"""Reads out of the stick engine what really exists: movements, poses, places with their spots, moods, things, effects, traits. No Blender needed.   python -X utf8 studio/local/forms/catalog.py > studio/local/forms/catalog.json"""
import json, os, re, sys, types
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../blender"); S = f"{R}/stick"; sys.path[:0] = [S, R]
class M(types.ModuleType):
    def __getattr__(s, n):
        if n.startswith("__"): raise AttributeError(n)
        return M(n)
    def __call__(s, *a, **k): return s
for n in ("bpy", "mathutils", "bmesh", "bpy_extras", "bpy_extras.anim_utils"): sys.modules[n] = M(n)
import stick_acts as A, stick_cast as C
P = open(f"{S}/stick_places.py", encoding="utf8").read(); F = open(f"{S}/stick_fx.py", encoding="utf8").read(); L = open(f"{S}/stick_looks.py", encoding="utf8").read(); CI = open(f"{R}/cinema.py", encoding="utf8").read()
spots = {}
for m in re.finditer(r'SPOTS\["(\w+)"\] = dict\((.*?)\);', P + ";"):
    d = {}
    for q in re.finditer(r"(\w+)=\(([^()]*(?:\([^()]*\))?[^()]*)\)", m[2]):
        v = [x.strip() for x in q[2].split(",")]
        try: d[q[1]] = [round(float(x), 2) for x in v[:3]]
        except ValueError: pass
    spots[m[1]] = d
sizes = eval(re.search(r"^SIZES\s*=\s*(dict\(.*?\)|\{.*?\})", CI, re.M | re.S)[1]); aim = eval(re.search(r"AIM\s*=\s*(dict\(.*?\)|\{.*?\})", CI, re.M | re.S)[1])
print(json.dumps(dict(
    clips={k: [v[0], round(v[1], 2)] for k, v in A.CLIPS.items() if isinstance(v, tuple)}, poses=sorted(A.POSES), low=sorted(A.LOW), fast=sorted(A.FAST),
    places=re.findall(r'^@place\("(\w+)"\)', P, re.M), spots=spots, looks=re.findall(r"^\s{4}(\w+)=mood\(|^\s{4}(\w+)=dict\(", L, re.M) and sorted({a or b for a, b in re.findall(r"^\s*(\w+)=mood\(|^\s*(\w+)=dict\(", L, re.M)}) or re.findall(r"^(\w+) = ", L, re.M),
    things=sorted(set(re.findall(r"^def t_(\w+)\(", P, re.M))), fx=re.findall(r"def f_(\w+)\(", F), sizes=sizes, aim=aim,
    traits={k: dict(col=v["col"], how=v["how"]) for k, v in C.TRAITS.items()}), ensure_ascii=False, indent=1))
