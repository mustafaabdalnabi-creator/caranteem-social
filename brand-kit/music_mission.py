# Mission reel (15 Dec): game-mission C# minor, 122 BPM, seed 1515, i-VI-III-VII with square-wave arpeggio. Hits on cuts, list pops, objective ticks, VIN ticks, stamp, 'mission passed' fanfare.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1515)
sr=44100;BPM=122;B=60/BPM;T=27.157;n=int(sr*T);out=np.zeros((n,2))
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.3);return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*35))/sr)*np.exp(-t*10)
def clap():
    t=tt(.25);x=hp(rng.standard_normal(len(t)),1200);env=np.exp(-t*20)
    for d in (0.01,0.02):env[int(d*sr):]+=np.exp(-(t[int(d*sr):]-d)*60)*.6
    return x*env*.5
def hat(open_=False):t=tt(.18 if open_ else .05);return hp(rng.standard_normal(len(t)),7000)*np.exp(-t*(15 if open_ else 80))*.25
def saw(f,d):
    t=tt(d);s=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8));return s
def chord(fs,d):
    s=sum(saw(f,d)+saw(f*1.004,d) for f in fs)/len(fs);t=tt(d);env=np.minimum(1,t/.02)*np.exp(-t*2.2);return lp(s*env,2500)*.25
def bass(f,d):t=tt(d);s=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t)*np.exp(-t*8);return s*np.exp(-t*3)*.6
def pluck(f,d=.2):t=tt(d);return lp(np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*12),4000)*.6
R=lambda s:2**(s/12)
root=110*R(4) # C# minor
prog=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]] # F C Dm Bb # A F#m D E # Dm Bb F C # Em Am C D # Dm Bb C A (minor, driving)
nb=int(T/B)
for b in range(nb):
    t0=b*B;bar=b//4;ch=prog[bar%4]
    add(kick(),t0,.9 if b>=2 else .5)
    if b%2==1 and b>=4:add(clap(),t0,.8)
    for h in range(4):add(hat(h==2),t0+h*B/4,(.9 if h==2 else .5),(-.3 if h%2 else .3))
    if b%4==0:add(chord([root*2*R(x) for x in ch],B*3.8),t0,.9)
    if b>=4:
        for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
mel=[0,7,12,15,12,7,3,7]
for b in range(4,nb-4):
    ch=prog[(b//4)%4]
    for h in range(2):add(pluck(root*2*R(ch[0]+mel[(2*b+h)%8])),b*B+h*B/2,.10,(.4 if h else -.4))
# whoosh on scene changes
CUTS=[3.443,6.393,9.836,13.279,16.721,20.164,23.115]
def click():t=tt(.12);return (hp(rng.standard_normal(len(t)),900)*np.exp(-t*45)+np.sin(2*np.pi*180*t)*np.exp(-t*30))*.35
def tick():t=tt(.04);return np.sin(2*np.pi*2200*t)*np.exp(-t*120)*.25
def coin(f=988):
    t=tt(.35);a=np.sign(np.sin(2*np.pi*f*t))*(t<.07);b=np.sign(np.sin(2*np.pi*f*1.335*t))*(t>=.07);return lp((a+b)*np.exp(-t*7),5000)*.25
def bell():t=tt(.8);return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1975*t))*np.exp(-t*5)*.2
add(coin(740),0.0,1)                                     # mission banner
for i in range(4):add(click(),3.443+0.5+i*B,1,(-.3 if i%2 else .3))   # list pops
for tc in (6.393,9.836,13.279):add(coin(),tc+1.6,1.3)    # objective ticks
for i in range(17):add(tick(),16.721+0.7+i*0.06,1,(-.3 if i%2 else .3))
add(click(),16.721+2.0,1.6);add(coin(1175),16.721+2.1,1.2)  # stamp
for k,f in enumerate([523,659,784,1047]):add(coin(f),20.164+k*0.1,1.1)   # mission passed fanfare
add(bell(),20.164+0.45,1.2);add(bell(),23.115+0.9,.8)
def hit():t=tt(.6);return (np.sin(2*np.pi*np.cumsum(40+90*np.exp(-t*25))/sr)*np.exp(-t*6)+hp(rng.standard_normal(len(t)),2000)*np.exp(-t*18)*.3)*.7
for tc in CUTS:add(hit(),tc,.8)
for tc in CUTS:
    t=tt(.4);w=hp(rng.standard_normal(len(t)),500)*np.sin(np.pi*t/.4)**2*.25;add(w,tc-.25,1)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_mission.wav',sr,(out*32767).astype(np.int16));print('ok')
