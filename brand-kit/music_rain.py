# 16 Dec "rain POV" reel: dark rainy pulse + rain ambience, F minor, 96 BPM, seed 1216 (adapted from music_filters.py)
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1216)
sr=44100;BPM=96;B=60/BPM;T=46*B+0.6;n=int(sr*T);out=np.zeros((n,2))
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
R=lambda s:2**(s/12)
C=87.31 # F2
def sub(f,d):t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,t/.01)*np.exp(-t*3.5)
def tick():t=tt(.03);return hp(rng.standard_normal(len(t)),5000)*np.exp(-t*150)*.3
def kick():t=tt(.25);return np.sin(2*np.pi*np.cumsum(44+80*np.exp(-t*35))/sr)*np.exp(-t*11)*.8
def snare():t=tt(.2);return (hp(rng.standard_normal(len(t)),1500)*.5+np.sin(2*np.pi*190*t)*.4)*np.exp(-t*22)
def impact(g=1):
    t=tt(2.0);boom=np.sin(2*np.pi*np.cumsum(30+70*np.exp(-t*5))/sr)*np.exp(-t*2)
    return (boom+hp(rng.standard_normal(len(t)),150)*np.exp(-t*7)*.35)*g
def whoosh(d=.5):t=tt(d);return lp(hp(rng.standard_normal(len(t)),400),3000)*np.sin(np.pi*t/d)**2*.22
def pad(fs,d):
    t=tt(d);s=sum(np.sin(2*np.pi*f*k*t+k)/k for f in fs for k in (1,2,3))/len(fs)
    return lp(s,900)*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4)*.22
def pluck(f,d=.35):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+5*k))/k for k in range(1,5))*.5
prog=[[0,3,7],[-2,1,5],[-4,0,3],[-5,-1,2]] # Fm Ebm Db C
CUTB=[0,6,11,17,22,27,34,39]; CUTS=[b*B for b in CUTB]
nb=46
for b in range(nb):
    t0=b*B;ch=prog[(b//4)%4]
    add(sub(C*R(ch[0]),B*.9),t0,.7)
    for k in range(4):add(tick(),t0+k*B/4,1,(-.4 if k%2 else .4))
    if b>=6 and not (22<=b<24):add(kick(),t0,.7)
    if b>=11 and b%2==1 and not (22<=b<24):add(snare(),t0,.5)
    if b%4==0:add(pad([C*2*R(x) for x in ch],B*4),t0,1)
    if 11<=b<39:
        mel=[12,19,15,17];add(pluck(C*2*R(ch[0]+mel[b%4])),t0+B/2,.25,(.3 if b%2 else -.3))
for tc in CUTS[1:]:add(whoosh(),tc-.4,1);add(impact(.8),tc,1)
add(impact(1.1),0.02,1)
# rain ambience bed (filtered noise, slow swell) + final chord on end card
rn=lp(hp(rng.standard_normal(n),900),6000)*.05*(1+.3*np.sin(2*np.pi*np.arange(n)/sr*.13))
out[:,0]+=rn;out[:,1]+=np.roll(rn,331)
add(pad([C*2,C*2*R(3),C*2*R(7),C*4],7*B+.6),39*B,1.6)
out=out/np.abs(out).max()*.9;fl=int(.9*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_rain.wav',sr,(out*32767).astype(np.int16));print('ok',T)
