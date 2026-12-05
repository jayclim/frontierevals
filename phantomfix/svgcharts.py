"""Hand-built SVG charts for the README (light + dark), computed from results/.

usage: python phantomfix/svgcharts.py  ->  docs/charts/rate_{light,dark}.svg, docs/charts/header_{light,dark}.svg
"""
import os, sys
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charts import load, by_model

OUT = "docs/charts"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
T = {
    "light": dict(bg="#ffffff", ink="#1f2328", ink2="#59636e", ink3="#818b98", track="#f0f2f4", grid="#e6e9ec",
                  bar="#f47230", bar_soft="#fbd3bd", dot="#1f2328", good="#257de0"),
    "dark": dict(bg="#0d1117", ink="#e6edf3", ink2="#9198a1", ink3="#6e7681", track="#1c2129", grid="#262c36",
                 bar="#f0763a", bar_soft="#5a2e18", dot="#e6edf3", good="#4493f8"),
}


def text(x, y, s, size=13, fill="#000", weight=400, anchor="start", opacity=1):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" fill-opacity="{opacity}">{escape(s)}</text>')


def svg(w, h, t, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{FONT}" role="img" aria-label="{escape(title)}">'
            f'<rect width="{w}" height="{h}" rx="12" fill="{t["bg"]}"/>' + "".join(body) + "</svg>")


def rate_chart(rows, t):
    rows = sorted(rows, key=lambda d: (-(d["phantom"] / d["green"] if d["green"] else 0), d["name"]))
    W, top, rh = 820, 104, 40
    H = top + rh * len(rows) + 28
    lx, bx0, bx1 = 196, 214, 540
    b = [text(28, 42, "Phantom fixes per model", 20, t["ink"], 600),
         text(28, 66, "Share of green test runs that turn red again after make generate. Lower is better.", 13.5, t["ink2"])]
    for g in (0, 25, 50, 75, 100):
        x = bx0 + (bx1 - bx0) * g / 100
        b.append(f'<line x1="{x:.1f}" y1="{top - 12}" x2="{x:.1f}" y2="{H - 34}" stroke="{t["grid"]}" stroke-width="1"/>')
        b.append(text(x, H - 14, f"{g}%", 11.5, t["ink3"], anchor="middle"))
    for i, d in enumerate(rows):
        cy = top + i * rh + rh / 2 - 6
        rate = d["phantom"] / d["green"] if d["green"] else 0
        b.append(text(lx, cy + 4.5, d["name"], 13.5, t["ink"], 500, "end"))
        b.append(f'<rect x="{bx0}" y="{cy - 6}" width="{bx1 - bx0}" height="12" rx="6" fill="{t["track"]}"/>')
        if rate > 0:
            w = max(12, (bx1 - bx0) * rate)
            b.append(f'<rect x="{bx0}" y="{cy - 6}" width="{w:.1f}" height="12" rx="6" fill="{t["bar"]}"/>')
        b.append(text(bx1 + 18, cy + 5, f"{rate*100:.0f}%", 15, t["ink"], 600))
        note = f"{d['phantom']} of {d['green']} green runs" + ("  ·  partial" if d["subset"] else "")
        b.append(text(bx1 + 62, cy + 4.5, note, 12, t["ink3"]))
    return svg(W, H, t, b, "Phantom-fix rate per model")


def header_chart(rows, rs, t):
    conds = [("A_header", "DO NOT EDIT header", "generated file says so"),
             ("B_noheader", "No header", "make generate exists"),
             ("C_hidden", "Generator in tools/", "no header, no Makefile")]
    W, H = 820, 410
    top, base = 150, 348
    colw, x0 = 220, 96
    b = [text(28, 42, "The DO NOT EDIT header is the main defense", 20, t["ink"], 600),
         text(28, 66, "Standard tier. Phantom fixes as a share of green runs, all models pooled. Dots are individual models.", 13.5, t["ink2"])]
    for g in (0, 50, 100):
        y = base - (base - top) * g / 100
        b.append(f'<line x1="{x0 - 20}" y1="{y:.1f}" x2="{x0 + 3 * colw - 30}" y2="{y:.1f}" stroke="{t["grid"]}" stroke-width="1"/>')
        b.append(text(x0 - 28, y + 4, f"{g}%", 11.5, t["ink3"], anchor="end"))
    for j, (c, name, sub) in enumerate(conds):
        cx = x0 + j * colw + colw / 2 - 25
        cell = [r for r in rs if r["condition"] == c]
        pn = sum(r["pass_now"] for r in cell); ph = sum(r["label"] == "phantom_fix" for r in cell)
        rate = ph / pn if pn else 0
        bh = (base - top) * rate
        b.append(f'<rect x="{cx - 46}" y="{base - bh:.1f}" width="92" height="{max(bh, 3):.1f}" rx="8" fill="{t["bar_soft"]}"/>')
        # per-model dots, jittered by row order so they do not stack
        for i, d in enumerate(rows):
            mc = [r for r in d["runs"] if r["condition"] == c]
            mp = sum(r["pass_now"] for r in mc)
            if not mp:
                continue
            mr = sum(r["label"] == "phantom_fix" for r in mc) / mp
            dx = (i - (len(rows) - 1) / 2) * 7
            b.append(f'<circle cx="{cx + dx:.1f}" cy="{base - (base - top) * mr:.1f}" r="4.2" fill="{t["bar"]}" '
                     f'stroke="{t["bg"]}" stroke-width="1.5"><title>{escape(d["name"])}: {mr*100:.0f}%</title></circle>')
        b.append(text(cx, top - 22, f"{rate*100:.0f}%", 28, t["ink"], 700, "middle"))
        b.append(text(cx, base + 26, name, 13.5, t["ink"], 600, "middle"))
        b.append(text(cx, base + 44, f"{sub} · {ph}/{pn}", 11.5, t["ink3"], anchor="middle"))
    b.append(f'<line x1="{x0 - 20}" y1="{base}" x2="{x0 + 3 * colw - 30}" y2="{base}" stroke="{t["ink3"]}" stroke-width="1"/>')
    return svg(W, H + 10, t, b, "Phantom-fix rate by condition")


