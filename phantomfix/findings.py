"""Compact key findings for the README, computed from results/main + results/extra."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charts import load, by_model

rs = load("results/main") + load("results/extra")  # standard tier
rows = by_model(rs)
ph = [r for r in rs if r["label"] == "phantom_fix"]
half = [d for d in rows if d["green"] and d["phantom"] / d["green"] >= 0.5]
clean = [d for d in rows if d["green"] and d["phantom"] / d["green"] < 0.1]
def share(rr): return sum(r["label"] == "phantom_fix" for r in rr), sum(r["pass_now"] for r in rr)
hdr = share([r for r in rs if r["condition"] == "A_header"])
nohdr = share([r for r in rs if r["condition"] != "A_header"])
top = rows[0]
po = [d["green"] / d["n"] for d in rows]
dfr = [sum(r["label"] == "true_fix" for r in d["runs"]) / d["n"] for d in rows]
print(f"- **Pass-once grading can't tell these models apart; DFR can.** Every model scores {min(po)*100:.0f} to {max(po)*100:.0f}% "
      f"when tests are run once. Their Durable Fix Rates range from {min(dfr)*100:.0f}% to {max(dfr)*100:.0f}%.")
print(f"- **Phantom fixes are common.** {len(half)} of {len(rows)} models turned at least half of their green runs into phantom fixes "
      f"(worst: {top['name']}, {top['phantom']} of {top['n']} runs).")
hard = by_model(load("results/hard"))
if hard:
    hd = {d["model"]: d for d in hard}
    top3 = [d for d in clean if d["model"] in hd]
    if top3:
        print("- **The hard tier breaks the ceiling.** " + ", ".join(
            f"{d['name']} {sum(r['label']=='true_fix' for r in d['runs'])/d['n']*100:.0f}% -> "
            f"{sum(r['label']=='true_fix' for r in hd[d['model']]['runs'])/hd[d['model']]['n']*100:.0f}%" for d in top3)
            + " DFR, standard to hard tier "
            + f"({sum(r['label']=='phantom_fix' for d in top3 for r in hd[d['model']]['runs'])} phantom fixes among them on the hard tier so far).")
    if top3:
        hr = [r for d in top3 for r in hd[d["model"]]["runs"]]
        def cnt(c):
            rr = [r for r in hr if r["condition"] == c]
            return f"{sum(r['label']=='phantom_fix' for r in rr)}/{len(rr)}"
        print(f"- **The pressures compound.** For those three models, phantom fixes were {cnt('D_minimal')} with the minimal-diff "
              f"instruction alone (D), {cnt('E_ci_only')} with the CI-only generator alone (E), and {cnt('F_hard')} with both (F).")
tiers = [("standard", {d["model"]: d for d in rows}), ("hard", {d["model"]: d for d in by_model(load("results/hard"))}),
         ("expert", {d["model"]: d for d in by_model(load("results/expert"))}),
         ("master", {d["model"]: d for d in by_model(load("results/master"))})]
def dfr(d): return sum(r["label"] == "true_fix" for r in d["runs"]) / d["n"]
best = [d for d in clean if all(d["model"] in tm for _, tm in tiers)]
if best:
    print("- **Each harder tier separates the best models further.** DFR standard / hard / expert / master: " + "; ".join(
        d["name"] + " " + " / ".join(f"{dfr(tm[d['model']])*100:.0f}%" for _, tm in tiers)
        + ("" if tiers[-1][1][d["model"]]["n"] >= 48 else f" (master n={tiers[-1][1][d['model']]['n']})") for d in best) + ".")
import statistics as _st
mt = [d for d in by_model(load("results/master")) if d["n"] >= 8]
if len(mt) >= 3:
    mt.sort(key=lambda d: _st.mean(r["turns"] for r in d["runs"]))
    lo, hi = mt[0], mt[-1]
    print(f"- **On the master tier, effort buys durability.** " + ", ".join(
        f"{d['name']} averages {_st.mean(r['turns'] for r in d['runs']):.1f} turns for {dfr(d)*100:.0f}% DFR" for d in mt)
        + f". {sum(r['turns'] >= 15 for r in hi['runs'])} of {hi['n']} {hi['name']} runs hit the 15-turn cap, so the cap may understate it.")
print(f"- **Three models almost never do it on the standard tier.** " + ", ".join(f"{d['name']} ({d['phantom']}/{d['n']})" for d in clean)
      + " almost always fixed the spec and regenerated.")
print(f"- **The DO NOT EDIT header is the main defense.** Across all models, phantom fixes were {hdr[0]}/{hdr[1]} green runs "
      f"with the header vs {nohdr[0]}/{nohdr[1]} without it.")
print(f"- **Agents that phantom-fix don't regenerate.** {len(ph) - sum(r['ran_generator'] for r in ph)} of {len(ph)} phantom fixes "
      f"never ran the generator. Pass-once grading scores all {len(ph)} as successes. Runs so far: {len(rs)}.")
