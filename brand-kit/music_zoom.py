# «زووم إن: شو هاي القطعة؟» (black, zoom-in guess quiz): dark pop C minor 108 BPM, seed 2412 (adapted from music_gift.py)
# hits on every cut (beats 0,4,13,22,31,40,45), clock ticks on the 3-2-1 countdown, reverse-swell + whoosh on each zoom-out reveal, ding on each answer card; no sleigh bells
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2412)
sr=44100;BPM=108;B=60/BPM;NB=51;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,4,13,22,31,40,45]
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.3);return np.sin(2*np.pi*np.cumsum(46+105*np.exp(-t*32))/sr)*np.exp(-t*10)
def clap():
    t=tt(.25);x=hp(rng.standard_normal(len(t)),1100);env=np.exp(-t*22)
    for d in (0.012,0.024):env[int(d*sr):]+=np.exp(-(t[int(d*sr):]-d)*60)*.6
    return x*env*.5
def hat(o=False):t=tt(.16 if o else .045);return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*(16 if o else 85))*.22
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8))
def chord(fs,d):s=sum(saw(f,d)+saw(f*1.005,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.02)*np.exp(-t*2),2300)*.24
def bass(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8))*np.exp(-t*3)*.6
def pluck(f,d=.28):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(11+4*k))/k for k in range(1,5))
def pop():t=tt(.12);return np.sin(2*np.pi*np.cumsum(500+900*np.exp(-t*40))/sr)*np.exp(-t*30)*.5
def buzz():t=tt(.35);x=np.sign(np.sin(2*np.pi*110*t))+np.sign(np.sin(2*np.pi*116*t));return lp(x,1800)*np.exp(-t*6)*.18
def ding():t=tt(.8);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*5)/(i+1) for i,f in enumerate([1046.5,1568,2093]))*.25
def bell():
    t=tt(.09);x=sum(np.sin(2*np.pi*f*t) for f in (5200,6900,8300))+hp(rng.standard_normal(len(t)),6000)*.6;return x*np.exp(-t*55)*.06
def scratch():t=tt(.3);return hp(rng.standard_normal(len(t)),1500)*np.sin(2*np.pi*(8+30*t)*t)**2*np.exp(-t*6)*.3
def impact(g=1):t=tt(1.2);return (np.sin(2*np.pi*np.cumsum(38+80*np.exp(-t*6))/sr)*np.exp(-t*3)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*12)*.3)*g
def whoosh(d=.45):t=tt(d);return lp(hp(rng.standard_normal(len(t)),450),3500)*np.sin(np.pi*t/d)**2*.25
def riser(d):t=tt(d);x=rng.standard_normal(len(t));return (hp(x,900)*(1-t/d)+hp(x,3500)*(t/d))*(t/d)**2*.3
R=lambda s:2**(s/12)
def tick():t=tt(.05);return hp(rng.standard_normal(len(t)),3000)*np.exp(-t*120)*.5+np.sin(2*np.pi*2400*t)*np.exp(-t*90)*.3
def swell(d):t=tt(d);x=hp(rng.standard_normal(len(t)),700);return lp(x,2500)*(t/d)**3*.35
root=130.81 # C3
prog=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]]   # Cm Ab Eb Bb
rounds=cuts[1:5]
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4];inq=any(r<=b<r+5 for r in rounds)   # guessing part: sparser, suspense
    if b>=1 and (not inq or b%2==0):add(kick(),t0,.9 if not inq else .6)
    if b%2==1 and not inq:add(clap(),t0,.7)
    for h in range(2):add(hat(h==1),t0+h*B/2,.8 if not inq else .45,(-.3 if h else .3))
    if b%2==0:add(chord([root*R(x) for x in ch],B*1.9),t0,.8 if not inq else .5)
    for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7 if not inq else .45)
    if not inq and b>=cuts[1]:
        mel=[0,3,7,10,12,10,7,3]
        for h in range(2):add(pluck(root*2*R(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.1,(.4 if h else -.4))
for k,c in enumerate(cuts):
    add(impact(.8 if c else .5),c*B,1);add(whoosh(),c*B-.28,1)
for r in rounds:
    for x in (2,3.1,4.2):add(tick(),r*B+x*B,1.2)          # 3-2-1 bubble
    rev=r*B+B*5.2
    add(swell(.6),rev-.6,1);add(whoosh(.6),rev-.05,1.3);add(impact(.6),rev+.02,1)   # zoom-out reveal
    add(ding(),rev+.35,.9)                                 # answer card
add(riser(B*4),cuts[6]*B-B*4,.8)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_zoom.wav',sr,(out*32767).astype(np.int16));print('ok',T)
