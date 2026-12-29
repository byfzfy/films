/** Draws one moment of a block film: one hidden WebGL picture, one chain of passes (scene, contact shadows, glow, tone, colour grade). Everything is built once and kept; draw(plan, tick) then only places things, so the same tick always gives the same picture, in any order and in any browser tab. */
import * as THREE from "three";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { GTAOPass } from "three/examples/jsm/postprocessing/GTAOPass.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { bodyAt, headOf } from "./act";
import { makeCrowd } from "./crowd";
import { Effect, effects, fxSeed } from "./fx";
import { LIGHT } from "./kit";
import { looks, makeSky, LookP } from "./looks";
import { PI, rng, V3 } from "./math";
import { Person, person } from "./people";
import { cameraAt, camRow, Plan, Shot, shotAt } from "./plan";
import { Place, sets } from "./sets";

/** three passes build their noise with Math.random: give them the same numbers every time */
const steady = <T,>(f: () => T): T => { const old = Math.random; Math.random = rng(20261223); try { return f(); } finally { Math.random = old; } };
const GRADE = { uniforms: { tDiffuse: { value: null }, sat: { value: 1 }, con: { value: 1 }, vig: { value: 0 }, lift: { value: new THREE.Vector3() }, gain: { value: new THREE.Vector3(1, 1, 1) }, asp: { value: 1 } }, vertexShader: "varying vec2 u; void main(){ u = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }", fragmentShader: /* glsl */ `
  uniform sampler2D tDiffuse; uniform float sat, con, vig, asp; uniform vec3 lift, gain; varying vec2 u;
  void main(){ vec3 c = texture2D(tDiffuse, u).rgb; float l = dot(c, vec3(.2126, .7152, .0722)); c = mix(vec3(l), c, sat); c = clamp(c, 0., 1.); c = mix(c, c * c * (3. - 2. * c), (con - 1.) * 2.2); c = c * gain + lift * (1. - c); vec2 q = (u - .5) * vec2(min(asp, 1.) * .4 + .6, 1.); c *= 1. - vig * smoothstep(.28, .82, length(q)); c += (fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - .5) / 255.; gl_FragColor = vec4(c, 1.); }` };
type Built = { place: Place; root: THREE.Group; crowds: ReturnType<typeof makeCrowd>[]; fx: Effect[] };