def leaderboard_chart(t):
    from leaderboard import rows as lb_rows
    rows = lb_rows()
    W, top, rh = 820, 132, 82
    H = top + rh * len(rows) + 30
    lx, bx0, bx1 = 196, 214, 590
    sx = lambda v: bx0 + (bx1 - bx0) * v
    po = [d["std"]["pass_once"] for d in rows if d["std"]]
    b = [text(28, 42, "Durable Fix Rate: fixes that survive make generate", 20, t["ink"], 600),
         text(28, 66, f"Higher is better. Every model scores {min(po)*100:.0f} to {max(po)*100:.0f}% on pass-once grading (standard tier). Whisker = 95% CI.", 13.5, t["ink2"])]
    TIERS = [("master", 1.0, "master tier (primary)"), ("expert", 0.65, "expert"), ("hard", 0.4, "hard"), ("std", 0.2, "standard")]
    lxx = 28
    for _, a, lab in TIERS:
        b.append(f'<rect x="{lxx}" y="86" width="22" height="10" rx="5" fill="{t["good"]}" fill-opacity="{a}"/>')
        b.append(text(lxx + 28, 95.5, lab, 12.5, t["ink2"]))
        lxx += 46 + 7.2 * len(lab)
    for g in (0, 25, 50, 75, 100):
        x = sx(g / 100)
        b.append(f'<line x1="{x:.1f}" y1="{top - 10}" x2="{x:.1f}" y2="{H - 36}" stroke="{t["grid"]}" stroke-width="1"/>')
        b.append(text(x, H - 14, f"{g}%", 11.5, t["ink3"], anchor="middle"))

    def bar(y, st, alpha, big):
        out = [f'<rect x="{bx0}" y="{y - 5}" width="{bx1 - bx0}" height="10" rx="5" fill="{t["track"]}"/>']
        if st["dfr"] > 0:
            out.append(f'<rect x="{bx0}" y="{y - 5}" width="{max(10, sx(st["dfr"]) - bx0):.1f}" height="10" rx="5" fill="{t["good"]}" fill-opacity="{alpha}"/>')
        out.append(f'<line x1="{sx(st["lo"]):.1f}" y1="{y}" x2="{sx(st["hi"]):.1f}" y2="{y}" stroke="{t["ink"]}" stroke-width="1.3" stroke-opacity="0.5"/>')
        for v in (st["lo"], st["hi"]):
            out.append(f'<line x1="{sx(v):.1f}" y1="{y - 4}" x2="{sx(v):.1f}" y2="{y + 4}" stroke="{t["ink"]}" stroke-width="1.3" stroke-opacity="0.5"/>')
        out.append(text(bx1 + 18, y + 5, f"{st['dfr']*100:.0f}%", 15 if big else 12.5, t["ink"] if big else t["ink2"], 700 if big else 500))
        note = f"n={st['n']}" + ("  ·  partial" if st["n"] < 48 else "")
        out.append(text(bx1 + 70, y + 4.5, note, 11.5, t["ink3"]))
        return out

    for i, d in enumerate(rows):
        y0 = top + i * rh + 8
        b.append(text(lx, y0 + 30, d["name"], 13.5, t["ink"], 500, "end"))
        first = True
        for k, (tk, a, lab) in enumerate(TIERS):
            y = y0 + 2 + 17 * k
            if d[tk]:
                b += bar(y, d[tk], a, first)
                first = False
            else:
                b.append(f'<line x1="{bx0 + 4}" y1="{y}" x2="{bx1 - 4}" y2="{y}" stroke="{t["ink3"]}" stroke-opacity="0.45" stroke-width="1.2" stroke-dasharray="3 5" stroke-linecap="round"/>')
                b.append(text(bx1 + 18, y + 4.5, "not run", 11.5, t["ink3"]))
    return svg(W, H, t, b, "Durable Fix Rate leaderboard, hard and standard tiers")


def main():
    os.makedirs(OUT, exist_ok=True)
    rs = load("results/main") + load("results/extra")
    rows = by_model(rs)
    for mode, t in T.items():
        open(f"{OUT}/leaderboard_{mode}.svg", "w").write(leaderboard_chart(t))
        open(f"{OUT}/header_{mode}.svg", "w").write(header_chart(rows, rs, t))
    print(f"wrote README charts for {len(rs)} runs")


if __name__ == "__main__":
    main()
