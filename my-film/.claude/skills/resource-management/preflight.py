"""Pre-flight before any heavy job (Blender render, TTS batch, Remotion render, Whisper batch).
Usage: python preflight.py [--job blender|tts|remotion|whisper]
Prints free RAM, VRAM, disk on C:/D:, and heavy processes already running; exits 1 if the job should wait."""
import shutil, subprocess, sys
import psutil

job = sys.argv[sys.argv.index("--job") + 1] if "--job" in sys.argv else "generic"
NEED = {"blender": (6, 2.5), "tts": (6, 4.0), "remotion": (8, 0.5), "whisper": (3, 0.0), "generic": (4, 0.0)}  # GB RAM, GB VRAM
need_ram, need_vram = NEED.get(job, NEED["generic"])
vm = psutil.virtual_memory(); ram_free = vm.available / 2**30
print(f"RAM   {ram_free:5.1f} GB free of {vm.total / 2**30:.0f} GB")
vram_free = None
try:
    q = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"],
                       capture_output=True, text=True, timeout=10).stdout.strip().split(",")
    used, tot = float(q[0]), float(q[1]); vram_free = (tot - used) / 1024
    print(f"VRAM  {vram_free:5.1f} GB free of {tot / 1024:.0f} GB  (desktop apps, browsers and games also hold VRAM)")
except Exception as e:
    print("VRAM  unknown:", e)
for d in ("C:\\", "D:\\"):
    try:
        print(f"DISK  {d} {shutil.disk_usage(d).free / 2**30:6.1f} GB free")
    except OSError:
        print(f"DISK  {d} not found")
heavy = []
for p in psutil.process_iter(["name", "memory_info", "cmdline"]):
    n = (p.info["name"] or "").lower()
    if any(k in n for k in ("blender", "python", "ffmpeg", "chrome-headless", "remotion")):
        mb = p.info["memory_info"].rss / 2**20 if p.info["memory_info"] else 0
        if mb > 300:
            heavy.append((mb, n, p.pid))
for mb, n, pid in sorted(heavy, reverse=True):
    print(f"BUSY  {n:<24} pid {pid:<7} {mb / 1024:4.1f} GB")
ok = ram_free >= need_ram and (vram_free is None or vram_free >= need_vram) and shutil.disk_usage("D:\\").free / 2**30 > 10
print(f"\njob={job} needs >= {need_ram} GB RAM, >= {need_vram} GB VRAM, > 10 GB on D:  ->  {'GO' if ok else 'WAIT'}")
sys.exit(0 if ok else 1)
