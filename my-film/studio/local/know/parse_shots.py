"""Cuts shots.py files into single scenes without running them (ast only). usage: parse_shots.py <shots.py> ... -> JSON {path: {scenes, skipped, error}}"""
import ast, json, math, re, sys

MOVES = "hold push pull travel track orbit crane reveal whip dollyzoom rack".split()
SKIP_KW = {"focus", "fstop", "at", "key", "cam", "act", "look", "set", "hit", "hitk", "fx", "eyes", "gait", "hold", "mocap", "noblob", "raw", "z", "lay", "say", "d", "l", "a", "st", "label", "sit", "why"}
IDLE = {"g", "p", "r", "b", "c", "s", "p0", "b0", "the", "end", "up", "lr", "l", "a", "x", "y"}


_LINES = {}


def src(text, node, cap=0):
    # own segment cut: ast.get_source_segment splits the whole file on every call (minutes on big files)
    L = _LINES.get(id(text)) or _LINES.setdefault(id(text), text.encode("utf-8").split(b"\n"))
    a, b = node.lineno - 1, node.end_lineno - 1
    part = L[a:b + 1]
    part[-1] = part[-1][:node.end_col_offset]
    part[0] = part[0][node.col_offset:]
    s = b"\n".join(part).decode("utf-8", "replace")
    return s if not cap or len(s) <= cap else s[:cap] + " ..."


def value(node, env, depth=0):
    """small safe evaluator for numbers and tuples that may use module constants"""
    if depth > 6 or node is None:
        raise ValueError
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, (ast.Tuple, ast.List)):
        out = []
        for e in node.elts:
            if isinstance(e, ast.Starred):
                out.extend(value(e.value, env, depth + 1))
            else:
                out.append(value(e, env, depth + 1))
        return tuple(out)
    if isinstance(node, ast.Name) and node.id in env:
        return value(env[node.id], env, depth + 1)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -value(node.operand, env, depth + 1)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        a, b = value(node.left, env, depth + 1), value(node.right, env, depth + 1)
        if not all(isinstance(v, (int, float)) for v in (a, b)):
            raise ValueError
        return a + b if isinstance(node.op, ast.Add) else a - b if isinstance(node.op, ast.Sub) else a * b if isinstance(node.op, ast.Mult) else a / b
    raise ValueError


def point(v):
    return isinstance(v, tuple) and len(v) == 3 and all(isinstance(q, (int, float)) for q in v)


