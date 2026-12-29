import React from 'react';
import {registerRoot,Composition,useCurrentFrame} from 'remotion';
import {SkinFigure} from '../../src/components/SkinFigure';
import {ToonDefs,Stars,Moon,Hills,FarTowers,Ground} from '../../src/films/far/toon';
type Props={frames:number,segments:{start:number,length:number,line:string,mood:string,shot:string,action:string,place:string}[]};
const scene=({segments}:Props)=>{
 const f=useCurrentFrame(), b=segments.find(s=>s.start+s.length>f)!;
 const t=f-b.start,u=t/b.length,run=/\b(run|race|sprint|dash|climb|chase)\w*/i.test(b.line)||b.action==='run',win=b.action==='cheer',reach=b.action==='reach',both=b.shot==='both';
 const stride=Math.sin(f*.43),zoom=(both?1:1.57)+u*.09,center=both?540:b.shot==='gold'?320:760;
 const move=run?u*178-89:0;
 const figure=(blue:boolean)=>{
 const dir=blue&&!run?-1:1,base=!both&&b.shot!==(blue?'blue':'gold')?(blue?1350:-260):blue?760:320,color=blue?'#46cfff':'#ffb02d',g=run?stride*62:0;
 const arm=win?148:reach?89:b.action==='point'?107:run?30+stride*49:14;
 return <g transform={`translate(${base+move+(reach?dir*28*u:0)},1370) scale(${dir} 1)`}>
 <ellipse rx={155} ry={28} fill="#170d35" opacity=".5"/>
 <SkinFigure frame={f+(blue?7:0)} x={0} y={run?-Math.abs(stride)*17:0} scale={1.19} kind="ember" headband={blue}
 skin={{fill:color,ink:'#130d24',limb:color,stroke:'#130d24',strokeW:7,limbW:22,limbEdge:'#130d24',limbEdgeW:34,eyes:'dot',band:'#fd495b'}}
 armR={arm+4*Math.sin(f*.21)} armL={win?143:run?32-stride*48:17} legL={42+g} legR={42-g} liftL={Math.max(0,g)} liftR={Math.max(0,-g)}
 mouth={win||b.mood==='relief'?1:-.6} look={1} eyeOpen={f%109<3?.1:1} brow={b.mood==='urgent'?1:0}/>
 </g>};
 const words=b.line.split(/\s+/),num=Math.ceil(words.length/3),i=Math.min(num-1,Math.floor(u*num));
 const caption=words.slice(Math.round(words.length*i/num),Math.round(words.length*(i+1)/num)).join(' ').toUpperCase();
 return <svg width="1080" height="1920" style={{background:'#151038'}}><ToonDefs/>
 <defs><linearGradient id="localSky" x2="0" y2="1"><stop stopColor="#100f38"/><stop offset=".55" stopColor="#693781"/><stop offset="1" stopColor="#ff9a55"/></linearGradient></defs>
 <rect width="1080" height="1450" fill="url(#localSky)"/><Stars frame={f} w={1080} h={920} count={85}/><Moon x={b.shot==='blue'?185:856} y={645} k={.88}/>
 <g transform={`translate(540 1030) scale(${zoom}) translate(${-center} -1030)`}>
 <Hills y={1380} scroll={f*1.4} color="#422e68" rim="#ffbf94" minH={335} maxH={570} seed={7}/>
 {b.place==='city'?<FarTowers x0={-120} x1={1320} baseY={1390} minH={187} maxH={510} frame={f}/>:<Hills y={1380} scroll={f*2} color="#25214c" minH={145} maxH={345} seed={4}/>}
 <Ground y={1350} scroll={run?f*9:f} w={1920} h={780} frozen={b.place==='ice'} frame={f}/>
 {figure(false)}{figure(true)}</g>
 <text x="506" y="398" textAnchor="middle" fontFamily="Impact, sans-serif" fontSize={Math.min(118,1580/caption.length)} stroke="#110e26" strokeWidth={17} strokeLinejoin="round" paintOrder="stroke" fill={b.shot==='gold'?'#ffe462':'white'}>{caption}</text></svg>
};
registerRoot(()=> <Composition id="LocalShort" component={scene} fps={30} width={1080} height={1920} durationInFrames={30} defaultProps={{frames:30,segments:[] as Props['segments']}} calculateMetadata={({props})=>({durationInFrames:props.frames})}/>);
