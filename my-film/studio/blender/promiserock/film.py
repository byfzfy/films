"""In This Town, Every Promise Turns Into A Rock. Engine: ../blocky/engine.py, run right here so that studio/tools/scene_audit.py can look inside; only shots.py and world.py belong to the film."""
import os; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ["BLOCKY_FILM"] = HERE; ENGINE = os.path.join(HERE, "../blocky/engine.py")
exec(compile(open(ENGINE, encoding="utf8").read(), ENGINE, "exec"))
