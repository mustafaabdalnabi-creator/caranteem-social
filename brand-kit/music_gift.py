# «هدية راس السنة» (red, festive): pop F major 112 BPM, seed 2312 (adapted from music_flags.py)
# hits on every cut (beats 0,7,13,20,27,33,40,48), sleigh-bell 16ths, scratch on the ❌ strike, ding+confetti pop when the box opens, chime on each gift card
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2312)
sr=44100;BPM=112;B=60/BPM;NB=54;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,7,13,20,27,33,40,48]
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
root=87.31*2 # F3
major=[[0,4,7],[-3,0,4],[-7,-3,0],[-5,-1,2]]   # F Dm Bb C
minor=[[-3,0,4],[-7,-3,0],[-3,0,4],[-5,-1,2]] # Am F Am G (red halves)
for b in range(NB-1):
    t0=b*B;tense=(cuts[1]<=b<cuts[1]+3);ch=(minor if tense else major)[(b//2)%4]
    if b>=1:add(kick(),t0,.9)
    if b%2==1:add(clap(),t0,.75)
    for h in range(2):add(hat(h==1),t0+h*B/2,.9,(-.3 if h else .3))
    for q in range(4):add(bell(),t0+q*B/4,(.5 if q%2 else .8)*(b>=cuts[2]),.2)
    if b%2==0:add(chord([root*R(x) for x in ch],B*1.9),t0,.85)
    for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
    if not tense and b>=cuts[1]:
        mel=[0,7,4,9,12,9,7,4]
        for h in range(2):add(pluck(root*2*R(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.11,(.4 if h else -.4))
for k,c in enumerate(cuts):
    add(impact(.8 if c else .5),c*B,1);add(whoosh(),c*B-.28,1)
    if 2<=k<=5:add(ding(),c*B+0.05,.8)   # gift card number
add(scratch(),cuts[1]*B+1.1,1);add(scratch(),cuts[1]*B+1.25,.8)   # ❌ strike
add(pop(),cuts[1]*B+1.95,1.2);add(ding(),cuts[1]*B+2.0,1)         # box opens + confetti
add(riser(B*4),cuts[6]*B-B*4,1)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_gift.wav',sr,(out*32767).astype(np.int16));print('ok',T)
