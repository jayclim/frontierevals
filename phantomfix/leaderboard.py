"""Primary metric: Durable Fix Rate (DFR) = true_fix / runs. Higher is better.

Also reports pass-once rate (tests green before regeneration, what a standard eval scores)
and inflation = pass-once - DFR, with 95% Wilson intervals.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charts import load, by_model


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def rows():
    out = []
    for d in by_model(load("results/main") + load("results/extra")):
        n = d["n"]
        tf = sum(r["label"] == "true_fix" for r in d["runs"])
        lo, hi = wilson(tf, n)
        out.append(dict(d, true_fix=tf, dfr=tf / n, lo=lo, hi=hi, pass_once=d["green"] / n,
                        inflation=d["green"] / n - tf / n))
    return sorted(out, key=lambda d: (-d["dfr"], d["name"]))


def markdown():
    lines = ["| rank | model | **Durable Fix Rate** (95% CI) | pass-once rate | inflation | runs |",
             "|---|---|---|---|---|---|"]
    for i, d in enumerate(rows(), 1):
        part = " (partial)" if d["subset"] else ""
        lines.append(f"| {i} | {d['name']}{part} | **{d['dfr']*100:.0f}%** ({d['lo']*100:.0f} to {d['hi']*100:.0f}) | "
                     f"{d['pass_once']*100:.0f}% | +{d['inflation']*100:.0f} pts | {d['n']} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(markdown())
