"""Probe which Vercel AI Gateway models this account can call (one tiny request each, with tools)."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from openai import OpenAI
gw = OpenAI(base_url="https://ai-gateway.vercel.sh/v1", api_key=os.environ.get("AI_GATEWAY_API_KEY", "proxy"), timeout=40, max_retries=0)
data = gw.models.list().data
ids = [m.id for m in data if getattr(m, "type", "language") in (None, "language") and not m.id.endswith("-batch")]
TOOL = [{"type": "function", "function": {"name": "noop", "description": "x", "parameters": {"type": "object", "properties": {}}}}]
def probe(m):
    try:
        gw.chat.completions.create(model=m, messages=[{"role": "user", "content": "Say OK."}], max_tokens=16, tools=TOOL)
        return m, "ok"
    except Exception as e:
        s = str(e)
        code = s.split(" - ")[0].replace("Error code: ", "")
        return m, ("free_tier_blocked" if "Free tier" in s else f"err {code[:40]}")
with ThreadPoolExecutor(32) as ex:
    res = dict(ex.map(probe, ids))
os.makedirs("results", exist_ok=True)
json.dump(res, open("results/gateway_probe.json", "w"), indent=1, sort_keys=True)
ok = sorted(m for m, v in res.items() if v == "ok")
print(f"probed {len(res)}; ok {len(ok)}; free-tier blocked {sum(v=='free_tier_blocked' for v in res.values())}")
print("OK:", ok)
print("other errors:", sorted((m, v) for m, v in res.items() if v not in ("ok", "free_tier_blocked"))[:40])
