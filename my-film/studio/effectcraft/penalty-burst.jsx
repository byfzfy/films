// Winning-goal burst, gold stars and blue sparks over the Discipline lane. Transparent, 84 frames.
var c = app.project.items.addComp("Burst", 1080, 1920, 1, 84 / 30, 30);
function emitter(name, col, death, type, size, seed, vel, pos) {
  var s = c.layers.addSolid([0, 0, 0], name, 1080, 1920, 1);
  var e = s.property("ADBE Effect Parade").addProperty("Particle Emitter 2D");
  var set = function (n, v) { e.property(n).setValue(v); };
  e.property("Birth Rate").setValueAtTime(0, 14); e.property("Birth Rate").setValueAtTime(0.2, 14); e.property("Birth Rate").setValueAtTime(0.27, 0);
  set("Longevity (sec)", 2.2); set("Position", pos); set("Velocity", vel); set("Gravity", 0.9);
  set("Birth Size", size); set("Death Size", size * 0.6); set("Size Variation", 60); set("Max Opacity", 100);
  set("Birth Color", col); set("Death Color", death); set("Random Seed", seed);
  try { e.property("Particle Type").setValue(type); } catch (x) { writeLn("type: " + x); }
  return e;
}
var e = emitter("Gold", [1, 0.86, 0.25, 1], [1, 0.5, 0.1, 1], 5, 0.42, 3, 2.2, [760, 1330]);
emitter("Blue", [0.75, 0.9, 1, 1], [0.2, 0.5, 1, 1], 3, 0.2, 9, 2.8, [760, 1330]);
var out = []; for (var i = 1; i <= Math.min(e.numProperties, 40); i++) out.push(e.property(i).name); writeLn(out.join(" | "));
