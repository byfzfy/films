"""World of the example film for the new Normal style. A real film builds only the places it needs (every place costs a few seconds at the start).
film.py wants: SETS, CAST, LOOKS (light of every look), GRADE, MOVING, WIND, DUST, AIR, FRONT, move(), late()"""
from places2 import *
from places2 import move, late
from people2 import PEOPLE
kitchen("kitchen"); town("town"); school("school")
CAST = dict(Y=(PEOPLE["mia"], 34), D=(PEOPLE["dad"], 50), T=(PEOPLE["teacher"], 12))
LOOKS = LOOKS2
GRADE = ("#8a90c8", "#fff4e0", 1.02, 1.04)
DUST = dict(morning="#f0dfc0", sunny="#e8dcc8", golden="#f0c898", rain2="#c4d0e0", afternoon="#f0dfc0")
