"""Sync helpers."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for step in ("normalize.py", "render.py"):
    subprocess.run([sys.executable, os.path.join(HERE, step)], check=True)
