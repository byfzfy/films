"""Ready lights. A film's world.py:  from rooms.looks import LOOKS as ALL;  LOOKS = {k: ALL[k] for k in ("dark", "night")}
low, high, sky: colour of the air near the ground and above, and how strong; sun ...: outside light through windows; key: soft light from the camera side; lit = (how much real light counts on people, level that leaves their colour as drawn, colour left in full shadow)"""
LOOKS = dict(
    dark=dict(low="#0b0a14", high="#07060e", sky=.55, sun=0, suncol="#ffd8a0", dir=(.10, .55, -.85), key=5, keycol="#8f86ff", tint=(1.02, .99, .95), ground="#08060c", rim="#8d84d8", rimk=.55, night=0, lit=(.62, .80, .52)),
    xray=dict(low="#050812", high="#04050c", sky=.6, sun=0, suncol="#8fd0ff", dir=(.10, .55, -.85), key=3, keycol="#5aa8e0", tint=(.75, .95, 1.15), ground="#04060c", rim="#8fe0ff", rimk=1., night=0, lit=(.5, .8, .5)),
    night=dict(low="#2a3270", high="#141a48", sky=2.2, sun=11., suncol="#a8b8ff", dir=(1, .10, -.27), key=55, keycol="#8f9cff", tint=(.90, .90, 1.05), ground="#0c0a1c", rim="#b8c8ff", rimk=.9, night=1, lit=(.85, .95, .42)),
    evening=dict(low="#ff9a6a", high="#4a3f8c", sky=.8, sun=5., suncol="#ff9a58", dir=(1, .22, -.22), key=40, keycol="#c8a0e0", tint=(1.03, .95, .95), ground="#2a1a34", rim="#ffb880", rimk=1., night=.3, lit=(.7, 1.05, .45)),
    day=dict(low="#ffd9a0", high="#6aa8dc", sky=.62, sun=6., suncol="#ffe2a8", dir=(1, .10, -.35), key=45, keycol="#ffffff", tint=(1, .98, .95), ground="#3a2c50", rim="#fff0c0", rimk=.7, night=0, lit=(.7, 1.2, .45)),
    clean=dict(low="#cfe4ee", high="#9cc4d8", sky=.55, sun=0, suncol="#ffffff", dir=(.2, .5, -.8), key=60, keycol="#f0faff", tint=(1, 1, 1), ground="#4a5a68", rim="#ffffff", rimk=.5, night=0, lit=(.5, 1.1, .6)),
    under=dict(low="#141022", high="#0a0812", sky=.8, sun=0, suncol="#ffb060", dir=(.4, .5, -.6), key=10, keycol="#7a6cd0", tint=(1, .95, .92), ground="#0a0710", rim="#ffb870", rimk=.8, night=0, lit=(.8, .85, .42)))
