"""People who leave the floor, and the rope.  Everything is a pure function of the frame.
stand(toon, i, cam, target, M): the person is acted and drawn as always (standing on z = 0), then the whole drawing is moved and turned by M. The camera is brought into the person's own space first, so the face still knows where we are.
M turns around the y axis only (we look at the house from the front), otherwise a drawn person would show its thin edge."""
import math, bpy, numpy as np
from mathutils import Matrix, Vector
PI = math.pi
def body(x=0., z=0., turn=0., mid=.86):
    """x, z = how far the person is away from where it was acted; turn = radians around the middle of the body (pi = head down)"""
    return Matrix.Translation((x, 0, z)) @ Matrix.Translation((0, 0, mid)) @ Matrix.Rotation(turn, 4, "Y") @ Matrix.Translation((0, 0, -mid))
def floor_to_ceiling(u, H, mid=.86, turn=None, dirn=1):
    """u = 0 on the floor .. 1 on the ceiling of a room of height H. The middle of the body travels in a straight line and the body turns once there is room for it, feet first toward the new ground."""
    z = (H - 2 * mid) * u; a = PI * (3 * (q := max(0, min(1, (u - .10) / .82))) ** 2 - 2 * q ** 3) if turn is None else turn; return body(0, z, a * dirn, mid)
def rise(t, H, mid=.86, g=9.8, slow=1.):
    """how far the fall up has come after t seconds (0..1): real gravity, pointing the wrong way; slow < 1 stretches time"""
    return max(0, min(1, .5 * g * (max(0, t) * slow) ** 2 / (H - 2 * mid)))
def stand(r, i, cam, tgt, M=None):
    if M is None: M = Matrix.Identity(4)
    root = r.at(i)[0]; T = Matrix.Translation(Vector((root.translation.x, 0, 0))); M = T @ M @ T.inverted(); I = M.inverted(); r.set(i, I @ Vector(cam), I @ Vector(tgt))
    for o in r.objs: o.matrix_world = M
    r.g.hide_render = abs(M.to_euler().y) > .05 and abs(abs(M.to_euler().y) - PI) > .05   # the soft shadow under the feet only makes sense when they touch something
    r.M = M; r.hands_w = [M @ h for h in r.hw]; r.head_w = M @ r.headP; hip = Vector(r.p["hip"]); r.waist_w = M @ (r.root @ (hip + Vector((math.sin(r.p.get("lean", 0)) * .12, 0, .10)))); return M
def hang(a, b, length, n=22):
    """points of a rope of this length between a and b: straight when it is tight, a hanging curve when there is spare rope"""
    a, b = Vector(a), Vector(b); d = (b - a).length; spare = max(0, length - d); h = math.sqrt(max(0, spare * (d + spare * .5) * .375)) if spare > .001 else 0
    return [a.lerp(b, j / n) - Vector((0, 0, h * 4 * (j / n) * (1 - j / n))) for j in range(n + 1)]
class Rope:
    """one mesh that is laid again on every frame; the twist of the strands is drawn with vertex positions, so it reads as rope and not as a hose"""
    def __init__(s, name, mat, r=.034, seg=9):
        s.me = bpy.data.meshes.new(name); s.me.materials.append(mat); s.o = bpy.data.objects.new(name, s.me); bpy.context.scene.collection.objects.link(s.o); s.r, s.seg = r, seg
    def lay(s, P, slide=0.):
        """P = points in the world; slide moves the twist along the rope, so a rope that runs through a hand is seen running"""
        P = [np.array(p, float) for p in P]; Q = [P[0]]; step = .035
        for p in P[1:]:
            L = np.linalg.norm(p - Q[-1]); k = max(1, int(L / step)); a = Q[-1]; Q += [a + (p - a) * (j + 1) / k for j in range(k)]
        Q = np.array(Q); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; U = np.cross(T, (0, 1, 0)); U /= np.linalg.norm(U, axis=1, keepdims=True) + 1e-9; W = np.cross(T, U); far = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]) + slide
        a = 2 * PI * np.arange(s.seg) / s.seg; tw = far[:, None] * 26; rad = s.r * (1 + .16 * np.cos(3 * (a[None] + tw / 3))); V = Q[:, None] + U[:, None] * (np.cos(a)[None] * rad)[..., None] + W[:, None] * (np.sin(a)[None] * rad)[..., None]; n = len(Q)
        i = np.arange(n - 1)[:, None] * s.seg; j = np.arange(s.seg)[None]; F = np.stack([i + j, i + (j + 1) % s.seg, i + s.seg + (j + 1) % s.seg, i + s.seg + j], -1).reshape(-1, 4)
        s.me.clear_geometry(); s.me.from_pydata(V.reshape(-1, 3).tolist(), [], F.tolist()); s.me.polygons.foreach_set("use_smooth", [True] * len(F)); s.me.update()
