"""Builds ONE self-contained HTML director report from the measured files (no invented numbers).
Run: D:/studio/venvs/audio/Scripts/python -I studio/reports/build_report.py
"""
import base64
import io
import json
import os

import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
R = "D:/studio/renders"
S = "D:/studio/showcase"


def img_b64(path, width=1400):
    im = cv2.imread(path)
    if im is None:
        return ""
    h, w = im.shape[:2]
    im = cv2.resize(im, (width, int(h * width / w)), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 80])
    return "data:image/jpeg;base64," + base64.b64encode(buf.tobytes()).decode()


def load(p, d=None):
    try:
        return json.load(open(p, encoding="utf8"))
    except Exception:
        return d


ar = load(f"{S}/audio_report.json", {})
vr = load(f"{S}/video_report.json", {})
mix = load("D:/studio/audio/stayed/stems.json", {})
vis = {k: load(f"D:/studio/voice/vis/{k}.vis.json", {}).get("stats", {}) for k in ("w1", "e1", "w2")}

styles = [
    ("A", "Cinematic 3D blocks", "Blender EEVEE, pixel-texel materials", 3, "Strong blocky read, but dark, puppet-like motion and an RMS jaw-flap mouth."),
    ("B", "Anime cel-shaded 3D", "Blender toon ramp, inverted-hull ink", 3, "Clean graphic shapes. Floating brows and stiff motion undercut the emotion."),
    ("C", "Professional 2D", "Remotion SVG, viseme lip sync", 5, "Best faces and lip sync (Gemini 7/10); the emotion lands. Flat side-on staging."),
    ("D", "Stylized 3D movie", "Blender EEVEE, soft round forms, depth of field", 6, "Most cinematic and appealing. r1 had fire blowouts and mushy mouths (fixed in r2)."),
]
cards = ""
for key, name, how, score, note in styles:
    sheet = img_b64(f"{R}/vsheet_{key}.png")
    cards += f"""<section class=card><h3>Style {key}: {name}</h3><p class=how>{how}</p>
    <p><b>Gemini overall (r1):</b> {score}/10. {note}</p>{f'<img src="{sheet}">' if sheet else ''}</section>"""

voice_rows = """
<tr><td>Kokoro audition</td><td>36 takes, 30 PASS (Whisper)</td><td>failures were names, fixed with hotwords and pauses</td></tr>
<tr><td>Chatterbox audition</td><td>24 takes, 17 PASS</td><td>blind Gemini test: naturalness 6.8 vs Kokoro 5.4, so Chatterbox for acting</td></tr>
<tr><td>Scene mix r1</td><td>Gemini: voices 3/10, emotion 2/10</td><td>"same voice for both": recast</td></tr>
<tr><td>Wemmbu v2 takes</td><td>Gemini 7/10 naturalness, 7/10 emotion</td><td>am_puck 0.7 + am_michael 0.3</td></tr>
<tr><td>Eggchan v3</td><td>Gemini 8/10 naturalness, 8/10 emotion</td><td><b>clearly different from Wemmbu: yes</b> (bm_lewis + am_adam)</td></tr>
"""
pm = mix.get("pre_master", {})
issues = ", ".join(i.get("type", "") for i in vr.get("issues", [])) or "none"

