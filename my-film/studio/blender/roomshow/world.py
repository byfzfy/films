import os
from rooms import *
import rooms, toon25
from rooms.looks import LOOKS
ONLY = [r for r in os.environ.get("ROOMS", "").split(",") if r] or list(rooms.ALL_ROOMS)
for r in ONLY: getattr(rooms, r)(r)
L_ = toon25.LOOKS; CAST = dict(Y=(dict(L_["hero"], top="#3f8fd0", trim="#fff0d8", pants="#4a4568", cuff="#6a6490", shoe="#fff0dc", sole="#e2483c", scarf=None, bag=0), 34))
GRADE = ("#7a84c8", "#fff0dc", 1.0, 1.0); DUST = {k: "#6a6480" for k in LOOKS}
