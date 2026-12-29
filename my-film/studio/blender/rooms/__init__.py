"""Room library.  from rooms import *  gives every room function and the building kit; a film calls the rooms it needs, nothing else is built.
Pictures, lights and moving parts of every room: rooms/README.md"""
from rooms.kit import *
from rooms.home import *
from rooms.dark import *
from rooms.public import *
from rooms.out import *
from rooms.explain import *
# room -> looks that were tried with it (rooms/show pictures)
ALL_ROOMS = dict(studio=["dark"], lab=["dark"], underground=["under"], graph=["dark"], bedroom=["night", "day"], living=["evening", "night"], kitchen=["night", "day"], classroom=["day", "evening"], hallway=["clean", "night"], hospital=["clean", "night"], office=["night", "evening"], warehouse=["dark", "night"], street=["night", "evening"], city=["night"], forest=["night", "evening"], arena=["dark"], cutaway=["evening"], deep=["xray"])
