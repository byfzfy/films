"""Driving test: the finished street, a taxi and a scooter. The castle and the kitchen are here to look at places from the side."""
from places import *
street("road"); castle("castle"); kitchen("kitchen")
thing("cab", "taxi"); thing("scoot", "scooter")
CAST = dict(Bo=(dict(skin="#8a5634", hair="curls", hairc="#241a1c", top="#f0b429", trim="#e2483c", wear=["stripe", "watch"], eyes="#7a4a24"), 11))
LOOKS = {k: ALL[k] for k in ("morning", "dusk", "indoor_day")}
