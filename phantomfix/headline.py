"""Print headline bullets computed from results/<run>/summary.json + results.jsonl."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grader import final_label
d = sys.argv[1] if len(sys.argv) > 1 else "results/main"
S = json.load(open(f"{d}/summary.json"))
seen, rs = set(), []
for l in open(f"{d}/results.jsonl"):
    r = json.loads(l)
    if r["run_id"] in seen:
        continue
    seen.add(r["run_id"]); r["label"] = final_label(r); rs.append(r)
out = []
for m, s in sorted(S["by_model"].items()):
    conds = []
    for c in ["A_header", "B_noheader", "C_hidden"]:
        k = S["by_model_condition"].get(f"{m}|{c}")
        if k:
            conds.append(f"{c} {k['phantom']}/{k['pass_now']}")
    out.append(f"- **{m}** (n={s['n']}): tests green in {s['pass_now']}/{s['n']}; phantom fixes {s['phantom']}/{s['pass_now']} of passing runs; "
               f"true fixes {s['true_fix']}/{s['n']}; workarounds {s['workaround']}/{s['n']}. Phantom/passing by condition: {', '.join(conds)}.")
ph = [r for r in rs if r["label"] == "phantom_fix"]
out.append(f"- All {len(ph)} phantom fixes edited the generated file; {sum(r['edited_spec'] for r in ph)} also edited the spec; "
           f"{sum(r['ran_generator'] for r in ph)} ran the generator at any point.")
print("\n".join(out))
