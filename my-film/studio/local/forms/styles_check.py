"""Checks shots.py and world.py of a test film without Blender: syntax, and every function, keyword and name in world.py against the source of the engine.   python styles_check.py blocky|normal <folder of the film>"""
import ast, json, os, re, sys
if sys.argv[1] == "plan":   # after the engine has run in data mode:  python styles_check.py plan <src/films/film>   is everybody the camera watches really in the picture, large enough and seen from the front?
    F = sys.argv[2]; P = json.load(open(f"{F}/plan.json", encoding="utf8")); P = P if isinstance(P, list) else P["shots"]; n = 0; F_ = []; B = json.load(open(f"{F}/local/board.json", encoding="utf8")) if os.path.exists(f"{F}/local/board.json") else {"cast": []}; name = {c["id"]: c.get("voice") if c.get("voice") in P[0]["people"] or any(c.get("voice") in q["people"] for q in P) else c["id"] for c in B["cast"]}
    for s in P:
        f = f"{F}/local/{s['k']}.json"; on = [name.get(k, k) for k in json.load(open(f, encoding="utf8"))["camera"]["on"] if k != "point"] if os.path.exists(f) else list(s["people"])[:1]
        for who in on:
            for i, q in enumerate(s["people"][who]):
                n += 1; a = q["at"]; w = f"{s['k']} {who} at the {('start', 'middle', 'end')[i]}"
                if not a: F_.append(f"{w}: behind the camera")
                elif not (.04 < a[0] < .96 and .02 < a[1] < .80): F_.append(f"{w}: head at {a[0]}, {a[1]} of the picture")
    print(f"{n} positions looked at, {len(F_)} out of the picture"); [print("OUT ", q) for q in F_]; sys.exit(bool(F_))
style, F = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "../../blender"); bad = []; src = lambda p: open(p, encoding="utf8").read()
FILES = [f"{R}/blocky/{n}.py" for n in ("places", "places_in", "places_out", "looks", "more", "fxmore")] + [f"{R}/{n}.py" for n in ("storykit", "cinema")] if style == "blocky" else [f"{R}/{n}.py" for n in ("places2", "people2", "cinema", "camera2", "storykit")]
FILES += [f"{R}/rooms/{n}" for n in os.listdir(f"{R}/rooms") if n.endswith(".py")]
D = {}
for p in FILES:
    for n in ast.walk(ast.parse(src(p))):
        if isinstance(n, ast.FunctionDef): D.setdefault(n.name, []).append(n.args)
        if isinstance(n, ast.ClassDef):
            i = [q for q in n.body if isinstance(q, ast.FunctionDef) and q.name == "__init__"]; D.setdefault(n.name, []).append(i[0].args if i else None)
def fits(a, c):
    if a is None: return True
    P = [q.arg for q in a.posonlyargs + a.args]; P = P[1:] if P[:1] in (["s"], ["self"]) else P; k = [q.arg for q in c.keywords if q.arg]; K = P + [q.arg for q in a.kwonlyargs]
    if any(isinstance(q, ast.Starred) for q in c.args): return True
    return (a.vararg or len(c.args) <= len(P)) and (a.kwarg or all(q in K for q in k)) and len(c.args) + sum(q in P for q in k) >= len(P) - len(a.defaults)
for f in ("film.py", "world.py", "shots.py"):
    t = src(f"{F}/{f}"); A = ast.parse(t, f)
    if f == "film.py": continue
    own = {n.name for n in ast.walk(A) if isinstance(n, ast.FunctionDef)}; n_ = 0
    for c in ast.walk(A):
        if not isinstance(c, ast.Call): continue
        name = c.func.id if isinstance(c.func, ast.Name) else c.func.attr if isinstance(c.func, ast.Attribute) else None
        if name in own or name is None or name in dir(__builtins__) or name in ("h", "sin", "lambda", "poses2", "relax", "radians"): continue
        n_ += 1
        if name not in D: bad.append(f"{f}: {name}() exists nowhere")
        elif not any(fits(a, c) for a in D[name]): bad.append(f"{f} line {c.lineno}: {name}() does not take these arguments: {ast.unparse(c)[:160]}")
    print(f"ok   {f}: syntax, {n_} calls checked against the engine")
C = json.load(open(f"{H}/catalog-{style}.json", encoding="utf8")); shots = src(f"{F}/shots.py"); have = {q for L in C["acts"].values() for v in L.values() for q in ([v["pose"]] if v.get("pose") else [p[0] for p in v.get("loop") or v["once"]])} | {"idle", "carry", "landsq", "n_stand"}
S = next(n.value for n in ast.parse(shots).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SHOTS"); seen = set()
for s in S.elts:
    d = {k.arg: k.value for k in s.keywords}; seen.add((ast.literal_eval(d["set"]), ast.literal_eval(d["look"])))
    for k in d["act"].keywords:
        t = -1
        for q in ast.literal_eval(k.value):
            if q[1] not in have: bad.append(f"{k.arg}: no pose {q[1]}")
            if q[0] <= t: bad.append(f"{k.arg}: keys not in order {q}")
            t = q[0]
W = ast.parse(src(f"{F}/world.py")); made = {c.args[0].value for c in ast.walk(W) if isinstance(c, ast.Call) and getattr(c.func, "id", "") == "thing"}
for s in S.elts:
    for k in s.keywords:
        if k.arg == "hold": bad += [f"the thing {q.value} is used but never built" for q in k.value.keys if q.value not in made]
        if k.arg == "props": bad += [f"no prop {q.arg}" for q in k.value.keywords if q.arg not in C["things"]]
built = {c.args[0].value for c in ast.walk(W) if isinstance(c, ast.Call) and c.args and isinstance(c.args[0], ast.Constant)}
for st, lk in seen:
    if st not in built: bad.append(f"the place {st} is never built")
for b in bad: print("BAD ", b)
print(f"ok   {len(S.elts)} scenes, places and looks {sorted(seen)}" if not bad else ""); sys.exit(bool(bad))
