"""Shows every room of the library with a person in it: blender -b --factory-startup -P studio/blender/roomshow/film.py -- <out> shots 50 [room_look,...]"""
import os
_b = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../base/film.py"); exec(compile(open(_b, encoding="utf8").read(), _b, "exec"))
