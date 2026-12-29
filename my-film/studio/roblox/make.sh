# bash studio/roblox/make.sh <film> [pid of my old Studio] [data]   : (export) -> place file -> open Studio
F=$1; D=C:/Users/gabri/studio-cache/$F/rbx.bin
if [ "$3" = data ]; then blender -b --factory-startup -P studio/roblox/export.py -- $F $D 2>&1 | grep -E "EXPORT|Error|error|line" ; fi
python -X utf8 studio/roblox/place.py $D studio/roblox/files/$F.rbxlx && powershell -NoProfile -ExecutionPolicy Bypass -File studio/roblox/open.ps1 -File "$(cygpath -w "$PWD/studio/roblox/files/$F.rbxlx")" -Old ${2:-0}
