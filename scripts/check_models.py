import os, sys
from openai import OpenAI
cands = []
gw = OpenAI(base_url="https://ai-gateway.vercel.sh/v1", api_key="proxy", timeout=60)
for m in sys.argv[1:] or ["google/gemini-4-hydrogen","openai/gpt-5.5","anthropic/claude-sonnet-5-5"]:
    cands.append(("gateway", gw, m))
if os.environ.get("MODAL_BASE_URL"):
    cands.append(("modal", OpenAI(base_url=os.environ["MODAL_BASE_URL"], api_key="proxy", timeout=120), os.environ["MODAL_MODEL"]))
for name, c, m in cands:
    try:
        r = c.chat.completions.create(model=m, messages=[{"role":"user","content":"Say OK."}], max_tokens=20)
        print("OK  ", name, m, "->", r.model, repr(r.choices[0].message.content)[:40])
    except Exception as e:
        print("FAIL", name, m, type(e).__name__, str(e)[:200])
