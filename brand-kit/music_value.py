# «قيمة كارانتيم» brand film (black): cinematic pulse G# minor 92 BPM, seed 2713 (adapted from music_hottake.py / music_zoom.py)
# cuts at beats 0,5,9,13,18,24,31,36 (impact + whoosh), 17 VIN ticks, stamp thud on «مطابق», counter ticks, a swish per map route, glass shimmer, big hit on «مطابقة.» and logo
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2713)
sr=44100;BPM=92;B=60/BPM;NB=42;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,5,9,13,18,24,31,36]
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.45);return np.sin(2*np.pi*np.cumsum(40+120*np.exp(-t*28))/sr)*np.exp(-t*7)
def snare():t=tt(.3);return hp(rng.standard_normal(len(t)),1200)*np.exp(-t*14)*.4+np.sin(2*np.pi*180*t)*np.exp(-t*25)*.3
def hat():t=tt(.04);return hp(rng.standard_normal(len(t)),8000)*np.exp(-t*90)*.18
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9))
def pad(fs,d):s=sum(saw(f,d)+saw(f*1.007,d)+saw(f*0.995,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.3+0.01),1300)*.16
def sub(f,d):t=tt(d);return np.sin(2*np.pi*f*t)*np.exp(-t*1.5)*.75
def pulse(f,d):t=tt(d);return lp(saw(f,d),900)*np.exp(-t*9)*.22
def tick():t=tt(.05);return hp(rng.standard_normal(len(t)),3000)*np.exp(-t*120)*.45+np.sin(2*np.pi*2600*t)*np.exp(-t*90)*.25
def thud():t=tt(.8);return (np.sin(2*np.pi*np.cumsum(55+60*np.exp(-t*20))/sr)*np.exp(-t*6)+lp(rng.standard_normal(len(t)),900)*np.exp(-t*18)*.5)
def impact(g=1):t=tt(1.6);return (np.sin(2*np.pi*np.cumsum(34+85*np.exp(-t*6))/sr)*np.exp(-t*2.5)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*10)*.3)*g
def whoosh(d=.5):t=tt(d);return lp(hp(rng.standard_normal(len(t)),450),3500)*np.sin(np.pi*t/d)**2*.25
def swish():t=tt(.18);return hp(rng.standard_normal(len(t)),2500)*np.sin(np.pi*t/.18)**2*.12
def shimmer(d):t=tt(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*2)/(i+2) for i,f in enumerate([1661,2489,3322,4978]))*.12*np.minimum(1,t/.05)
def riser(d):t=tt(d);x=rng.standard_normal(len(t));return (hp(x,900)*(1-t/d)+hp(x,3500)*(t/d))*(t/d)**2*.3
R=lambda s:2**(s/12)
root=207.65 # G#3
prog=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]]   # G#m E B F#
for b in range(NB-1):
    t0=b*B;ch=prog[(b//4)%4]
    if b%4==0:add(pad([root*R(x) for x in ch],B*4.05),t0,.9)
    sec=next(k for k in range(len(cuts)) if b>=cuts[k] and (k==len(cuts)-1 or b<cuts[k+1]))
    full=sec in (1,2,4,5,6)
    if b>=cuts[1]:
        add(kick(),t0,.9)
        if b%2==1:add(snare(),t0,.6 if full else .35)
        for h in range(4 if full else 2):add(hat(),t0+h*B/(4 if full else 2),.7,(-.3 if h%2 else .3))
    add(sub(root/2*R(ch[0]),B*.95),t0,.55)
    for h in range(2):add(pulse(root*R(ch[0]+(12 if h else 0)),B/2*.9),t0+h*B/2,.8,(.3 if h else -.3))
for c in cuts:add(impact(.85 if c else .6),c*B,1);add(whoosh(),c*B-.3,1)
for i in range(17):add(tick(),cuts[1]*B+0.3+i*1.3/17,1)              # VIN boxes filling
add(thud(),cuts[3]*B+1.5,1.3)                                          # «مطابق» stamp
for i in range(10):add(tick(),cuts[4]*B+0.15+i*0.13,.7)                # counters
for i in range(11):add(swish(),cuts[5]*B+0.9+i*0.13,1,(-.4 if i%2 else .4))   # map routes
add(impact(.5),cuts[5]*B+2.6,1)                                        # delivery pill
add(shimmer(2.5),cuts[6]*B+0.3,1)                                      # glass
add(riser(B*3-0.12),cuts[7]*B-B*3,.6);add(kick(),cuts[7]*B,1.2);add(snare(),cuts[7]*B,.8)
add(impact(1.2),cuts[7]*B+1.1,1);add(thud(),cuts[7]*B+1.0,1)           # «مطابقة.»
add(shimmer(2.0),cuts[7]*B+1.9,1)                                      # logo
out=out/np.abs(out).max()*.9
fl=int(1.5*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_value.wav',sr,(out*32767).astype(np.int16));print('ok',T)
