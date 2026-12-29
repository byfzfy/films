"""Moods of light for the Stickman worlds: a cool dark world and one warm lamp that sits where the goal is.  No Blender in here.
  look="night" in a scene, or look=("night", "dawn", 1.0, 3.0) = changes from second 1 to 3.   world.LOOKS = {"mine": mood("night", lamps=.3)} for a film.
low / high = sky at the horizon and above, sky = strength of that light, sun + suncol + dir = the hard light (sun, moon), key = soft light from the camera side, rimc + rimk = light edge from behind,
fog, fogat, foglen, fogk = colour, start, length and strength of the haze, mist = extra near the ground, lamps = strength of the lamps of the place, stars, exp = exposure,
flat, tint, lit, rim = the figure: brightness, colour of the place on it, how early its dark tone ends, strength of its light edge."""
from toonrig import lin
def mood(base=None, **k): d = dict(LOOKS[base]) if base else {}; d.update(k); return d
LOOKS = dict(
    late=dict(low="#1c2440", high="#0a0f22", sky=1.1, stars=1., sun=.35, suncol="#8fb0ff", dir=(.5, .55, -.8), key=55, keycol="#8094cc", rimc="#a8c4ff", rimk=60, rim=.55, fog="#1c2440", fogat=6., foglen=26., fogk=.75, mist=.1, lamps=.05, flat=0.40, tint="#dfe6f6", lit=1.8, exp=0.90),   # everybody has gone home, only what he brought himself gives light
    night=dict(low="#26304e", high="#0a0f22", sky=1.5, stars=1., sun=1.1, suncol="#8fb0ff", dir=(.5, .55, -.8), key=110, keycol="#9db4e8", rimc="#a8c4ff", rimk=70, rim=.55, fog="#26304e", fogat=6., foglen=26., fogk=.75, mist=.25, lamps=1., flat=0.43, tint="#dfe6f6", lit=1.6, exp=0.95),
    lamp=dict(low="#2a2c40", high="#181a28", sky=1.25, stars=0., sun=.0, suncol="#ffffff", dir=(.4, .5, -.8), key=120, keycol="#8c9cd0", rimc="#ffc27a", rimk=60, rim=.75, fog="#1c1d32", fogat=6., foglen=24., fogk=.4, mist=.0, lamps=1.25, flat=0.40, tint="#ffeedd", lit=1.8, exp=1.10),
    rain=dict(low="#343c56", high="#1a2034", sky=1.45, stars=0., sun=.35, suncol="#90a8e0", dir=(.4, .5, -.9), key=110, keycol="#93a5d2", rimc="#ffcf96", rimk=80, rim=.7, fog="#2d3552", fogat=4., foglen=18., fogk=.85, mist=.35, lamps=1.3, flat=0.39, tint="#d3dcea", lit=1.7, exp=1.05),
    storm=dict(low="#46505f", high="#1c2431", sky=1.35, stars=0., sun=.3, suncol="#9fb2cc", dir=(.4, .5, -.9), key=120, keycol="#93a5c2", rimc="#ffcf96", rimk=60, rim=.6, fog="#3b4656", fogat=3.5, foglen=15., fogk=.92, mist=.5, lamps=1.3, flat=0.40, tint="#d3dcea", lit=1.7, exp=0.95),   # grey blue, no evening sun: use without=("evening",) on the mountain
    cold=dict(low="#a3b2bd", high="#6f8290", sky=0.95, stars=0., sun=1.6, suncol="#dfe8f2", dir=(.45, .55, -.9), key=90, keycol="#dbe6f0", rimc="#ffffff", rimk=20, rim=.25, fog="#7d8c98", fogat=8., foglen=30., fogk=.45, mist=0., lamps=.6, flat=0.84, tint="#f6f8fb", lit=.9, exp=0.10),
    dawn=dict(low="#ffb27a", high="#4a5a92", sky=1.0, stars=.15, sun=3.2, suncol="#ffb270", dir=(-.85, .30, -.34), key=60, keycol="#a9b8e8", rimc="#ffcf9a", rimk=70, rim=.8, fog="#d88f74", fogat=8., foglen=38., fogk=.72, mist=.35, lamps=.5, flat=0.77, tint="#ffeedd", lit=1.0, exp=0.15),
    sunset=dict(low="#ff8a4a", high="#3c2c5e", sky=0.9, stars=.1, sun=3.6, suncol="#ffae74", dir=(.85, .35, -.28), key=60, keycol="#9a90d0", rimc="#ffb070", rimk=90, rim=.9, fog="#9a5f68", fogat=8., foglen=34., fogk=.75, mist=.3, lamps=.8, flat=0.71, tint="#ffe3cc", lit=1.0, exp=0.20),
    day=dict(low="#cfe4f2", high="#5b93cf", sky=0.95, stars=0., sun=3.6, suncol="#fff0d6", dir=(-.45, .50, -.85), key=40, keycol="#ffffff", rimc="#ffffff", rimk=20, rim=.25, fog="#a9c6dc", fogat=14., foglen=70., fogk=.7, mist=.1, lamps=.0, flat=0.97, tint="#ffffff", lit=.7, exp=-0.15),
    stage=dict(low="#26283a", high="#0e0f18", sky=1.1, stars=0., sun=.0, suncol="#ffffff", dir=(.3, .5, -.9), key=120, keycol="#98a6dc", rimc="#9db8ff", rimk=140, rim=.8, fog="#171727", fogat=7., foglen=20., fogk=.85, mist=.35, lamps=1.2, flat=0.47, tint="#f2f3ff", lit=1.8, exp=1.10),
    ember=dict(low="#3a1712", high="#120608", sky=1.1, stars=0., sun=.4, suncol="#ff7a3a", dir=(.3, .4, -.9), key=90, keycol="#a07a9c", rimc="#ff9a4a", rimk=150, rim=1., fog="#3a1a22", fogat=6., foglen=24., fogk=.8, mist=.5, lamps=1.2, flat=0.56, tint="#ffdcc6", lit=1.6, exp=0.60))
