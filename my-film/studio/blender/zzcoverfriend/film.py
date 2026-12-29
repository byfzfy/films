"""Cover pictures of friend. Not a film: it borrows the figures, the umbrella and the street of friend (read only) and puts its own camera on them."""
import os; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ["STICK_FILM"] = HERE; ENGINE = os.path.join(HERE, "../stick/engine.py")
exec(compile(open(ENGINE, encoding="utf8").read(), ENGINE, "exec"))
