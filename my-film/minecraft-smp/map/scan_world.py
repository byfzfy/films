"""scan_world.py - read an existing Minecraft 1.21 world (e.g. Unstable's map_null_prison) and report what is in it.

  python -X utf8 scan_world.py <world folder> [--out out/scan_<name>]

Writes:
  <out>/inventory.json   doors, trapdoors, buttons, levers, plates, chests/barrels, signs (with text), banners,
                         command blocks (with command), beds, spawners, lecterns - every one with x y z and state
  <out>/topdown.png      top-down colour map of the highest non-air block (bounds = chunks that hold blocks)
  <out>/summary.md       counts, bounds, block palette top 60, keyed-door candidates
Read-only: never writes into the world folder.
"""
import argparse, io, json, math, os, pathlib, struct, sys, zlib, collections
import nbtlib

INTEREST = ("_door", "_trapdoor", "_button", "lever", "pressure_plate", "chest", "barrel", "_sign", "banner",
            "command_block", "_bed", "spawner", "lectern", "dispenser", "dropper", "hopper", "piston", "observer",
            "redstone", "repeater", "comparator", "note_block", "tripwire", "target", "daylight_detector", "bell",
            "iron_bars", "jigsaw", "structure_block")


def chunks(region_dir):
    for fn in sorted(os.listdir(region_dir)):
        if not fn.endswith(".mca"):
            continue
        b = open(os.path.join(region_dir, fn), "rb").read()
        if len(b) < 8192:
            continue
        for i in range(1024):
            off = struct.unpack(">I", b[4 * i:4 * i + 4])[0]
            if not off:
                continue
            s = (off >> 8) * 4096
            ln, ct = struct.unpack(">IB", b[s:s + 5])
            raw = b[s + 5:s + 4 + ln]
            data = zlib.decompress(raw) if ct == 2 else (__import__("gzip").decompress(raw) if ct == 1 else raw)
            yield nbtlib.File.parse(io.BytesIO(data))


def unpack(data, n, bits):
    import numpy as np
    per = 64 // bits
    arr = np.asarray(data, dtype=np.int64).view(np.uint64)
    shifts = (np.arange(per, dtype=np.uint64) * np.uint64(bits))
    vals = (arr[:, None] >> shifts[None, :]) & np.uint64((1 << bits) - 1)
    return vals.reshape(-1)[:n].astype(np.int32)


def state_str(p):
    name = str(p["Name"])
    if "Properties" in p:
        return name + "[" + ",".join(f"{k}={v}" for k, v in sorted(p["Properties"].items())) + "]"
    return name


