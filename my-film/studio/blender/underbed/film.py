"""Episode 1 of the Mommy Shorts: "Mommy, There's Something Under My Bed!".  Engine: ../mommy/engine.py ("layer" pictures for drafts are supported), people ../mommy/cast.py, places ../mommy/sets.py, acting shots.py (here)."""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../mommy")]
import look; look.run("underbed", HERE)
