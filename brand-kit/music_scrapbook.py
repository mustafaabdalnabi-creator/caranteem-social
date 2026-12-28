# «كارانتيم 2026… بسكراب بوك 📒» (white, scrapbook recap): warm lo-fi pop F major 96 BPM, seed 2912 (adapted from music_resolutions.py)
# page-flip paper swoosh + hit on every cut (beats 0,5,10,15,20,25,32,37), counter ticks on the 3 number pages, pops on stickers,
# taps on the 12 governorate tags, pencil scribble on the 3 notes, VIN clicks + stamp thump, soft bells on the thank-you card
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2912)
sr=44100;BPM=96;B=60/BPM;NB=43;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,5,10,15,20,25,32,37]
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
def flipsnd():t=tt(.38);x=rng.standard_normal(len(t));x=lp(hp(x,700),5000)*(0.6+0.4*np.abs(np.sin(2*np.pi*22*t)));return x*np.sin(np.pi*t/.38)**1.5*.32
def tick():t=tt(.025);return hp(rng.standard_normal(len(t)),4000)*np.exp(-t*200)*.25
def keys(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*2.2)*np.minimum(1,t/.01)
Rt=lambda s:2**(s/12)
root=87.31 # F2
prog=[[0,4,7],[9,12,16],[5,9,12],[7,11,14]]   # F Dm Bb C (I-vi-IV-V)
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4]
    hook=b<cuts[1];end=b>=cuts[7];pre=b in (30,31)
    if not pre:
        if b%2==0:add(kick(),t0,.6 if hook else .85)
        if b%2==1 and not hook:add(clap(),t0,.55)
        for h in range(2 if hook or end else 4):add(hat(h==3),t0+h*B/(2 if hook or end else 4),.55,(-.3 if h%2 else .3))
    if b%2==0:
        for i,x in enumerate(ch):add(keys(root*4*Rt(x),B*2),t0+i*.03,.10,(i-1)*.3)
        add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.55)
    add(bass(root*Rt(ch[0]),B*.9),t0,.6 if not pre else .3)
    if not hook:
        mel=[12,7,9,4,7,12,11,7]
        for h in range(2):add(pluck(root*8*Rt(ch[0]+mel[(2*b+h)%8]-12)),t0+h*B/2,.06,(.4 if h else -.4))
for c in cuts:add(impact(.6 if c else .45),c*B,1);add(flipsnd(),c*B-.12,1.1,.3)
add(riser(B*2),30*B,.7)
for c in [5,10,15]:
    for k in range(22):add(tick(),c*B+.5+k*.05,.9,(k%2-.5)*.4)
    add(pop(),c*B+.1,.7);add(pop(),c*B+1.3,.6)
for s0 in [.6,.8,1.0]:add(pop(),s0,.6,(s0-.8))
add(bell(1396.9),1.6,.7)
for i in range(12):add(click(),20*B+.35+i*.07,1,(i%3-1)*.4)
add(pop(),20*B+1.4,.7)
for d in [.6,1.7,2.8]:add(pop(),25*B+d,.7);add(scribble(.35),25*B+d+.15,.8,.2)
for i in range(17):add(click(),32*B+.55+i*.04,.9,(i/8-1)*.5)
add(pop(),32*B+.9,.6);add(pop(),32*B+1.05,.6);add(thump(),32*B+1.6,1);add(ding(),32*B+1.62,.7)
for i,f in enumerate([698.5,880,1046.5,1396.9]):add(bell(f,1.4),37*B+.5+i*.14,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_scrapbook.wav',sr,(out*32767).astype(np.int16));print('ok',T)
