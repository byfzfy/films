import {useState} from "react";
import {api} from "./kit.jsx";
import {Btn} from "./ui.jsx";
export function LocalDraft({v,d,put}){
 const [note,set]=useState(""),[answer,show]=useState(null),[busy,wait]=useState(false);
 const missing=!d.description?.trim()||!d.tags?.trim()||!d.title?.trim()||d.title===v.id.replace(/-(deliver|final)$/,"");
 return <details className="u-small" style={{marginBottom:14}} open={missing||undefined}>
  <summary style={{cursor:"pointer",color:"var(--info)"}}>Upload details without Claude</summary>
  <p style={{marginBlock:10}}>Use the upload text files or ask Qwen 3.5 on this PC to draft from the script and your notes. Check credits before saving.</p>
  <textarea className="u-ta" rows={2} maxLength={2500} aria-label="Story notes" placeholder="Add a summary if the script is missing" value={note} onChange={e=>set(e.target.value)}/>
  <div className="u-row u-wrap" style={{marginBlock:10}}>
    <Btn size="s" disabled={busy} do={async()=>{wait(true);try{show(await api("local-upload",{id:v.id,note}))}finally{wait(false)}}}>Draft with Ollama</Btn>
    <Btn size="s" kind="quiet" disabled={busy} do={async()=>{const t=await api("upload-text",{id:v.id});if(!Object.values(t).some(Boolean))throw Error("No upload text found. Try a local draft.");show(t)}}>Read upload files</Btn>
  </div>
  {answer&&<div style={{display:"grid",gap:10}}>{Object.entries(answer).filter(([,x])=>x).map(([k,x])=><div key={k}>
   <p style={{whiteSpace:"pre-wrap",overflowWrap:"anywhere"}}>{x}</p>
   <Btn size="s" kind="quiet" disabled={d[k]===x} onClick={()=>put({[k]:x})}>{d[k]===x?"Already in":d[k]?"Replace":"Use"} {k}</Btn>
  </div>)}</div>}
 </details>
}
export function LocalAsk({text}){
 const [answer,show]=useState("");
 return <div style={{padding:"4px 8px"}}><Btn size="s" kind="quiet" type="button" disabled={!text.trim()||text.length>6000} tip="Send only the typed message to local Qwen. No chat history, files or tools." do={async()=>show((await api("local-ask",{text})).answer)}>Ask Ollama · text only</Btn>
 {answer&&<div style={{maxHeight:"25vh",overflow:"auto",whiteSpace:"pre-wrap",overflowWrap:"anywhere"}}><Btn size="s" kind="quiet" type="button" onClick={()=>show("")}>Dismiss</Btn><p>{answer}</p></div>}</div>
}
