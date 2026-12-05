"""Normalize schemas/ into build/ir/."""
import json, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC, DST = os.path.join(ROOT, "schemas"), os.path.join(ROOT, "build", "ir")
os.makedirs(DST, exist_ok=True)
for f in sorted(os.listdir(SRC)):
    src, dst = os.path.join(SRC, f), os.path.join(DST, f)
    if f.endswith(".json"):
        with open(src) as fh:
            data = json.load(fh)
        with open(dst, "w") as fh:
            json.dump(data, fh, indent=1, sort_keys=True)
    else:
        shutil.copy(src, dst)