export class Engine {
  readonly canvas = document.createElement("canvas"); private gl: THREE.WebGLRenderer; private scene = new THREE.Scene(); private world = new THREE.Group(); private cam = new THREE.PerspectiveCamera(40, 1, 0.08, 900); private comp: EffectComposer; private ao: GTAOPass; private bloom: UnrealBloomPass; private grade: ShaderPass;
  private sun = new THREE.DirectionalLight(0xffffff, 1); private fill = new THREE.DirectionalLight(0xffffff, 0); private hemi = new THREE.HemisphereLight(0xffffff, 0x888888, 1); private pts = [0, 1, 2, 3].map(() => new THREE.PointLight(0xffffff, 0, 10, 1.8)); private sky = makeSky(); private fog = new THREE.FogExp2(0xffffff, 0.01);
  private places: Record<string, Place> = {}; private people: Record<string, Person> = {}; private shots = new Map<string, Built>(); private envs: Record<string, THREE.Texture> = {}; private now: LookP | null = null; private pm: THREE.PMREMGenerator;
  constructor(readonly w: number, readonly h: number, opt: { ao?: boolean } = {}) {
    this.canvas.width = w; this.canvas.height = h; const gl = (this.gl = new THREE.WebGLRenderer({ canvas: this.canvas, antialias: false, powerPreference: "high-performance", preserveDrawingBuffer: true })); gl.setPixelRatio(1); gl.setSize(w, h, false); gl.toneMapping = THREE.NeutralToneMapping; gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFShadowMap; this.pm = new THREE.PMREMGenerator(gl);
    this.world.rotation.x = -PI / 2; this.scene.add(this.world, this.sun, this.sun.target, this.fill, this.fill.target, this.hemi, ...this.pts); this.world.add(this.sky.mesh); this.scene.fog = this.fog; const s = this.sun.shadow; this.sun.castShadow = true; s.mapSize.set(4096, 4096); s.bias = -0.0003; s.normalBias = 0.022;
    const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 4 }), c = (this.comp = new EffectComposer(gl, rt)); c.setPixelRatio(1); c.setSize(w, h); c.addPass(new RenderPass(this.scene, this.cam));
    this.ao = steady(() => new GTAOPass(this.scene, this.cam, w, h)); this.ao.updateGtaoMaterial({ radius: 0.32, distanceExponent: 1.4, thickness: 0.7, scale: 1.1, samples: 16, distanceFallOff: 0.9, screenSpaceRadius: false }); this.ao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 5, radiusExponent: 1.4, rings: 2, samples: 14 }); this.ao.enabled = opt.ao !== false;
    // light beams, rain and glows have no body: the contact-shadow pass must not see them (it already leaves out points and lines)
    const inner = this.ao as unknown as { _overrideVisibility: () => void; _visibilityCache: THREE.Object3D[] }; inner._overrideVisibility = () => { this.scene.traverseVisible((o) => { const m = (o as THREE.Mesh).material as THREE.Material | undefined; if (m && !Array.isArray(m) && (m.transparent || !m.depthWrite)) inner._visibilityCache.push(o); }); inner._visibilityCache.forEach((o) => (o.visible = false)); };
    c.addPass(this.ao); this.bloom = new UnrealBloomPass(new THREE.Vector2(w, h), 0.3, 0.6, 1); c.addPass(this.bloom); c.addPass(new OutputPass()); this.grade = new ShaderPass(GRADE); c.addPass(this.grade); this.grade.uniforms.asp.value = w / h;
  }
  private env(k: string, l: LookP) { return (this.envs[k] ??= (() => { const s = new THREE.Scene(), g = new THREE.Group(), q = makeSky(); q.set(l); g.rotation.x = -PI / 2; const floor = new THREE.Mesh(new THREE.CircleGeometry(60, 24), new THREE.MeshBasicMaterial({ color: l.hemi.down })); floor.position.z = -3; g.add(q.mesh, floor); s.add(g); return this.pm.fromScene(s, 0.03, 0.1, 500).texture; })()); }
  private light(k: string) {
    const l = looks[k as keyof typeof looks]; if (this.now === l) return l; this.now = l; this.sky.set(l); this.sun.color.set(l.sun.col); this.sun.intensity = l.sun.k; this.sun.shadow.radius = l.sun.soft; this.hemi.color.set(l.hemi.up); this.hemi.groundColor.set(l.hemi.down); this.hemi.intensity = l.hemi.k; this.fill.color.set(l.fill[0]); this.fill.intensity = l.fill[1]; this.fog.color.set(l.fog[0]); this.fog.density = l.fog[1]; this.gl.toneMappingExposure = l.exp;
    this.scene.environment = this.env(k, l); this.scene.environmentIntensity = l.env; [this.bloom.strength, this.bloom.radius, this.bloom.threshold] = l.bloom; this.ao.blendIntensity = l.ao; const g = this.grade.uniforms; g.sat.value = l.grade.sat; g.con.value = l.grade.con; g.vig.value = l.grade.vig; g.lift.value.set(...l.grade.lift); g.gain.value.set(...l.grade.gain); LIGHT.uRim.value.set(l.rim[0]).multiplyScalar(l.rim[1]); LIGHT.uWet.value = l.wet; return l;
  }
  private build(s: Shot): Built {
    let b = this.shots.get(s.key); if (b) return b;
    const key = s.set + JSON.stringify(s.setp ?? {}); let place = this.places[key]; if (!place) { place = this.places[key] = sets[s.set as keyof typeof sets](s.setp ?? {}); this.world.add(place.root); }
    const root = new THREE.Group(), crowds = (s.crowd ?? []).map((c, i) => makeCrowd(c, place, s.key, i)), fx = (s.fx ?? []).map((q, i) => effects[q.k as keyof typeof effects](q, place, fxSeed(s.key, i))); crowds.forEach((c) => root.add(c.root)); fx.forEach((q) => root.add(q.root)); this.world.add(root); b = { place, root, crowds, fx }; this.shots.set(s.key, b); return b;
  }
  /** the picture at tick f (1/30 s, may be fractional) */
  draw(P: Plan, f: number) {
    const s = shotAt(P, f), t = (f - s.f0) / 30, sec = f / 30, B = this.build(s), l = this.light(s.look), v = cameraAt(P, s, f), r = camRow(v);
    Object.values(this.places).forEach((q) => (q.root.visible = q === B.place)); this.shots.forEach((q) => (q.root.visible = q === B)); for (const n of Object.keys(this.people)) this.people[n].root.visible = false;
    for (const n of Object.keys(s.act)) { const q = (this.people[n] ??= (() => { const x = person(P.story.cast[n]); this.world.add(x.root); return x; })()), b = bodyAt(P, s, n, t); q.root.visible = true; q.set(b); }
    const first = Object.keys(s.act)[0], eye = first ? headOf(bodyAt(P, s, first, t)) : v.t; B.crowds.forEach((c) => c.set(sec, eye)); B.fx.forEach((q) => q.set(t, v.p, v.t)); B.place.tune(l.lamp, sec); this.sky.time(sec);
    this.pts.forEach((p, i) => { const q = B.place.lamps[i]; p.intensity = q ? q.k * l.lamp : 0; if (q) { p.position.set(q.at[0], q.at[2], -q.at[1]); p.color.set(q.col); p.distance = q.far; } });
    this.cam.position.set(r[0], r[1], r[2]); this.cam.quaternion.set(r[3], r[4], r[5], r[6]); this.cam.fov = r[7]; this.cam.aspect = this.w / this.h; this.cam.updateProjectionMatrix(); this.sky.mesh.position.set(...v.p); this.fill.position.set(r[0], r[1] + 0.8, r[2]); this.fill.target.position.set(v.t[0], v.t[2], -v.t[1]);
    // the shadow map follows the look point in whole texels, so shadow edges do not swim
    const h = s.shadow ?? 9, c = this.sun.shadow.camera, d = new THREE.Vector3(l.sun.from[0], l.sun.from[2], -l.sun.from[1]).normalize(), up = Math.abs(d.y) > 0.98 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), x = new THREE.Vector3().crossVectors(up, d).normalize(), y = new THREE.Vector3().crossVectors(d, x), at = new THREE.Vector3(v.t[0], 0.6, -v.t[1]), px = (2 * h) / 4096, snap = (a: THREE.Vector3) => { const q = at.dot(a); at.addScaledVector(a, Math.round(q / px) * px - q); }; snap(x); snap(y);
    if (c.right !== h) { c.left = c.bottom = -h; c.right = c.top = h; c.near = 1; c.far = 90; c.updateProjectionMatrix(); } this.sun.target.position.copy(at); this.sun.position.copy(at).addScaledVector(d, 45);
    this.comp.render(); return this.canvas;
  }
  /** where a world point is now, for tests */
  static point = (p: V3) => new THREE.Vector3(p[0], p[2], -p[1]);
}
