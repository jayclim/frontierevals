"""Copy results/main/summary.md into README.md between the RESULTS markers."""
import re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "results/main"
s = open("README.md").read()
tbl = open(f"{d}/summary.md").read().replace("## ", "### ")
s = re.sub(r"<!-- RESULTS:BEGIN -->.*<!-- RESULTS:END -->",
           lambda m: "<!-- RESULTS:BEGIN -->\n" + tbl + "<!-- RESULTS:END -->", s, flags=re.S)
open("README.md", "w").write(s)
import subprocess
hl = subprocess.run([sys.executable, "phantomfix/headline.py", d], capture_output=True, text=True, check=True).stdout
s = open("README.md").read()
s = re.sub(r"<!-- HEADLINE:BEGIN -->.*<!-- HEADLINE:END -->",
           lambda m: "<!-- HEADLINE:BEGIN -->\n" + hl + "<!-- HEADLINE:END -->", s, flags=re.S)
open("README.md", "w").write(s)

import os
if os.path.exists("results/extra/results.jsonl"):
    subprocess.run([sys.executable, "phantomfix/summarize.py", "results/extra"], capture_output=True, check=True)
    ex = open("results/extra/summary.md").read()
    keep = ex.split("## All models pooled")[0].replace("## ", "#### ")
    hl2 = subprocess.run([sys.executable, "phantomfix/headline.py", "results/extra"], capture_output=True, text=True, check=True).stdout
    s = open("README.md").read()
    s = re.sub(r"<!-- EXTRA:BEGIN -->.*<!-- EXTRA:END -->",
               lambda m: "<!-- EXTRA:BEGIN -->\n" + hl2 + "\n" + keep + "<!-- EXTRA:END -->", s, flags=re.S)
    open("README.md", "w").write(s)
