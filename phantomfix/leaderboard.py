"""Primary metric: Durable Fix Rate (DFR) = true_fix / runs. Higher is better.

Two tiers: standard (conditions A-C, results/main + results/extra) and hard (conditions D-F, results/hard).
Also reports the standard-tier pass-once rate (what a standard eval scores) and inflation = pass-once - DFR.
95% Wilson intervals.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charts import load, by_model, NICE


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def tier_stats(runs):
    n = len(runs)
    if not n:
        return None
    tf = sum(r["label"] == "true_fix" for r in runs)
    green = sum(r["pass_now"] for r in runs)
    lo, hi = wilson(tf, n)
    return dict(n=n, dfr=tf / n, lo=lo, hi=hi, pass_once=green / n, inflation=(green - tf) / n,
                phantom=sum(r["label"] == "phantom_fix" for r in runs))


def rows():
    std = {d["model"]: d for d in by_model(load("results/main") + load("results/extra"))}
    hard = {d["model"]: d for d in by_model(load("results/hard"))}
    out = []
    for m in set(std) | set(hard):
        s = tier_stats(std[m]["runs"]) if m in std else None
        h = tier_stats(hard[m]["runs"]) if m in hard else None
        out.append(dict(model=m, name=NICE.get(m, m), std=s, hard=h))
    # rank by hard-tier DFR where measured, then standard DFR
    return sorted(out, key=lambda d: (d["hard"] is None, -(d["hard"] or d["std"])["dfr"], -(d["std"] or {"dfr": 0})["dfr"], d["name"]))


def cell(s, full):
    if not s:
        return "not run yet"
    part = "" if s["n"] >= full else f", partial n={s['n']}"
    return f"**{s['dfr']*100:.0f}%** ({s['lo']*100:.0f} to {s['hi']*100:.0f}{part})"


def markdown():
    lines = ["| rank | model | **DFR, hard tier** (95% CI) | DFR, standard tier (95% CI) | pass-once, standard | inflation, standard |",
             "|---|---|---|---|---|---|"]
    for i, d in enumerate(rows(), 1):
        s = d["std"]
        lines.append(f"| {i} | {d['name']} | {cell(d['hard'], 48)} | {cell(s, 48)} | "
                     f"{(str(round(s['pass_once']*100)) + '%') if s else ''} | {('+' + str(round(s['inflation']*100)) + ' pts') if s else ''} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(markdown())
