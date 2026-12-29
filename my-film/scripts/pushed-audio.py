"""Run from my-film with D:/studio/venvs/audio/Scripts/python.exe -I scripts/pushed-audio.py"""
from pathlib import Path
import numpy as np, soundfile as sf, scipy.signal as sig, subprocess, json
out=Path("public/pushed")
vo=Path("D:/studio/voice/pushed")
if not (vo/"takes.json").exists():
    subprocess.run(["tools/piper/venv/Scripts/python.exe","-I","studio/tools/kokoro_cast.py",str(out/"cast.json"),str(vo),"--takes","1"],check=True)
sr=48000
mix=np.zeros((23*sr,2))
def read(path,rate=1):
    a,r=sf.read(path,always_2d=True)
    return sig.resample(a.mean(axis=1),round(len(a)*sr/r/rate))
def put(a,t,pan=0):
    i=round(t*sr); n=min(len(a),len(mix)-i)
    mix[i:i+n]+=a[:n,None]*np.sqrt([1-pan,1+pan])
def fx(name,t,gain,rate=1,pan=0):
    p=Path("D:/studio/assets/sfx/kenney-impact")/(name+".ogg") if name.startswith("impact-") else Path("public/fx")/(name+".wav")
    a=read(p,rate); put(a*gain/np.max(abs(a)),t,pan)
for i,t in enumerate([0,.24,.48,.71,.93,1.1,4.77,5.12,5.49,5.84,6.18,6.56,11.42,11.84,12.14,17.31,17.63,17.93,18.24,18.53,18.83,19.09,19.34,19.56,19.79,20.01]):
    fx('snow'+str(i%4),t,.081 if t<19 else .136,.94+.05*(i%4),(-1)**i*.22)
for args in [('move1',0,.22),('hit',.11,.2,1.27),('move3',1.36,.2,.69,-.3),('heart',2.99,.21),('snow1',3.59,.48,.48,-.25),('puff',3.72,.25,.7),('crowd-small',3.7,.23,.8,.1),('crowd-small',3.8,.17,.72,-.3),('snow3',6.74,.14,.5),('heart',7.95,.24),('stone2',8.58,.3),('impact-glass-heavy-000',8.6,.25,.77),('hit',8.62,.3,.71),('impact-glass-medium-003',8.71,.17,.62,-.35),('stone1',8.8,.19,.53),('splash0',8.91,.38,.58),('splash1',9.07,.3,.72,.31),('bubble1',9.34,.1),('heart',11.23,.17),('stone2',15.4,.27),('impact-glass-heavy-000',15.4,.2,.77),('impact-glass-medium-003',15.51,.11,.62,-.35),('catch1',16.96,.18,.81),('move1',17.06,.16),('swell',18.95,.12),('crowd',20.17,.26),('crowd-small',21.21,.23,1.09,-.34),('hit',20.26,.25,1.28)]:
    fx(*args)
lines=[]
voice=np.zeros_like(mix)
for l,stop in zip(json.loads((out/"cast.json").read_text()),[1.78,3.53,6.82,8.43,11.95,13.84,15.26,17.45,20.21,22]):
    t=l['start']; a=read(vo/(l['id']+'_t0.wav'))
    ii=np.where(abs(a)>.007)[0]; a=a[max(0,ii[0]-1100):ii[-1]+2000]
    if len(a)>(stop-t)*sr:
        speed=len(a)/(stop-t)/sr
        print(l['id'],'speed',speed)
        b=subprocess.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','atempo='+str(speed),'-f','f32le','-'],input=a.astype('f').tobytes())
        a=np.frombuffer(b,'f').astype(float)
    a[:180]*=np.linspace(0,1,180); a[-600:]*=np.linspace(1,0,600)
    a=.8*np.tanh(a*.206/np.sqrt(np.mean(a*a)))
    i=round(t*sr); j=i+len(a)
    voice[i:j]+=a[:,None]
    mix[i:j]*=.47
    mix[i-2400:i]*=np.linspace(1,.47,2400)[:,None]
    mix[j:j+4800]*=np.linspace(.47,1,4800)[:,None]
    lines.append(dict(start=t,end=round(j/sr,3),text=l['text']))
(out/"lines.json").write_text(json.dumps(lines,indent=2))
mix+=voice
mix[-19200:]*=np.linspace(1,0,19200)[:,None]
mix*=.85/np.max(abs(mix))
sf.write(out/"mix.wav",mix,sr)
print(lines)
