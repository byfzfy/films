import {localText} from "./local-ai.mjs";
import {ROOT, Bad} from "./core.mjs";
import fs from "node:fs";
import path from "node:path";
import {randomUUID} from "node:crypto";
import {promisify} from "node:util";
import {execFile} from "node:child_process";
const exec=promisify(execFile);
const obj=properties=>({type:"object",properties,required:Object.keys(properties),additionalProperties:false});
const choice=(...values)=>({type:"string",enum:values});
const str=maxLength=>({type:"string",minLength:1,maxLength});
const schema=obj({title:str(80),beats:{type:"array",minItems:6,maxItems:9,items:obj({
 line:str(68),shot:choice("gold","blue","both"),action:choice("run","stop","reach","cheer","point","wait"),mood:choice("urgent","relief","grief","wonder","action","payoff"),place:choice("hill","city","ice")})}});
const run=async(cmd,args)=>exec(cmd,args,{cwd:ROOT,windowsHide:true,timeout:360000,maxBuffer:4000000});
export async function localShort(idea,progress=()=>{}){
 if(typeof idea!=="string"||!idea.trim()||idea.length>6000)throw new Bad("Enter a story of up to 6000 characters.");
 const id="local-"+randomUUID().slice(0,12),work=path.join(ROOT,"out",id);
 fs.mkdirSync(work);
 progress("Writing with Ollama");
 const story=await localText("Write a fictional English animated Short based on the brief. 7 short cinematic beats. Each line is spoken narration of 4 to 9 words. Start in action. Two characters Gold and Blue. Give them a conflict, a surprising act of kindness and a concrete ending. The stage has no props or other people. Use only running, waiting, pointing, reaching out and cheering. No invented objects, food or equipment. Choose camera subject, emotion and visible action for each line. Keep the same place unless travel is essential. No hashtags, production notes or closing question. Brief: "+idea,schema);
 const segments=story.beats.map((b,i)=>({...b,id:'b'+i,lines:[b.line]}));
 const json=path.join(work,"script.json");
 fs.writeFileSync(json,JSON.stringify({title:story.title,segments},null,2));
 progress("Recording with Kokoro");
 await run(path.join(ROOT,"tools/piper/venv/Scripts/python.exe"),["-I","-X","utf8","studio/voice/gen_kokoro.py",json,work,"am_michael"]);
 let frames=0;
 const sounds=[];
 for(const s of segments){
   const file=path.join(work,"am_michael",s.id+".wav");
   const {stdout}=await run("ffprobe",["-v","error","-show_entries","format=duration","-of","csv=p=0",file]);
   const len=Number(stdout);if(!(len>0&&len<14))throw Error("Invalid voice length");
   s.start=frames;s.length=Math.ceil(len*30)+8;frames+=s.length;sounds.push("-i",file);
 }
 if(frames>3600)throw Error("Voice track too long");
 const props=path.join(work,"timing.json");fs.writeFileSync(props,JSON.stringify({segments,frames}));
 progress("Animating "+segments.length+" shots");
 const pic=path.join(work,"picture.mp4");
 await run(process.execPath,["node_modules/@remotion/cli/remotion-cli.js","render","studio/web/local-short.tsx","LocalShort",pic,"--props="+props,"--concurrency=4","--log=error","--crf=17"]);
 progress("Mixing and checking the draft");
 const out=path.join(work,"delivery");fs.mkdirSync(out);
 const video=path.join(out,"FINAL_SHORT.mp4");
 const filter=segments.map((s,i)=>'['+(i+1)+':a]adelay='+Math.round(s.start*1000/30)+':all=1[v'+i+']').join(';')+';'+segments.map((s,i)=>'[v'+i+']').join('')+'amix=inputs='+segments.length+':normalize=0,apad,loudnorm=I=-15:TP=-2:LRA=8[a]';
 await run("ffmpeg",["-v","error","-i",pic,...sounds,"-filter_complex",filter.replace("apad,","apad=whole_dur="+frames/30+","),"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-ar","48000","-t",String(frames/30),"-movflags","+faststart",video]);
 await run("ffmpeg",["-v","error","-ss","0.4","-i",video,"-frames:v","1",path.join(out,"THUMBNAIL.png")]);
 const check=JSON.parse((await run("ffprobe",["-v","error","-show_streams","-of","json",video])).stdout);
 if(!["audio","video"].every(k=>check.streams.some(s=>s.codec_type===k&&Math.abs(Number(s.duration)-frames/30)<.15)))throw Error("Audio or picture failed duration check");
 fs.writeFileSync(path.join(out,"UPLOAD_INFO.txt"),"=== TITLE ===\n"+story.title.replace(/[\r\n]/g," ")+"\n\n=== DESCRIPTION ===\n"+segments[0].line+"\n\nAnimated with Remotion. Story drafted locally with Ollama. Voice by Kokoro.\n\n#shorts #animation\n\n=== TAGS ===\nstick figure animation, animated story, brickmind, shorts\n");
 fs.renameSync(out,work+"-deliver");
 fs.unlinkSync(pic);
 return {id:id+"-deliver",title:story.title,frames};
}
