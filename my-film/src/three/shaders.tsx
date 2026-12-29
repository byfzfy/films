import * as THREE from "three";
import { useMemo } from "react";

/** Cel/toon material with a hard light ramp, rim light and optional emissive glow. `uTime` is set by the caller from the frame. */
export const useToonMaterial = (base: string, rim = "#ffffff", rimPow = 3, steps = 3) =>
  useMemo(() => {
    const m = new THREE.ShaderMaterial({
      uniforms: { uBase: { value: new THREE.Color(base) }, uRim: { value: new THREE.Color(rim) }, uPow: { value: rimPow }, uSteps: { value: steps }, uLight: { value: new THREE.Vector3(0.5, 0.8, 0.4).normalize() } },
      vertexShader: `varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`,
      fragmentShader: `uniform vec3 uBase; uniform vec3 uRim; uniform float uPow; uniform float uSteps; uniform vec3 uLight; varying vec3 vN; varying vec3 vV;
        void main(){ float d = max(dot(normalize(vN), normalize((viewMatrix*vec4(uLight,0.)).xyz)),0.); d = floor(d*uSteps+0.5)/uSteps;
          float r = pow(1.-max(dot(normalize(vN),vV),0.), uPow); vec3 c = uBase*(0.35+0.75*d) + uRim*r*0.6; gl_FragColor = vec4(c,1.); }`,
    });
    return m;
  }, [base, rim, rimPow, steps]);

/** Dissolve / burn-away material: threshold goes 0..1 with the frame; edge glows. Used for ghosts and deaths. */
export const makeDissolve = (color: string, edge: string) =>
  new THREE.ShaderMaterial({
    transparent: true,
    uniforms: { uT: { value: 0 }, uC: { value: new THREE.Color(color) }, uE: { value: new THREE.Color(edge) } },
    vertexShader: `varying vec3 vP; varying vec3 vN; void main(){ vP = position; vN = normal; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform float uT; uniform vec3 uC; uniform vec3 uE; varying vec3 vP; varying vec3 vN;
      float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,37.719)))*43758.5453); }
      void main(){ float n = h(floor(vP*18.)) * .6 + (vP.y*.2+.5)*.4; if(n < uT) discard; float e = smoothstep(uT, uT+.08, n); vec3 c = mix(uE*3., uC, e); gl_FragColor = vec4(c, 1.); }`,
  });

/** Fresnel energy / aura shell: render it on a slightly scaled copy with additive blending. */
export const makeAura = (color: string, strength = 1.6, pow = 2.5) =>
  new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.BackSide,
    uniforms: { uC: { value: new THREE.Color(color) }, uS: { value: strength }, uP: { value: pow }, uT: { value: 0 } },
    vertexShader: `varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 uC; uniform float uS; uniform float uP; uniform float uT; varying vec3 vN; varying vec3 vV;
      void main(){ float f = pow(1.-abs(dot(normalize(vN),vV)), uP); f *= .8+.2*sin(uT*.5); gl_FragColor = vec4(uC*f*uS, f); }`,
  });
