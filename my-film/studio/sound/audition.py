"""Sound auditions: make candidates (file, part, speed, low-pass) and let Gemini judge them blind before they go into a film. Example list from the long video fallup.
  D:/studio/venvs/audio/Scripts/python -X utf8 -I studio/sound/audition.py     then  ASK="They are candidate sound effects for A THICK ROPE UNDER LOAD. Not metal, not a hinge." node studio/tools/listen.mjs out.json 1 strain-*.wav
File names lie: "creak" was a squeaky toy, "belt" was jingling keys, two listeners complained about both. Winners are in studio/knowledge/SOUND_WINNERS.md"""
import sys,os,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfiltfilt
L="D:/studio/assets/sfx/"; O="D:/studio/fallup/cand/"; os.makedirs(O,exist_ok=True); SR=48000
def mk(n,f,skip=0,ln=1.2,rate=1,lp=0,hp=0,rep=1,gap=.4):
    y,_=librosa.load(L+f,sr=SR); y=y[int(skip*SR):int((skip+ln)*SR)]
    m=int(len(y)/rate); y=np.interp(np.arange(m)*rate,np.arange(len(y)),y)
    if lp: y=sosfiltfilt(butter(2,lp,"lowpass",fs=SR,output="sos"),y)
    if hp: y=sosfiltfilt(butter(2,hp,"highpass",fs=SR,output="sos"),y)
    y*=.25/max(1e-6,np.sqrt(np.max(np.convolve(y**2,np.ones(4800)/4800,"same")))); y[-960:]*=np.linspace(1,0,960)
    y=np.tanh(np.concatenate([np.concatenate([y,np.zeros(int(gap*SR))]) for _ in range(rep)])); sf.write(f"{O}{n}.wav",y,SR)
mk("strain-a","rubberduck/door-02.ogg",0,1.6,.55,1800,rep=2); mk("strain-b","rubberduck/door-01.ogg",0,1.6,.5,1500,rep=2); mk("strain-c","kenney/creak-02.ogg",0,.8,.38,1600,rep=2); mk("strain-d","kenney/leather-handle.ogg",0,.3,.35,2200,rep=3); mk("strain-e","kenney/cloth-belt.ogg",0,.8,.5,1500,rep=2); mk("strain-f","youtube/sail-flapping-series.mp3",17,1.4,.7,2500,rep=2); mk("strain-g","kenney/creak-01.ogg",0,.7,.35,1400,rep=2)
mk("slip-a","youtube/cotton-rip.mp3",.5,1.0,.8,3500,rep=2); mk("slip-b","youtube/sheet-woosh-thin.mp3",.5,.9,.8,4000,rep=2); mk("slip-c","youtube/sheet-rip-thin-series.mp3",.3,.9,.7,3000,rep=2); mk("slip-d","kenney/leather-handle-02.ogg",0,.3,.4,2500,rep=3); mk("slip-e","kenney/cloth-move-01.ogg",0,.7,.7,3500,rep=3); mk("slip-f","youtube/rock-scraping-on-boulder.mp3",.7,.8,1.2,3500,250,rep=2); mk("slip-g","kenney/cloth-move-03.ogg",0,.5,.6,3000,rep=3)
mk("snap-a","kenney/cloth-belt.ogg",0,.8,.6,2500,rep=2); mk("snap-b","kenney/leather-drop.ogg",0,.4,.6,rep=3); mk("snap-c","rubberduck/hit-04.ogg",0,.5,.7,rep=3); mk("snap-d","rubberduck/body-hit-01.ogg",0,.7,.7,rep=3); mk("snap-e","pixabay/wave-cape-cloth-in-wind.mp3",0,1.2,.9,rep=2)
mk("room-a","youtube/ambient-hum-pitched.mp3",5,6,1,300); mk("room-b","youtube/soft-wind.mp3",8,6,1,350); mk("room-c","youtube/outside-night.mp3",10,6,1,900); mk("room-d","youtube/gas-lamp-flickering.mp3",3,6,.6,500); mk("room-e","youtube/fire.mp3",30,6,.5,400)
mk("splat-a","rubberduck/splash-01.ogg",0,.7,.7,rep=3); mk("splat-b","rubberduck/splash-02.ogg",0,.6,.8,rep=3); mk("splat-c","youtube/water-splash-on-cement-series.mp3",0,1.2,1,rep=2); mk("splat-d","rubberduck/footstep-wet-03.ogg",0,.4,.6,rep=3)
mk("crash-a","youtube/rocks-on-concrete-series.mp3",0,2.0,.9,rep=1); mk("crash-b","pixabay/falling-pebbles-rocks-boulders.mp3",.1,2.5,1,rep=1); mk("crash-c","rubberduck/wood-break-03.ogg",0,.5,.6,rep=2); mk("crash-d","rubberduck/breaking-01.ogg",0,1.1,.7,rep=2); mk("crash-e","rubberduck/falling-04.ogg",0,1.5,.8,rep=2)
