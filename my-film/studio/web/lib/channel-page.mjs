import {q,one,get,set,Bad,tell} from "./core.mjs";
const limits={banner:90,about:1000,keywords:500,trailer:11,checks:8};
const initial={
 banner:"Stickman battles. Impossible choices.",
 about:"Brickmind makes stickman animations about the choices you make under pressure. When the floor gives way, do you jump or stop to think?\n\nWatch talent vs discipline in Trait Battles, meet the friend who comes back for you in our animated Shorts, or follow a single impossible rule through a whole life in What If Stories.",
 keywords:"Brickmind, Brick Mind, stickman animation, stickman battles, trait battles, talent vs discipline, animated stories, friendship stories, what if stories, animated shorts",
 trailer:"",checks:"0000"
};
function key(){return "channel-plan:"+(get("yt_channel")?.id||"local")}
export function savePlan(value){
 const clean={};
 for(const [field,max] of Object.entries(limits)){
   const v=value?.[field];
   if(typeof v!=="string"||v.length>max)throw new Bad("Check the length of "+field);
   clean[field]=v;
 }
 if(!/^[01]{4}$/.test(clean.checks)||!/^([\w-]{11})?$/.test(clean.trailer))throw new Bad("Invalid selection");
 set(key(),clean);tell("channel-plan",{});return clean;
}
export function plan(){
 const end=one("select max(day) b from yt_days where video in (select id from yt_videos where privacy='public' and not gone)")?.b;
 const start=end?one("select date(?, '-27 days') a",end).a:null;
 const videos=q("select v.id,v.title,v.short,sum(d.views) views,sum(d.subs) subs from yt_videos v left join yt_days d on d.video=v.id and d.day between ? and ? where v.privacy='public' and not v.gone group by v.id order by subs desc,views desc,v.title",start,end||null);
 const search=q("select name,views,a,b from yt_shares where dim='search' and scope='@channel' and span='28d' and b=(select max(b) from yt_shares where dim='search' and scope='@channel' and span='28d') and views>0 order by views desc");
 const terms=search.filter(x=>/brick ?mind|stick ?(man|figure)|quicksand|discipline|friendship|motivation|obsession|talent vs|what if/i.test(x.name)).slice(0,8);
 return {id:get("yt_channel")?.id, draft:get(key(),initial),videos,start,end,terms};
}
