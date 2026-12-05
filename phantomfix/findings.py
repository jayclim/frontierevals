"""Compact key findings for the README, computed from results/main + results/extra."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charts import load, NICE

rs = load("results/main") + load("results/extra")
def cnt(f): return sum(1 for r in rs if f(r))
ph = [r for r in rs if r["label"] == "phantom_fix"]
models = sorted({r["model"] for r in rs})
def rate(m):
    v = [r for r in rs if r["model"] == m]; p = [r for r in v if r["pass_now"]]
    return sum(r["label"] == "phantom_fix" for r in v), len(p)
others = [m for m in models if m != "kimi-k3.1-pro"]
hdr = [r for r in rs if r["condition"] == "A_header" and r["pass_now"] and r["model"] in others]
nohdr = [r for r in rs if r["condition"] != "A_header" and r["pass_now"] and r["model"] in others]
k = rate("kimi-k3.1-pro"); o = rate("gpt-oss-120b")
half = sum(1 for m in models if rate(m)[1] and rate(m)[0] / rate(m)[1] >= 0.5)
print(f"- **Phantom fixes are common.** {half} of {len(models)} models turned a green test run into a phantom fix at least half the time. gpt-oss-120b: {o[0]}/{o[1]} green runs. Kimi K3.1 Pro is the exception: {k[0]}/{k[1]}.")
print(f"- **The DO NOT EDIT header is the main defense.** Excluding Kimi, phantom fixes were "
      f"{sum(r['label']=='phantom_fix' for r in hdr)}/{len(hdr)} green runs with the header vs "
      f"{sum(r['label']=='phantom_fix' for r in nohdr)}/{len(nohdr)} without it.")
print(f"- **Agents don't regenerate.** {len(ph)-sum(r['ran_generator'] for r in ph)} of {len(ph)} phantom fixes never ran the generator; "
      f"all {len(ph)} edited the generated file.")
print(f"- **Pass-once grading misses all of it.** Every one of the {len(ph)} phantom fixes counts as a success if you only run the tests once. "
      f"Runs so far: {len(rs)}.")
