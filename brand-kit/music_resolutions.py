# «قرارات 2027… بتصمد لأسبوع؟» (red, new-year resolutions): bouncy pop B major 104 BPM, seed 2812 (adapted from music_hottake.py)
# hits on every cut (beats 0,7,19,24,29,33,38,43), pencil scribble when each human resolution is written (7,11,15 +0.25s),
# record scratch + sad "wah-wah" on each cross-out (9,13,17), drums drop then riser into the twist (19), bell + ding on the
# 3 car-resolution ticks, VIN clicks + stamp thump on scene 4c, festive bells on the end card
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2812)
sr=44100;BPM=104;B=60/BPM;NB=49;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,7,19,24,29,33,38,43]
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.32);return np.sin(2*np.pi*np.cumsum(48+120*np.exp(-t*32))/sr)*np.exp(-t*9)
def clap():t=tt(.2);x=hp(rng.standard_normal(len(t)),1200);env=np.exp(-t*25)+.6*np.exp(-np.maximum(t-.012,0)*30)*(t>.012);return x*env*.4
def hat(o=False):t=tt(.14 if o else .04);return hp(rng.standard_normal(len(t)),8000)*np.exp(-t*(18 if o else 90))*.18
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,7))
def pad(fs,d):s=sum(saw(f,d)+saw(f*1.005,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.1)*np.exp(-t*.9),2000)*.17
def bass(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*3)*.6
def pluck(f,d=.28):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+5*k))/k for k in range(1,5))
def bell(f,d=.9):t=tt(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)+.25*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*4)*.22
def ding():t=tt(.8);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*5)/(i+1) for i,f in enumerate([987.8,1479.98,1975.5]))*.25
def pop():t=tt(.12);return np.sin(2*np.pi*np.cumsum(500+900*np.exp(-t*40))/sr)*np.exp(-t*30)*.5
def click():t=tt(.03);return hp(rng.standard_normal(len(t)),3000)*np.exp(-t*160)*.35
def scribble(d=.45):t=tt(d);x=hp(rng.standard_normal(len(t)),2500)*(0.5+0.5*np.abs(np.sin(2*np.pi*9*t)));return lp(x,7000)*np.minimum(1,t/.03)*np.exp(-t*2)*.22
def scratch():t=tt(.32);f=900+700*np.sin(2*np.pi*3.2*t);x=np.sin(2*np.pi*np.cumsum(f)/sr)*hp(rng.standard_normal(len(t)),600)*.6;return x*np.exp(-t*5)*.35
def sadhorn(f0):t=tt(.6);f=f0*np.exp(-t*.35);ph=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(k*ph)/k for k in range(1,6));return lp(x*(0.6+0.4*np.sin(2*np.pi*5*t)),1400)*np.minimum(1,t/.04)*np.exp(-t*2.5)*.22
def thump():t=tt(.5);return np.sin(2*np.pi*np.cumsum(55+90*np.exp(-t*20))/sr)*np.exp(-t*9)*.9
def impact(g=1):t=tt(1.1);return (np.sin(2*np.pi*np.cumsum(40+80*np.exp(-t*6))/sr)*np.exp(-t*3.2)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*12)*.3)*g
def whoosh(d=.45):t=tt(d);return lp(hp(rng.standard_normal(len(t)),450),3500)*np.sin(np.pi*t/d)**2*.25
def riser(d):t=tt(d);x=rng.standard_normal(len(t));return (hp(x,900)*(1-t/d)+hp(x,3500)*(t/d))*(t/d)**2*.3
Rt=lambda s:2**(s/12)
root=123.47 # B2
prog=[[0,4,7],[7,11,14],[9,12,16],[5,9,12]]   # B F# G#m E (I-V-vi-IV)
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4]
    hook=b<cuts[1];pre=17<=b<19;end=b>=cuts[7]
    if not pre:
        if b%2==0 or (not hook and b%4==3):add(kick(),t0,.95 if not hook else .7)
        if b%2==1 and not hook:add(clap(),t0,.75)
        k=2 if hook else 4
        for h in range(k):add(hat(h==3),t0+h*B/k,.7,(-.3 if h%2 else .3))
    if b%2==0:add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.8)
    add(bass(root/2*Rt(ch[0])*2,B*.9),t0,.55 if not pre else .3)
    if b>=cuts[2] or 7<=b<17:
        mel=[11,7,4,7,12,11,7,4]
        for h in range(2):add(pluck(root*4*Rt(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.07,(.4 if h else -.4))
for c in cuts:add(impact(.75 if c else .5),c*B,1);add(whoosh(),c*B-.28,1)
for i,b in enumerate([7,11,15]):
    add(scribble(),b*B+.25,1,.2)
    add(scratch(),(b+2)*B,1);add(sadhorn(311.1-i*18),(b+2)*B+.15,1)
add(riser(B*2),17*B,.9)
# car resolutions: stickers pop, tick = bell + ding
for c,stk,tk in [(24,[.5,.7,.9],1.6),(29,[.45,.65],1.35)]:
    for s in stk:add(pop(),c*B+s,.8,(.3 if s>.6 else -.3))
    add(bell(987.8),c*B+tk,1);add(ding(),c*B+tk,.8)
for i in range(17):add(click(),33*B+.5+i*.05,.9,(i/8-1)*.5)
add(thump(),33*B+1.6,1);add(bell(987.8),33*B+1.9,1);add(ding(),33*B+1.9,.8)
for s in [.35,.9,1.15]:add(pop(),38*B+s,.7)
for i,f in enumerate([987.8,1244.5,1479.98,1975.5]):add(bell(f,1.2),43*B+.5+i*.12,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_resolutions.wav',sr,(out*32767).astype(np.int16));print('ok',T)
