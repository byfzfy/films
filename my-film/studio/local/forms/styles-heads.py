"""Where the head really is in every movement, measured by the engine: reads the plan.json of the test film zzstyle<style>all (styles_check.mjs writes it, the engine fills it in data mode) and keeps [metres in front of the feet, height] for a person of size 1 in heads-<style>.json. The camera of the forms is built on these numbers.   python -X utf8 studio/local/forms/styles-heads.py blocky|normal"""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../../.."; style = sys.argv[1]; P = json.load(open(f"{R}/src/films/zzstyle{style}all/plan.json", encoding="utf8"))["shots"]; M = json.load(open(f"{R}/studio/blender/zzstyle{style}all/moves.json", encoding="utf8")); B = json.load(open(f"{H}/catalog-{style}.json", encoding="utf8")); o = {}
import re; SIZE = {k: float(v) for k, v in re.findall(r"(\w+)=([\d.]+)", re.search(r"SIZE = dict\((.*?)\)", open(f"{R}/studio/blender/zzstyle{style}all/shots.py", encoding="utf8").read())[1])}
sub = lambda a, b: [p - q for p, q in zip(a, b)]; unit = lambda a: [p / math.sqrt(sum(q * q for q in a)) for p in a]; cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
for s in P:
    who = next(iter(s["people"])); q = s["people"][who][2]; (c, t, lens), a = s["cam"][2], q["at"]
    if not a: continue
    f = unit(sub(t, c)); r = unit(cross(f, [0, 0, 1])); u = cross(r, f); k = a[2] / (lens / 36); h = (a[0] - .5) * k * (1080 / 1920); v = (.5 - a[1]) * k   # back from the picture into the place
    w = [c[i] + f[i] * a[2] + r[i] * h + u[i] * v for i in range(3)]; g = math.radians(q["face"]); d = w[0] - q["x"], w[1] - q["y"]; z = SIZE[who]; do = M[s["k"]].split(" in ")[0]
    o.setdefault(do, [round((d[0] * math.cos(g) + d[1] * math.sin(g)) / z, 2), round((w[2] - q["z"]) / z, 2)])
json.dump(o, open(f"{H}/heads-{style}.json", "w", newline="\n"), indent=0); print(style, len(o), {k: v for k, v in o.items() if abs(v[0]) > .3 or v[1] < 1.35})
