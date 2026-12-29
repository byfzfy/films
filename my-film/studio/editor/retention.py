"""Offline diagnostics on a finished master. No uploads or edits to the original."""
import json, sys, subprocess, tempfile, re, difflib
from pathlib import Path
import numpy as np

def runs(mask):
    edges=np.diff(np.r_[0,mask,0].astype(int))
    return zip(np.flatnonzero(edges==1),np.flatnonzero(edges==-1))

def activity(samples):
    from faster_whisper.vad import get_vad_model
    model=get_vad_model()
    x=np.pad(samples,(0,(-len(samples))%512))
    return model(x).reshape(-1)

def analyze(frames,samples,prob,lines,short,level):
    duration=len(samples)/16000
    dim=(frames.mean(1)<10)
    motion=np.r_[0,np.abs(np.diff(frames.astype('int16'),axis=0)).mean(1)]
    count=min(len(frames),len(samples)//4000)
    if count<2: raise ValueError("Incomplete picture or audio")
    db=10*np.log10(1e-10+np.mean(samples[:4000*count].reshape(-1,4000)**2,axis=1))
    speech=np.zeros(count,bool)
    active=np.flatnonzero(prob>.4)*.032
    speech[np.minimum((4*active).astype(int),count-1)]=True
    protected=speech.copy()
    for l in lines: protected[max(0,int(l['t']*4)-1):int(4*(l['t']+l['d']))+2]=True
    notes=[]; cuts=[]
    def add(t,kind,msg):
        notes.append(dict(t=round(float(t),2),kind=kind,text=msg))
    onset=round(float(active[0]),2) if len(active) else None
    if onset is not None and onset>(1.4 if short else 3):
        add(0,'Opening',f'First detected speech at {onset:g}s. Check that the first picture explains the conflict before then.')
    if dim[:3].all() or motion[1:min(count,8)].mean()<1.1:
        add(0,'Opening','Dark or nearly still start. Try opening on the first visible action.')
    if lines:
        first=' '.join(l['text'] for l in lines if l['t']<6)
        if re.search(r'\b(welcome back|in this video|today we|before we start|hey guys)\b',first,re.I):
            add(0,'Opening','Move the greeting behind the first consequence or cut it.')
        for i,l in enumerate(lines):
            words=re.findall(r"\w+",l['text'].lower())
            if len(words)<5: continue
            for p in lines[max(i-8,0):i]:
                if difflib.SequenceMatcher(None,words,re.findall(r"\w+",p['text'].lower())).ratio()>=.81:
                    add(l['t'],'Repeat',f"Similar wording at {p['t']:.1f}s. Keep this line only if the meaning changes.")
                    break
    # Never suggest removing low-motion dialogue, intentional musical sections or the ending.
    calm=(motion[:count]<1.6)&(~protected)&(db<-36)
    for i,j in runs(calm):
        if (j-i)<(6 if short else 12) or j/4>duration-3:continue
        a=round(i/4+.5,2); b=round(j/4-.5,2)
        add(i/4,'Pause',f'{(j-i)/4:g}s of quiet, nearly still footage. Check the shorter preview against the original.')
        if len(cuts)<8 and sum(y-x for x,y in cuts)+b-a<duration*.15:cuts.append([a,b])
    for i,j in runs(~protected):
        if (j-i)/4>=(3 if short else 8) and i>0 and j<count and not calm[i:j].all():
            add(i/4,'Pacing',f'{(j-i)/4:g}s without detected speech. Keep if action or music carries the story.')
    # Compare moving one-second sequences, ignoring adjacent samples and blank frames.
    last={}; previous=-20
    for i in range(0,count-4,4):
        if motion[i:i+4].mean()<2:continue
        key=frames[i:i+4,::32].tobytes()
        if key in last and i-last[key]>12 and i-previous>24:
            add(i/4,'Repeat',f'This second matches footage at {last[key]/4:g}s. Check for an accidental replay.')
            previous=i
        last[key]=i
    # Compare typical speech windows to nearby non-speech. This is not stem separation.
    if speech.sum()>=4:
        normal=np.median(db[speech])
        for i,j in runs(speech):
            if j-i>=3 and np.median(db[i:j])<normal-9:
                add(i/4,'Voice','Much quieter than the typical spoken passage. Check on phone speakers.')
        for i,j in runs(~protected):
            if i and j<count and j-i>=6 and np.median(db[i:j])>normal+3:
                add(i/4,'Mix','This break is louder than typical speech. Check the music or effect into the next line.')
    if level is not None and (level < -18 or level > -11):
        add(0,'Mix',f'Integrated loudness is {level} LUFS. Check volume against another upload.')
    notes.sort(key=lambda n:n['t'])
    return dict(seconds=round(duration,2),first=onset,level=level,opening=next((x['text'] for x in lines),None),
                notes=notes,cuts=cuts,script=bool(lines))

def main():
    req=json.load(sys.stdin)
    with tempfile.TemporaryDirectory() as tmp:
        audio=Path(tmp)/'audio.f32'
        cmd=[req['ff'],'-hide_banner','-nostats','-threads','3','-i',req['path'],'-map','0:v:0','-vf','fps=4,scale=96:54:flags=area,format=gray','-f','rawvideo','pipe:1','-map','0:a:0','-af','ebur128=framelog=verbose','-ac','1','-ar','16000','-f','f32le',str(audio)]
        r=subprocess.run(cmd,capture_output=True,check=True)
        frames=np.frombuffer(r.stdout,np.uint8).reshape(-1,96*54)
        audio=np.fromfile(audio,np.float32)
        if abs(len(frames)/4-req['seconds'])>1 or abs(len(audio)/16000-req['seconds'])>1: raise ValueError('Incomplete decode')
        levels=re.findall(rb'I:\s+(-?[\d.]+) LUFS',r.stderr)
        print(json.dumps(analyze(frames,audio,activity(audio),req['lines'],req['short'],float(levels[-1]) if levels else None)))
if __name__=='__main__':main()
