// EffectCraft: two spark bursts for "What If Shadows Could Fight?". Transparent 1080x1080, the hit is in the middle; Remotion pins them to the 3D point (src/studio/FxClip.tsx).
function burst(name, list) {
  var c = app.project.items.addComp(name, 1080, 1080, 1, 1.4, 60);
  for (var i = 0; i < list.length; i++) {
    var L = list[i], s = c.layers.addSolid([0, 0, 0], L.n, 1080, 1080, 1), e = s.property("ADBE Effect Parade").addProperty("Particle Emitter 2D");
    var set = function (n, v) { e.property(n).setValue(v); };
    e.property("Birth Rate").setValueAtTime(0, L.rate); e.property("Birth Rate").setValueAtTime(0.07, L.rate); e.property("Birth Rate").setValueAtTime(0.1, 0);
    set("Longevity (sec)", L.life); set("Position", [540, 540]); set("Velocity", L.vel); set("Gravity", L.grav); set("Birth Size", L.size); set("Death Size", L.size * 0.15); set("Size Variation", 70); set("Max Opacity", 100);
    set("Birth Color", L.a); set("Death Color", L.b); set("Random Seed", L.seed);
    try { e.property("Particle Type").setValue(L.type); } catch (x) { writeLn("type: " + x); }
  }
}
burst("Rip", [{ n: "Shreds", rate: 4, life: 1.0, vel: 1.5, grav: 0.8, size: 1.0, a: [0.35, 0.75, 1, 1], b: [0.05, 0.12, 0.4, 1], seed: 4, type: 5 }, { n: "Sparks", rate: 5, life: 0.7, vel: 2.4, grav: 0.4, size: 0.5, a: [0.85, 0.97, 1, 1], b: [0.3, 0.7, 1, 1], seed: 9, type: 3 }]);
burst("Catch", [{ n: "Violet", rate: 6, life: 0.9, vel: 2.0, grav: 0.7, size: 1.0, a: [0.85, 0.5, 1, 1], b: [0.35, 0.05, 0.7, 1], seed: 6, type: 3 }, { n: "Blue", rate: 5, life: 0.8, vel: 2.6, grav: 0.5, size: 0.65, a: [0.9, 0.98, 1, 1], b: [0.25, 0.6, 1, 1], seed: 12, type: 3 }]);
