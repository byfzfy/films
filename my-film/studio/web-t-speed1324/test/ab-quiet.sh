# waits until no video has been made for two minutes, then runs both halves of the comparison one after the other. bash studio/web/test/ab-quiet.sh <film> <hidden films>
busy() { node --no-warnings -e "const {DatabaseSync}=require('node:sqlite');const x=new DatabaseSync('D:/studio/web-data/studio.db',{readOnly:true});process.exit(x.prepare(\"select 1 from makes where state in ('running','waiting') and prio>=0 union select 1 from jobs where state='running' limit 1\").get()?0:1)"; }
quiet() { local n=0; while [ $n -lt 4 ]; do if busy; then n=0; else n=$((n+1)); fi; sleep 30; done; }
export STUDIO_HIDE="$1,$2"
quiet; echo "new way starts $(date +%T)"; node --no-warnings studio/web/test/ab.mjs "$1" abnew 2>&1 | cut -c1-900
export STUDIO_HIDE="$STUDIO_HIDE,abnew"
quiet; echo "old way starts $(date +%T)"; node --no-warnings studio/web-old/test/ab-old.mjs "$1" abold 2>&1 | cut -c1-900; echo "both ended $(date +%T)"
