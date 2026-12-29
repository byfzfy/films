import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import {randomUUID} from "node:crypto";
import {spawn} from "node:child_process";
import {fileURLToPath} from "node:url";
import {createInterface} from "node:readline";
export const adapter = fileURLToPath(import.meta.url);
export const exe = path.join(os.homedir(), ".gemini", "bin", "agy.exe");
import {models} from "./engines.mjs";
export function check(id) {
  if(typeof id !== "string" || !Object.hasOwn(models,id)) throw new Error("Choose an available Antigravity model.");
  if(!fs.existsSync(exe)) throw new Error("Antigravity CLI is missing on this PC.");
}
export async function invoke(id,text,edit=false) {
  check(id);
  if (!text?.trim() || (!edit && text.length>6000)) throw new Error("Enter a brief of 1 to 6000 characters.");
  const cwd=edit?process.cwd():fs.mkdtempSync(path.join(os.tmpdir(),"studio-idea-"));
  const file="studio-brief-"+randomUUID()+".md";
  const brief=path.join(cwd,file);
  const env={...process.env};
  for(const k in env) if(/^(ANTHROPIC|CLAUDE|STUDIO|GOOGLE_APPLICATION_CREDENTIALS)|API_KEY|SECRET|PASSWORD|TOKEN/i.test(k)) delete env[k];
  try {
    if(edit) fs.writeFileSync(brief,text,{flag:"wx"});
    const p=edit?"First read "+file+" with your file reader. Complete the film task there with native file tools. No terminal commands, networking, credentials, publishing or changes to the studio itself. Report any required unavailable action by starting your answer with BLOCKED: . Summarize the files actually changed.":"You are an editorial assistant for Brickmind. Respond in plain text only. Do not use tools or access files. No publishing. Request:\n"+text;
    const child=spawn(exe,["--model",id,"--mode",edit?"accept-edits":"plan","--sandbox","--disable-slash-commands","--print-timeout",edit?"25m":"90s","--output-format","stream-json","-p",p],{cwd,env,windowsHide:true,stdio:["ignore","pipe","pipe"],timeout:edit?1550000:105000});
    let result,err="",last=-1,possibleEdit=false;
    const closed=new Promise((resolve,reject)=>{child.once("error",reject);child.once("close",resolve)});
    child.stderr.on("data",x=>{err=(err+x).slice(-2000)});
    createInterface({input:child.stdout}).on("line",line=>{
      let x;try{x=JSON.parse(line)}catch{return}
      if(x.event==="result")result=x.result;
      const s=x.step_update;
      if(s?.tool_name && !/^(read_file|list_dir|list_directory|grep_search|find_by_name|view_file)$/.test(s.tool_name))possibleEdit=true;
      if(edit && s?.state==="DONE" && s.tool_name && last!==s.step_index){
        last=s.step_index;
        console.log(JSON.stringify({type:"assistant",message:{content:[{type:"text",text:models[id]+" · "+s.tool_name}]}}));
      }
    });
    const code=await closed;
    if(code!==0||result?.status!=="SUCCESS"||!result.response?.trim()){
      const problem=[err,result?.status,result?.error?.message,result?.response].join(" ");
      const unavailable=/quota|rate.limit|capacity|model unavailable|resource.exhausted/i.test(problem);
      const blocked=/permission denied|unauthorized|sign.in required|access denied|cancelled|canceled|BLOCKED:/i.test(problem);
      const error=new Error(unavailable?"Model unavailable or out of quota. Choose another model.":"Antigravity returned no usable answer. Check permissions, sign-in and model availability.");
      error.kind=unavailable?"limit":/unauthorized|sign.in required/i.test(problem)?"auth":blocked?"":"down";
      error.retryWriter=!possibleEdit && !blocked && code!==null && (unavailable || !result?.response?.trim());
      throw error;
    }
    return result;
  } finally {
    if(edit)fs.rmSync(brief,{force:true});
    else fs.rmSync(cwd,{recursive:true,force:true});
  }
}
/** one job, one provider. When it is unavailable the step stops and says so: only the person changes the provider (Live Studio, "Provider") */
export async function productionWriter(id,input,run=invoke){
  try{return await run(id,input,true)}
  catch(error){
    if(error.retryWriter)error.message=models[id]+" is unavailable: "+error.message+" Nothing was switched. Choose another provider in Live Studio, or try again later.";
    throw error;
  }
}
if(process.argv[1] && path.resolve(process.argv[1])===adapter){
  let input="";process.stdin.setEncoding("utf8");
  for await(const x of process.stdin)input+=x;
  try{
    const r=await productionWriter(process.argv[2],input);
    if(/^\s*BLOCKED:/i.test(r.response))throw new Error(r.response);
    console.log(JSON.stringify({type:"result",is_error:false,result:r.response,duration_ms:Math.round(r.duration_seconds*1000),num_turns:r.num_turns}));
  }catch(e){console.log(JSON.stringify({type:"result",is_error:true,result:e.message,...(e.kind?{problem:e.kind}:{})}));process.exitCode=1}
}

