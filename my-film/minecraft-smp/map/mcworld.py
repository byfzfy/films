"""mcworld.py - reusable, dependency-light Minecraft Java world writer (numpy + nbtlib).

Canvas: a dense voxel box (block-state strings in a palette) you draw into with fill/set helpers.
write_world(): Anvil region files (DataVersion 4671 = Java 1.21.11) into a world folder.
write_schem(): Sponge schematic v3 (.schem, WorldEdit 7.3+/FAWE/Unstable bots read it).

Coordinates are real world coordinates. Pure and deterministic: same script -> same bytes.
Chunks are saved with isLightOn=0 so the game relights them on first load; heightmaps are primed by the game.
"""
from __future__ import annotations
import io, struct, time, zlib, gzip, re
import numpy as np
import nbtlib
from nbtlib import Compound, List, String, Int, Byte, Long, IntArray, LongArray, ByteArray, Short

DATA_VERSION = 4671  # Java 1.21.11 (read from versions/1.21.11.jar version.json)

_STATE = re.compile(r"^(?:minecraft:)?([a-z0-9_]+)(?:\[(.*)\])?$")


def norm(state: str) -> str:
    """'oak_stairs[facing=east]' -> 'minecraft:oak_stairs[facing=east]' with sorted properties."""
    m = _STATE.match(state.strip())
    if not m:
        raise ValueError(f"bad block state {state!r}")
    name, props = m.group(1), m.group(2)
    if not props:
        return f"minecraft:{name}"
    kv = sorted(p.split("=") for p in props.split(","))
    return f"minecraft:{name}[" + ",".join(f"{k}={v}" for k, v in kv) + "]"


class Canvas:
    def __init__(self, x0: int, y0: int, z0: int, sx: int, sy: int, sz: int):
        self.x0, self.y0, self.z0 = x0, y0, z0
        self.sx, self.sy, self.sz = sx, sy, sz
        self.palette: list[str] = ["minecraft:air"]
        self.index: dict[str, int] = {"minecraft:air": 0}
        self.a = np.zeros((sx, sy, sz), dtype=np.uint16)  # [x, y, z]
        self.block_entities: dict[tuple[int, int, int], dict] = {}

    # ---- palette
    def id(self, state: str | None) -> int:
        if state is None:
            return 0
        s = norm(state)
        if s not in self.index:
            self.index[s] = len(self.palette)
            self.palette.append(s)
        return self.index[s]

    def _sl(self, x0, y0, z0, x1, y1, z1):
        xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
        xa, xb = max(xa - self.x0, 0), min(xb - self.x0, self.sx - 1)
        ya, yb = max(ya - self.y0, 0), min(yb - self.y0, self.sy - 1)
        za, zb = max(za - self.z0, 0), min(zb - self.z0, self.sz - 1)
        return slice(xa, xb + 1), slice(ya, yb + 1), slice(za, zb + 1)

    # ---- drawing
    def set(self, x, y, z, state, be: dict | None = None):
        i, j, k = x - self.x0, y - self.y0, z - self.z0
        if 0 <= i < self.sx and 0 <= j < self.sy and 0 <= k < self.sz:
            self.a[i, j, k] = self.id(state)
            if be is not None:
                self.block_entities[(x, y, z)] = be
            else:
                self.block_entities.pop((x, y, z), None)

    def get(self, x, y, z) -> str:
        return self.palette[self.a[x - self.x0, y - self.y0, z - self.z0]]

    def fill(self, x0, y0, z0, x1, y1, z1, state, only_air=False, replace: str | None = None):
        sl = self._sl(x0, y0, z0, x1, y1, z1)
        v = self.id(state)
        if only_air:
            sub = self.a[sl]; sub[sub == 0] = v
        elif replace is not None:
            r = self.id(replace); sub = self.a[sl]; sub[sub == r] = v
        else:
            self.a[sl] = v
        for p in [p for p in self.block_entities if x0 <= p[0] <= x1 and y0 <= p[1] <= y1 and z0 <= p[2] <= z1]:
            del self.block_entities[p]

    def hollow(self, x0, y0, z0, x1, y1, z1, wall, floor=None, ceil=None, inside=None):
        """Box shell. floor/ceil default to wall; inside default air."""
        self.fill(x0, y0, z0, x1, y1, z1, wall)
        self.fill(x0 + 1, y0 + 1, z0 + 1, x1 - 1, y1 - 1, z1 - 1, inside)
        self.fill(x0, y0, z0, x1, y0, z1, floor or wall)
        self.fill(x0, y1, z0, x1, y1, z1, ceil or wall)

    def walls(self, x0, y0, z0, x1, y1, z1, state):
        self.fill(x0, y0, z0, x1, y1, z0, state); self.fill(x0, y0, z1, x1, y1, z1, state)
        self.fill(x0, y0, z0, x0, y1, z1, state); self.fill(x1, y0, z0, x1, y1, z1, state)

    def sprinkle(self, sl_box, frm: str, to: str, share: float, seed: int):
        rng = np.random.default_rng(seed)
        sl = self._sl(*sl_box); sub = self.a[sl]
        f, t = self.id(frm), self.id(to)
        mask = (sub == f) & (rng.random(sub.shape) < share)
        sub[mask] = t

    def door(self, x, y, z, facing, kind="iron_door", hinge="left"):
        for half, dy in (("lower", 0), ("upper", 1)):
            self.set(x, y + dy, z, f"{kind}[facing={facing},half={half},hinge={hinge},open=false,powered=false]")




