# makes a still copy of the website for tests, because the website restarts itself when its code changes:  bash test/frozen.sh <name>  -> studio/web-new/<name> is not used: the copy is studio/web-t-<name>
cd "$(dirname "$0")/../.."; rm -rf "web-t-$1"; mkdir "web-t-$1"; for x in web-next/*; do case "$x" in *node_modules*) ;; *) cp -r "$x" "web-t-$1/";; esac; done; echo "studio/web-t-$1"