# lights of the surroundings in stick_scenery.py: dark coloured world, bright people, warm goal
LOOKS.update(
    snownight=mood("night", low="#6d6aa6", high="#141d42", sky=1.05, stars=.8, sun=1.15, suncol="#a9c2ff", dir=(.55, .60, -.70), key=120, keycol="#a9b9e6", rimc="#ffc68a", rimk=90, rim=.6, fog="#4d5a90", fogat=11., foglen=40., fogk=.7, mist=.2, lamps=1., flat=.62, tint="#e6edfa", lit=1.4, exp=.38),
    citynight=mood("night", low="#7a4a8c", high="#141640", sky=1.1, stars=.5, sun=.9, suncol="#b7a8ff", dir=(.5, .6, -.75), key=125, keycol="#b0a8ea", rimc="#ffb46a", rimk=110, rim=.75, fog="#5a4488", fogat=12., foglen=46., fogk=.7, mist=.2, lamps=1.2, flat=.62, tint="#efe8ff", lit=1.4, exp=.42),
    forestnight=mood("night", low="#3f8a8a", high="#0f2440", sky=1.1, stars=.4, sun=1.1, suncol="#a8f0e0", dir=(.5, .6, -.75), key=120, keycol="#a6d6d0", rimc="#ffe08a", rimk=95, rim=.65, fog="#2f6a70", fogat=9., foglen=30., fogk=.75, mist=.35, lamps=1.2, flat=.64, tint="#e8f8f0", lit=1.4, exp=.42),
    canyondusk=mood("sunset", low="#ff9a5a", high="#4a2f72", sky=1.0, sun=3.0, fog="#b0646a", fogat=11., foglen=44., fogk=.7, mist=.2, flat=.78, exp=.15))
DEFAULT = dict(bedroom="lamp", gym="lamp", street="rain", track="dawn", mountain="sunset", hall="stage", office="cold", pit="ember", empty="stage")
_N = {}
def numbers(a):
    k = id(a)
    if k not in _N: _N[k] = {q: lin(v) if isinstance(v, str) else v for q, v in a.items()}
    return _N[k]
