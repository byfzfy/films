"""Reads the scenes of another Stickman film and measures its joints. Everything is written into src/films/zzjointcheck, nothing into the film that is measured, so its production goes on.
Choose with src/films/zzjointcheck/check.json: {"film": "everything", "fix": false, "air": []}. fix true = the same measurement with stick_body.py switched on (air = movements that are no steps).   Then: node studio/web/cli.mjs data zzjointcheck"""
import json, os, sys
_here = os.path.dirname(os.path.abspath(__file__)); _F = os.path.join(_here, "../../../src/films"); _C = json.load(open(f"{_F}/zzjointcheck/check.json", encoding="utf8")); _f = sys._getframe()
while not ("DATA" in _f.f_globals and "WORK" in _f.f_globals): _f = _f.f_back
_E = _f.f_globals; _R = lambda n, d: json.load(open(f"{_F}/{_C['film']}/{n}", encoding="utf8")) if os.path.exists(f"{_F}/{_C['film']}/{n}") else d
_E["SCR"] = _R("script.json", {}).get("segments", []); _E["V"] = _R("voice.json", {}); _E["WIDE"] = bool(_R("render.json", {}).get("wide"))
_P = os.path.abspath(os.path.join(_here, "..", _C["film"])); sys.path.insert(0, _P); exec(compile(open(f"{_P}/shots.py", encoding="utf8").read(), f"{_P}/shots.py", "exec"))
import stick_body, stick_jointcheck
for _s in SHOTS: _s.update(_C.get("set", {}).get(_s["key"], {}))   # try a value without touching the film
stick_body.on(globals(), air=_C.get("air", ())) if _C["fix"] else stick_jointcheck.hook()
