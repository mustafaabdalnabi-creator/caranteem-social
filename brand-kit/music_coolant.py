# «لون الأنتي فريز» (red, info): cool pop C# minor 112 BPM, seed 2012 (adapted from music_stages.py)
# hits on every cut (beats 0,5,14,25,32,41,47), drip 'pop' on each scene title, breakdown on the twist (اللون مش هو المعيار)
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2012)
sr=44100;BPM=112;B=60/BPM;NB=53;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,5,14,25,32,41,47]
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
def impact(g=1):t=tt(1.2);return (np.sin(2*np.pi*np.cumsum(38+80*np.exp(-t*6))/sr)*np.exp(-t*3)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*12)*.3)*g
def whoosh(d=.45):t=tt(d);return lp(hp(rng.standard_normal(len(t)),450),3500)*np.sin(np.pi*t/d)**2*.25
def riser(d):t=tt(d);x=rng.standard_normal(len(t));return (hp(x,900)*(1-t/d)+hp(x,3500)*(t/d))*(t/d)**2*.3
R=lambda s:2**(s/12)
root=69.30*2 # C#3
major=[[0,3,7],[-4,0,3],[-7,-3,0],[-5,-1,2]]   # C#m A F#m G# (main)
minor=[[0,3,7],[0,3,7],[-4,0,3],[-4,0,3]] # twist breakdown
for b in range(NB-1):
    t0=b*B;tense=cuts[3]<=b<cuts[4];ch=(minor if tense else major)[(b//2)%4]
    if b>=1 and not (tense and b%2):add(kick(),t0,.9)
    if b%2==1:add(clap(),t0,.75)
    for h in range(2):add(hat(h==1),t0+h*B/2,.9,(-.3 if h else .3))
    if b%2==0:add(chord([root*R(x) for x in ch],B*1.9),t0,.85)
    for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
    if not tense and b>=cuts[1]:
        mel=[0,7,4,12,7,4,9,7]
        for h in range(2):add(pluck(root*2*R(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.11,(.4 if h else -.4))
for k,c in enumerate(cuts):
    add(impact(.8 if c else .5),c*B,1);add(whoosh(),c*B-.28,1)
    if k>=1:add(pop(),c*B+.3,1)   # scene title drip
add(riser(B*4),cuts[3]*B-B*4,1)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_coolant.wav',sr,(out*32767).astype(np.int16));print('ok',T)
