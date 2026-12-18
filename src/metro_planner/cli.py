import json
import sys

from . import __version__
from .core import demo_request, plan_route
from .grafico import grafico_svg


def print_result(res):
    print("%s -> %s · %s" % (res["origin"], res["destination"], " → ".join(res["stations"])))
    for leg in res["legs"]:
        print("%-8s %s -> %s · %d stops · %.1f min" % (leg["line"], leg["from"], leg["to"], leg["stops"], leg["ride_min"]))
    print("total %.1f min (ride %.1f + transfer %.1f) · %d transfers · %d stations"
          % (res["total_min"], res["ride_min"], res["transfer_min"], res["transfers"], len(res["stations"])))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1802 " + __version__)
        elif cmd == "demo":
            print("ARA 1802 — Metro Line Planner (demo, 2026-12-18)")
            print_result(plan_route(demo_request()))
        elif cmd == "route":
            if len(args) < 2:
                print("usage: ara1802 route exemplo/metro.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(plan_route(json.load(fh)))
        elif cmd == "grafico":
            svg = grafico_svg(plan_route(demo_request()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("grafico written to " + args[1])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1802 [demo|route <file>|grafico [path]|serve|--version]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