def cam_info(text, cam, env):
    """move name, why, camera position/target/lens at the start and end"""
    move, why, pos, at, lens, end = None, "", None, None, None, None
    if cam is None:
        return move, why, pos, at, lens, end
    if isinstance(cam, ast.Call) and isinstance(cam.func, ast.Name) and cam.func.id in MOVES:
        move = cam.func.id
        strings = [a.value for a in list(cam.args) + [k.value for k in cam.keywords if k.arg == "why"] if isinstance(a, ast.Constant) and isinstance(a.value, str)]
        why = max(strings, key=len) if strings else ""
        vals = []
        for a in cam.args[:6]:
            try:
                vals.append(value(a, env))
            except Exception:
                vals.append(None)
        if move in ("hold", "push", "pull", "reveal", "rack", "crane", "whip"):
            pos, at = (vals + [None, None])[:2]
            lens = vals[3] if move in ("crane", "whip") and len(vals) > 3 else (vals[2] if len(vals) > 2 else None)
        elif move == "travel" and cam.args:
            keys = cam.args[0]
            if isinstance(keys, ast.List) and keys.elts:
                try:
                    k0, k1 = value(keys.elts[0], env), value(keys.elts[-1], env)
                    pos, at, lens, end = k0[1], k0[2], k0[3], (k1[1], k1[2])
                except Exception:
                    pass
    elif isinstance(cam, ast.Call):
        strings = [q.value for q in ast.walk(cam) if isinstance(q, ast.Constant) and isinstance(q.value, str)]
        move = next((q for q in strings if q in MOVES), None) or next((q.func.id for q in ast.walk(cam) if isinstance(q, ast.Call) and isinstance(q.func, ast.Name) and q.func.id in MOVES), None)
        why = max((q for q in strings if len(q.split()) >= 3), key=len, default="")
        points, nums = [], []
        for q in cam.args:
            try:
                v = value(q, env)
            except Exception:
                continue
            for p in v if isinstance(v, tuple) and v and all(point(z) for z in v) else [v]:
                if point(p):
                    points.append(p)
                elif isinstance(p, (int, float)) and 14 <= p <= 120:
                    nums.append(p)
        if len(points) >= 2 and nums:
            pos, at, lens = points[0], points[1], nums[0]
    else:
        try:
            v = value(cam, env)
        except Exception:
            v = None
        if isinstance(v, tuple) and v:
            first, last = v[0], v[-1]
            if first and isinstance(first, tuple) and point(first[0]) and len(first) >= 3:  # lies / pals: (pos, target, lens)
                pos, at, lens, end = first[0], first[1], first[2], (last[0], last[1])
            elif first and isinstance(first, tuple) and len(first) >= 4 and point(first[1]):  # (progress, pos, target, lens, roll)
                pos, at, lens, end = first[1], first[2], first[3], (last[1], last[2])
        if point(pos) and point(at) and end and point(end[0]):
            go = math.dist(pos, at) - math.dist(end[0], end[1])
            side = math.dist(pos, end[0])
            move = "push" if go > .15 else "pull" if go < -.15 else "track" if side > .15 else "hold"
    return move, why, pos if point(pos) else None, at if point(at) else None, lens if isinstance(lens, (int, float)) else None, end


def shot_size(pos, at, lens, wide):
    """how much of a person fits into the picture, from distance and lens (36 mm sensor on the long side)"""
    if not (pos and at and lens):
        return "", ""
    h = math.dist(pos, at) * 36 / lens * (9 / 16 if wide else 1)
    size = "close-up" if h < .9 else "medium close shot" if h < 1.6 else "full figure shot" if h < 2.7 else "wide shot" if h < 4.8 else "very wide shot"
    angle = "low angle" if pos[2] < at[2] - .2 or pos[2] < .6 else "high angle" if pos[2] - at[2] > 1.1 else "eye level"
    return size, angle


