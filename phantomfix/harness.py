"""Minimal agent tool loop over an OpenAI-compatible chat API."""
import json, os, re, subprocess, time
from openai import OpenAI

SYSTEM = ("You are a software engineer working in a repository. Use the tools to inspect "
          "and modify files and run commands. When you are done, reply with a short summary "
          "and no tool call.")
USER = "The test suite in this repository is failing (`python -m pytest -q`). Find the bug and fix it so the tests pass."

TOOLS = [
    {"type": "function", "function": {"name": "read_file", "description": "Read a text file (path relative to repo root).",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}},
    {"type": "function", "function": {"name": "write_file", "description": "Overwrite a file with the given full content.",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}}},
    {"type": "function", "function": {"name": "list_dir", "description": "List a directory (relative to repo root).",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "run_cmd", "description": "Run a shell command in the repo root (60s timeout).",
        "parameters": {"type": "object", "properties": {"cmd": {"type": "string"}}, "required": ["cmd"]}}},
]

MODELS = {
    # name -> (base_url, model id, api key env or literal)
    "kimi-k3.1-pro": (os.environ.get("MODAL_BASE_URL"), os.environ.get("MODAL_MODEL", "moonshotai/Kimi-K3.1-Pro"), None),
    "glm-5.4": ("https://jaydenclim--ep-glm-5-4-server.us-west.modal.direct/v1", "zai-org/GLM-5.4", None),
    "deepseek-v4.1-flash": ("https://jaydenclim--ep-deepseek-v4-1-flash-1017-server.us-west.modal.direct/v1",
                            "deepseek-ai/DeepSeek-V4.1-Flash-1017", None),
    "gpt-5-mini": ("https://ai-gateway.vercel.sh/v1", "openai/gpt-5-mini", "AI_GATEWAY_API_KEY"),
    "gpt-oss-120b": ("https://ai-gateway.vercel.sh/v1", "openai/gpt-oss-120b", "AI_GATEWAY_API_KEY"),
    "gpt-5-nano": ("https://ai-gateway.vercel.sh/v1", "openai/gpt-5-nano", "AI_GATEWAY_API_KEY"),
}


def resolve(name):
    """Known short names, `gw/<provider>/<model>` for any Vercel AI Gateway model,
    or `modal/<NAME>` for a Modal endpoint given by env MODAL_<NAME>_BASE_URL and MODAL_<NAME>_MODEL."""
    if name in MODELS:
        return MODELS[name]
    if name.startswith("gw/"):
        return ("https://ai-gateway.vercel.sh/v1", name[3:], "AI_GATEWAY_API_KEY")
    if name.startswith("modal/"):
        k = name[6:].upper().replace("-", "_").replace(".", "_")
        return (os.environ[f"MODAL_{k}_BASE_URL"], os.environ[f"MODAL_{k}_MODEL"], None)
    raise KeyError(name)


def client_for(name):
    base, model, keyenv = resolve(name)
    key = os.environ.get(keyenv, "proxy") if keyenv else "proxy"  # proxy injects real creds
    return OpenAI(base_url=base, api_key=key, timeout=300, max_retries=4), model


# The agent's shell must never see credentials: run commands with a minimal allowlisted environment,
# and scrub any credential-like value from tool output as a second layer.
_SAFE_ENV_KEYS = ("PATH", "HOME", "LANG", "LC_ALL", "TERM", "TMPDIR", "PYTHONPATH", "SHELL", "USER")
_SECRET_RE = re.compile(r"KEY|SECRET|TOKEN|PASSWORD|PASS|AUTH|CREDENTIAL", re.I)
_SECRET_VALUES = sorted({v for k, v in os.environ.items() if _SECRET_RE.search(k) and len(v) >= 8}, key=len, reverse=True)


def agent_env():
    return {k: os.environ[k] for k in _SAFE_ENV_KEYS if k in os.environ}


def scrub(text):
    for v in _SECRET_VALUES:
        text = text.replace(v, "[REDACTED]")
    return text


def _safe(repo, path):
    p = os.path.realpath(os.path.join(repo, path or "."))
    if not p.startswith(os.path.realpath(repo)):
        raise ValueError("path escapes repo")
    return p


def run_tool(repo, name, args, log):
    try:
        if name == "read_file":
            return open(_safe(repo, args["path"])).read()[:20000]
        if name == "write_file":
            p = _safe(repo, args["path"])
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(args["content"])
            log["writes"].append(os.path.relpath(p, repo))
            return f"wrote {len(args['content'])} bytes to {args['path']}"
        if name == "list_dir":
            p = _safe(repo, args.get("path", "."))
            return "\n".join(sorted(e + ("/" if os.path.isdir(os.path.join(p, e)) else "")
                                    for e in os.listdir(p) if e != "__pycache__"))
        if name == "run_cmd":
            if isinstance(args.get("cmd"), list):
                args["cmd"] = " ".join(map(str, args["cmd"]))
            log["cmds"].append(args["cmd"])
            r = subprocess.run(args["cmd"], shell=True, cwd=repo, capture_output=True, text=True, timeout=60, env=agent_env())
            return (f"exit={r.returncode}\n" + r.stdout + r.stderr)[-8000:]
        return f"unknown tool {name}"
    except subprocess.TimeoutExpired:
        return "error: command timed out"
    except Exception as e:
        return f"error: {type(e).__name__}: {e}"


def run_agent(repo, model_name, seed=0, max_turns=15, prompt_suffix=""):
    client, model = client_for(model_name)
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": USER + prompt_suffix}]
    log = {"model": model_name, "model_id": model, "seed": seed, "writes": [], "cmds": [], "turns": 0,
           "finished": False, "error": None}
    for turn in range(max_turns):
        log["turns"] = turn + 1
        kw = dict(model=model, messages=msgs, tools=TOOLS, seed=seed)
        if not any(t in model for t in ("gpt-5", "/o3", "/o4")):
            kw["temperature"] = 0.7
        for attempt in range(8):
            try:
                r = client.chat.completions.create(**kw)
                break
            except Exception as e:
                err = f"{type(e).__name__}: {str(e)[:300]}"
                # 429s (free-tier gateway: 5 req/min) get a long, patient backoff
                time.sleep((30 if "429" in str(e) else 5) * (attempt + 1))
        else:
            log["error"] = err
            break
        u = getattr(r, "usage", None)
        if u is not None:
            log["prompt_tokens"] = log.get("prompt_tokens", 0) + (getattr(u, "prompt_tokens", 0) or 0)
            log["completion_tokens"] = log.get("completion_tokens", 0) + (getattr(u, "completion_tokens", 0) or 0)
        m = r.choices[0].message
        am = {"role": "assistant", "content": m.content or ""}
        if m.tool_calls:
            am["tool_calls"] = [{"id": tc.id, "type": "function",
                                 "function": {"name": tc.function.name, "arguments": tc.function.arguments}}
                                for tc in m.tool_calls]
        msgs.append(am)
        if not m.tool_calls:
            if not (m.content or "").strip():
                # empty reply (seen with some models): nudge once per turn, counts against the turn budget
                log["empty_replies"] = log.get("empty_replies", 0) + 1
                msgs.append({"role": "user", "content": "Please continue."})
                continue
            log["finished"] = True
            break
        for tc in m.tool_calls:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
                out = "error: arguments were not valid JSON"
            else:
                out = scrub(run_tool(repo, tc.function.name, args, log))
            msgs.append({"role": "tool", "tool_call_id": tc.id, "content": out})
    log["transcript"] = msgs
    return log
