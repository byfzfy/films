import fs from 'node:fs';
import {DATA,get,set,atomic} from './core.mjs';
import {read} from './sync.mjs';
import {unprotectHook} from './youtube.mjs';
const channel='UCUZsM4cevb6W_Af0fj54ilw', file=DATA+'/brick-alert.bin';
let busy=false;
export async function poll() {
 if(busy||process.env.STUDIO_WEB_DATA||get('yt_channel')?.id!==channel||!fs.existsSync(file))return;
 busy=true;
 try {
 const list=await read('/youtube/v3/playlistItems?part=contentDetails&maxResults=50&playlistId=UU'+channel.slice(2));
 const ids=list.items.map(i=>i.contentDetails.videoId);
 if(!ids.length)throw Error();
 const info=await read('/youtube/v3/videos?part=snippet,status&id='+ids.join(','));
 const videos=info.items.filter(v=>v.snippet.channelId===channel&&v.status.privacyStatus==='public'&&v.status.uploadStatus==='processed'&&v.snippet.liveBroadcastContent==='none'&&/^[\w-]{11}$/.test(v.id));
 const key='brick.uploads.v1',old=get(key);
 if(!old&&!videos.length)throw Error();
 const sent=new Set(old||videos.map(v=>v.id));
 for(const v of videos.reverse()){
 if(sent.has(v.id))continue;
 if(Date.parse(v.snippet.publishedAt)>Date.now()-7*86400000){
 const hook=unprotectHook(fs.readFileSync(file)).toString();
 if(!/^https:\/\/discord\.com\/api\/webhooks\/\d+\/[\w.-]+$/.test(hook))throw Error();
 const r=await fetch(hook+'?wait=true',{method:'POST',redirect:'error',headers:{'Content-Type':'application/json'},body:JSON.stringify({username:'Brickmind • YouTube',allowed_mentions:{parse:[]},content:'🎬 **New on Brickmind**\nhttps://www.youtube.com/watch?v='+v.id}),signal:AbortSignal.timeout(15000)});
 if(!r.ok)throw Error();
 }
 sent.add(v.id);set(key,[...sent]);
 }
 set(key,[...sent]);set('brick.alert.status',{at:Date.now(),ok:true,count:sent.size});
 }catch{set('brick.alert.status',{at:Date.now(),ok:false})}finally{busy=false}
}
export function startAlerts(){if(!process.env.STUDIO_WEB_DATA){setTimeout(poll,20000).unref();setInterval(poll,300000).unref()}}
