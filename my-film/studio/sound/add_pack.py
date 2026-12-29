"""Add a downloaded CC0 pack to the library: pick by name, copy with a clear name, log licence and hash.  python -I studio/sound/add_pack.py
Each rule: (regex on the file name, new name, category, tags). What no rule picks stays out (toilet, ufo, spring noises ...). Files that are nearly silent or already in the library are skipped."""
import hashlib, json, re, shutil, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; M = R / "studio/sound/manifest.json"; LIB = Path("D:/studio/assets/sfx"); IN = Path("D:/studio/inbox/kenney"); FF = "D:/studio/tools/ffmpeg/bin/"
P = [
 ("rpg", "kenney", "Kenney", "https://opengameart.org/content/50-rpg-sound-effects", [
  (r"footstep(\d+)", "footstep", "footsteps", ["step", "walk", "foot"]), (r"cloth(\d)$", "cloth-move", "cloth", ["fabric", "clothes", "move"]), (r"clothBelt(\d?)", "cloth-belt", "cloth", ["fabric", "belt"]), (r"beltHandle(\d)", "belt-handle", "cloth", ["belt", "leather"]), (r"(dropLeather)()", "leather-drop", "cloth", ["leather", "drop", "bag"]), (r"handleSmallLeather(\d?)", "leather-handle", "cloth", ["leather", "bag"]),
  (r"doorClose_(\d)", "door-close", "door", ["door", "close"]), (r"doorOpen_(\d)", "door-open", "door", ["door", "open"]), (r"creak(\d)", "creak", "door", ["creak", "wood", "hinge"]), (r"(metalLatch)()", "metal-latch", "metal", ["latch", "lock"]), (r"(metalClick)()", "metal-click", "metal", ["click"]), (r"metalPot(\d)", "metal-pot", "metal", ["pot", "clang"]), (r"drawKnife(\d)", "blade-draw", "metal", ["blade", "scrape"]), (r"(chop)()", "chop", "impact", ["chop", "hit"]),
  (r"bookFlip(\d)", "page-flip", "paper", ["page", "book"]), (r"book(Close|Open)", "book", "paper", ["book"]), (r"bookPlace(\d)", "book-place", "paper", ["book", "put down"])]),
 ("cc0a", "rubberduck", "rubberduck", "https://opengameart.org/content/100-cc0-sfx", [
  (r"^bell_(\d+)", "bell", "bell", ["bell", "ring"]), (r"gong_(\d+)", "gong", "bell", ["gong"]), (r"^door_(\d+)", "door", "door", ["door"]), (r"^door_close_(\d+)", "door-shut", "door", ["door", "close"]), (r"^(door_open)()", "door-opening", "door", ["door", "open"]), (r"key_open_(\d+)", "key-open", "door", ["key", "lock"]), (r"^hit_(\d+)", "hit", "impact", ["hit"]), (r"slam_(\d+)", "slam", "impact", ["slam", "hit"]), (r"^metal_(\d+)", "metal", "metal", ["metal", "clang"]), (r"wooden_(\d+)", "wooden", "wood", ["wood"]), (r"(wooded_box_open)()", "wooden-box-open", "wood", ["wood", "box"]), (r"^glass_(\d+)", "glass", "glass", ["glass"]), (r"paper_(\d+)", "paper", "paper", ["paper"]), (r"splash_(\d+)", "splash", "water", ["water", "splash"]), (r"dishes_(\d+)", "dishes", "glass", ["dishes", "kitchen"]), (r"tools_(\d+)", "tools", "metal", ["tools"]), (r"^(explosion)()", "explosion", "impact", ["explosion"])]),
 ("cc0b", "rubberduck", "rubberduck", "https://opengameart.org/content/100-cc0-sfx-2", [
  (r"air_(\d+)", "air", "whoosh", ["air", "whoosh"]), (r"door_(\d+)", "door-b", "door", ["door"]), (r"footstep_(\d+)", "footstep-plain", "footsteps", ["step", "foot"]), (r"footstep_wet_(\d+)", "footstep-wet", "footsteps", ["step", "wet"]), (r"footstep_wood_(\d+)", "footstep-wood", "footsteps", ["step", "wood"]), (r"glass_(\d+)", "glass-b", "glass", ["glass"]), (r"stones_(\d+)", "stones", "debris", ["stone", "rocks"]), (r"thunder_(\d+)", "thunder", "weather", ["thunder", "storm"]), (r"v2_wood_(\d+)", "wood", "wood", ["wood"]), (r"wood_hit_(\d+)", "wood-knock", "wood", ["wood", "hit"]), (r"switch_(\d+)", "switch", "ui", ["switch", "click"]), (r"metal_(\d+)", "metal-b", "metal", ["metal"]), (r"metal_hit_(\d+)", "metal-hit-b", "metal", ["metal", "hit"])]),
 ("breaking", "rubberduck", "rubberduck", "https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx", [
  (r"bfh1_breaking_(\d+)", "breaking", "debris", ["break"]), (r"bfh1_falling_(\d+)", "falling", "debris", ["fall", "drop"]), (r"bfh1_hit_(\d+)", "body-hit", "impact", ["hit", "thud", "body"]), (r"metal_falling_(\d+)", "metal-fall", "metal", ["metal", "fall"]), (r"metal_hit_(\d+)", "metal-hit", "metal", ["metal", "hit"]), (r"rock_breaking_(\d+)", "rock-break", "debris", ["rock", "break"]), (r"rock_falling_(\d+)", "rock-fall", "debris", ["rock", "fall", "rubble"]), (r"rock_hit_(\d+)", "rock-hit", "impact", ["rock", "hit"]), (r"wood_breaking_(\d+)", "wood-break", "wood", ["wood", "break", "beam"]), (r"wood_falling_(\d+)", "wood-fall", "wood", ["wood", "fall", "beam"]), (r"wood_hit_(\d+)", "wood-hit", "wood", ["wood", "hit"]), (r"glass_breaking_(\d+)", "glass-break", "glass", ["glass", "break"]), (r"glass_falling_(\d+)", "glass-fall", "glass", ["glass", "fall"]), (r"glass_hit_(\d+)", "glass-hit", "glass", ["glass", "hit"])]),
 ("steps", "tinyworlds", "TinyWorlds", "https://opengameart.org/content/different-steps-on-wood-stone-leaves-gravel-and-mud", [
  (r"(gravel)()", "step-gravel", "footsteps", ["step", "gravel"]), (r"leaves(\d+)", "step-leaves", "footsteps", ["step", "leaves"]), (r"mud(\d+)", "step-mud", "footsteps", ["step", "mud"]), (r"stone(\d+)", "step-stone", "footsteps", ["step", "stone"]), (r"wood(\d+)", "step-wood", "footsteps", ["step", "wood"])]),
 ("creature", "rubberduck", "rubberduck", "https://opengameart.org/content/80-cc0-creature-sfx", [
  (r"^(breath)()", "breath", "human", ["breath"]), (r"grunt_(\d+)", "grunt", "human", ["grunt", "effort"]), (r"hurt_(\d+)", "hurt", "human", ["hurt", "pain"]), (r"monster_(\d+)", "monster", "creature", ["monster", "growl"]), (r"roar_(\d+)", "roar", "creature", ["monster", "roar"]), (r"troll_(\d+)", "troll", "creature", ["monster", "troll"]), (r"^(howl)()", "howl", "creature", ["howl", "wolf"]), (r"^(ooh)()", "ooh", "human", ["voice", "surprise"])]),
 ("../kenney-impact/Audio", "kenney-impact", "Kenney", "https://kenney.nl/assets/impact-sounds", [
  (r"footstep_carpet_(\d+)", "step-carpet", "footsteps", ["step", "carpet"]),
  (r"footstep_concrete_(\d+)", "step-concrete", "footsteps", ["step", "concrete", "stone", "run"]),
  (r"footstep_grass_(\d+)", "step-grass", "footsteps", ["step", "grass"]),
  (r"footstep_snow_(\d+)", "step-snow", "footsteps", ["step", "snow"]),
  (r"footstep_wood_(\d+)", "step-floorboard", "footsteps", ["step", "wood"]),
  (r"impactBell_heavy_(\d+)", "impact-bell-heavy", "bell", ["impact", "hit", "bell", "heavy"]),
  (r"impactGeneric_light_(\d+)", "impact-generic-light", "impact", ["impact", "hit", "generic", "light"]),
  (r"impactGlass_heavy_(\d+)", "impact-glass-heavy", "glass", ["impact", "hit", "glass", "heavy"]),
  (r"impactGlass_light_(\d+)", "impact-glass-light", "glass", ["impact", "hit", "glass", "light"]),
  (r"impactGlass_medium_(\d+)", "impact-glass-medium", "glass", ["impact", "hit", "glass", "medium"]),
  (r"impactMetal_heavy_(\d+)", "impact-metal-heavy", "metal", ["impact", "hit", "metal", "heavy"]),
  (r"impactMetal_light_(\d+)", "impact-metal-light", "metal", ["impact", "hit", "metal", "light"]),
  (r"impactMetal_medium_(\d+)", "impact-metal-medium", "metal", ["impact", "hit", "metal", "medium"]),
  (r"impactMining_(\d+)", "impact-mining", "impact", ["impact", "hit", "mining"]),
  (r"impactPlank_medium_(\d+)", "impact-plank-medium", "wood", ["impact", "hit", "plank", "medium"]),
  (r"impactPlate_heavy_(\d+)", "impact-plate-heavy", "impact", ["impact", "hit", "plate", "heavy"]),
  (r"impactPlate_light_(\d+)", "impact-plate-light", "impact", ["impact", "hit", "plate", "light"]),
  (r"impactPlate_medium_(\d+)", "impact-plate-medium", "impact", ["impact", "hit", "plate", "medium"]),
  (r"impactPunch_heavy_(\d+)", "impact-punch-heavy", "impact", ["impact", "hit", "punch", "heavy"]),
  (r"impactPunch_medium_(\d+)", "impact-punch-medium", "impact", ["impact", "hit", "punch", "medium"]),
  (r"impactSoft_heavy_(\d+)", "impact-soft-heavy", "impact", ["impact", "hit", "soft", "heavy"]),
  (r"impactSoft_medium_(\d+)", "impact-soft-medium", "impact", ["impact", "hit", "soft", "medium"]),
  (r"impactTin_medium_(\d+)", "impact-tin-medium", "metal", ["impact", "hit", "tin", "medium"]),
  (r"impactWood_heavy_(\d+)", "impact-wood-heavy", "wood", ["impact", "hit", "wood", "heavy"]),
  (r"impactWood_light_(\d+)", "impact-wood-light", "wood", ["impact", "hit", "wood", "light"]),
  (r"impactWood_medium_(\d+)", "impact-wood-medium", "wood", ["impact", "hit", "wood", "medium"])]),
]
D = json.loads(M.read_text(encoding="utf-8")); seen = {s["sha256"] for s in D["sounds"]}; have = {s["file"] for s in D["sounds"]}; n = q = 0
for pack, folder, who, url, rules in P:
    for f in sorted((IN / pack).rglob("*.ogg")):
        r = next(((m, *x[1:]) for x in rules if (m := re.search(x[0], f.stem))), None)
        if not r: continue
        k = r[0].group(1); k = k.zfill(2) if k.isdigit() else ("" if len(k) == 0 else k.lower() if k in ("Close", "Open") else ""); name = f"{folder}/{r[1]}{'-' + k if k else ''}.ogg"; h = hashlib.sha256(f.read_bytes()).hexdigest()
        if h in seen or name in have: continue
        e = subprocess.run([FF + "ffmpeg", "-hide_banner", "-i", str(f), "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr; mx = float(re.search(r"max_volume: (-?[\d.]+)", e).group(1)); du = float(subprocess.run([FF + "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
        if mx < -35: q += 1; continue
        (LIB / folder).mkdir(parents=True, exist_ok=True); shutil.copy2(f, LIB / name); seen.add(h); have.add(name); n += 1
        D["sounds"].append(dict(file=name, title=f"{r[1].replace('-', ' ').title()} {k}".strip(), source_url=f"{url} (file {f.name})", creator=who, licence="CC0 1.0", licence_url="https://creativecommons.org/publicdomain/zero/1.0/", attribution_required=False, attribution_text="", restrictions="", date="2026-12-22", sha256=h, duration=round(du, 3), tags=r[3], category=r[2]))
M.write_text(json.dumps(D, indent=1, ensure_ascii=False), encoding="utf-8"); print("added", n, "too quiet", q, "total", len(D["sounds"]))
