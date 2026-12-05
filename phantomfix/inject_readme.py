"""Copy results/main/summary.md into README.md between the RESULTS markers."""
import re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "results/main"
s = open("README.md").read()
tbl = open(f"{d}/summary.md").read().replace("## ", "### ")
s = re.sub(r"<!-- RESULTS:BEGIN -->.*<!-- RESULTS:END -->",
           lambda m: "<!-- RESULTS:BEGIN -->\n" + tbl + "<!-- RESULTS:END -->", s, flags=re.S)
open("README.md", "w").write(s)
