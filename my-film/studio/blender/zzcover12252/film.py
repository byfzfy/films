"""Cover pictures of auto12252. Not a film: it borrows the figures, poses and the court of auto12252 (read only) and puts its own camera on them."""
import os; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ["STICK_FILM"] = HERE; ENGINE = os.path.join(HERE, "../stick/engine.py")
exec(compile(open(ENGINE, encoding="utf8").read(), ENGINE, "exec"))
