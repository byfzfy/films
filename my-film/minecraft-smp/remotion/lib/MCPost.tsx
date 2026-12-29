import { useFrame, useThree } from "@react-three/fiber";
import { useMemo } from "react";
import * as THREE from "three";
import { useCurrentFrame } from "remotion";

/**
 * Cinematic post chain for Minecraft scenes (own code; EffectComposer renders blank under @remotion/three here).
 * bloom -> depth of field (from the depth buffer) -> colour grade (lift/gamma/gain, teal-orange split, saturation)
 * -> vignette -> grain -> flash. Pure function of the frame.
 * focus: distance (world units) that is sharp; aperture: blur strength (0 = off). Animate both for rack focus.
 */
export type Grade = { lift?: [number, number, number]; gamma?: [number, number, number]; gain?: [number, number, number]; split?: number; sat?: number; exposure?: number };
export const GRADES: Record<string, Grade> = {
  prisonNight: { lift: [0.0, 0.01, 0.03], gamma: [1.0, 1.0, 1.05], gain: [1.0, 0.97, 0.95], split: 0.35, sat: 0.85, exposure: 1.0 },
  warmDawn: { lift: [0.03, 0.01, 0.0], gamma: [1.05, 1.0, 0.95], gain: [1.12, 1.0, 0.86], split: 0.15, sat: 1.05, exposure: 1.05 },
  war: { lift: [0.02, 0.0, 0.0], gamma: [1.0, 0.97, 0.95], gain: [1.08, 0.98, 0.9], split: 0.25, sat: 0.8, exposure: 1.0 },
  cold: { lift: [0.0, 0.01, 0.04], gamma: [0.97, 1.0, 1.06], gain: [0.92, 0.98, 1.08], split: 0.1, sat: 0.7, exposure: 0.95 },
  neutral: {},
};

