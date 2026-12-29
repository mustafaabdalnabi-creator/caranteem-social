# «عدّ تنازلي لـ 2027 ⏳» (red, NYE countdown): festive pop A major 116 BPM, seed 3012 (adapted from music_resolutions.py)
# hits on all 11 cuts (beats 0,8,10,16,18,24,26,32,36,42,46), clock ticks under the hook, big low "count" hit + whoosh on each
# number slam (8,16,24) plus a ding when each check's product lands, drums drop + riser before «0», confetti pop + sparkle burst
# on 2027 (32 +0.45s), stamp thump on «مطابق برقم الشاصي» (36 +1.6s), festive bells on the end card
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(3012)
sr=44100;BPM=116;B=60/BPM;NB=52;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,8,10,16,18,24,26,32,36,42,46]
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.32);return np.sin(2*np.pi*np.cumsum(50+120*np.exp(-t*32))/sr)*np.exp(-t*9)
def clap():t=tt(.2);x=hp(rng.standard_normal(len(t)),1200);env=np.exp(-t*25)+.6*np.exp(-np.maximum(t-.012,0)*30)*(t>.012);return x*env*.4
def hat(o=False):t=tt(.14 if o else .04);return hp(rng.standard_normal(len(t)),8000)*np.exp(-t*(18 if o else 90))*.18
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,7))
def pad(fs,d):s=sum(saw(f,d)+saw(f*1.006,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.08)*np.exp(-t*.9),2200)*.16
def bass(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*3)*.6
def pluck(f,d=.26):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+5*k))/k for k in range(1,5))
def bell(f,d=.9):t=tt(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)+.25*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*4)*.22
def ding(f=1760):t=tt(.8);return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*5)/(i+1) for i,m in enumerate([1,1.5,2]))*.22
def tick():t=tt(.04);return hp(rng.standard_normal(len(t)),2500)*np.exp(-t*140)*.35+np.sin(2*np.pi*2400*t)*np.exp(-t*120)*.15
def pop():t=tt(.12);return np.sin(2*np.pi*np.cumsum(500+900*np.exp(-t*40))/sr)*np.exp(-t*30)*.5
def sparkle(d=1.6):
    s=np.zeros(int(sr*d))
    for k in range(40):
        st=int(rng.uniform(0,d*.8)*sr);f=rng.uniform(2000,5000);t=tt(.15);x=np.sin(2*np.pi*f*t)*np.exp(-t*30)*.08
        e=min(len(s),st+len(x));s[st:e]+=x[:e-st]
    return s
def thump():t=tt(.5);return np.sin(2*np.pi*np.cumsum(55+90*np.exp(-t*20))/sr)*np.exp(-t*9)*.9
def impact(g=1):t=tt(1.1);return (np.sin(2*np.pi*np.cumsum(38+85*np.exp(-t*6))/sr)*np.exp(-t*3.2)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*12)*.3)*g
def whoosh(d=.4):t=tt(d);return lp(hp(rng.standard_normal(len(t)),450),3500)*np.sin(np.pi*t/d)**2*.25
def riser(d):t=tt(d);x=rng.standard_normal(len(t));return (hp(x,900)*(1-t/d)+hp(x,3500)*(t/d))*(t/d)**2*.3
Rt=lambda s:2**(s/12)
root=110.0 # A2
prog=[[0,4,7],[9,12,16],[5,9,12],[7,11,14]]   # A F#m D E (I-vi-IV-V)
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4]
    hook=b<cuts[1];pre=30<=b<32;end=b>=cuts[10]
    if hook:add(tick(),t0,1,.2);add(tick(),t0+B/2,.6,-.2)
    if not pre:
        if b%2==0 or (not hook and b%4==3):add(kick(),t0,.95 if not hook else .6)
        if b%2==1 and not hook:add(clap(),t0,.75)
        k=2 if hook else 4
        for h in range(k):add(hat(h==3),t0+h*B/k,.7,(-.3 if h%2 else .3))
    if b%2==0:add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.8)
    add(bass(root*Rt(ch[0]),B*.9),t0,.55 if not pre else .3)
    if not hook and not pre:
        mel=[7,4,0,4,9,7,4,12]
        for h in range(2):add(pluck(root*4*Rt(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.07,(.4 if h else -.4))
for c in cuts:add(impact(.75 if c else .5),c*B,1);add(whoosh(),c*B-.26,1)
for c in [8,16,24]:add(impact(1.0),c*B,.6);add(bell(440*Rt([0,4,7][[8,16,24].index(c)])),c*B,.7)
for c in [10,18,26]:add(pop(),c*B+.3,.8,-.3);add(ding(1760),c*B+.5,.7,.3)
add(riser(B*2),30*B,1)
add(pop(),32*B+.45,1);add(pop(),32*B+.5,.8,.4);add(pop(),32*B+.55,.8,-.4);add(sparkle(),32*B+.45,1)
for s in [.25,.5,.65]:add(pop(),36*B+s,.7,(s-.45))
add(thump(),36*B+1.6,1)
add(sparkle(1.2),46*B+.1,.8)
for i,f in enumerate([880,1108.7,1318.5,1760]):add(bell(f,1.2),46*B+.4+i*.12,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_countdown.wav',sr,(out*32767).astype(np.int16));print('ok',T)
