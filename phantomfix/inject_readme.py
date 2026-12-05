"""Refresh README.md (findings) and docs/RESULTS.md (headline + tables) and charts from results/."""
import os, re, subprocess, sys
PY = sys.executable


def run(*a):
    return subprocess.run([PY, *a], capture_output=True, text=True, check=True).stdout


def sub(path, marker, body):
    s = open(path).read()
    s = re.sub(rf"<!-- {marker}:BEGIN -->.*<!-- {marker}:END -->",
               lambda m: f"<!-- {marker}:BEGIN -->\n{body}<!-- {marker}:END -->", s, flags=re.S)
    open(path, "w").write(s)


run("phantomfix/summarize.py", "results/main")
sub("docs/RESULTS.md", "RESULTS", open("results/main/summary.md").read().replace("## ", "### "))
sub("docs/RESULTS.md", "HEADLINE", run("phantomfix/headline.py", "results/main"))
if os.path.exists("results/extra/results.jsonl"):
    run("phantomfix/summarize.py", "results/extra")
    ex = open("results/extra/summary.md").read().split("## All models pooled")[0].replace("## ", "#### ")
    sub("docs/RESULTS.md", "EXTRA", run("phantomfix/headline.py", "results/extra") + "\n" + ex)
run("phantomfix/charts.py")
run("phantomfix/svgcharts.py")
sub("README.md", "FINDINGS", run("phantomfix/findings.py"))
sub("README.md", "LEADERBOARD", run("phantomfix/leaderboard.py"))
