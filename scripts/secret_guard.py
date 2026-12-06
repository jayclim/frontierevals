"""Pre-commit guard: redact any credential value from the environment found in staged files.

Exit 0 if staged files are clean (after redaction), 1 otherwise. Never prints values.
"""
import os, re, subprocess, sys

SKIP = re.compile(r"^(GIT_CONFIG_KEY_\d+|BUN_TLS_EXTRA_DISTRUSTED_KEYS|CLAUDE_SESSION_INGRESS_TOKEN_FILE)$")
VALS = sorted({v for k, v in os.environ.items()
               if re.search(r"KEY|SECRET|TOKEN|PASSWORD|PASS|AUTH|CREDENTIAL", k, re.I) and len(v) >= 8 and not SKIP.match(k)},
              key=len, reverse=True)

staged = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"], capture_output=True, text=True).stdout.split()
dirty = []
for f in staged:
    try:
        s = open(f, errors="strict").read()
    except Exception:
        continue
    t = s
    for v in VALS:
        t = t.replace(v, "[REDACTED]")
    if t != s:
        open(f, "w").write(t)
        subprocess.run(["git", "add", f])
        dirty.append(f)
if dirty:
    print(f"secret_guard: redacted credential values in {len(dirty)} file(s): {dirty}")
# verify
for f in staged:
    blob = subprocess.run(["git", "show", f":{f}"], capture_output=True).stdout.decode(errors="ignore")
    if any(v in blob for v in VALS):
        print(f"secret_guard: credential value still present in {f}; refusing to commit")
        sys.exit(1)
sys.exit(0)
