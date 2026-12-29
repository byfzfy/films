import {useState} from "react";
import {api,useData,useApp} from "../kit.jsx";
import {Btn} from "../ui.jsx";
import {Panel,Loading} from "./parts.jsx";
import "./channel-page.css";

const shelves=[
 ["Real Friends | Animated Shorts",/friend|rival|picked him last/i],
 ["Trait Battles | Who Survives?",/discipline|mindset|only one|quicksand|talent vs|motivation/i],
 ["What If Stories | Animated Films",/what if|every time you lie|what happens if/i]
];
const tasks=["Check the banner crop on phone, desktop and TV.","Use descriptive link names and remove inactive destinations.","Check that the logo watermark is readable over the footage.","Review translated descriptions for languages your audience speaks."];
const title=v=>v.title.split("#")[0].trim();
function Watch({v}){return <a href={"https://youtu.be/"+v.id} target="_blank" rel="noreferrer">{title(v)}</a>}
function Copy({text}){return <Btn size="s" kind="quiet" disabled={!text} do={()=>navigator.clipboard.writeText(text)} ok="Copied">Copy</Btn>}
export function ChannelPage(){
 const [data,load,e,update]=useData("channel-plan",["channel-plan","youtube","again"]);
 const [changes,change]=useState({}),[sort,order]=useState("subs"),[busy,wait]=useState(false);
 const {say}=useApp();
 if(!data)return <Loading e={e} again={load}/>;
 const {videos,terms,start,end}=data,d={...data.draft,...changes},dirty=Object.keys(changes).length>0;
 const put=(k,v)=>change(x=>({...x,[k]:v}));
 const save=async()=>{wait(true);try{const draft=await api("channel-plan",d);update(x=>({...x,draft}));change({});say("Saved in StudioCraft")}finally{wait(false)}};
 const measured=videos.filter(v=>v.views>0&&v.subs!=null),rate=v=>v.subs*1000/v.views;
 const ranked=sort==="subs"?measured:measured.filter(v=>v.views>=1000).sort((a,b)=>rate(b)-rate(a));
 const chosen=videos.find(v=>v.id===d.trailer);
 const words=d.keywords.split(",").map(t=>t.trim().toLowerCase()).filter(Boolean);
 const field=(name,k,max,rows)=><div className="cp-edit"><div className="u-row"><label className="u-grow" htmlFor={"cp-"+k}><b>{name}</b></label><small>{d[k].length}/{max}</small><Copy text={d[k]}/></div>
 <textarea id={"cp-"+k} rows={rows} value={d[k]} maxLength={max} onChange={e=>put(k,e.target.value)}/></div>;
 return <div className="pg-stack cp-plan">
 <div className="cp-save u-row u-wrap"><div className="u-grow"><b>{dirty?"Unsaved changes":"Local channel plan"}</b><div className="u-small u-2">Saving here leaves YouTube unchanged.</div></div>
 <Btn kind="main" disabled={!dirty||busy} do={save}>Save plan</Btn></div>
 <fieldset disabled={busy} className="pg-stack">
 <Panel t="Pick a channel trailer" sub={end?start+" to "+end+" · "+measured.length+" of "+videos.length+" public uploads have reported views and subscriber data.":"Waiting for daily YouTube reports."}>
 <div className="u-row u-wrap">{[["subs","Subscribers gained"],["rate","Per 1,000 views"]].map(([k,label])=><Btn size="s" key={k} kind={sort===k?"main":"quiet"} aria-pressed={sort===k} onClick={()=>order(k)}>{label}</Btn>)}</div>
 <p className="u-small u-2">{sort==="subs"?"Which videos brought in the most subscribers?":"At least 1,000 reported views to reduce small-sample swings."} These are video results. Trailer performance is unknown.</p>
 {ranked.slice(0,3).map((v,i)=><div key={v.id} className="cp-video">
 <div><small>{i+1} · {v.short?"Short":"Video"}</small><br/><Watch v={v}/><div className="u-small u-2">{v.views.toLocaleString()} views · {v.subs} subscribers · {rate(v).toFixed(2)} per 1,000</div></div>
 <Btn size="s" kind={chosen===v?"main":"quiet"} aria-pressed={chosen===v} onClick={()=>put("trailer",chosen===v?"":v.id)}>{chosen===v?"Selected":"Choose"}</Btn></div>)}
 {!ranked.length&&<p>No videos qualify for this view yet.</p>}
 {chosen?<div className="u-row u-wrap"><b>Planned trailer</b><Watch v={chosen}/><Copy text={"https://youtu.be/"+chosen.id}/></div>:d.trailer?<p>Your pick is no longer public. Choose a replacement.</p>:null}
 </Panel>
 <Panel t="Channel identity" sub="Editable suggestions for Brickmind. Check the actual crop in YouTube Studio.">
 <div className="cp-banner"><small>BRICKMIND</small><strong>{d.banner}</strong></div>
 {field("Banner line","banner",90,2)}{field("Channel description","about",1000,7)}
 <p className="u-small u-2">{d.about.slice(0,20).toLowerCase().includes("brickmind")?"Brickmind appears in the opening 20 characters.":"Consider naming Brickmind in the opening 20 characters."} {new Set(words.filter(w=>d.about.toLowerCase().includes(w))).size} distinct keywords appear in the description. Keep the wording natural.</p>
 {field("Channel keywords","keywords",500,4)}
 <p className="u-small u-2">Separate from upload tags. {terms.length?"Topic matches from YouTube search, "+terms[0].a+" to "+terms[0].b+". Select a term to add it.":"No matching search terms reported yet."}</p>
 <div className="u-row u-wrap">{terms.map(x=>{const has=words.includes(x.name.toLowerCase()),next=[d.keywords.trim(),x.name].filter(Boolean).join(", ");return <Btn key={x.name} size="s" kind="quiet" disabled={has||next.length>500} onClick={()=>put("keywords",next)}>{has?"✓ ":"+ "}{x.name} · {x.views} views</Btn>})}</div>
 </Panel>
 <Panel t="Suggested Home sections" sub="Playlist ideas in display order. Videos matched by title, ranked by subscribers gained.">
 {shelves.map(([name,match])=>{const list=videos.filter(v=>match.test(v.title));return <div className="cp-shelf" key={name}><div className="u-row"><b className="u-grow">{name}</b><Copy text={name}/></div>
 {list.length?<details><summary>{list.length} matching uploads</summary>{list.map(v=><div key={v.id}><Watch v={v}/></div>)}</details>:<small>No matching public uploads yet.</small>}</div>})}
 </Panel>
 <Panel t="Final checks" end={<small>{d.checks.split("1").length-1} / 4</small>}>
 {tasks.map((text,i)=><label className="cp-task" key={i}><input type="checkbox" checked={d.checks[i]==="1"} onChange={e=>put("checks",d.checks.slice(0,i)+(e.target.checked?"1":"0")+d.checks.slice(i+1))}/>{text}</label>)}
 <div className="u-row u-wrap">{data.id&&<a target="_blank" rel="noreferrer" href={"https://www.youtube.com/channel/"+data.id}>View channel ↗</a>}<a href="https://studio.youtube.com/" target="_blank" rel="noreferrer">YouTube Studio ↗</a><a href="https://blog.kdcc.social/your-youtube-channel-page-is-costing-you-views/" rel="noreferrer" target="_blank">KDCC guide ↗</a></div>
 </Panel>
 </fieldset></div>
}
