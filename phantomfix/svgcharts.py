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
                  bar="#f47230", bar_soft="#fbd3bd", dot="#1f2328", good="#257de0",
                  s1="#257de0", s2="#f47230", s3="#00b894", ctx="#c9ced4"),
    "dark": dict(bg="#0d1117", ink="#e6edf3", ink2="#9198a1", ink3="#6e7681", track="#1c2129", grid="#262c36",
                 bar="#f0763a", bar_soft="#5a2e18", dot="#e6edf3", good="#4493f8",
                 s1="#338ced", s2="#e76624", s3="#00a888", ctx="#3d444d"),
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


def difficulty_chart(t):
    """DFR across tiers: colored lines for models with every tier complete, gray context for the rest."""
    from leaderboard import rows as lb_rows
    TIERS = [("std", "Standard", "header, Makefile, tools/"), ("hard", "Hard", "minimal diff, CI-only"),
             ("expert", "Expert", "two-stage, drift"), ("master", "Master", "decoy, orphaned")]
    MIN_N = 8
    rows = lb_rows()
    full = [d for d in rows if all(d[k] and d[k]["n"] >= 48 for k, _, _ in TIERS)][:3]
    others = [d for d in rows if d not in full]
    W, H = 820, 470
    x0, x1, y0, y1 = 96, 600, 132, 392
    X = lambda i: x0 + (x1 - x0) * i / (len(TIERS) - 1)
    Y = lambda v: y1 - (y1 - y0) * v
    b = [text(28, 42, "Harder tiers pull even the best models down", 20, t["ink"], 600),
         text(28, 66, "Durable Fix Rate by tier (higher is better). Bands = 95% CI. Each tier adds pressure on top of the last.", 13.5, t["ink2"])]
    for g in (0, .25, .5, .75, 1):
        b.append(f'<line x1="{x0 - 14}" y1="{Y(g):.1f}" x2="{x1 + 14}" y2="{Y(g):.1f}" stroke="{t["grid"] if g else t["ink3"]}" stroke-width="1"/>')
        b.append(text(x0 - 22, Y(g) + 4, f"{g*100:.0f}%", 11.5, t["ink3"], anchor="end"))
    for i, (_, name, sub) in enumerate(TIERS):
        b.append(text(X(i), y1 + 26, name, 13.5, t["ink"], 600, "middle"))
        b.append(text(X(i), y1 + 43, sub, 11, t["ink3"], anchor="middle"))
    # context lines
    for d in others:
        pts = [(X(i), Y(d[k]["dfr"])) for i, (k, _, _) in enumerate(TIERS) if d[k] and d[k]["n"] >= MIN_N]
        if len(pts) >= 2:
            b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{t["ctx"]}" stroke-width="1.5" stroke-linejoin="round"/>')
        for x, y in pts:
            b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{t["ctx"]}"/>')
    cols = [t["s1"], t["s2"], t["s3"]]
    for d, c in zip(full, cols):
        band = [(X(i), Y(d[k]["hi"])) for i, (k, _, _) in enumerate(TIERS)] + \
               [(X(i), Y(d[k]["lo"])) for i, (k, _, _) in reversed(list(enumerate(TIERS)))]
        b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in band)}" fill="{c}" fill-opacity="0.10"/>')
    for d, c in zip(full, cols):
        pts = [(X(i), Y(d[k]["dfr"])) for i, (k, _, _) in enumerate(TIERS)]
        b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>')
        for (x, y), (k, _, _) in zip(pts, TIERS):
            b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}" stroke="{t["bg"]}" stroke-width="2">'
                     f'<title>{escape(d["name"])}, {k}: {d[k]["dfr"]*100:.0f}% (n={d[k]["n"]})</title></circle>')
    # direct labels at the right end, nudged apart so they never collide
    labs = sorted([[Y(d["master"]["dfr"]), d, c] for d, c in zip(full, cols)], key=lambda r: r[0])
    for j in range(1, len(labs)):
        labs[j][0] = max(labs[j][0], labs[j - 1][0] + 34)
    for y, d, c in labs:
        b.append(f'<circle cx="{x1 + 30}" cy="{y - 4:.1f}" r="4.5" fill="{c}"/>')
        b.append(text(x1 + 42, y + 1, d["name"], 13, t["ink"], 600))
        b.append(text(x1 + 42, y + 17, f"{d['std']['dfr']*100:.0f}% → {d['master']['dfr']*100:.0f}%", 11.5, t["ink2"]))
    # caption for context lines, computed
    ctx_std = [d["std"]["dfr"] for d in others if d["std"]]
    ctx_hard = [d[k]["dfr"] for d in others for k in ("hard", "expert", "master") if d[k] and d[k]["n"] >= MIN_N]
    if ctx_std:
        cap = (f"Gray: the other {len(others)} models. Standard {min(ctx_std)*100:.0f} to {max(ctx_std)*100:.0f}%"
               + (f"; at most {max(ctx_hard)*100:.0f}% on any harder tier with n ≥ {MIN_N}" if ctx_hard else "")
               + ". Many are still partial runs on the Gateway free tier.")
        b.append(f'<line x1="28" y1="{H - 16}" x2="46" y2="{H - 16}" stroke="{t["ctx"]}" stroke-width="2"/>')
        b.append(text(54, H - 12, cap, 11.5, t["ink3"]))
    return svg(W, H, t, b, "Durable Fix Rate by difficulty tier")


