"""Makes our own evening sky:   blender -b --factory-startup -P make_sky.py -- <name>
The Poly Haven pictures (CC0) are photographs: near the sun they are nearly white, so a picture of a film showed a white sky. This sky keeps only the shapes of the clouds of
kloofendal_48d_partly_cloudy_puresky and paints new colours: orange at the horizon, peach, then clear blue above. Nothing is brighter than the film can show, so the colours stay.
stage.py turns every sky so that its brightest spot stands where the sun lamp stands. Here that spot lies under the ground (nobody sees it), GLOW degrees beside the orange glow:
the lamp may light the fronts of the houses while the orange part of the sky stands behind the people."""
import os, sys
import bpy, numpy as np
HOME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sky"); NAME = sys.argv[sys.argv.index("--") + 1]
KINDS = dict(   # height in degrees: colour, on the side of the glow and on the other side; clouds: lit, shaded; GLOW = degrees between lamp and glow
    evening_gold=dict(glow=70, near=((-90, (.36, .24, .18)), (0, (1.30, .42, .07)), (5, (1.12, .46, .13)), (11, (.82, .46, .27)), (18, (.42, .40, .46)), (27, (.15, .29, .62)), (45, (.07, .22, .64)), (90, (.04, .16, .54))), far=((-90, (.26, .22, .22)), (0, (1.00, .42, .16)), (5, (.82, .42, .22)), (11, (.50, .38, .36)), (18, (.22, .31, .54)), (27, (.09, .24, .62)), (45, (.06, .20, .60)), (90, (.04, .15, .52))), lit=(1.15, .56, .32), dark=(.46, .28, .40), cloud=.85),
    day_blue=dict(glow=0, near=((-90, (.40, .46, .44)), (0, (.80, .92, 1.05)), (6, (.55, .78, 1.05)), (16, (.24, .54, 1.02)), (32, (.09, .33, .88)), (90, (.04, .20, .70))), far=((-90, (.36, .42, .42)), (0, (.66, .84, 1.02)), (6, (.42, .69, 1.02)), (16, (.17, .46, .98)), (32, (.07, .29, .84)), (90, (.03, .18, .66))), lit=(1.45, 1.42, 1.36), dark=(.62, .74, .95), cloud=.95),
    morning_soft=dict(glow=60, near=((-90, (.40, .34, .26)), (0, (1.25, .78, .36)), (6, (1.10, .78, .48)), (14, (.74, .72, .66)), (24, (.32, .56, .84)), (40, (.12, .38, .84)), (90, (.05, .24, .68))), far=((-90, (.34, .34, .32)), (0, (.92, .74, .56)), (6, (.72, .70, .66)), (14, (.40, .60, .82)), (24, (.17, .46, .86)), (40, (.09, .33, .80)), (90, (.04, .22, .66))), lit=(1.40, 1.06, .80), dark=(.62, .60, .74), cloud=.9),
    dusk_violet=dict(glow=60, near=((-90, (.20, .12, .18)), (0, (1.35, .36, .10)), (6, (1.05, .28, .20)), (13, (.62, .20, .34)), (22, (.27, .15, .42)), (36, (.10, .10, .38)), (90, (.03, .05, .24))), far=((-90, (.12, .09, .18)), (0, (.70, .22, .26)), (6, (.50, .18, .32)), (13, (.27, .14, .38)), (22, (.13, .11, .38)), (36, (.06, .08, .33)), (90, (.02, .04, .22))), lit=(1.05, .36, .34), dark=(.26, .13, .34), cloud=.85),
)
K = KINDS[NAME]; im = bpy.data.images.load(os.path.join(HOME, "kloofendal_48d_partly_cloudy_puresky.hdr")); w, h = im.size; a = np.empty(w * h * im.channels, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, im.channels)[..., :3]
el = ((np.arange(h) + .5) / h - .5) * 180; az = -((np.arange(w) + .5) / w - .5) * 360   # a picture runs from right to left when one turns to the left
d = np.abs((az - 0 + 180) % 360 - 180); n = np.clip(1 - d / 130, 0, 1); n = (n * n * (3 - 2 * n))[None, :, None]     # 1 at the glow, 0 on the other side
ramp = lambda T: np.stack([np.interp(el, [q[0] for q in T], [q[1][i] for q in T]) for i in range(3)], 1)[:, None, :]; base = ramp(K["near"]) * n + ramp(K["far"]) * (1 - n)
L = a.mean(2); q = np.clip((a[..., 0] / np.maximum(a[..., 2], 1e-4) - .52) / .34, 0, 1); q = q * q * (3 - 2 * q); q *= np.clip((el - 6) / 10, 0, 1)[:, None] * np.clip((85 - el) / 20, 0, 1)[:, None] * K["cloud"]   # where clouds are
s = np.clip((L - .25) / .9, 0, 1)[..., None]; c = np.array(K["dark"]) * (1 - s) + np.array(K["lit"]) * s; c = c * (.72 + .28 * n); out = base * (1 - q[..., None]) + c * q[..., None]
i = int(round((.5 - K["glow"] / 360) * w)) % w; j = int(h * (.5 - 50 / 180)); out[j - 12:j + 12, max(0, i - 12):i + 12] = 6.   # the mark for the lamp, under the ground
out = np.where(out <= .04045, out / 12.92, ((out + .055) / 1.055) ** 2.4)   # Blender 5.2 brightens a made picture when it writes .hdr; this takes it back (checked by reading the file)
o = bpy.data.images.new("sky", w, h, float_buffer=True); o.pixels.foreach_set(np.concatenate([out, np.ones((h, w, 1))], 2).astype(np.float32).ravel()); o.filepath_raw = os.path.join(HOME, NAME + ".hdr"); o.file_format = "HDR"; o.save(); print("SKY", o.filepath_raw, os.path.getsize(o.filepath_raw))