def to_nbt(v):
    """Plain python -> nbtlib tags (str->String, bool->Byte, int->Int, float->Float, dict->Compound, list->List)."""
    from nbtlib.tag import Base
    if isinstance(v, Base):
        return v
    if isinstance(v, bool):
        return Byte(int(v))
    if isinstance(v, int):
        return Int(v)
    if isinstance(v, float):
        return nbtlib.Float(v)
    if isinstance(v, str):
        return String(v)
    if isinstance(v, dict):
        return Compound({k: to_nbt(x) for k, x in v.items()})
    if isinstance(v, (list, tuple)):
        items = [to_nbt(x) for x in v]
        return List[type(items[0])](items) if items else List[Compound]()
    raise TypeError(type(v))

# ---------------------------------------------------------------- Anvil writer
def _pack(indices: np.ndarray, n_palette: int) -> np.ndarray:
    bits = max(4, int(np.ceil(np.log2(n_palette))))
    per = 64 // bits
    flat = indices.astype(np.uint64).ravel()
    pad = (-len(flat)) % per
    if pad:
        flat = np.concatenate([flat, np.zeros(pad, np.uint64)])
    g = flat.reshape(-1, per)
    shifts = (np.arange(per, dtype=np.uint64) * np.uint64(bits))
    longs = np.bitwise_or.reduce(g << shifts, axis=1)
    return longs.view(np.int64)


def _state_nbt(s: str) -> Compound:
    m = _STATE.match(s)
    c = Compound({"Name": String("minecraft:" + m.group(1))})
    if m.group(2):
        c["Properties"] = Compound({k: String(v) for k, v in (p.split("=") for p in m.group(2).split(","))})
    return c


def _chunk_nbt(cv: Canvas, cx: int, cz: int, biome_at, fill_below: str | None) -> Compound:
    sections = List[Compound]()
    pal = np.array(cv.palette, dtype=object)
    bx, bz = cx * 16 - cv.x0, cz * 16 - cv.z0
    for sy in range(-4, 20):
        y0 = sy * 16 - cv.y0
        if y0 + 16 <= 0 or y0 >= cv.sy:
            if fill_below and y0 + 16 <= 0:
                block = Compound({"palette": List[Compound]([_state_nbt(norm(fill_below))])})
            else:
                continue
        else:
            sub = cv.a[bx:bx + 16, y0:y0 + 16, bz:bz + 16]  # x, y, z
            arr = np.transpose(sub, (1, 2, 0))  # -> y, z, x  (index = y*256 + z*16 + x)
            u, inv = np.unique(arr, return_inverse=True)
            block = Compound({"palette": List[Compound]([_state_nbt(pal[i]) for i in u])})
            if len(u) > 1:
                block["data"] = LongArray(_pack(inv.reshape(-1), len(u)))
        b = biome_at(cx, sy, cz)
        sections.append(Compound({"Y": Byte(sy), "block_states": block, "biomes": Compound({"palette": List[String]([String(b)])})}))
    bes = List[Compound]()
    for (x, y, z), be in cv.block_entities.items():
        if x // 16 == cx and z // 16 == cz:
            c = Compound({"x": Int(x), "y": Int(y), "z": Int(z), "keepPacked": Byte(0)})
            c.update(to_nbt(be))
            bes.append(c)
    return Compound({
        "DataVersion": Int(DATA_VERSION), "xPos": Int(cx), "zPos": Int(cz), "yPos": Int(-4),
        "Status": String("minecraft:full"), "LastUpdate": Long(0), "InhabitedTime": Long(0),
        "isLightOn": Byte(0), "sections": sections, "block_entities": bes,
        "block_ticks": List[Compound](), "fluid_ticks": List[Compound](),
        "structures": Compound({"References": Compound(), "starts": Compound()}),
    })


