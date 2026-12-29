"""Test of swimming, the walking crowd, better poses, people who break into blocks (blocky/more.py)."""
from places import *
import more
from more_house import *
from more_map import *
street("yard"); more.walkers("yard", 12)
cuthouse("home"); cuthouse("home3", cols=3)
worldmap("map"); more.walkers("map", 10, MAPWALK["map"], size=(.42, .50), kids=0, speed=.6, gap=.40); worldmap("mapt", split="y", kinds=("snow", "lava"), border="crack")
CAST = dict(Max=(dict(skin="#d99a6c", hair="spikes", hairc="#20222e", top="#2f7f6d", pants="#39405e", wear=["backpack"], hat="cap"), 9), Bo=(dict(skin="#8a5634", hair="curls", hairc="#241a1c", top="#f0b429", trim="#e2483c", pants="#39405e", wear=["stripe", "watch"]), 11), Pip=(dict(skin="#f3cba6", hair="ponytail", hairc="#c4602c", top="#e76f8a", pants="#5d4a8a", wear=["hoodie"]), 5))
LOOKS = dict(gold=ALL["gold"], storm=ALL["storm"])