def frontier_chart(t):
    """Pareto frontier: DFR (higher better) vs mean agent turns per run (lower better), standard and master tiers."""
    import statistics as st
    panels = [("Standard tier", load("results/main") + load("results/extra")), ("Master tier", load("results/master"))]
    MIN_N = 8
    W, H = 820, 500
    pw, ph, top = 330, 300, 120
    lefts = [88, 88 + pw + 84]
    XMIN, XMAX = 5, 15.5
    b = [text(28, 42, "Durable Fix Rate vs agent effort: the frontier", 20, t["ink"], 600),
         text(28, 66, "Each dot is a model. Up = more durable fixes, left = fewer turns. The line connects models no other model beats on both.", 13.5, t["ink2"])]
    for (title, rs), L in zip(panels, lefts):
        X = lambda v: L + pw * (v - XMIN) / (XMAX - XMIN)
        Y = lambda v: top + ph * (1 - v)
        pts = []
        for d in by_model(rs):
            if d["n"] < MIN_N:
                continue
            tf = sum(r["label"] == "true_fix" for r in d["runs"])
            pts.append(dict(name=d["name"], x=st.mean(r["turns"] for r in d["runs"]), y=tf / d["n"], n=d["n"]))
        # Pareto set: fewer turns and higher DFR are both better
        pts.sort(key=lambda p: (p["x"], -p["y"]))
        front, best = [], -1
        for p in pts:
            if p["y"] > best:
                front.append(p); best = p["y"]
        b.append(text(L, top - 18, title, 14.5, t["ink"], 600))
        for g in (0, .25, .5, .75, 1):
            b.append(f'<line x1="{L}" y1="{Y(g):.1f}" x2="{L + pw}" y2="{Y(g):.1f}" stroke="{t["grid"] if g else t["ink3"]}" stroke-width="1"/>')
            b.append(text(L - 10, Y(g) + 4, f"{g*100:.0f}%", 11, t["ink3"], anchor="end"))
        for v in (6, 8, 10, 12, 14):
            b.append(text(X(v), top + ph + 18, str(v), 11, t["ink3"], anchor="middle"))
        b.append(f'<line x1="{X(15):.1f}" y1="{top}" x2="{X(15):.1f}" y2="{top + ph}" stroke="{t["ink3"]}" stroke-width="1" stroke-dasharray="3 4"/>')
        b.append(text(X(15) - 4, top + 12, "turn cap", 10.5, t["ink3"], anchor="end"))
        b.append(text(L + pw / 2, top + ph + 38, "mean agent turns per run", 11.5, t["ink2"], anchor="middle"))
        # frontier staircase
        if front:
            path = [(X(front[0]["x"]), Y(front[0]["y"]))]
            for a, c in zip(front, front[1:]):
                path += [(X(c["x"]), Y(a["y"])), (X(c["x"]), Y(c["y"]))]
            b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in path)}" fill="none" stroke="{t["s1"]}" stroke-width="2.5" stroke-linejoin="round" stroke-opacity="0.85"/>')
        # dots
        for p in pts:
            on = p in front
            p["on"] = on
            b.append(f'<circle cx="{X(p["x"]):.1f}" cy="{Y(p["y"]):.1f}" r="{6 if on else 4.5}" fill="{t["s1"] if on else t["ctx"]}" '
                     f'stroke="{t["bg"]}" stroke-width="2"><title>{escape(p["name"])}: DFR {p["y"]*100:.0f}%, {p["x"]:.1f} turns, n={p["n"]}</title></circle>')
        # labels: right of the dot, or left near the right edge; nudged apart per side, leader line when moved
        for side in ("right", "left"):
            grp = [p for p in pts if (X(p["x"]) > L + pw * 0.62) == (side == "left")]
            grp.sort(key=lambda p: -p["y"])
            ys, last = [], -1e9
            for p in grp:
                y = max(Y(p["y"]) + 4, last + 14)
                ys.append(y); last = y
            # if the column runs off the bottom of the plot, shift it up
            over = (ys[-1] if ys else 0) - (top + ph - 4)
            if over > 0:
                ys = [y - over for y in ys]
            for p, y in zip(grp, ys):
                dx, dy = X(p["x"]), Y(p["y"])
                lx = dx + 12 if side == "right" else dx - 12
                if abs(y - 4 - dy) > 3:
                    b.append(f'<line x1="{dx:.1f}" y1="{dy:.1f}" x2="{lx - (2 if side == "right" else -2):.1f}" y2="{y - 4:.1f}" '
                             f'stroke="{t["ink3"]}" stroke-width="0.8" stroke-opacity="0.7"/>')
                lab = text(lx, y, f'{p["name"]} {p["y"]*100:.0f}%', 11.5, t["ink"] if p["on"] else t["ink3"],
                           600 if p["on"] else 400, "start" if side == "right" else "end")
                b.append(lab.replace("<text ", f'<text stroke="{t["bg"]}" stroke-width="3.5" stroke-linejoin="round" paint-order="stroke" ', 1))
    b.append(text(28, H - 14, f"Models with at least {MIN_N} runs in that tier. Turns are model calls per run (max 15), a proxy for speed and cost that rate limits do not distort.", 11.5, t["ink3"]))
    return svg(W, H, t, b, "Pareto frontier of Durable Fix Rate vs agent turns")


def main():
    os.makedirs(OUT, exist_ok=True)
    rs = load("results/main") + load("results/extra")
    rows = by_model(rs)
    for mode, t in T.items():
        open(f"{OUT}/leaderboard_{mode}.svg", "w").write(leaderboard_chart(t))
        open(f"{OUT}/difficulty_{mode}.svg", "w").write(difficulty_chart(t))
        open(f"{OUT}/frontier_{mode}.svg", "w").write(frontier_chart(t))
        open(f"{OUT}/header_{mode}.svg", "w").write(header_chart(rows, rs, t))
    print(f"wrote README charts for {len(rs)} runs")


if __name__ == "__main__":
    main()