def _nbt_bytes(c: Compound) -> bytes:
    buf = io.BytesIO()
    nbtlib.File(c).write(buf)
    return buf.getvalue()


def write_world(cv: Canvas, region_dir, biome_at=lambda cx, sy, cz: "minecraft:plains", fill_below="minecraft:deepslate", log=print):
    """Write every chunk the canvas covers. Canvas x0/z0/sx/sz must be multiples of 16."""
    import pathlib
    assert cv.x0 % 16 == 0 and cv.z0 % 16 == 0 and cv.sx % 16 == 0 and cv.sz % 16 == 0
    region_dir = pathlib.Path(region_dir); region_dir.mkdir(parents=True, exist_ok=True)
    regions: dict[tuple[int, int], dict[tuple[int, int], bytes]] = {}
    cxs = range(cv.x0 // 16, (cv.x0 + cv.sx) // 16)
    czs = range(cv.z0 // 16, (cv.z0 + cv.sz) // 16)
    n = 0
    for cx in cxs:
        for cz in czs:
            data = zlib.compress(_nbt_bytes(_chunk_nbt(cv, cx, cz, biome_at, fill_below)), 6)
            regions.setdefault((cx >> 5, cz >> 5), {})[(cx & 31, cz & 31)] = data
            n += 1
        log(f"  chunks {n}/{len(cxs) * len(czs)}")
    now = int(time.time())
    for (rx, rz), chunks in regions.items():
        loc = bytearray(4096); ts = bytearray(4096); body = bytearray()
        sector = 2
        for (lx, lz), data in sorted(chunks.items()):
            payload = struct.pack(">IB", len(data) + 1, 2) + data
            payload += b"\0" * ((-len(payload)) % 4096)
            cnt = len(payload) // 4096
            assert cnt < 256, "chunk too large for one region entry"
            i = 4 * (lx + lz * 32)
            loc[i:i + 4] = struct.pack(">I", (sector << 8) | cnt)
            ts[i:i + 4] = struct.pack(">I", now)
            body += payload; sector += cnt
        (region_dir / f"r.{rx}.{rz}.mca").write_bytes(bytes(loc) + bytes(ts) + bytes(body))
    return n


# ---------------------------------------------------------------- Sponge schematic v3
def _varints(vals) -> bytes:
    out = bytearray()
    for v in vals:
        v = int(v)
        while True:
            b = v & 0x7F; v >>= 7
            out.append(b | (0x80 if v else 0))
            if not v:
                break
    return bytes(out)


def write_schem(cv: Canvas, path, box, offset=(0, 0, 0), metadata: dict | None = None):
    """box = (x0,y0,z0,x1,y1,z1) world coords inclusive. Origin of the schematic = box min corner."""
    x0, y0, z0, x1, y1, z1 = box
    sl = cv._sl(x0, y0, z0, x1, y1, z1)
    sub = cv.a[sl]  # x, y, z
    W, H, L = sub.shape
    u, inv = np.unique(sub, return_inverse=True)
    pal = Compound({cv.palette[g]: Int(i) for i, g in enumerate(u)})
    order = np.transpose(inv.reshape(sub.shape), (1, 2, 0)).ravel()  # index = x + z*W + y*W*L
    bes = List[Compound]()
    for (x, y, z), be in cv.block_entities.items():
        if x0 <= x <= x1 and y0 <= y <= y1 and z0 <= z <= z1:
            data = to_nbt({k: v for k, v in be.items() if k != "id"})
            bes.append(Compound({"Pos": IntArray([x - x0, y - y0, z - z0]), "Id": String(be["id"]), "Data": data}))
    meta = Compound({"Name": String("prison"), "Date": Long(int(time.time() * 1000))})
    if metadata:
        meta.update({k: String(str(v)) for k, v in metadata.items()})
    root = Compound({"Schematic": Compound({
        "Version": Int(3), "DataVersion": Int(DATA_VERSION),
        "Width": Short(W), "Height": Short(H), "Length": Short(L),
        "Offset": IntArray(list(offset)), "Metadata": meta,
        "Blocks": Compound({"Palette": pal, "Data": ByteArray(np.frombuffer(_varints(order), dtype=np.int8)), "BlockEntities": bes}),
    })})
    with gzip.open(path, "wb") as f:
        f.write(_nbt_bytes(root))
    return W, H, L, len(u)
