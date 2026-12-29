import sys; sys.path.insert(0,'.')
from worldbox import Box
import build_null_prison_pack as P
r=sys.argv[1]; W=f"C:/Users/gabri/AppData/Local/Temp/{r}/u/gametestworld"
b=Box(W,10000700,109,9999950,10000900,118,10000180)
print({g:b.get(*P.GATES[g][1]).split('lit=')[1][:5] for g in P.GATES})
for g in P.GATES:
    d=P.GATES[g][2][0][0]; be=b.be(*d)
    print(g, "dropper", b.get(*d).split('[')[1], [str(i['id']) for i in be.get('Items',[])])
