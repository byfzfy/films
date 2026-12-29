"""Places and people of "Test of the forms". Written by a program from the forms in src/films/<film>/local/ (local AI). Animators do not change this file."""
import rooms, rooms.looks
from places2 import *
from places2 import move, late
from people2 import PEOPLE
kitchen("kitchen")
town("town_wet", pots=(), wet=True); put_rain("town_wet")
town("town", pots=())
rooms.bedroom("room")
CAST = dict(
    mia=(PEOPLE["mia"], 12),   # Mia
    dad=(dict(PEOPLE["leo"], wear="jacket", top="#3f7a5a"), 23),   # Dad
)
LOOKS = dict(rooms.looks.LOOKS, **LOOKS2)
GRADE = ("#8a90c8", "#fff4e0", 1.02, 1.04)
DUST = dict(morning="#f0dfc0", sunny="#e8dcc8", golden="#f0c898", rain2="#c4d0e0", afternoon="#f0dfc0")
