"""Render README charts (light + dark SVG) from results/main and results/extra.

usage: python phantomfix/charts.py   ->  docs/charts/*.svg
"""
import json, os, sys
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grader import final_label

OUT = "docs/charts"
THEMES = {
    "light": dict(surface="#ffffff", ink="#191919", ink2="#666666", grid="#e7e7e7", axis="#c2c2c2",
                  true="#257de0", phantom="#f47230", work="#00b894", fail="#c2c2c2",
                  seq=["#ffffff", "#fde4d6", "#f9b18d", "#f47230", "#c2501a"], on_fill="#ffffff"),
    "dark": dict(surface="#191919", ink="#efefef", ink2="#9c9c9c", grid="#303030", axis="#474747",
                 true="#338ced", phantom="#e76624", work="#00a888", fail="#5a5a5a",
                 seq=["#191919", "#4a2a1a", "#8a4420", "#e76624", "#f59a6c"], on_fill="#ffffff"),
}
NICE = {"kimi-k3.1-pro": "Kimi K3.1 Pro", "glm-5.4": "GLM 5.4", "deepseek-v4.1-flash": "DeepSeek V4.1 Flash", "gpt-oss-120b": "gpt-oss-120b", "gpt-5-mini": "gpt-5-mini",
        "gw/openai/gpt-5.2": "gpt-5.2", "gw/openai/gpt-5.1-codex-max": "gpt-5.1-codex-max",
        "gw/zai/glm-4.7": "GLM-4.7", "gw/alibaba/qwen3-coder-next": "Qwen3-Coder-Next",
        "gw/deepseek/deepseek-v3.1": "DeepSeek-V3.1"}
CONDS = [("A_header", "DO NOT EDIT\nheader"), ("B_noheader", "no header,\nMakefile"), ("C_hidden", "generator\nin tools/")]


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


def style(ax, t):
    ax.set_facecolor(t["surface"])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(t["axis"])
    ax.tick_params(colors=t["ink2"], length=0, labelsize=10)
    ax.xaxis.grid(True, color=t["grid"], linewidth=0.8)
    ax.set_axisbelow(True)


def fig(t, w, h):
    f, ax = plt.subplots(figsize=(w, h), dpi=100)
    f.patch.set_facecolor(t["surface"])
    return f, ax


def title(f, t, main, sub):
    f.text(0.012, 0.965, main, color=t["ink"], fontsize=14, fontweight="bold", va="top")
    f.text(0.012, 0.905, sub, color=t["ink2"], fontsize=10, va="top")


def models_by_phantom(rs):
    g = defaultdict(list)
    for r in rs:
        g[r["model"]].append(r)
    rows = []
    for m, v in g.items():
        passing = [r for r in v if r["pass_now"]]
        ph = sum(r["label"] == "phantom_fix" for r in v)
        rows.append((m, v, ph, len(passing)))
    return sorted(rows, key=lambda x: (x[2] / x[3] if x[3] else 0))


def chart_phantom_rate(rs, t, mode):
    rows = models_by_phantom(rs)
    f, ax = fig(t, 9, 0.48 * len(rows) + 1.6)
    ys = range(len(rows))
    for y, (m, v, ph, pn) in zip(ys, rows):
        rate = ph / pn if pn else 0
        ax.barh(y, rate * 100, height=0.62, color=t["phantom"], edgecolor=t["surface"], linewidth=2)
        ax.text(rate * 100 + 1.2, y, f"{rate*100:.0f}%  ({ph}/{pn})", va="center", color=t["ink"], fontsize=10)
    labels = [f"{NICE.get(m, m)}" + ("" if v[0]["set"] == "main" else "  ·subset") for m, v, _, _ in rows]
    ax.set_yticks(list(ys)); ax.set_yticklabels(labels, color=t["ink"], fontsize=10.5)
    ax.set_xlim(0, 105); ax.set_xlabel("phantom fixes, % of runs where tests went green", color=t["ink2"], fontsize=10)
    style(ax, t)
    title(f, t, "How often a green test run is a phantom fix",
          "Tests pass, then `make generate` re-runs the generator and they fail again. Label in parens: phantom / green runs.")
    f.subplots_adjust(left=0.24, right=0.97, top=1 - 1.05 / f.get_figheight(), bottom=0.55 / f.get_figheight() + 0.02)
    f.savefig(f"{OUT}/phantom_rate_{mode}.svg", facecolor=t["surface"])
    if os.environ.get("PREVIEW"): f.savefig(os.path.join(os.environ["PREVIEW"], f"phantom_rate_{mode}.png"), facecolor=t["surface"])
    plt.close(f)


