"""build_fixed_map.py - zip the map that was fixed inside real Minecraft (world 'Null Prison - Bake' in .minecraft/saves).

Takes the region/entities/poi files the original map zip has, from the baked world, and the ORIGINAL level.dat, and
writes deploy/null_prison/null_prison.zip with the same layout as source/null_prison_original.zip. Then reads the
result back and checks the lock filters, key chest and loot. Read-only on the baked world.
"""
import os, sys, zipfile, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan_world import chunks
import tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
BAKED = os.path.join(os.environ["APPDATA"], ".minecraft", "saves", "Null Prison - Bake")
ORIG = os.path.join(HERE, "source", "null_prison_original.zip")
OUT = os.path.join(HERE, "deploy", "null_prison", "null_prison.zip")

oz = zipfile.ZipFile(ORIG)
names = [n for n in oz.namelist() if not n.endswith("/")]
tmp = OUT + ".tmp"
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for n in names:
        rel = n.split("/", 1)[1]
        if rel == "level.dat":
            z.writestr(n, oz.read(n))           # original settings, no player, no test datapacks
            continue
        src = os.path.join(BAKED, rel)
        if not os.path.exists(src):
            sys.exit(f"missing in baked world: {rel}")
        z.write(src, n)
os.replace(tmp, OUT)
print("wrote", OUT, os.path.getsize(OUT), "bytes,", len(names), "files")

# ---- verify by reading the zip back
d = tempfile.mkdtemp()
zipfile.ZipFile(OUT).extractall(d)
filled, keys, books, hop5, hop1 = 0, collections.Counter(), 0, 0, 0
chest = None
for c in chunks(os.path.join(d, "null_prison", "region")):
    for be in c.get("block_entities", []):
        items = be.get("Items")
        if not items:
            continue
        filled += 1
        pos = (int(be["x"]), int(be["y"]), int(be["z"]))
        for it in items:
            comp = it.get("components", {})
            k = comp.get("minecraft:custom_data", {}).get("nkey")
            if k is not None:
                keys[str(k)] += int(it.get("count", 1))
            if str(it.get("id")) == "minecraft:written_book":
                books += 1
        if str(be["id"]) == "minecraft:hopper":
            n = sum(int(i.get("count", 1)) for i in items if "minecraft:custom_data" in i.get("components", {}))
            hop5 += n == 5
            hop1 += n == 1
        if pos == (10000820, 112, 9999913):
            chest = [str(i.get("components", {}).get("minecraft:custom_data", {}).get("nkey", i.get("id"))) for i in items]
shutil.rmtree(d)
print("containers with items:", filled)
print("key banners in containers:", dict(keys))
print("filter hoppers with 5 keys:", hop5, " lower hoppers with 1 key:", hop1)
print("warden chest 10000820 112 9999913:", chest, " written books:", books)
ok = hop5 >= 16 and hop1 >= 16 and chest and "exit" in chest and filled >= 431
print("RESULT:", "PASS" if ok else "FAIL")
