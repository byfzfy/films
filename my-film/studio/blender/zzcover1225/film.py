"""Cover pictures of auto1225. Not a film: it borrows the people and the tower of auto1225 (read only) and puts its own camera on them."""
import os; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ["BLOCKY_FILM"] = HERE; ENGINE = os.path.join(HERE, "../blocky/engine.py")
exec(compile(open(ENGINE, encoding="utf8").read(), ENGINE, "exec"))
