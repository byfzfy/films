import {useEffect,useState} from "react";
import {api,useData} from "./kit.jsx";
import {Btn} from "./ui.jsx";
import {models,nativeModels,nativeId} from "../lib/engines.mjs";
const optionStyle={background:"var(--raised)",color:"var(--text)",padding:"11px 12px",border:"1px solid var(--line2)",borderRadius:10,width:"100%",minWidth:0,fontSize:16};
export function Picker({label,value,change,disabled,native=false}){
  const options=(entries,prefix="")=>entries.map(([id,name])=><option key={id} value={prefix+id}>{name}</option>);
  return <label style={{display:"grid",gap:7,minWidth:0}}>
    <b>{label}</b>
    <select style={optionStyle} value={value} disabled={disabled} onChange={e=>change(e.target.value)}>
      {!value && <option value="">Loading models…</option>}
      {!native && ["Claude","Gemini"].map(group=><optgroup key={group} label={"Antigravity · "+group}>
        {options(Object.entries(models).filter(([id])=>id.startsWith(group.toLowerCase()+"-")))}
      </optgroup>)}
      {!native && <optgroup label="ChatGPT"><option value="code:chatgpt">ChatGPT (Codex)</option></optgroup>}
      <optgroup label="Claude Code">{options(Object.entries(nativeModels),native?"":"code:")}</optgroup>
    </select>
  </label>
}
export function ModelSettings(){
  const [data,reload,error,update]=useData("studio-models",["studio-models","again"]);
  const [draft,edit]=useState({}),[busy,wait]=useState(false),[msg,notify]=useState("");
  if(!data)return <div role="status">{error?<Btn onClick={reload}>Retry model settings</Btn>:"Loading models…"}</div>;
  const current={...data,...draft},dirty=current.local!==data.local||current.native!==data.native||current.engine!==data.engine;
  const change=k=>id=>{edit(old=>({...old,[k]:id}));notify("")};
  async function save(){
    wait(true);
    try{update(await api("studio-models",current));edit({});notify("Saved on this PC for all connected devices.")}
    catch(e){notify(e.message)}finally{wait(false)}
  }
  return <div className="pg-stack">
    <Picker label="Default for new videos" value={current.engine} disabled={busy} change={change("engine")}/>
    <p className="u-small u-2">{nativeId(current.engine)==="desktop"?"Work goes to a Claude session in the desktop app and uses your plan there. Type /studiocraft-worker in a session of the my-film folder.":nativeId(current.engine)?"Claude Code uses its own sign-in.":"Antigravity uses the account connected on this PC."} You can override this for one video on Create.</p>
    <label className="u-row"><input type="checkbox" checked={!!current.local} disabled={busy} onChange={e=>change("local")(e.target.checked)}/>Use local Ollama for text-only analysis and idea buttons</label>
    <small className="u-2">Create → Short also offers a separate Ollama animation draft. When this one cannot work, the next one on the page AI Team goes on by itself, and every change is written down there. You can turn that off. Upload drafts and Ask Ollama always work locally. Web research, reference images and full chat use the Claude chosen below. Film edits follow the project model.</small>
    <Picker label="Claude Code chat and research" native value={current.native} disabled={busy} change={change("native")}/>
    <p className="u-small u-2">Model access depends on your account. Sonnet 5.6 is a manual choice and has not been verified. Saving does not start a job.</p>
    <div className="u-row u-wrap"><Btn kind="main" onClick={save} disabled={busy||!dirty}>{busy?"Saving…":"Save defaults"}</Btn>
    <span role="status" className="u-small u-2">{msg||(dirty?"Unsaved changes":"Shared across your devices")}</span></div>
  </div>
}
export function useEngine(){
  const [settings,,error]=useData("studio-models",["studio-models","again"]);
  const [override,choose]=useState(null);
  return {engine:override??settings?.engine??"",choose,error};
}
export function OfflineShort({idea}){
 const [status,setStatus]=useState({}),[pending,wait]=useState(false);
 useEffect(()=>{
  let live=true,timer;
  const poll=async()=>{try{const s=await api("offline-status",{});if(live)setStatus(s)}catch{}finally{if(live)timer=setTimeout(poll,4000)}};
  poll();return ()=>{live=false;clearTimeout(timer)};
 },[]);
 const start=async()=>{wait(true);try{setStatus(await api("offline-short",{idea}))}catch(e){setStatus({step:e.message})}finally{wait(false)}};
 return <section style={{display:"grid",gap:8,background:"var(--raised)",borderRadius:12,padding:14}}>
 <b>Local Short · Ollama</b>
 <small>Use your story text to animate Gold and Blue in six to nine shots. Includes Kokoro narration and captions. No cloud, music or publishing. Uses preset scenes and ignores reference files.</small>
 <button type="button" style={{padding:11,borderRadius:10,background:"var(--surface)",color:"var(--text)",border:"1px solid var(--line2)"}} disabled={pending||status.busy||!idea?.trim()||idea.length>6000} onClick={start}>{status.busy?"Rendering locally…":"Make local Short"}</button>
 <small role="status">{status.step||"Enter your idea in the story field."}</small>
 {status.id&&<a href={"#/videos/"+status.id+"/publish"}>Review {status.title}</a>}
 </section>
}
export function Engine({engine,choose,draft,error:loadError}){
  const [question,write]=useState(""),[answer,show]=useState(""),[error,warn]=useState(""),[busy,wait]=useState(false);
  async function ask(){
    wait(true);warn("");show("");
    try{show((await api("studio-idea",{engine,text:question})).answer)}
    catch(e){warn(e.message)}finally{wait(false)}
  }
  const field={background:"var(--surface, #212631)",color:"var(--text, #fafafa)",padding:"10px 12px",border:"1px solid #80889970",borderRadius:10,width:"100%",fontSize:16};
  return <div style={{display:"grid",gap:9,marginBlock:16,minWidth:0}}>

    <Picker label="Production model" value={engine} disabled={busy||!engine} change={id=>{choose(id);show("");warn("")}}/>
    {loadError && <small role="alert">Could not load model settings. Refresh to retry.</small>}
    {nativeId(engine) && <small>{nativeId(engine)==="desktop"?"Claude desktop app · Uses the account you are signed in with there. A worker session has to be open.":"Claude Code · Uses your separate Claude sign-in for this film."}</small>}
    {models[engine] && <><small>Uses Antigravity on your PC for this new film. Existing projects keep their settings.</small>
    <details><summary style={{cursor:"pointer",fontWeight:600}}>Try a story idea first</summary>
      <textarea aria-label="Ask Antigravity" style={{...field,marginBlock:10}} rows={3} maxLength={6000} value={question} onChange={e=>write(e.target.value)} placeholder="Give me three opening shots for a 25-second stickman race."/>
      <button type="button" style={field} disabled={busy||!question.trim()} onClick={ask}>{busy?"Thinking…":"Ask "+models[engine]}</button>
      <div aria-live="polite" style={{whiteSpace:"pre-wrap",overflowWrap:"anywhere",marginBlock:10}}>{error||answer}</div>
      {answer && <button type="button" style={field} onClick={()=>{draft.set([draft.t,answer].filter(Boolean).join("\n\n"));show("")}}>Append to story idea</button>}
    </details></>}
  </div>
}