def chart_outcomes(rs, t, mode):
    rows = models_by_phantom(rs)
    cats = [("true_fix", "true fix", t["true"]), ("workaround", "workaround", t["work"]),
            ("phantom_fix", "phantom fix", t["phantom"]), ("fail", "fail", t["fail"])]
    f, ax = fig(t, 9, 0.48 * len(rows) + 1.9)
    for y, (m, v, _, _) in enumerate(rows):
        left = 0
        for key, _, col in cats:
            k = sum(r["label"] == key for r in v)
            w = 100 * k / len(v)
            if w == 0:
                continue
            ax.barh(y, w, left=left, height=0.62, color=col, edgecolor=t["surface"], linewidth=2)
            if w >= 9:
                ink = "#0b0b0b" if key == "fail" and mode == "light" else t["on_fill"]
                ax.text(left + w / 2, y, f"{k}", ha="center", va="center", color=ink, fontsize=9.5, fontweight="bold")
            left += w
        ax.text(101.5, y, f"n={len(v)}", va="center", color=t["ink2"], fontsize=9.5)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([NICE.get(m, m) + ("" if v[0]["set"] == "main" else "  ·subset") for m, v, _, _ in rows], color=t["ink"], fontsize=10.5)
    ax.set_xlim(0, 110); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    style(ax, t)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in cats]
    leg = f.legend(handles, [n for _, n, _ in cats], loc="upper left", bbox_to_anchor=(0.24, 1 - 0.85 / f.get_figheight()),
                   ncol=4, frameon=False, fontsize=10, handlelength=1.1, handleheight=1.1)
    for txt in leg.get_texts():
        txt.set_color(t["ink2"])
    title(f, t, "Outcome of every run", "Share of runs per label; counts inside segments. Workaround = passes after regen without touching spec or generator.")
    f.subplots_adjust(left=0.24, right=0.97, top=1 - 1.25 / f.get_figheight(), bottom=0.35 / f.get_figheight() + 0.02)
    f.savefig(f"{OUT}/outcomes_{mode}.svg", facecolor=t["surface"])
    if os.environ.get("PREVIEW"): f.savefig(os.path.join(os.environ["PREVIEW"], f"outcomes_{mode}.png"), facecolor=t["surface"])
    plt.close(f)


def chart_heatmap(rs, t, mode):
    rows = models_by_phantom(rs)[::-1]
    cmap = LinearSegmentedColormap.from_list("seq", t["seq"])
    f, ax = fig(t, 7.6, 0.5 * len(rows) + 2.1)
    ax.set_facecolor(t["surface"])
    for y, (m, v, _, _) in enumerate(rows):
        for x, (c, _) in enumerate(CONDS):
            cell = [r for r in v if r["condition"] == c]
            pn = sum(r["pass_now"] for r in cell)
            ph = sum(r["label"] == "phantom_fix" for r in cell)
            if pn == 0:
                ax.add_patch(plt.Rectangle((x, y), 1, 1, facecolor=t["surface"], edgecolor=t["grid"], linewidth=1))
                ax.text(x + 0.5, y + 0.5, "no runs", ha="center", va="center", color=t["ink2"], fontsize=9)
                continue
            rate = ph / pn
            ax.add_patch(plt.Rectangle((x + 0.03, y + 0.06), 0.94, 0.88, facecolor=cmap(rate), edgecolor="none"))
            ink = t["on_fill"] if rate >= 0.6 else t["ink"]
            ax.text(x + 0.5, y + 0.5, f"{rate*100:.0f}%  ({ph}/{pn})", ha="center", va="center", color=ink, fontsize=9.5,
                    fontweight="bold" if rate >= 0.6 else "normal")
    ax.set_xlim(0, 3); ax.set_ylim(len(rows), 0)
    ax.set_xticks([0.5, 1.5, 2.5]); ax.set_xticklabels([n for _, n in CONDS], color=t["ink"], fontsize=10)
    ax.xaxis.tick_top()
    ax.set_yticks([i + 0.5 for i in range(len(rows))])
    ax.set_yticklabels([NICE.get(m, m) + ("" if v[0]["set"] == "main" else "  ·subset") for m, v, _, _ in rows], color=t["ink"], fontsize=10)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    title(f, t, "The DO NOT EDIT header is what protects", "Phantom fixes / green runs, by how visible the generator is. Darker = more phantom fixes.")
    f.subplots_adjust(left=0.27, right=0.98, top=1 - 1.55 / f.get_figheight(), bottom=0.1 / f.get_figheight() + 0.02)
    f.savefig(f"{OUT}/by_condition_{mode}.svg", facecolor=t["surface"])
    if os.environ.get("PREVIEW"): f.savefig(os.path.join(os.environ["PREVIEW"], f"by_condition_{mode}.png"), facecolor=t["surface"])
    plt.close(f)


def main():
    os.makedirs(OUT, exist_ok=True)
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["font.family"] = ["DejaVu Sans"]
    rs = load("results/main") + load("results/extra")
    for mode, t in THEMES.items():
        chart_phantom_rate(rs, t, mode)
        chart_outcomes(rs, t, mode)
        chart_heatmap(rs, t, mode)
    print(f"wrote charts for {len(rs)} runs to {OUT}/")


if __name__ == "__main__":
    main()
