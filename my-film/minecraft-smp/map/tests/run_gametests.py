"""run_gametests.py - behaviour tests of the prison datapack inside a real headless Minecraft 1.21.11 (GameTest server).

  python -X utf8 tests/run_gametests.py
Uses the installed client jar + libraries from %APPDATA%/.minecraft and a local Java 21 (auto-found, or --java).
No EULA step: the GameTest server is the developer test harness built into the game. Nothing touches real saves.
Prints PASS/FAIL lines; exit code 1 on any FAIL or datapack load error.
"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys, tempfile, glob
import nbtlib
from nbtlib import Compound, List, Int, String
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_prison as bp

NOGRAV = ",NoGravity:1b"
MC = pathlib.Path(os.environ["APPDATA"]) / ".minecraft"


def classpath():
    d = json.load(open(MC / "versions/1.21.11/1.21.11.json"))
    ps = []
    for l in d["libraries"]:
        a = l.get("downloads", {}).get("artifact")
        if not a:
            continue
        r = l.get("rules")
        if r and not any(x["action"] == "allow" and x.get("os", {}).get("name") in (None, "windows") for x in r):
            continue
        p = MC / "libraries" / a["path"]
        if p.exists():
            ps.append(str(p))
    ps.append(str(MC / "versions/1.21.11/1.21.11.jar"))
    return os.pathsep.join(ps)


def find_java():
    c = glob.glob(os.path.expanduser("~/.lunarclient/jre/*/zulu21*/bin/java.exe"))
    return c[0] if c else shutil.which("java")


def checks_doors():
    hero = next(d for d in bp.DOORS if d["name"] == "cell_" + bp.HERO_CELL["id"])
    x, y, z = hero["x"], hero["y"], hero["z"]; sx, sy, sz = hero["slot"]
    door_open = f"minecraft:iron_door[open=true]"; door_closed = f"minecraft:iron_door[open=false]"
    def expect(name, cond):
        return [f"execute if {cond} run say RESULT {name} PASS", f"execute unless {cond} run say RESULT {name} FAIL"]
    step = ["function prison:tick", "function prison:doors"]
    L = [f"forceload add {x - 8} {z - 8} {x + 8} {z + 8}", f"fill {x - 2} {sy} {z - 2} {x + 2} {y + 2} {z + 2} minecraft:air",
         f"setblock {sx} {sy} {sz} minecraft:polished_deepslate",
         f"setblock {x} {y} {z} minecraft:iron_door[facing=east,half=lower,hinge=left]",
         f"setblock {x} {y + 1} {z} minecraft:iron_door[facing=east,half=upper,hinge=left]", "scoreboard players set #hold pk 0"]
    L += step + expect("closed_without_key", f"block {x} {y} {z} {door_closed}")
    L += [f'summon minecraft:armor_stand {x + 1.5} {y} {z + 0.5} {{Tags:["t_bot"]{NOGRAV}}}',
          f"item replace entity @e[tag=t_bot,limit=1] weapon.mainhand with {bp.key_item('cell')} 1"]
    L += expect("bot_stand_spawned", "entity @e[tag=t_bot]")
    L += step + expect("key_holder_tagged", "entity @e[tag=t_bot,tag=pk_cell]")
    L += expect("power_slot_redstone", f"block {sx} {sy} {sz} minecraft:redstone_block")
    L += expect("cell_key_opens_door", f"block {x} {y} {z} {door_open}")
    L += [f"item replace entity @e[tag=t_bot,limit=1] weapon.mainhand with {bp.key_item('vault')} 1"] + step
    L += expect("wrong_key_keeps_closed", f"block {x} {y} {z} {door_closed}")
    L += [f"item replace entity @e[tag=t_bot,limit=1] weapon.mainhand with {bp.key_item('master')} 1"] + step
    L += expect("master_key_opens", f"block {x} {y} {z} {door_open}")
    L += [f"tp @e[tag=t_bot] {x + 6.5} {y} {z + 0.5}"] + step
    L += expect("out_of_range_closes", f"block {x} {y} {z} {door_closed}")
    L += ["function prison:doors/open_all", "function prison:doors"] + expect("hold_override_open", f"block {x} {y} {z} {door_open}")
    L += ["function prison:doors/close_all"] + expect("close_all_closes", f"block {x} {y} {z} {door_closed}")
    # stepped vault door: run the step function to the end and check the whole door is gone
    vd = bp.MECH["vault_door"]
    (vx0, vy0, vz0) = vd[0]
    L += [f"forceload add {vx0 - 4} {vz0 - 8} {vx0 + 4} {vz0 + 8}"] + [f"setblock {a} {b} {c} minecraft:iron_block" for a, b, c in vd]
    L += ["scoreboard players set #vault pk 1"] + ["function prison:vault/step"] * 45
    L += expect("vault_door_fully_open", " ".join([]) or f"block {vd[-1][0]} {vd[-1][1]} {vd[-1][2]} minecraft:air")
    L += expect("vault_door_first_col_open", f"block {vd[0][0]} {vd[0][1]} {vd[0][2]} minecraft:air")
    L += ["function prison:vault/close"] + expect("vault_close_restores", f"block {vd[0][0]} {vd[0][1]} {vd[0][2]} minecraft:iron_block")
    L += ["kill @e[tag=t_bot]"]
    return L


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--java", default=find_java())
    ap.add_argument("--pack", help="test this shipped ironhold_prison folder (its dimension id is rewritten to overworld in a temp copy)")
    ap.add_argument("--gravity", action="store_true", help="let the stand-in bot fall (debug)")
    a = ap.parse_args()
    bp.build()
    work = pathlib.Path(tempfile.mkdtemp(prefix="prison_gt_"))
    packs = work / "packs"; packs.mkdir()
    if a.pack:
        shutil.copytree(a.pack, packs / "ironhold_prison")
        for f in (packs / "ironhold_prison").rglob("*.mcfunction"):
            f.write_text(re.sub(r"minecraft:map_ironhold_prison", "minecraft:overworld", f.read_text(encoding="utf8")), encoding="utf8")
    else:
        bp.write_datapack(packs, "minecraft:overworld")
    global NOGRAV; NOGRAV = "" if a.gravity else ",NoGravity:1b"
    t = packs / "prison_tests"
    for sub in ("test_instance", "test_environment", "structure", "function/test"):
        (t / "data/prison" / sub).mkdir(parents=True)
    shutil.copy(packs / "ironhold_prison/pack.mcmeta", t / "pack.mcmeta")
    (t / "data/prison/function/test/doors.mcfunction").write_text("\n".join(checks_doors()) + "\n", encoding="utf8")
    json.dump({"type": "minecraft:function", "setup": "prison:test/doors"}, open(t / "data/prison/test_environment/door_env.json", "w"))
    json.dump({"type": "minecraft:function", "function": "minecraft:always_pass", "environment": "prison:door_env", "structure": "prison:empty", "max_ticks": 20}, open(t / "data/prison/test_instance/doors.json", "w"))
    nbtlib.File(Compound({"DataVersion": Int(4671), "size": List[Int]([Int(1)] * 3), "palette": List[Compound]([Compound({"Name": String("minecraft:air")})]),
                          "blocks": List[Compound]([Compound({"pos": List[Int]([Int(0)] * 3), "state": Int(0)})]), "entities": List[Compound]()}), gzipped=True).save(t / "data/prison/structure/empty.nbt")
    r = subprocess.run([a.java, "-Xmx2G", "-cp", classpath(), "net.minecraft.gametest.Main", "--universe", str(work / "u"), "--packs", str(packs)],
                       cwd=work, capture_output=True, text=True, timeout=300)
    log = r.stdout + r.stderr
    (HERE / "last_gametest.log").write_text(log, encoding="utf8")
    res = re.findall(r"RESULT (\S+) (PASS|FAIL)", log)
    errs = re.findall(r"ERROR\]: (Failed to load function \S+)", log)
    for n, s in res:
        print(f"{s:4}  {n}")
    for e in errs:
        print("LOAD ", e)
    bad = errs or any(s == "FAIL" for _, s in res) or not res
    print(f"\n{sum(s == 'PASS' for _, s in res)}/{len(res)} passed, {len(errs)} load errors")
    shutil.rmtree(work, ignore_errors=True)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
