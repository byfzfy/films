"""Stickman film. The engine is ../stick/engine.py; only shots.py and world.py belong to this film."""
import os; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ["STICK_FILM"] = HERE; ENGINE = os.path.join(HERE, "../stick/engine.py")
exec(compile(open(ENGINE, encoding="utf8").read(), ENGINE, "exec"))
