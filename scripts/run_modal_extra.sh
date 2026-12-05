#!/usr/bin/env bash
# Usage: set the endpoints, then run this script.
#   export MODAL_GLM_BASE_URL=https://<...>.us-west.modal.direct/v1  MODAL_GLM_MODEL=<model id>
#   export MODAL_DEEPSEEK_BASE_URL=https://<...>.us-west.modal.direct/v1  MODAL_DEEPSEEK_MODEL=<model id>
# Modal endpoints have no per-minute cap here, so these run all 24 tasks x 2 seeds.
set -e
cd "$(dirname "$0")/.."
for m in modal/glm modal/deepseek; do
  python3 phantomfix/run.py --models "$m" --seeds 0 1 --out results/main --workers 12 > "results/log_$(echo $m | tr / -).txt" 2>&1 &
done
wait
python3 phantomfix/summarize.py results/main && python3 phantomfix/inject_readme.py results/main
