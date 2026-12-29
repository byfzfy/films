"""Discovery check for project skills.
Usage: python check_skills.py [.claude/skills] [--mtimes snapshot.txt]
Checks every */SKILL.md: YAML frontmatter parses, name == folder, description 1..1024 chars,
file length 40-120 lines (remotion-* skills are third-party: only presence/mtime checked),
plus the 28 studio skills all exist. Optional --mtimes file (lines 'epoch path') proves remotion-* untouched."""
import glob, os, sys
import yaml

root = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".claude/skills"
STUDIO = """cinematic-reasoning professional-film-director cinematic-screenwriting storyboard-design character-design
minecraft-animation blender-modeling character-rigging advanced-character-animation facial-animation cinematic-camera
cinematic-lighting environment-design cinematic-vfx voice-generation emotional-voice-direction audio-understanding
professional-sound-design lip-sync original-music-production remotion-editing video-analysis visual-quality-control
independent-quality-review production-learning resource-management youtube-packaging autonomous-film-production""".split()
bad, n = [], 0
for f in sorted(glob.glob(os.path.join(root, "*", "SKILL.md"))):
    folder = os.path.basename(os.path.dirname(f)); n += 1
    txt = open(f, encoding="utf8").read()
    if not txt.startswith("---\n"):
        bad.append(f"{folder}: no frontmatter"); continue
    try:
        fm = yaml.safe_load(txt.split("---\n", 2)[1])
    except Exception as e:
        bad.append(f"{folder}: YAML error {e}"); continue
    if fm.get("name") != folder:
        bad.append(f"{folder}: name '{fm.get('name')}' != folder")
    d = fm.get("description") or ""
    if not (1 <= len(d) <= 1024):
        bad.append(f"{folder}: description length {len(d)}")
    lines = txt.count("\n") + 1
    if folder in STUDIO and not (40 <= lines <= 120):
        bad.append(f"{folder}: {lines} lines (want 40-120)")
    print(f"ok? {folder:<32} lines={lines:<4} desc={len(d)}")
missing = [s for s in STUDIO if not os.path.exists(os.path.join(root, s, "SKILL.md"))]
bad += [f"{m}: MISSING" for m in missing]
if "--mtimes" in sys.argv:
    for line in open(sys.argv[sys.argv.index("--mtimes") + 1], encoding="utf8"):
        t, p = line.strip().split(" ", 1)
        if int(os.path.getmtime(p)) != int(t):
            bad.append(f"{p}: MODIFIED")
print(f"\n{n} SKILL.md files, {len(STUDIO) - len(missing)}/28 studio skills present")
print("ALL CHECKS PASS" if not bad else "PROBLEMS:\n - " + "\n - ".join(bad))
sys.exit(1 if bad else 0)
