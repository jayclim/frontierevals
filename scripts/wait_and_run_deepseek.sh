#!/usr/bin/env bash
# Wait until the DeepSeek V4.1 Flash Modal endpoint generates a reply, then run the full eval on it.
cd "$(dirname "$0")/.."
U=https://jaydenclim--ep-deepseek-v4-1-flash-1017-server.us-west.modal.direct/v1/chat/completions
for i in $(seq 1 8); do
  code=$(curl -s -m 600 -o /dev/null -w "%{http_code}" "$U" -H "Authorization: Bearer proxy" -H "Content-Type: application/json" \
    -d '{"model":"deepseek-ai/DeepSeek-V4.1-Flash-1017","messages":[{"role":"user","content":"Say OK."}],"max_tokens":20}')
  echo "$(date -u +%H:%M) probe $i -> $code"
  if [ "$code" = "200" ]; then
    exec python3 phantomfix/run.py --models deepseek-v4.1-flash --seeds 0 1 --out results/main --workers 12
  fi
  sleep 30
done
echo "DeepSeek never answered; giving up"
