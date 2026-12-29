import { useFrame, useThree } from "@react-three/fiber";
import { useMemo } from "react";
import * as THREE from "three";
import { useCurrentFrame } from "remotion";

/**
 * Own post-process chain (bloom + vignette + film grain + optional chromatic aberration).
 * Written because @react-three/postprocessing's EffectComposer renders a blank frame under @remotion/three 4.0.549
 * (observed 2026-12-19: scene fine without it, canvas empty with it, even Vignette alone, headless ANGLE and swangle).
 * Everything is a pure function of the Remotion frame.
 */
export const PostFX: React.FC<{ bloom?: number; threshold?: number; vignette?: number; grain?: number; aberration?: number; flash?: number }> = ({
  bloom = 0.8, threshold = 0.75, vignette = 0.75, grain = 0.05, aberration = 0.0015, flash = 0,
}) => {
  const frame = useCurrentFrame();
  const { gl, scene, camera, size } = useThree();
  const R = useMemo(() => {
    const w = Math.max(2, Math.floor(size.width)), h = Math.max(2, Math.floor(size.height));
    const opts = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter } as const;
    const rt = (a: number) => new THREE.WebGLRenderTarget(Math.floor(w / a), Math.floor(h / a), opts);
    const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2));
    const sc = new THREE.Scene(); sc.add(quad);
    const vs = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy,0.,1.); }`;
    const bright = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, th: { value: threshold } }, vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform float th; varying vec2 vUv; void main(){ vec3 c = texture2D(t,vUv).rgb; float l = max(c.r,max(c.g,c.b)); gl_FragColor = vec4(c*smoothstep(th,th+.25,l),1.); }` });
    const blur = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, d: { value: new THREE.Vector2() } }, vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform vec2 d; varying vec2 vUv; void main(){ vec3 s = texture2D(t,vUv).rgb*.227; vec2 o1=d*1.385, o2=d*3.231; s += (texture2D(t,vUv+o1).rgb+texture2D(t,vUv-o1).rgb)*.316; s += (texture2D(t,vUv+o2).rgb+texture2D(t,vUv-o2).rgb)*.07; gl_FragColor = vec4(s,1.); }` });
    const comp = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, b: { value: null }, bl: { value: bloom }, vg: { value: vignette }, gr: { value: grain }, ab: { value: aberration }, fl: { value: flash }, f: { value: 0 } }, vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform sampler2D b; uniform float bl; uniform float vg; uniform float gr; uniform float ab; uniform float fl; uniform float f; varying vec2 vUv;
        float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)))*43758.5453); }
        void main(){ vec2 c = vUv-.5; vec2 o = c*ab;
          vec3 col = vec3(texture2D(t,vUv+o).r, texture2D(t,vUv).g, texture2D(t,vUv-o).b);
          col += texture2D(b,vUv).rgb*bl;
          col = pow(col, vec3(1./2.2)) ; // linear -> display (renderer outputs linear target)
          float v = 1.-vg*smoothstep(.25,.85,length(c*vec2(1.,.85))*1.3); col *= v;
          col += (h(vUv*1000.+f)-.5)*gr; col += fl; gl_FragColor = vec4(col,1.); }` });
    return { rt: rt(1), a: rt(2), b: rt(2), cam, quad, sc, bright, blur, comp };
  }, [size.width, size.height, bloom, threshold, vignette, grain, aberration, flash]);
  const draw = (mat: THREE.Material, target: THREE.WebGLRenderTarget | null) => { R.quad.material = mat; gl.setRenderTarget(target); gl.render(R.sc, R.cam); };
  useFrame(() => {
    const prevTone = gl.toneMapping, prevCS = gl.outputColorSpace;
    gl.toneMapping = THREE.NoToneMapping; gl.outputColorSpace = THREE.LinearSRGBColorSpace;
    gl.setRenderTarget(R.rt); gl.clear(); gl.render(scene, camera);
    R.bright.uniforms.t.value = R.rt.texture; draw(R.bright, R.a);
    for (let i = 0; i < 2; i++) {
      R.blur.uniforms.t.value = R.a.texture; R.blur.uniforms.d.value.set(1 / R.a.width, 0); draw(R.blur, R.b);
      R.blur.uniforms.t.value = R.b.texture; R.blur.uniforms.d.value.set(0, 1 / R.a.height); draw(R.blur, R.a);
    }
    R.comp.uniforms.t.value = R.rt.texture; R.comp.uniforms.b.value = R.a.texture; R.comp.uniforms.f.value = frame; R.comp.uniforms.fl.value = flash;
    gl.toneMapping = prevTone; gl.outputColorSpace = prevCS;
    draw(R.comp, null);
  }, 1);
  return null;
};
