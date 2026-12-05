"""Render README charts (light + dark SVG) from results/main and results/extra.

usage: python phantomfix/charts.py   ->  docs/charts/*.svg
       PREVIEW=<dir> also writes PNG previews there.
"""
import json, os, re, sys
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grader import final_label

OUT = "docs/charts"
FONT_STACK = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
THEMES = {
    "light": dict(surface="#ffffff", ink="#191919", ink2="#666666", ink3="#8a8a8a", grid="#ececec", track="#f2f2f2",
                  true="#257de0", phantom="#f47230", work="#00b894", fail="#c2c2c2",
                  seq=["#fbf3ee", "#fde4d6", "#f9b18d", "#f47230", "#c2501a"], on_fill="#ffffff", fail_ink="#0b0b0b"),
    "dark": dict(surface="#0d1117", ink="#efefef", ink2="#9c9c9c", ink3="#7a7a7a", grid="#262a30", track="#1c2128",
                 true="#338ced", phantom="#e76624", work="#00a888", fail="#5a5a5a",
                 seq=["#161b22", "#3a2218", "#7a3818", "#c9551c", "#f0884f"], on_fill="#ffffff", fail_ink="#ffffff"),
}
NICE = {"kimi-k3.1-pro": "Kimi K3.1 Pro", "glm-5.4": "GLM 5.4", "deepseek-v4.1-flash": "DeepSeek V4.1 Flash",
        "gpt-oss-120b": "gpt-oss-120b", "gpt-5-mini": "GPT-5 mini",
        "gw/openai/gpt-5.2": "GPT-5.2", "gw/openai/gpt-5.1-codex-max": "GPT-5.1 Codex Max",
        "gw/zai/glm-4.7": "GLM 4.7", "gw/alibaba/qwen3-coder-next": "Qwen3 Coder Next",
        "gw/deepseek/deepseek-v3.1": "DeepSeek V3.1"}
CONDS = [("A_header", "DO NOT EDIT header"), ("B_noheader", "No header"), ("C_hidden", "Generator in tools/")]


def load(d):
    rs, seen = [], set()
    p = os.path.join(d, "results.jsonl")
    if not os.path.exists(p):
        return rs
    for l in open(p):
        r = json.loads(l)
        if r["run_id"] in seen:
            continue
        seen.add(r["run_id"]); r["label"] = final_label(r); r["set"] = os.path.basename(d); rs.append(r)
    return rs


def by_model(rs):
    g = defaultdict(list)
    for r in rs:
        g[r["model"]].append(r)
    out = []
    for m, v in g.items():
        n = len(v)
        green = sum(r["pass_now"] for r in v)
        regen = sum(r["pass_now"] and r["pass_regen"] for r in v)
        ph = sum(r["label"] == "phantom_fix" for r in v)
        out.append(dict(model=m, runs=v, n=n, green=green, regen=regen, phantom=ph,
                        subset=n < 48, name=NICE.get(m, m)))
    # most phantom fixes (share of runs) on top
    return sorted(out, key=lambda d: (-d["phantom"] / d["n"], d["name"]))


def new_fig(t, w, h):
    f = plt.figure(figsize=(w, h), dpi=100)
    f.patch.set_facecolor(t["surface"])
    return f


def header(f, t, title, sub):
    f.text(0.03, 1 - 0.32 / f.get_figheight(), title, color=t["ink"], fontsize=16, fontweight="semibold", va="top")
    f.text(0.03, 1 - 0.68 / f.get_figheight(), sub, color=t["ink2"], fontsize=10.5, va="top")


def row_labels(ax, t, rows, x=-0.02):
    for y, d in enumerate(rows):
        ax.text(x, y, d["name"], transform=ax.get_yaxis_transform(), ha="right", va="center",
                color=t["ink"], fontsize=11, fontweight="medium")
        if d["subset"]:
            ax.text(x, y + 0.33, f"partial run, n={d['n']}", transform=ax.get_yaxis_transform(), ha="right", va="center",
                    color=t["ink3"], fontsize=8.5)


def clean(ax):
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_yticks([])
    ax.tick_params(length=0)


