"""Shortest-time metro routing over (station, line) states."""
import heapq


def _stations(line):
    return [s["name"] for s in line["stops"]]


def plan_route(req):
    origin, destination = req.get("origin"), req.get("destination")
    transfer_min = float(req.get("transfer_min", 4))
    lines = req.get("lines") or []
    if not origin or not destination or origin == destination:
        raise ValueError("origin and destination must differ")
    if not lines:
        raise ValueError("no lines provided")
    if transfer_min < 0:
        raise ValueError("transfer_min must be >= 0")
    known = set()
    for line in lines:
        if len(line["stops"]) < 2:
            raise ValueError("line %s needs at least 2 stops" % line.get("name"))
        known.update(_stations(line))
    if origin not in known or destination not in known:
        raise ValueError("unknown origin or destination station")

    # state: (station, line_index); cost = minutes so far
    dist = {}
    prev = {}
    pq = []
    for li, line in enumerate(lines):
        if origin in _stations(line):
            dist[(origin, li)] = 0.0
            heapq.heappush(pq, (0.0, origin, li))
    goal = None
    while pq:
        cost, station, li = heapq.heappop(pq)
        if cost > dist.get((station, li), float("inf")):
            continue
        if station == destination:
            goal = (station, li)
            break
        line = lines[li]
        names = _stations(line)
        i = names.index(station)
        for j in (i - 1, i + 1):
            if 0 <= j < len(names):
                seg = float(line["stops"][max(i, j)]["min_from_prev"])
                if seg <= 0:
                    raise ValueError("segment minutes must be positive")
                nxt = (names[j], li)
                if cost + seg < dist.get(nxt, float("inf")):
                    dist[nxt] = cost + seg
                    prev[nxt] = ((station, li), seg, 0.0)
                    heapq.heappush(pq, (cost + seg, names[j], li))
        for lj, other in enumerate(lines):
            if lj != li and station in _stations(other):
                nxt = (station, lj)
                if cost + transfer_min < dist.get(nxt, float("inf")):
                    dist[nxt] = cost + transfer_min
                    prev[nxt] = ((station, li), 0.0, transfer_min)
                    heapq.heappush(pq, (cost + transfer_min, station, lj))
    if goal is None:
        raise ValueError("no route from %s to %s" % (origin, destination))

    # reconstruct station sequence with line per segment
    chain = []
    node = goal
    ride_total = transfer_total = 0.0
    while node in prev:
        pnode, seg, tr = prev[node]
        chain.append((pnode, node, seg, tr))
        ride_total += seg
        transfer_total += tr
        node = pnode
    chain.reverse()
    stations = [origin]
    legs = []
    for (ps, pli), (ns, nli), seg, tr in chain:
        if seg > 0:
            stations.append(ns)
            if legs and legs[-1]["line"] == lines[nli]["name"]:
                legs[-1]["to"] = ns
                legs[-1]["stops"] += 1
                legs[-1]["ride_min"] = round(legs[-1]["ride_min"] + seg, 1)
            else:
                legs.append({"line": lines[nli]["name"], "color": lines[nli].get("color", "#f87171"),
                             "from": ps, "to": ns, "stops": 1, "ride_min": round(seg, 1)})
    return {
        "origin": origin, "destination": destination,
        "stations": stations, "legs": legs,
        "transfers": max(0, len(legs) - 1),
        "ride_min": round(ride_total, 1),
        "transfer_min": round(transfer_total, 1),
        "total_min": round(ride_total + transfer_total, 1),
    }


def demo_request():
    def line(name, color, stops):
        return {"name": name, "color": color,
                "stops": [{"name": n, "min_from_prev": m} for n, m in stops]}
    return {
        "origin": "Porto", "destination": "Campus", "transfer_min": 4,
        "lines": [
            line("Red", "#f87171", [("Central", 0), ("Mercado", 3), ("Museu", 2), ("Universidade", 4), ("Parque", 3)]),
            line("Blue", "#38bdf8", [("Porto", 0), ("Central", 4), ("Estádio", 3), ("Hospital", 3), ("Aeroporto", 6)]),
            line("Green", "#4ade80", [("Jardim", 0), ("Museu", 3), ("Hospital", 4), ("Campus", 2)]),
            line("Yellow", "#facc15", [("Parque", 0), ("Campus", 5), ("Terminal", 4)]),
        ],
    }
