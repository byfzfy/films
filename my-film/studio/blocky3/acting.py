"""Copies the acting numbers of our Blender block people (poses, hand shapes, elbows, feelings, mouth shapes) into src/blocky/acting.json, so both engines act the same.
Run again when studio/blender/blocky/acts.py or people.py changed:   python -X utf8 -B studio/blocky3/acting.py
Blender is not needed: its modules are replaced by empty stand-ins, only the number tables are read. Nothing under studio/blender is written."""
import json, os, sys
from unittest.mock import MagicMock
sys.dont_write_bytecode = True
for m in ("bpy", "bmesh", "mathutils", "mathutils.noise", "bpy_extras", "bpy_extras.object_utils"): sys.modules[m] = MagicMock()
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); B = f"{R}/studio/blender"; sys.path[:0] = [B, f"{B}/blocky"]; sys.argv = ["x", "--", "", ""]
import storykit, motion, acts, people
acts.add(storykit.PO); r4 = lambda v: [r4(q) for q in v] if isinstance(v, (list, tuple)) else round(v, 4) if isinstance(v, float) else v
O = dict(poses={n: {k: r4(v) for k, v in p.items() if v != storykit.IDLE.get(k) or n == "idle"} for n, p in storykit.PO.items()}, hands=acts.HANDS, elbows=r4(motion.EL), busy=sorted(motion.BUSY), air=sorted(motion.AIR), fast=sorted(motion.FAST), feel=people.FEEL, vis=people.VIS)
json.dump(O, open(f"{R}/src/blocky/acting.json", "w", encoding="utf8"), separators=(",", ":")); print(len(O["poses"]), "poses,", len(O["feel"]), "feelings,", len(O["vis"]), "mouth shapes")