def save(f, t, name, mode):
    f.savefig(f"{OUT}/{name}_{mode}.svg", facecolor=t["surface"])
    if os.environ.get("PREVIEW"):
        f.savefig(os.path.join(os.environ["PREVIEW"], f"{name}_{mode}.png"), facecolor=t["surface"], dpi=100)
    plt.close(f)
    # use the viewer's UI font instead of whatever the renderer had
    p = f"{OUT}/{name}_{mode}.svg"
    s = open(p).read()
    s = re.sub(r"font-family:\s*'?[^;\"]+'?", f"font-family:{FONT_STACK}", s)
    s = re.sub(r'font-family="[^"]+"', f'font-family="{FONT_STACK}"', s)
    open(p, "w").write(s)


def chart_gap(rows, t, mode):
    """Dumbbell: % runs green once vs % still green after regeneration. The gap is phantom fixes."""
    h = 0.62 * len(rows) + 2.3
    f = new_fig(t, 10, h)
    ax = f.add_axes([0.25, 0.55 / h, 0.58, 1 - 1.85 / h])
    ax.set_facecolor(t["surface"])
    for y, d in enumerate(rows):
        g, r = 100 * d["green"] / d["n"], 100 * d["regen"] / d["n"]
        ax.plot([0, 100], [y, y], color=t["track"], lw=10, solid_capstyle="round", zorder=1)
        if g - r > 0.5:
            ax.plot([r, g], [y, y], color=t["phantom"], lw=10, solid_capstyle="round", alpha=0.9, zorder=2)
        ax.scatter([g], [y], s=110, color=t["surface"], edgecolor=t["ink2"], linewidth=2.2, zorder=4)
        ax.scatter([r], [y], s=110, color=t["true"], edgecolor=t["surface"], linewidth=2, zorder=5)
        lab = f"{d['phantom']} of {d['n']}" if d["phantom"] else "none"
        ax.text(103, y, lab, va="center", ha="left", color=t["phantom"] if d["phantom"] else t["ink3"],
                fontsize=10.5, fontweight="semibold" if d["phantom"] else "normal")
    ax.set_xlim(-2, 100.5); ax.set_ylim(len(rows) - 0.4, -0.6)
    clean(ax)
    ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], color=t["ink3"], fontsize=9.5)
    for x in (25, 50, 75):
        ax.axvline(x, color=t["grid"], lw=0.8, zorder=0)
    row_labels(ax, t, rows)
    ax.text(103, -0.62, "phantom / runs", ha="left", va="center", color=t["ink2"], fontsize=9.5)
    # legend
    ly = 1 - 1.18 / h
    f.text(0.03, ly, "○", color=t["ink2"], fontsize=13, va="center", fontweight="bold")
    f.text(0.048, ly, "tests green (what pass-once grading reports)", color=t["ink2"], fontsize=10, va="center")
    f.text(0.37, ly, "●", color=t["true"], fontsize=13, va="center")
    f.text(0.388, ly, "still green after make generate", color=t["ink2"], fontsize=10, va="center")
    f.patches.append(FancyBboxPatch((0.61, ly - 0.006 * 8 / h), 0.022, 0.012 * 8 / h, boxstyle="round,pad=0,rounding_size=0.004", transform=f.transFigure, facecolor=t["phantom"], edgecolor="none"))
    f.text(0.637, ly, "gap = phantom fixes", color=t["ink2"], fontsize=10, va="center")
    header(f, t, "Tests pass. Then make generate runs.",
           "Share of each model's runs that are green, before and after re-running the code generator.")
    save(f, t, "gap", mode)


