import {spawn} from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import {ROOT,FF,DATA,get,set,q,one,event,tell,Bad} from "./core.mjs";
import * as VS from "./versions.mjs";
import {video} from "./library.mjs";

const key=m=>"retention.review.1."+m.sha;
const queue=new Map();
let active=null;
export function linesFor(m,timeline) {
  if(Math.abs(timeline?.length-m.length)<.2 && timeline.lines?.length)
    return timeline.lines.map(({t,d,text})=>({t,d,text}));
  const sidecar=path.join(path.dirname(m.path),"English.srt");
  if(!fs.existsSync(sidecar))return [];
  const seconds=s=>s.split(":").reduce((v,x)=>60*v+Number(x.replace(",",".")),0);
  const lines=fs.readFileSync(sidecar,"utf8").trim().split(/\r?\n\s*\r?\n/).map(block=>{
    const [,range,...words]=block.split(/\r?\n/);
    const [t,end]=(range||"").split(" --> ").map(seconds);
    return {t,d:end-t,text:words.join(" ")};
  });
  return lines.every(l=>l.d>0&&l.t>=0&&l.t+l.d<=m.length+.1&&l.text)?lines:[];
}
function runProcess(exe,args,input){
  return new Promise((resolve,reject)=>{
    const p=spawn(exe,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
    let out="",err="";
    p.on("error",reject);
    p.stdout.on("data",b=>out+=b);
    p.stderr.on("data",b=>err=(err+b).slice(-600));
    p.stdin.on("error",()=>{});
    p.stdin.end(input);
    p.on("close",code=>code===0?resolve(out):reject(new Error(err||"Scan stopped")));
  });
}
const preview=m=>path.join(DATA,"retention",m.sha+".mp4");
export function clip(id,sha){
  const m=VS.now(id);
  if(!m?.ok||sha!==m.sha||!get(key(m))?.preview||!fs.existsSync(preview(m)))throw new Bad("Preview unavailable",404);
  return preview(m);
}
export function plan(cuts,duration){
  let last=0;
  const segments=[];
  for(const [a,b] of [...cuts,[duration,duration]]){
    if(!(a>last&&b>=a&&duration>=b))throw Error("Invalid cut times");
    segments.push([last,a]);last=b;
  }
  return segments;
}
export async function render(m,cuts){
  const target=preview(m),temp=target+".part.mp4";
  fs.mkdirSync(path.dirname(target),{recursive:true});
  const seg=plan(cuts,m.length);
  const filter=seg.map(([start,end],i)=>{
    const f=i===0?"":",afade=t=in:d=0.025";
    const g=i===seg.length-1?"":",afade=t=out:st="+Math.max(0,end-start-.035)+":d=0.035";
    return "[0:v]trim=start="+start+":end="+end+",setpts=PTS-STARTPTS[v"+i+"];[0:a]atrim=start="+start+":end="+end+",asetpts=PTS-STARTPTS"+f+g+"[a"+i+"]";
  }).join(";")+";"+seg.map((_,i)=>"[v"+i+"][a"+i+"]").join("")+"concat=n="+seg.length+":v=1:a=1[v][a]";
  await runProcess(FF+"ffmpeg.exe",["-v","error","-y","-threads","3","-i",m.path,"-filter_complex",filter,"-map","[v]","-map","[a]","-c:v","libx264","-threads","3","-preset","veryfast","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","224k","-movflags","+faststart",temp]);
  const check=JSON.parse(await runProcess(FF+"ffprobe.exe",["-v","error","-show_entries","stream=duration","-of","json",temp]));
  const expected=seg.reduce((n,[a,b])=>n+b-a,0);
  if(check.streams.length!==2||!check.streams.every(s=>Math.abs(+s.duration-expected)<.35))throw Error("Preview duration mismatch");
  fs.renameSync(temp,target);
}
export function review(id){
  const m=VS.now(id);
  if(!m?.ok)return null;
  const saved=get(key(m));
  if(saved && !["error","ready"].includes(saved.state) && !active && !queue.has(key(m)))return {state:"waiting"};
  return saved||{state:"waiting"};
}
export function request(id,retry=false){
  const m=VS.now(id);
  if(!m?.ok)return null;
  const k=key(m),old=get(k);
  if(active===k||queue.has(k)||(!retry&&["ready","error"].includes(old?.state)))return review(id);
  queue.set(k,m);set(k,{state:"queued"});setImmediate(work);
  return review(id);
}
async function work(){
  if(active||!queue.size)return;
  const [k,m]=queue.entries().next().value;active=k;queue.delete(k);
  const id=m.video,current=()=>{const a=VS.now(id);return a?.ok&&a.sha===m.sha};
  try{
    if(!current())return;
    set(k,{state:"checking"});tell("video",{id});
    const v=video(id);
    const data={ff:FF+"ffmpeg.exe",path:m.path,seconds:m.length,short:!!v.short,lines:linesFor(m,v.timeline)};
    const result=JSON.parse(await runProcess("D:/studio/venvs/audio/Scripts/python.exe",["-X","utf8","-I",ROOT+"/studio/editor/retention.py"],JSON.stringify(data)));
    if(!current())return;
    if(result.cuts.length){
      set(k,{...result,state:"editing"});tell("video",{id});
      try{await render(m,result.cuts);result.preview=true;}
      catch(e){console.error("Pacing preview",e.message);result.previewError=true;}
    }
    if(!current())return;
    set(k,{...result,state:"ready",at:Date.now()});
    event({kind:"video",title:"Retention review complete · "+v.title,detail:result.notes.length+" moments flagged for review",area:v.film||""});
  }catch(e){
    console.error("Retention review",e.message);
    set(k,{state:"error",message:"The local media scan failed. Check the audio track and retry."});
  }finally{active=null;tell("video",{id});setImmediate(work)}
}
export function watch(){
  if(process.env.STUDIO_WEB_DATA)return;
  const start="retention.firstMaster";
  if(get(start)===null)set(start,one("select max(id) n from masters")?.n||0);
  function sweep(){
    for(const m of q("select m.* from masters m join master_now a on m.id=a.id where m.id>?",get(start))){
      if(!["ready","error"].includes(get(key(m))?.state))request(m.video);
    }
  }
  sweep();setInterval(sweep,30000).unref();
}

