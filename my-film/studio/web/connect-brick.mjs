import http from 'node:http';
import {protect} from './lib/youtube.mjs';
import {DATA,atomic} from './lib/core.mjs';
import {poll} from './lib/brick-alerts.mjs';
const host='127.0.0.1:49068';
const app=http.createServer(async(req,res)=>{
res.setHeader('Cache-Control','no-store');res.setHeader('Content-Type','text/html');res.setHeader('Content-Security-Policy',"default-src 'none'; frame-ancestors 'none'; form-action 'self'");
if(req.headers.host!==host||req.url!=='/connect')return res.end('Invalid');
if(req.method==='GET')return res.end('<title>Brickmind alerts</title><h2>Brickmind upload alerts</h2><form method="post" autocomplete="off"><label>Discord webhook <input type="password" name="hook" autocomplete="off"></label><button>Connect announcements</button></form>');
if(req.method!=='POST'||req.headers.origin!=='http://'+host)return res.end('Invalid');
try{
let b='';for await(const c of req){b+=c;if(b.length>1024)throw Error()}
let h=new URLSearchParams(b).get('hook');
if(!/^https:\/\/discord\.com\/api\/webhooks\/\d+\/[\w.-]+$/.test(h))throw Error();
let meta=await (await fetch(h,{redirect:'error'})).json();
if(meta.guild_id!=='1586920731915325623'||meta.channel_id!==process.argv[2])return res.end('Wrong channel');
atomic(DATA+'/brick-alert.bin',protect(Buffer.from(h)));await poll();
res.end('Connected Brickmind announcements.');app.close();
}catch{res.end('Check connection') }
});
app.listen(49068,'127.0.0.1');setTimeout(()=>app.close(),900000).unref()