html = f"""<!DOCTYPE html><html lang=en><head><meta charset=utf-8><title>Director Report: Style Prototypes</title>
<style>
body{{font-family:Segoe UI,system-ui,sans-serif;background:#0b0a12;color:#ece8f6;max-width:1500px;margin:auto;padding:32px;line-height:1.5}}
h1{{font-size:40px;margin:0}} h2{{border-bottom:2px solid #8B5CFF;padding-bottom:6px;margin-top:44px}}
.sub{{color:#b9b0d6}} .card{{background:#16142a;border-radius:14px;padding:18px 22px;margin:18px 0}}
.card img{{width:100%;border-radius:8px;margin-top:8px}} .how{{color:#ffd060;margin-top:-8px}}
table{{border-collapse:collapse;width:100%}} td,th{{border-bottom:1px solid #2c2846;padding:8px;text-align:left;vertical-align:top}}
.pill{{display:inline-block;background:#2a2050;border-radius:999px;padding:2px 12px;margin:2px}}
.warn{{background:#2a1a10;border-left:4px solid #ff9a3a;padding:12px 16px;border-radius:8px}}
</style></head><body>
<h1>Director Report: "The One Who Stayed"</h1>
<p class=sub>Cinematic Film Studio, Master Directive V3, 2026-12-13. Fan-made content. Synthetic voices (Kokoro + Chatterbox, offline, no real voice cloned). Sound and music made in code.</p>
<div class=warn><b>Decision needed:</b> pick a style (A, B, C, D, or a mix). The 10-minute film starts only after your choice.</div>

<h2>Recommendation</h2>
<p><b>Style D (stylized 3D movie) as the base, with Style C's viseme lip sync ported to 3D mouth shapes.</b>
D scored highest overall in Gemini's review (6/10) and has the most cinematic look and staging. Its main r1 flaws (fire blowouts, mushy mouth, a cropped shot) are technical and have been worked on in r2.
C is the safest and fastest to produce, and has the best lip sync, but its flat staging tires the eye over 10 minutes.
These scores are one AI reviewer's opinion. <b>Your eye decides.</b></p>

<h2>The showcase</h2>
<p>File: <code>D:\\studio\\showcase\\showcase_raw-youtube.mp4</code>, which runs title, A, B, C, D, a 2x2 grid, then the end card.</p>
<table><tr><th>Check</th><th>Measured</th></tr>
<tr><td>Loudness / true peak</td><td>{ar.get('integrated_lufs')} LUFS / {ar.get('true_peak_dbtp')} dBTP (target -14 / ≤ -1)</td></tr>
<tr><td>Video issues flagged</td><td>{issues}: the frozen and silent spans are the static title and end cards (deliberate)</td></tr>
<tr><td>Scene mix before mastering</td><td>{pm.get('input_i')} LUFS, {pm.get('input_tp')} dBTP, mastered to -16 LUFS / -1.5 dBTP</td></tr>
<tr><td>2D lip-sync tracks</td><td>w1 {vis['w1'].get('keys')} keys, e1 {vis['e1'].get('keys')}, w2 {vis['w2'].get('keys')}; flicker keys: {sum(v.get('flicker_keys_lt2f', 0) for v in vis.values())}</td></tr>
</table>

<h2>The four styles</h2>{cards}

<h2>Voices</h2><table><tr><th>Test</th><th>Result</th><th>Notes</th></tr>{voice_rows}</table>
<p>Still weak: laughs, whispers and shouts sound flat. Next step: emotion-specific reference clips.</p>

<h2>Sound and music</h2>
<p>All synthesised in <code>studio/tools/sound_lib.py</code>: fire bed and crackles, wind, crickets, grass footsteps with pan and distance, cloth, and an original piano and pad cue (D–Bm–G–A–D) with the music ducked 8 dB under dialogue. Four stems are delivered (dialogue, music, sfx, ambience).
Gemini r1 rated the ambience 3 and the foley 2 ("harsh pops", "artificial thuds"). r2 rebuilt the crackles and footsteps; r2 has not been re-rated yet.</p>

<h2>What was built</h2>
<p>
<span class=pill>28 skills (.claude/skills)</span><span class=pill>video_report.py</span><span class=pill>audio_report.py</span>
<span class=pill>speech_check.py (Whisper)</span><span class=pill>gemini_review.mjs</span><span class=pill>chatterbox_cast.py</span><span class=pill>kokoro_cast.py</span>
<span class=pill>sound_lib.py</span><span class=pill>Blender lib.py + scene_stayed.py</span><span class=pill>StayedC.tsx</span><span class=pill>yt-export loudness fix</span>
<span class=pill>Obsidian: Cinematic Film Studio/</span></p>

<h2>Honest gaps</h2><ul>
<li>Blender MCP is not tested (it needs the Blender window open with the add-on).</li>
<li>Codex has no films project entry yet.</li>
<li>No separate run-cycle, daylight or big-VFX demos. The scene covers walk, sit, faces, lip sync, fire and night lighting, and sparks.</li>
<li>The r2 fixes (D lighting, C firelight, sound r2) are rendered, but Gemini has not reviewed them again.</li>
<li>Possibly bad lines in shipped films, found by the skills agent's Whisper pass: <code>out/speech/ag-e-again1.wav</code> and <code>public/voice/h-warning.wav</code>. Not investigated.</li>
</ul>
<p class=sub>Files: PRODUCTION_STATE.md · TASKS.md · INSTALLATION_REPORT.md · QUALITY_STANDARDS.md · CHARACTER_BIBLE.md · VOICE_LIBRARY.json · ASSET_MANIFEST.json · REVIEW_HISTORY.md</p>
</body></html>"""
out = os.path.join(HERE, "director-report.html")
open(out, "w", encoding="utf8").write(html)
print(out, round(len(html) / 1e6, 2), "MB")
