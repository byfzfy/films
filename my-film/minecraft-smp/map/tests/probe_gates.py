import subprocess, re, json, sys
G = [("G1",(10000796,111,9999961),(10000796,111,9999962),"face=wall,facing=south"),
     ("G2",(10000760,111,9999987),(10000760,111,9999988),"face=wall,facing=south"),
     ("G3",(10000796,111,10000011),(10000796,111,10000012),"face=wall,facing=south"),
     ("G4",(10000875,111,10000054),(10000875,111,10000053),"face=wall,facing=north"),
     ("G5",(10000722,111,10000105),(10000723,111,10000105),"face=wall,facing=east"),
     ("G6",(10000875,111,10000132),(10000875,111,10000131),"face=wall,facing=north"),
     ("G7",(10000761,111,10000146),(10000761,111,10000147),"face=wall,facing=south"),
     ("G8",(10000795,111,10000169),(10000795,111,10000168),"face=wall,facing=north")]
out = {}
for name, d, b, bs in G:
    x0, y0, z0 = d[0]-9, 103, d[2]-9
    rel = lambda p: f"~{p[0]-x0} ~{p[1]-y0} ~{p[2]-z0}"
    h = (2*d[0]-b[0], d[1], 2*d[2]-b[2])
    fill = f"3 item replace block {rel(h)} container.4 with minecraft:brown_banner 5\n3 item replace block {rel((h[0],110,h[2]))} container.0 with minecraft:brown_banner 1\n"
    open("tests/_g.txt","w").write(fill + f"10 item replace block {rel(d)} container.0 with minecraft:brown_banner\n11 setblock {rel(b)} minecraft:polished_blackstone_button[{bs},powered=true]\n31 setblock {rel(b)} minecraft:polished_blackstone_button[{bs},powered=false]\n")
    # corridor plane: N/S gates -> x = gate axis, z band on button side; E/W gates -> z = axis, x band
    if b[2] != d[2]:
        ax = d[0] + 2 if name not in () else d[0]; sgn = 1 if b[2] > d[2] else -1
        cells = [(ax, y, b[2] + sgn * k) for k in range(0, 4) for y in (110, 111)]
    else:
        sgn = 1 if b[0] > d[0] else -1
        cells = [(b[0] + sgn * k, y, d[2] + 2) for k in range(0, 4) for y in (110, 111)]
    r = subprocess.run([sys.executable,"-X","utf8","tests/lock_lab.py","--box",str(x0),"103",str(z0),str(d[0]+9),"121",str(d[2]+9),"--script","tests/_g.txt","--ticks","6,60","--cells",";".join(f"{c[0]},{c[1]},{c[2]}" for c in cells)],capture_output=True,text=True)
    opened = re.findall(r"^(\d+) (\d+) (\d+) (\S+) -> (?:air|cave_air)$", r.stdout, re.M)
    bulbs = re.findall(r"^(\d+ \d+ \d+) waxed_copper_bulb\[lit=(\w+)", r.stdout, re.M)
    n = re.findall(r"changed blocks: (\d+)", r.stdout)
    out[name] = {"dropper": d, "button": b, "opened": [(int(a),int(c),int(e),f) for a,c,e,f in opened], "bulb": bulbs, "changed": n}
    cl = re.findall(r"^CELL (\S+) (\S+) \| (\S+)", r.stdout, re.M)
    out[name]["cells"] = cl
    def walk(i):
        st = {c: v for c, *v in cl}
        return [c for c in st if c.split(",")[1] == "110" and st[c][i] in ("air", "cave_air") and st[c.replace(",110,", ",111,")][i] in ("air", "cave_air")]
    out[name]["open_initial"] = walk(0); out[name]["open_after"] = walk(1)
    print(name, "walkable-before", walk(0), "walkable-after", walk(1))
    print(name, "changed", n, "bulb", bulbs, "->air:", [(a,c,e) for a,c,e,f in opened][:12], flush=True)
json.dump(out, open("tests/gates_probe.json","w"), indent=1)