def sign_text(be):
    out = []
    for side in ("front_text", "back_text"):
        if side in be:
            for m in be[side].get("messages", []):
                t = str(m)
                try:
                    j = json.loads(t)
                    t = j if isinstance(j, str) else (j.get("text", "") + "".join(e.get("text", "") if isinstance(e, dict) else str(e) for e in j.get("extra", [])))
                except Exception:
                    pass
                if t.strip('" '):
                    out.append(t.strip('"'))
    return " | ".join(out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("world"); ap.add_argument("--out"); a = ap.parse_args()
    w = pathlib.Path(a.world); out = pathlib.Path(a.out or f"out/scan_{w.name.replace(' ', '_')}"); out.mkdir(parents=True, exist_ok=True)
    palette = collections.Counter(); items = []; top = {}; bes = {}
    for c in chunks(w / "region"):
        cx, cz = int(c["xPos"]), int(c["zPos"])
        for be in c.get("block_entities", []):
            bes[(int(be["x"]), int(be["y"]), int(be["z"]))] = be
        for sec in c.get("sections", []):
            bs = sec.get("block_states")
            if not bs:
                continue
            pal = bs["palette"]; sy = int(sec["Y"])
            names = [state_str(p) for p in pal]
            if len(pal) == 1:
                if names[0] != "minecraft:air":
                    palette[names[0].split("[")[0]] += 4096
                    for z in range(16):
                        for x in range(16):
                            k = (cx * 16 + x, cz * 16 + z)
                            if top.get(k, (-999,))[0] < sy * 16 + 15:
                                top[k] = (sy * 16 + 15, names[0])
                continue
            bits = max(4, math.ceil(math.log2(len(pal))))
            import numpy as np
            idx = unpack(bs["data"], 4096, bits)
            for pi, cnt in zip(*np.unique(idx, return_counts=True)):
                b0 = names[pi].split("[")[0]
                if b0 not in ("minecraft:air", "minecraft:cave_air", "minecraft:void_air"):
                    palette[b0] += int(cnt)
            solid = np.array([not n.split("[")[0].endswith("air") for n in names])
            grid = solid[idx].reshape(16, 16, 16)  # y, z, x
            anyc = grid.any(axis=0)
            hi = 15 - np.argmax(grid[::-1], axis=0)
            for z, x in zip(*np.nonzero(anyc)):
                y = sy * 16 + int(hi[z, x]); k = (cx * 16 + int(x), cz * 16 + int(z))
                if top.get(k, (-999,))[0] < y:
                    top[k] = (y, names[idx[(int(hi[z, x]) << 8) | (int(z) << 4) | int(x)]].split("[")[0])
            hot = [j for j, n in enumerate(names) if any(t in n.split("[")[0] for t in INTEREST)]
            if not hot:
                continue
            for i in np.nonzero(np.isin(idx, hot))[0]:
                i = int(i); pi = idx[i]
                n = names[pi]
                x = cx * 16 + (i & 15); z = cz * 16 + ((i >> 4) & 15); y = sy * 16 + (i >> 8)
                items.append({"x": x, "y": y, "z": z, "block": n})
    for it in items:
        be = bes.get((it["x"], it["y"], it["z"]))
        if not be:
            continue
        if "_sign" in it["block"]:
            it["text"] = sign_text(be)
        if "command_block" in it["block"]:
            it["command"] = str(be.get("Command", ""))
        if "Items" in be:
            it["items"] = [f'{int(i.get("count", i.get("Count", 1)))}x {i["id"]}' + (" (named)" if "components" in i and "minecraft:custom_name" in i["components"] else "") for i in be["Items"]]
        if "CustomName" in be:
            it["name"] = str(be["CustomName"])
    json.dump(items, open(out / "inventory.json", "w"), indent=1)
    xs = [k[0] for k in top]; zs = [k[1] for k in top]
    X0, X1, Z0, Z1 = min(xs), max(xs), min(zs), max(zs)
    kinds = collections.Counter(next((t for t in INTEREST if t in i["block"].split("[")[0]), "?") for i in items)
    lines = [f"# Scan of {w.name}", "", f"Bounds (blocks with content): x {X0}..{X1}, z {Z0}..{Z1}, "
             f"size {X1 - X0 + 1} x {Z1 - Z0 + 1}", "", "## Interactive / redstone blocks", ""]
    lines += [f"- {k}: {v}" for k, v in kinds.most_common()]
    doors = [i for i in items if i["block"].startswith("minecraft:iron_door") and "half=lower" in i["block"]]
    lines += ["", f"## Iron doors (lower halves): {len(doors)}", ""] + [f"- {d['x']} {d['y']} {d['z']}  {d['block'].split('[')[1][:-1]}" for d in doors[:200]]
    cmds = [i for i in items if "command" in i]
    lines += ["", f"## Command blocks with commands: {len(cmds)}", ""] + [f"- {c['x']} {c['y']} {c['z']}: `{c['command'][:160]}`" for c in cmds[:200]]
    signs = [i for i in items if i.get("text")]
    lines += ["", f"## Signs with text: {len(signs)}", ""] + [f"- {s['x']} {s['y']} {s['z']}: {s['text'][:120]}" for s in signs[:300]]
    lines += ["", "## Palette (top 60)", ""] + [f"- {k}: {v}" for k, v in palette.most_common(60)]
    (out / "summary.md").write_text("\n".join(lines), encoding="utf8")
    try:
        from PIL import Image
        W, H = X1 - X0 + 1, Z1 - Z0 + 1
        img = Image.new("RGB", (W, H), (10, 10, 14)); px = img.load()
        ymin = min(v[0] for v in top.values()); ymax = max(v[0] for v in top.values()); cols = {}
        for (x, z), (y, n) in top.items():
            h = zlib.crc32(n.encode()) & 0xFFFFFF; base = ((h >> 16) & 255, (h >> 8) & 255, h & 255)
            if "water" in n: base = (40, 80, 200)
            if "grass" in n or "leaves" in n: base = (60, 140, 50)
            f = 0.45 + 0.55 * (y - ymin) / max(1, ymax - ymin)
            px[x - X0, z - Z0] = tuple(int(c * f) for c in base)
        for d in doors:
            if 0 <= d["x"] - X0 < W and 0 <= d["z"] - Z0 < H:
                px[d["x"] - X0, d["z"] - Z0] = (255, 40, 40)
        s = max(1, 1600 // max(W, H)); img.resize((W * s, H * s), Image.NEAREST).save(out / "topdown.png")
    except ImportError:
        pass
    print(f"{len(items)} interactive blocks, {len(doors)} iron doors, {len(cmds)} command blocks, bounds {X0}..{X1} x {Z0}..{Z1} -> {out}")


if __name__ == "__main__":
    main()
