"""Deterministic SVG bar chart of leg minutes."""


def grafico_svg(res):
    legs = res["legs"]
    maxv = max([l["ride_min"] for l in legs] + [res["transfer_min"], 1])
    rows = [(l["line"] + " " + l["from"] + "→" + l["to"], l["ride_min"], l["color"]) for l in legs]
    if res["transfer_min"]:
        rows.append(("transfers", res["transfer_min"], "#e2e8f0"))
    h = 90 + len(rows) * 54
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d" font-family="sans-serif">' % h,
           '<rect width="760" height="%d" fill="#0b1220"/>' % h,
           '<text x="32" y="44" fill="#eef4fb" font-size="24" font-weight="bold">ARA 1802 · minutes per leg</text>']
    for i, (label, val, color) in enumerate(rows):
        y = 72 + i * 54
        wdt = val / maxv * 380
        out.append('<text x="32" y="%d" fill="#c8d6e4" font-size="16">%s</text>' % (y + 20, label))
        out.append('<rect x="300" y="%d" width="%.1f" height="26" rx="13" fill="%s"/>' % (y, wdt, color))
        out.append('<text x="%.1f" y="%d" fill="#eef4fb" font-size="16" font-weight="bold">%.1f min</text>' % (312 + wdt, y + 20, val))
    out.append("</svg>")
    return "\n".join(out) + "\n"