export const MCPost: React.FC<{ bloom?: number; threshold?: number; vignette?: number; grain?: number; flash?: number; focus?: number; aperture?: number; grade?: Grade; fade?: number }> = ({
  bloom = 0.7, threshold = 0.8, vignette = 0.7, grain = 0.04, flash = 0, focus = 10, aperture = 0, grade = GRADES.neutral, fade = 0,
}) => {
  const frame = useCurrentFrame();
  const { gl, scene, camera, size } = useThree();
  const R = useMemo(() => {
    const w = Math.max(2, Math.floor(size.width)), h = Math.max(2, Math.floor(size.height));
    const opts = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter } as const;
    const main = new THREE.WebGLRenderTarget(w, h, { ...opts, samples: 4 });
    main.depthTexture = new THREE.DepthTexture(w, h); main.depthTexture.type = THREE.FloatType;
    const rt = (d: number) => new THREE.WebGLRenderTarget(Math.floor(w / d), Math.floor(h / d), opts);
    const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); const sc = new THREE.Scene(); sc.add(quad);
    const vs = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy,0.,1.); }`;
    const bright = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, th: { value: threshold } }, vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform float th; varying vec2 vUv; void main(){ vec3 c = texture2D(t,vUv).rgb; float l = max(c.r,max(c.g,c.b)); gl_FragColor = vec4(c*smoothstep(th,th+.3,l),1.); }` });
    const copy = new THREE.ShaderMaterial({ uniforms: { t: { value: null } }, vertexShader: vs, fragmentShader: `uniform sampler2D t; varying vec2 vUv; void main(){ gl_FragColor = texture2D(t,vUv); }` });
    const blur = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, d: { value: new THREE.Vector2() } }, vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform vec2 d; varying vec2 vUv; void main(){ vec3 s = texture2D(t,vUv).rgb*.227; vec2 o1=d*1.385, o2=d*3.231; s += (texture2D(t,vUv+o1).rgb+texture2D(t,vUv-o1).rgb)*.316; s += (texture2D(t,vUv+o2).rgb+texture2D(t,vUv-o2).rgb)*.07; gl_FragColor = vec4(s,1.); }` });
    const comp = new THREE.ShaderMaterial({
      uniforms: { t: { value: null }, sb: { value: null }, b: { value: null }, dp: { value: null }, near: { value: 0.1 }, far: { value: 100 }, focus: { value: focus }, ap: { value: aperture },
        bl: { value: bloom }, vg: { value: vignette }, gr: { value: grain }, fl: { value: flash }, f: { value: 0 }, fade: { value: 0 },
        lift: { value: new THREE.Vector3() }, gam: { value: new THREE.Vector3(1, 1, 1) }, gain: { value: new THREE.Vector3(1, 1, 1) }, split: { value: 0 }, sat: { value: 1 }, expo: { value: 1 } },
      vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform sampler2D sb; uniform sampler2D b; uniform sampler2D dp; uniform float near; uniform float far; uniform float focus; uniform float ap;
        uniform float bl; uniform float vg; uniform float gr; uniform float fl; uniform float f; uniform float fade; uniform vec3 lift; uniform vec3 gam; uniform vec3 gain; uniform float split; uniform float sat; uniform float expo; varying vec2 vUv;
        float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)))*43758.5453); }
        float lin(float z){ float n = z*2.-1.; return 2.*near*far/(far+near-n*(far-near)); }
        void main(){
          vec3 sharp = texture2D(t,vUv).rgb; vec3 soft = texture2D(sb,vUv).rgb;
          float dist = lin(texture2D(dp,vUv).r);
          float coc = clamp(abs(dist-focus)/max(focus,0.001)*ap, 0., 1.);
          vec3 col = mix(sharp, soft, coc);
          col += texture2D(b,vUv).rgb*bl;
          col *= expo;
          col = col/(1.+col*0.15); // gentle shoulder
          col = pow(max(col,0.), vec3(1./2.2));
          col = pow(max(col*gain + lift*(1.-col), 0.), 1./gam);
          float l = dot(col, vec3(.2126,.7152,.0722));
          col += split*0.12*mix(vec3(-0.25,0.05,0.25), vec3(0.25,0.05,-0.25), smoothstep(.2,.7,l));
          col = mix(vec3(l), col, sat);
          vec2 c = vUv-.5; col *= 1.-vg*smoothstep(.3,.9,length(c*vec2(1.,.8))*1.25);
          col += (h(vUv*1000.+f)-.5)*gr; col += fl; col *= 1.-fade;
          gl_FragColor = vec4(col,1.); }`,
    });
    return { main, a: rt(2), b: rt(2), sa: rt(2), sb: rt(2), cam, quad, sc, bright, blur, comp, copy };
  }, [size.width, size.height, threshold, bloom, vignette, grain, focus, aperture, flash]);
  const draw = (mat: THREE.Material, target: THREE.WebGLRenderTarget | null) => { R.quad.material = mat; gl.setRenderTarget(target); gl.render(R.sc, R.cam); };
  const blurInto = (src: THREE.Texture, A: THREE.WebGLRenderTarget, B: THREE.WebGLRenderTarget, passes: number, spread: number) => {
    R.copy.uniforms.t.value = src; draw(R.copy, A);
    for (let i = 0; i < passes; i++) {
      R.blur.uniforms.t.value = A.texture; R.blur.uniforms.d.value.set(spread / A.width, 0); draw(R.blur, B);
      R.blur.uniforms.t.value = B.texture; R.blur.uniforms.d.value.set(0, spread / A.height); draw(R.blur, A);
    }
  };
  useFrame(() => {
    const prevTone = gl.toneMapping, prevCS = gl.outputColorSpace;
    gl.toneMapping = THREE.NoToneMapping; gl.outputColorSpace = THREE.LinearSRGBColorSpace;
    gl.setRenderTarget(R.main); gl.clear(); gl.render(scene, camera);
    R.bright.uniforms.t.value = R.main.texture; draw(R.bright, R.a);
    for (let i = 0; i < 3; i++) {
      R.blur.uniforms.t.value = R.a.texture; R.blur.uniforms.d.value.set(1.5 / R.a.width, 0); draw(R.blur, R.b);
      R.blur.uniforms.t.value = R.b.texture; R.blur.uniforms.d.value.set(0, 1.5 / R.a.height); draw(R.blur, R.a);
    }
    if (aperture > 0) blurInto(R.main.texture, R.sa, R.sb, 2, 1.6);
    const u = R.comp.uniforms, pc = camera as THREE.PerspectiveCamera;
    u.t.value = R.main.texture; u.sb.value = aperture > 0 ? R.sa.texture : R.main.texture; u.b.value = R.a.texture; u.dp.value = R.main.depthTexture;
    u.near.value = pc.near; u.far.value = pc.far; u.f.value = frame; u.fl.value = flash; u.fade.value = fade; u.focus.value = focus; u.ap.value = aperture;
    u.lift.value.set(...(grade.lift ?? [0, 0, 0])); u.gam.value.set(...(grade.gamma ?? [1, 1, 1])); u.gain.value.set(...(grade.gain ?? [1, 1, 1]));
    u.split.value = grade.split ?? 0; u.sat.value = grade.sat ?? 1; u.expo.value = grade.exposure ?? 1;
    gl.toneMapping = prevTone; gl.outputColorSpace = prevCS;
    draw(R.comp, null);
  }, 1);
  return null;
};
