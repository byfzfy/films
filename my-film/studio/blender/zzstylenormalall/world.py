"""Places and people of "Everything". Written by a program from the forms in src/films/<film>/local/ (local AI). Animators do not change this file."""
import rooms, rooms.looks
from places2 import *
from places2 import move, late
from people2 import PEOPLE
kitchen("kitchen")
town("town", pots=())
town("town_wet", pots=(), wet=True); put_rain("town_wet")
school("school")
rooms.bedroom("bedroom")
rooms.living("living")
rooms.hallway("hallway")
rooms.hospital("hospital")
rooms.office("office")
rooms.warehouse("warehouse")
rooms.street("street2")
rooms.city("city2")
rooms.forest("forest")
rooms.arena("arena")
rooms.studio("studio")
rooms.lab("lab")
rooms.underground("underground")
CAST = dict(
    M=(PEOPLE["mia"], 12),   # Mia
    D=(dict(PEOPLE["leo"], wear="jacket", top="#3f7a5a"), 23),   # Dad
)
LOOKS = dict(rooms.looks.LOOKS, **LOOKS2)
GRADE = ("#8a90c8", "#fff4e0", 1.02, 1.04)
DUST = dict(morning="#f0dfc0", sunny="#e8dcc8", golden="#f0c898", rain2="#c4d0e0", afternoon="#f0dfc0")