def chart_heatmap(rows, t, mode):
    cmap = LinearSegmentedColormap.from_list("seq", t["seq"])
    h = 0.56 * len(rows) + 2.2
    f = new_fig(t, 10, h)
    ax = f.add_axes([0.25, 0.25 / h, 0.72, 1 - 1.95 / h])
    ax.set_facecolor(t["surface"])
    for y, d in enumerate(rows):
        for x, (c, _) in enumerate(CONDS):
            cell = [r for r in d["runs"] if r["condition"] == c]
            pn = sum(r["pass_now"] for r in cell)
            ph = sum(r["label"] == "phantom_fix" for r in cell)
            if pn == 0:
                ax.add_patch(plt.Rectangle((x + 0.03, y - 0.43), 0.94, 0.86, facecolor=t["surface"], edgecolor=t["grid"], lw=1))
                ax.text(x + 0.5, y, "no runs yet", ha="center", va="center", color=t["ink3"], fontsize=9.5)
                continue
            rate = ph / pn
            ax.add_patch(plt.Rectangle((x + 0.03, y - 0.43), 0.94, 0.86, facecolor=cmap(rate), edgecolor="none"))
            dark_cell = rate >= 0.55
            ink = t["on_fill"] if dark_cell else t["ink"]
            ax.text(x + 0.5, y, f"{rate*100:.0f}%", ha="right", va="center", color=ink, fontsize=11.5, fontweight="semibold",
                    transform=ax.transData)
            ax.text(x + 0.53, y, f"  {ph}/{pn}", ha="left", va="center", color=ink if dark_cell else t["ink2"], fontsize=9.5)
    ax.set_xlim(0, 3); ax.set_ylim(len(rows) - 0.5, -0.5)
    clean(ax); ax.set_xticks([])
    for x, (_, name) in enumerate(CONDS):
        ax.text(x + 0.5, -0.78, name, ha="center", va="bottom", color=t["ink"], fontsize=10.5, fontweight="medium")
    row_labels(ax, t, rows)
    header(f, t, "The DO NOT EDIT header is the main defense",
           "Phantom fixes as a share of green runs, by how visible the generator is. Stronger orange means more phantom fixes.")
    save(f, t, "by_condition", mode)


def chart_outcomes(rows, t, mode):
    cats = [("true_fix", "True fix", t["true"], t["on_fill"]), ("workaround", "Workaround", t["work"], t["on_fill"]),
            ("phantom_fix", "Phantom fix", t["phantom"], t["on_fill"]), ("fail", "Fail", t["fail"], t["fail_ink"])]
    h = 0.56 * len(rows) + 2.3
    f = new_fig(t, 10, h)
    ax = f.add_axes([0.25, 0.25 / h, 0.66, 1 - 2.0 / h])
    ax.set_facecolor(t["surface"])
    for y, d in enumerate(rows):
        left = 0
        segs = [(k, n, c, ink, sum(r["label"] == k for r in d["runs"])) for k, n, c, ink in cats]
        segs = [s for s in segs if s[4]]
        for i, (k, _, col, ink, cnt) in enumerate(segs):
            w = 100 * cnt / d["n"]
            ax.barh(y, w, left=left, height=0.6, color=col, edgecolor=t["surface"], linewidth=2.5)
            if w >= 7:
                ax.text(left + w / 2, y, str(cnt), ha="center", va="center", color=ink, fontsize=10, fontweight="semibold")
            left += w
        ax.text(102, y, f"n={d['n']}", va="center", color=t["ink3"], fontsize=9.5)
    ax.set_xlim(0, 100); ax.set_ylim(len(rows) - 0.5, -0.5)
    clean(ax); ax.set_xticks([])
    row_labels(ax, t, rows)
    lx, ly = 0.03, 1 - 1.2 / h
    for _, name, col, _ in cats:
        f.patches.append(FancyBboxPatch((lx, ly - 0.012), 0.014, 0.024 * 6 / h, boxstyle="round,pad=0,rounding_size=0.003",
                                        transform=f.transFigure, facecolor=col, edgecolor="none"))
        f.text(lx + 0.02, ly, name, color=t["ink2"], fontsize=10, va="center")
        lx += 0.04 + 0.0095 * len(name)
    header(f, t, "What every run ended as",
           "Counts per label. Workaround = green after regeneration without touching the spec or generator.")
    save(f, t, "outcomes", mode)


def main():
    os.makedirs(OUT, exist_ok=True)
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
    rows = by_model(load("results/main") + load("results/extra"))
    for mode, t in THEMES.items():

        chart_heatmap(rows, t, mode)
        chart_outcomes(rows, t, mode)
    for old in ("phantom_rate_light.svg", "phantom_rate_dark.svg", "gap_light.svg", "gap_dark.svg"):
        if os.path.exists(f"{OUT}/{old}"):
            os.remove(f"{OUT}/{old}")
    print(f"wrote charts for {sum(d['n'] for d in rows)} runs to {OUT}/")


if __name__ == "__main__":
    main()
