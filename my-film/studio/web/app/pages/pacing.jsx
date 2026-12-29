import React, {useState} from "react";
import {api} from "../kit.jsx";
import {Btn} from "../ui.jsx";
import {Panel} from "./parts.jsx";

const stamp = t => Math.floor(t/60)+":"+String(Math.floor(t%60)).padStart(2,"0");
export function Pacing({v,seek,load,compact}) {
  const r=v.retention;
  const [open,setOpen]=useState(false);
  if(!r)return null;
  const idle=["waiting","error"].includes(r.state), notes=r.notes||[];
  const busy=["queued","checking","editing"].includes(r.state);
  const url="/m/pacing/"+encodeURIComponent(v.id)+"/"+v.master.sha;
  const action=<Btn size="s" do={async()=>{await api("retentionreview",{id:v.id});await load()}}>{idle?"Run review":"Recheck"}</Btn>;
  return <Panel t="Retention review" end={busy?<small>Working locally</small>:action}>
    {idle?<p>{r.message||"Check this earlier video for slow passages, repetition and sound levels."}</p>:
    !r.notes?<p>Checking the current file for quiet gaps, pacing, repeated shots and sound levels. You can leave this page.</p>:
    <div className="pg-stack">
      <div><strong>{notes.length?notes.length+" moment"+(notes.length===1?"":"s")+" to review":"No obvious pacing issues detected"}</strong>
        <div>{r.first==null?"No speech detected":"First speech at "+r.first+"s"} · {r.level==null?"Loudness unavailable":r.level+" LUFS"} · Version {v.master.n}</div>
        <small>Editing suggestions only. Viewer retention is measured after release.</small>
      </div>
      {r.opening&&<div>“{r.opening}”</div>}
      {!r.script&&<small>No matching timed script. Repeated wording could not be checked.</small>}
      {!!notes.length&&<div>{notes.slice(0,open?notes.length:compact?2:5).map((o,i)=>
        <div key={i} style={{display:"flex",alignItems:"start",gap:10,marginBottom:10}}>
          <Btn size="s" onClick={()=>seek(Math.max(0,o.t-0.6))}>{stamp(o.t)}</Btn>
          <span><strong>{o.kind}</strong> · {o.text}</span>
        </div>)}
        {notes.length>(compact?2:5)&&<Btn size="s" onClick={()=>setOpen(!open)}>{open?"Show less":"See all "+notes.length}</Btn>}
      </div>}
      {r.state==="editing"&&<small>Preparing an alternate cut without the quiet holds…</small>}
      {r.previewError&&<small>The shorter preview failed. The original is safe.</small>}
      {r.preview&&<details><summary style={{cursor:"pointer"}}>Compare shorter cut · {r.cuts.reduce((a,[x,y])=>a+y-x,0).toFixed(1)}s removed</summary>
        <video controls playsInline preload="none" style={{width:"100%",maxHeight:420}} src={url}/>
        <p>Original remains selected for upload. Check these trims before using this file.</p>
        <p>{r.cuts.map(([a,b])=>stamp(a)+"–"+stamp(b)).join(", ")}</p>
        <a href={url} download={v.id+"-shorter-cut.mp4"}>Download alternate cut</a>
      </details>}
      {!compact&&<small>Voice and music checks compare the finished mix around speech. Listen for masking before publishing.</small>}
    </div>}
  </Panel>;
}
