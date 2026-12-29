"""Local voices for the Minecraft mod Verity JE (add-on Verity JE Extra > Offline Voice > Import .onnx).
The mod's engine (sherpa-onnx) needs a few facts inside the .onnx, a tokens.txt and the espeak data next to it. run: make_voices.py <mod jar> <out folder>"""
import io, json, sys, zipfile, os
jar, out = sys.argv[1], sys.argv[2]; SRC = "tools/piper/voices/en_US-%s-medium.onnx"
p = zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(jar).read("assets/verity/tts/piper.zip")))
def vi(n):
    b = b""
    while n > 127: b += bytes([n & 127 | 128]); n >>= 7
    return b + bytes([n])
def st(field, b): return vi(field << 3 | 2) + vi(len(b)) + b
for name, base, up in (("john", "john", 1.0), ("bryce", "bryce", 1.0), ("john-higher", "john", 1.13), ("bryce-higher", "bryce", 1.13)):
    d = f"{out}/{name}"; os.makedirs(d, exist_ok=True); c = json.load(open(SRC % base + ".json", encoding="utf8")); sr = round(c["audio"]["sample_rate"] * up)
    m = dict(model_type="vits", comment="piper", language="English", has_espeak="1", voice="en-us", n_speakers="1", sample_rate=str(sr))
    # protobuf allows adding entries of a list at the end: field 14 of an ONNX file is its list of facts
    open(f"{d}/{name}.onnx", "wb").write(open(SRC % base, "rb").read() + b"".join(st(14, st(1, k.encode()) + st(2, v.encode())) for k, v in m.items()))
    open(f"{d}/tokens.txt", "w", encoding="utf8", newline="\n").write("".join(f"{k} {v[0]}\n" for k, v in c["phoneme_id_map"].items()))
    for i in p.infolist():
        if "espeak-ng-data/" in i.filename and not i.is_dir(): p.extract(i, d)
    print(name, sr, sorted(os.listdir(d)))
