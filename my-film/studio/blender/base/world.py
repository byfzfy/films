"""World of the template film. Take rooms from ../rooms first; add only what this story really needs.
film.py wants: SETS, CAST, LOOKS (light of every look), GRADE, MOVING, WIND, DUST, AIR, FRONT, move()"""
from rooms import *
import toon25
bedroom("room")
L_ = toon25.LOOKS
CAST = dict(Y=(dict(L_["hero"], top="#3f8fd0", trim="#fff0d8", pants="#4a4568", cuff="#6a6490", shoe="#fff0dc", sole="#e2483c", scarf=None, bag=0), 34))
# sky low, sky high, sky strength; sun or moon strength, colour, direction it travels; soft light from the camera side; tint of the people; ground shadow; rim; night 0..1 (stars)
# lit = (how much people take the real light, light that leaves their colour as drawn, colour left in full shadow)
LOOKS = dict(
    night=dict(low="#2a3270", high="#141a48", sky=2.2, sun=11., suncol="#a8b8ff", dir=(1, .10, -.27), key=55, keycol="#8f9cff", tint=(.90, .90, 1.05), ground="#0c0a1c", rim="#b8c8ff", rimk=.9, night=1, lit=(.85, .95, .42)),
    day=dict(low="#ffd9a0", high="#6aa8dc", sky=.62, sun=6., suncol="#ffe2a8", dir=(1, .10, -.35), key=45, keycol="#ffffff", tint=(1, .98, .95), ground="#3a2c50", rim="#fff0c0", rimk=.7, night=0, lit=(.7, 1.2, .45)))
GRADE = ("#7a84c8", "#fff0dc", 1.0, 1.0)
DUST = dict(night="#54507c", day="#ecd9ae")
