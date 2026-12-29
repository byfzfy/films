"""Shared timeline for the stair demo (Blender build + SFX read the same numbers). 30 fps, 300 frames."""
import math

FPS, N_FRAMES = 30, 300
RISE, N_STEPS, TOP_X = 0.55, 16, 16.0


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def lerp_pts(pts, f):
    if f <= pts[0][0]:
        return pts[0][1]
    for (f0, v0), (f1, v1) in zip(pts, pts[1:]):
        if f <= f1:
            return v0 + (v1 - v0) * smooth((f - f0) / (f1 - f0)) if False else v0 + (v1 - v0) * (f - f0) / (f1 - f0)
    return pts[-1][1]


def bump(f, a, b, c, d):
    """0 -> 1 between a..b, hold to c, 1 -> 0 between c..d."""
    return smooth((f - a) / max(1e-6, b - a)) * (1 - smooth((f - c) / max(1e-6, d - c)))


# ---- paths (x along the stairs) ------------------------------------------------------------
HERO = [(0, -1.0), (100, 6.4), (124, 8.2), (130, 8.6), (154, 8.6), (172, 12.9), (188, 14.6), (214, 14.6),
        (250, 18.4), (300, 18.4)]
RIVAL = [(0, -2.0), (114, 10.5), (300, 10.5)]
CRUSH_X = 10.5
CRUSH_DOWN = [(116, 120), (170, 174)]          # (start slam, landed)
CRUSH_UP = [(138, 156), (186, 204)]            # (start rise, fully up)
BOULDER = (70, 146)                            # roll frames
HERO_JUMP, RIVAL_JUMP = (96, 108), (88, 100)
LIGHTNING = 196
VICTORY = 250


def hero_x(f): return lerp_pts(HERO, f)
def rival_x(f): return lerp_pts(RIVAL, f)


def boulder_x(f): return 15.0 - 0.26 * (f - BOULDER[0])


def stair_top(x):
    k = math.floor(x)
    return 0.0 if k < 0 else RISE * min(k + 1, N_STEPS)


def body_z(x):
    k = math.floor(x)
    base = 0.0 if k < -1 else (0.0 if k == -1 else RISE * min(k + 1, N_STEPS))
    lift = RISE * smooth((x - k - 0.55) / 0.4) if -1 <= k <= N_STEPS - 2 else 0.0
    return base + lift


def crusher_bottom(f):
    z_dn = stair_top(CRUSH_X)
    z_up = z_dn + 3.4
    z = z_up
    (s1, l1), (s2, l2) = CRUSH_DOWN
    (u1, t1), (u2, t2) = CRUSH_UP
    if f < s1: z = z_up
    elif f < l1: z = z_up + (z_dn - z_up) * ((f - s1) / (l1 - s1)) ** 2
    elif f < u1: z = z_dn
    elif f < t1: z = z_dn + (z_up - z_dn) * smooth((f - u1) / (t1 - u1))
    elif f < s2: z = z_up
    elif f < l2: z = z_up + (z_dn - z_up) * ((f - s2) / (l2 - s2)) ** 2
    elif f < u2: z = z_dn
    elif f < t2: z = z_dn + (z_up - z_dn) * smooth((f - u2) / (t2 - u2))
    return z


# camera shake: (frame, amplitude, decay frames)
SHAKES = [(116, 0.30, 12), (170, 0.20, 10), (LIGHTNING, 0.40, 14), (VICTORY + 2, 0.08, 8)]

# SFX events are derived from the same paths in sfx.py
