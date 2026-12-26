# «رأي غير شعبي 🌶️» (black, unpopular-opinion format): dark trap-pop Eb minor 104 BPM, seed 2712 (adapted from music_zoom.py)
# hits on every cut (beats 0,5,13,21,29,37,43), sizzle on each chili pop, two pops on the vote buttons (beat +2), ding + impact on each «الحقيقة» card (beat +4)
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2712)
sr=44100;BPM=104;B=60/BPM;NB=50;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,5,13,21,29,37,43]
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.35);return np.sin(2*np.pi*np.cumsum(42+110*np.exp(-t*30))/sr)*np.exp(-t*8)
def snare():t=tt(.22);return hp(rng.standard_normal(len(t)),1500)*np.exp(-t*20)*.45+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.3
def hat(o=False):t=tt(.14 if o else .04);return hp(rng.standard_normal(len(t)),8000)*np.exp(-t*(18 if o else 90))*.2
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8))
def pad(fs,d):s=sum(saw(f,d)+saw(f*1.006,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.15)*np.exp(-t*.8),1500)*.2
def sub(f,d):t=tt(d);return np.sin(2*np.pi*f*t)*np.exp(-t*2.2)*.7
def pluck(f,d=.3):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(10+4*k))/k for k in range(1,5))
def pop():t=tt(.12);return np.sin(2*np.pi*np.cumsum(450+900*np.exp(-t*40))/sr)*np.exp(-t*30)*.5
def ding():t=tt(.8);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*5)/(i+1) for i,f in enumerate([932.3,1396.9,1864.7]))*.25
def sizzle(d=.5):t=tt(d);x=hp(rng.standard_normal(len(t)),4000)*(0.6+0.4*np.sign(np.sin(2*np.pi*37*t)));return x*np.exp(-t*5)*.18
def impact(g=1):t=tt(1.2);return (np.sin(2*np.pi*np.cumsum(36+80*np.exp(-t*6))/sr)*np.exp(-t*3)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*12)*.3)*g
def whoosh(d=.45):t=tt(d);return lp(hp(rng.standard_normal(len(t)),450),3500)*np.sin(np.pi*t/d)**2*.25
def riser(d):t=tt(d);x=rng.standard_normal(len(t));return (hp(x,900)*(1-t/d)+hp(x,3500)*(t/d))*(t/d)**2*.3
R=lambda s:2**(s/12)
root=155.56 # Eb3
prog=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]]   # Ebm Cb Gb Db
takes=cuts[1:5]
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4];sus=any(r+2<=b<r+4 for r in takes)   # voting moment: drop drums
    if b>=1 and not sus and b%2==0:add(kick(),t0,.95)
    if b>=1 and not sus and b%4==3:add(kick(),t0+B/2,.6)
    if b%2==1 and not sus:add(snare(),t0,.7)
    for h in range(4 if b>=cuts[1] and not sus else 2):add(hat(h==3),t0+h*B/(4 if b>=cuts[1] and not sus else 2),.7,(-.3 if h%2 else .3))
    if b%2==0:add(pad([root*R(x) for x in ch],B*2.1),t0,.8)
    add(sub(root/2*R(ch[0]),B*.95),t0,.6 if not sus else .35)
    if b>=cuts[1] and not sus:
        mel=[7,3,0,3,10,7,3,7]
        for h in range(2):add(pluck(root*2*R(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.09,(.4 if h else -.4))
for c in cuts:add(impact(.8 if c else .5),c*B,1);add(whoosh(),c*B-.28,1)
add(sizzle(.9),0.25,1)
for r in takes:
    add(sizzle(),r*B+.05,1)                       # chili pops on the meter
    add(pop(),r*B+2*B,.9,.3);add(pop(),r*B+2*B+.12,.8,-.3)   # vote buttons
    add(ding(),r*B+4*B,.9);add(impact(.45),r*B+4*B,1)        # «الحقيقة» card
add(riser(B*4),cuts[6]*B-B*4,.8)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_hottake.wav',sr,(out*32767).astype(np.int16));print('ok',T)