def scene_file(path):
    _LINES.clear()  # keyed by id(text): a freed text of the file before can give its id to this one
    text = open(path, encoding="utf-8").read()
    tree = ast.parse(text)
    env, defs, poses_src, sh_def = {}, {}, {}, None
    for n in tree.body:
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    env[t.id] = n.value
                    defs[t.id] = n
                elif isinstance(t, ast.Tuple) and isinstance(n.value, ast.Tuple):
                    for a, b in zip(t.elts, n.value.elts):
                        if isinstance(a, ast.Name):
                            env[a.id] = b
                            defs[a.id] = n
        elif isinstance(n, ast.FunctionDef):
            defs[n.name] = n
            if n.name == "sh":
                sh_def = n
    wide = bool(re.search(r"\bwide\s*=\s*True", text))
    # pose and clip definitions: name=P(...) keywords and "name": ... entries
    for n in ast.walk(tree):
        if isinstance(n, ast.keyword) and n.arg and "_" in n.arg and isinstance(n.value, ast.Call):
            poses_src.setdefault(n.arg, f"{n.arg}={src(text, n.value, 400)}")
        elif isinstance(n, ast.Dict):
            for k, v in zip(n.keys, n.values):
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    poses_src.setdefault(k.value, f"{k.value!r}: {src(text, v, 400)}")
    params = [a.arg for a in sh_def.args.args] if sh_def else None
    calls, scenes, skipped = [], [], 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            kws = {k.arg for k in n.keywords}
            if n.func.id == "sh" and params:
                calls.append(n)
            elif n.func.id == "dict" and {"key", "cam"} <= kws and not (sh_def and sh_def.lineno <= n.lineno <= sh_def.end_lineno):
                calls.append(n)
    for n in sorted(calls, key=lambda c: (c.lineno, c.col_offset)):
        a = {}
        if n.func.id == "sh":
            a.update(zip(params, n.args))
        a.update({k.arg: k.value for k in n.keywords if k.arg})
        key = a.get("key") or a.get("label") or a.get("l")
        cam = a.get("cam")
        if not (isinstance(key, ast.Constant) and isinstance(key.value, str)) or cam is None:
            skipped += 1
            continue
        key = key.value
        if "l" in a and "key" not in a and "label" not in a:
            key = f"{key}-{len(scenes) + 1}"
        setn = a.get("set_") or a.get("st") or a.get("set")
        setv = setn.value if isinstance(setn, ast.Constant) else ""
        look = a.get("look")
        look = look.value if isinstance(look, ast.Constant) else ""
        move, why, pos, at, lens, _ = cam_info(text, cam, env)
        size, angle = shot_size(pos, at, lens, wide)
        # names of poses and clips that people use in this scene
        used, names = [], set()
        for q in ast.walk(n):
            if isinstance(q, ast.Constant) and isinstance(q.value, str) and q.value in poses_src:
                used.append(q.value)
            elif isinstance(q, ast.Name):
                names.add(q.id)
        act = a.get("act")
        acts = []
        if act is not None:
            for q in ast.walk(act):
                if isinstance(q, ast.Constant) and isinstance(q.value, str) and re.fullmatch(r"[a-z][a-zA-Z0-9_@+.]{2,30}", q.value):
                    acts.append(q.value)
            for x in names & set(defs):
                if isinstance(defs[x], ast.Assign):
                    acts += [q.value for q in ast.walk(defs[x]) if isinstance(q, ast.Constant) and isinstance(q.value, str) and "_" in q.value][:6]
        words = []
        for p in dict.fromkeys(acts):
            for w in re.split(r"[_@+.]", re.sub(r"^[a-z]{1,2}\d*[a-z]?_", "", p)):
                w = re.sub(r"\d+$", "", w).lower()
                if len(w) > 2 and w not in IDLE and w not in words:
                    words.append(w)
        fx = []
        for q in ast.walk(n):
            if isinstance(q, ast.keyword) and q.arg == "k" and isinstance(q.value, ast.Constant) and isinstance(q.value.value, str):
                fx.append(q.value.value)
            if isinstance(q, ast.Name) and q.id.isupper() and isinstance(env.get(q.id), ast.Call):
                fx += [k.value.value for k in env[q.id].keywords if k.arg == "k" and isinstance(k.value, ast.Constant)]
        if "hit" in a:
            fx.append("hit jolt")
        extra = [k for k in a if k not in SKIP_KW and k not in ("set_",)]
        needs, size_n, seen = [], 0, set()
        queue = [("p", u) for u in dict.fromkeys(used)] + [("n", x) for x in sorted(names & set(defs)) if x not in ("sh", "math")]
        for kind, x in queue:
            node_src = poses_src[x] if kind == "p" else src(text, defs[x], 320)
            if node_src in seen or size_n + len(node_src) > 1600:
                continue
            seen.add(node_src)
            needs.append(node_src)
            size_n += len(node_src)
        engine = isinstance(cam, ast.Call)  # cinema.py move or a helper around it; a bare list is the older form
        scenes.append(dict(engine=engine, key=key, set=setv, look=look, move=move or "", why=why, size=size, angle=angle, lens=lens,
                           moves=words[:16], fx=list(dict.fromkeys(fx)), extra=extra, code=src(text, n, 2600), needs="\n".join(needs), line=n.lineno))
    return dict(scenes=scenes, skipped=skipped, wide=wide)


out = {}
for f in sys.argv[1:]:
    try:
        out[f] = scene_file(f)
    except Exception as e:  # one broken file must not stop the others
        out[f] = dict(scenes=[], skipped=0, error=f"{type(e).__name__}: {e}")
sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False).encode("utf-8"))
