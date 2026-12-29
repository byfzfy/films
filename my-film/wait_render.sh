#!/bin/bash
cd "C:/Users/gabri/OneDrive/Escritorio/films/my-film"
while true; do
  out=$(node studio/web/cli.mjs status)
  line=$(echo "$out" | python -c "import sys,json; d=json.load(sys.stdin); r=[x for x in d['renders'] if x['film']=='strength']; print(r[0] if r else None)" 2>/dev/null)
  echo "$line"
  running=$(echo "$out" | grep -c '"running": true')
  if echo "$line" | grep -q "'running': False"; then
    echo DONE
    break
  fi
  sleep 8
done
