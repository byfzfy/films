"""Plants faults in small files and counts what the senses find, and what they wrongly find in good material.
python -I studio/local/senses/tests/run.py            measured half (CPU)
python -I studio/local/senses/tests/run.py --model    also asks the vision model through ask.mjs (needs the graphics card)
Test files and report.json go to C:/Users/gabri/studio-cache/senses-tests (SENSES_TESTS changes it)."""
import glob, json, os, subprocess, sys, time
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); SEN = os.path.dirname(HERE); ROOT = os.path.abspath(f"{SEN}/../../.."); OUT = os.environ.get("SENSES_TESTS", "C:/Users/gabri/studio-cache/senses-tests")
sys.path.insert(0, SEN); import hear, look  # noqa: E402
os.makedirs(OUT, exist_ok=True); sys.stdout.reconfigure(encoding="utf-8"); T0 = time.time()


def ff(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *a], capture_output=True)
    if r.returncode: raise SystemExit("ffmpeg: " + r.stderr.decode(errors="replace")[-300:])


# ---- good material: 6 pieces of finished films (read only)
FILMS = sorted(glob.glob(f"{ROOT}/out/*-final/FINAL_*.mp4") + glob.glob(f"{ROOT}/out/*-deliver/FINAL_*.mp4"))
PICK = [f for f in FILMS if any(k in f for k in ("auto1225-final", "auto12252", "everything2-v4", "friend2", "promiserock", "pushed"))][:6]
GOOD = []
for i, f in enumerate(PICK):
    p = f"{OUT}/good{i}.mp4"
    if not os.path.exists(p): ff("-ss", "8", "-t", "6", "-i", f, "-vf", "scale='if(gt(iw,ih),1280,720)':-2,fps=30", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", p)
    GOOD.append(p)
BASE = GOOD[4 % len(GOOD)]

# ---- planted picture faults
def vid(name, vf):
    p = f"{OUT}/{name}.mp4"
    if not os.path.exists(p): ff("-i", BASE, "-vf", vf, "-an", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", p)
    return p
FONT = "C\\:/Windows/Fonts/arialbd.ttf"
V = [("frozen 2.5 s", vid("frozen", "loop=loop=75:size=1:start=60,setpts=N/30/TB"), "frozen"),
     ("magenta area", vid("magenta", "drawbox=x=iw*0.3:y=ih*0.55:w=iw*0.25:h=ih*0.12:color=0xFF00FF:t=fill:enable='between(t,2,4)'"), "magenta"),
     ("black frames 0.1 s", vid("black", "drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:enable='between(t,3,3.1)'"), "black"),
     ("flicker", vid("flicker", "eq=brightness='if(between(t,2,4)*mod(n,2),0.22,0)':eval=frame"), "flicker"),
     ("flat empty 0.6 s", vid("empty", "drawbox=x=0:y=0:w=iw:h=ih:color=0x3a5f8f:t=fill:enable='between(t,3,3.6)'"), "empty"),
     ("tiny caption", vid("tiny", f"drawtext=fontfile='{FONT}':text='this caption is far too small':fontsize=14:fontcolor=white:box=1:boxcolor=black:x=(w-tw)/2:y=h*0.7"), "small_text")]
still = f"{OUT}/good.png"; ff("-ss", "2", "-i", BASE, "-frames:v", "1", still)
def pic(name, draw):
    p = f"{OUT}/{name}.png"; im = Image.open(still).convert("RGB"); draw(ImageDraw.Draw(im), im.width, im.height); im.save(p); return p
V += [("magenta still", pic("m", lambda d, w, h: d.ellipse((w * .4, h * .4, w * .62, h * .5), fill=(255, 0, 255))), "magenta"),
      ("black still", pic("k", lambda d, w, h: d.rectangle((0, 0, w, h), fill=(0, 0, 0))), "black"),
      ("tiny text still", pic("t", lambda d, w, h: d.text((w * .2, h * .6), "press the red button now", font=ImageFont.truetype("arial.ttf", 13), fill="white", stroke_width=1, stroke_fill="black")), "small_text")]
rep = dict(found=[], missed=[], false_alarms=[], good_checked=0)
def note(name, ok, info=""): rep["found" if ok else "missed"].append(name + (f" ({info})" if info and not ok else ""))
for name, p, kind in V:
    F = look.look(p); kinds = [x["kind"] for x in F["problems"]]; note("picture: " + name, kind in kinds, f"got {kinds}")
for p in GOOD:
    rep["good_checked"] += 1
    for x in look.look(p)["problems"]: rep["false_alarms"].append(f"{os.path.basename(p)}: {x['say']}")
for x in look.look(still)["problems"]: rep["false_alarms"].append(f"good.png: {x['say']}")

# ---- speech made with our own Kokoro voices (English and Spanish)
EN = "The little robot walked into the dark forest and found a golden key under an old tree."
ES = "El pequeño robot entró en el bosque oscuro y encontró una llave dorada debajo de un árbol viejo."
SAY = dict(en=(EN, "am_puck", "en-us"), en_wrong=(EN.replace("golden", "silver"), "am_puck", "en-us"), en_missing=(EN.replace("dark ", ""), "am_puck", "en-us"),
           es=(ES, "ef_dora", "es"), es_wrong=(ES.replace("llave", "moneda"), "ef_dora", "es"))
if not all(os.path.exists(f"{OUT}/{k}.wav") for k in SAY):
    code = "import json,sys,soundfile as sf;from kokoro_onnx import Kokoro;K=Kokoro(sys.argv[1]+'/tools/kokoro/kokoro-v1.0.int8.onnx',sys.argv[1]+'/tools/kokoro/voices-v1.0.bin')\nfor k,(t,v,l) in json.loads(open(sys.argv[2],encoding='utf8').read()).items():\n y,sr=K.create(t,voice=v,lang=l);sf.write(sys.argv[3]+'/'+k+'.wav',y,sr)"
    open(f"{OUT}/say.json", "w", encoding="utf8").write(json.dumps(SAY, ensure_ascii=False))
    r = subprocess.run([f"{ROOT}/tools/piper/venv/Scripts/python.exe", "-c", code, ROOT, f"{OUT}/say.json", OUT], capture_output=True)
    if r.returncode: print("Kokoro failed, speech tests skipped:", r.stderr.decode(errors="replace")[-300:])

def snd(name, src, af, extra=()):
    p = f"{OUT}/{name}.wav"
    if not os.path.exists(p): ff("-i", src, *extra, "-filter_complex", af, "-ar", "48000", "-ac", "2", p)
    return p
def M(p, **k): return hear.measure(p, **k)
if os.path.exists(f"{OUT}/en.wav"):
    en = f"{OUT}/en.wav"; F = M(en, script=EN); S = F["script_check"]
    for x in S["wrong"] + S["missing"] + S["extra"]: rep["false_alarms"].append(f"en.wav: script difference {x}")
    note("sound: good speech read without script difference", not (S["wrong"] + S["missing"] + S["extra"]), str(S))
    note("sound: wrong word", bool(M(f"{OUT}/en_wrong.wav", script=EN)["script_check"]["wrong"]))
    note("sound: missing word", bool(M(f"{OUT}/en_missing.wav", script=EN)["script_check"]["missing"]))
    F = M(f"{OUT}/es.wav", script=ES); S = F["script_check"]
    note("sound: Spanish recognised as Spanish", F.get("language") == "es", F.get("language")); note("sound: good Spanish without script difference", not (S["wrong"] + S["missing"] + S["extra"]), str(S))
    note("sound: Spanish wrong word", bool(M(f"{OUT}/es_wrong.wav", script=ES)["script_check"]["wrong"]))
    two = snd("two", en, "[0]apad=pad_dur=0.9[a];[0]adelay=0:all=1[b];[a][b]concat=n=2:v=0:a=1,adelay=900:all=1,apad=pad_dur=0.9")
    note("sound: clipping", M(snd("clip", two, "volume=14dB,alimiter=level=false:limit=1:attack=0.1:release=1" if False else "volume=16dB"), words_on=False)["clipped_runs"] > 0)
    note("sound: clipped then turned down", M(snd("clipq", f"{OUT}/clip.wav", "volume=-6dB"), words_on=False)["clipped_runs"] > 0)
    gap = snd("gap", two, "[0]atrim=0:3,asetpts=PTS-STARTPTS[a];anullsrc=r=48000:cl=stereo,atrim=0:1.5[s];[0]atrim=3,asetpts=PTS-STARTPTS[b];[a]aformat=channel_layouts=stereo[a2];[b]aformat=channel_layouts=stereo[b2];[a2][s][b2]concat=n=3:v=0:a=1")
    note("sound: 1.5 s silence", any(b - a >= 1.3 for a, b in M(gap, words_on=False)["silences"]))
    hm = snd("hum", two, "aevalsrc=0.012*sin(2*PI*50*t)+0.006*sin(2*PI*100*t):d=30:s=48000[h];[0][h]amix=2:duration=first:normalize=0")
    note("sound: mains hum", M(hm, words_on=False)["hum"].get("hum") is True)
    lo = snd("buried", two, "anoisesrc=color=pink:r=48000:amplitude=0.25:d=30,lowpass=f=1500[n];[0]volume=0.8[v];[v][n]amix=2:duration=first:normalize=0")
    v = M(lo)["voice_level"]["voice_above_background_db"]; note("sound: voice buried in noise", v != "not measured" and v < 8, v)
    v = M(two)["voice_level"]["voice_above_background_db"]
    if v != "not measured" and v < 8: rep["false_alarms"].append(f"two.wav: voice reported buried ({v} dB)")
    beep = lambda n, t: snd(n, two, f"sine=1200:d=0.15:r=48000,volume=6,adelay={int(t * 1000)}:all=1[b];[0]volume=0.02[v];[v][b]amix=2:duration=first:normalize=0")
    o = M(beep("shift", 2.35), words_on=False, events=[2.0])["sync"][0]["offset_s"]; note("sound: effect 0.35 s late", o != "not measured" and abs(o - .35) < .08, o)
    o = M(beep("onsync", 2.0), words_on=False, events=[2.0])["sync"][0]["offset_s"]
    if o == "not measured" or abs(o) > .1: rep["false_alarms"].append(f"onsync.wav: offset {o}")
    tone = snd("tone", GOOD[0], "sine=1900:d=1.2:r=48000,adelay=3200:all=1,volume=1.6[b];[0]volume=.45[a];[a][b]amix=2:duration=first:normalize=0")
    t = hear.find_tone(hear.decode(tone)); note("sound: hidden test tone", bool(t) and abs(t[0]["at"] - 3.2) < .3, t)
if os.path.exists(f"{OUT}/en.wav"):
    count = lambda p: (M(p)["speaker_count"] or {}).get("count")
    n = count(f"{OUT}/en.wav"); note("sound: one voice counted as one", n == 1, n)
    n = count(snd("both", f"{OUT}/en.wav", "[1]adelay=700:all=1[b];[0][b]concat=n=2:v=0:a=1", ("-i", f"{OUT}/es.wav"))); note("sound: two voices counted as two", n == 2, n)
for p in GOOD:
    F = M(p); d = []
    if F["clipped_runs"]: d.append(f"clipping {F['clipped_runs']}")
    if F["hum"].get("hum") is True: d.append("hum")
    if any(b - a >= 1.5 for a, b in F["silences"]): d.append("long silence")
    if hear.find_tone(hear.decode(p)): d.append("test tone")
    v = (F.get("voice_level") or {}).get("voice_above_background_db")
    if isinstance(v, float) and v < 8: d.append(f"voice buried {v} dB")
    rep["false_alarms"] += [f"{os.path.basename(p)} sound: {x}" for x in d]

# ---- the vision model, through the same door the callers use
if "--model" in sys.argv:
    def ask(prompt):
        r = subprocess.run(["node", f"{SEN}/ask.mjs", "-p", prompt], capture_output=True, encoding="utf-8", env={**os.environ, "STUDIO_ASK_SECONDS": "500"})
        if r.returncode: raise SystemExit("ask.mjs: " + r.stderr[-300:])
        return r.stdout
    rep["model"] = dict(pairs=[])
    for name, kind in (("magenta", "magenta"), ("black", "black"), ("frozen", "frozen"), ("flicker", "flicker")):
        for order in ((BASE, f"{OUT}/{name}.mp4"), (f"{OUT}/{name}.mp4", BASE)):
            q = "Watch these two short clips: {} , {} . They are two takes of the same moment. Which take is technically cleaner? Do not run any commands. Answer with ONLY one JSON object: {{\"better\": \"A\"}}".format(*order)
            j = json.loads(ask(q)); good = "A" if order[0] == BASE else "B"
            rep["model"]["pairs"].append(dict(fault=name, good_is=good, said=j["better"], right=j["better"] == good, why=j["why"]))
    # the model alone, without any measurement: does it see a planted fault on one picture?
    code = "import {see,close} from './vlm.mjs';const S={type:'object',properties:{broken:{type:'boolean'},what:{type:'string'}},required:['broken','what']};const R=[];for(const f of process.argv.slice(1))R.push(await see('This is a frame of a cartoon. Is something technically broken in it (a missing texture in pure pink, a black picture, unreadably small text)? Say what.',[f],S,{seed:1,temp:0.1}));await close();console.log(JSON.stringify(R))"
    files = [f"{OUT}/{n}.png" for n in ("m", "k", "t", "good")]
    r = subprocess.run(["node", "--input-type=module", "-e", code, *files], cwd=SEN, capture_output=True, encoding="utf-8", env={**os.environ})
    rep["model"]["alone"] = dict(zip(("magenta", "black", "tiny text", "good (should be false)"), json.loads(r.stdout or "[]")))

rep["seconds"] = round(time.time() - T0)
json.dump(rep, open(f"{OUT}/report.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
n = len(rep["found"]) + len(rep["missed"])
print(f"planted faults and checks: {len(rep['found'])} of {n} right; false alarms {len(rep['false_alarms'])} on {rep['good_checked']} good clips; {rep['seconds']} s")
for k in ("missed", "false_alarms"):
    for x in rep[k]: print(f"  {k}: {x[:200]}")
if "model" in rep: print(json.dumps(rep["model"], ensure_ascii=False)[:2500])
