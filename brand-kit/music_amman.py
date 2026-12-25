# «قلّي إنك بتسوق بعمّان… بدون ما تقلّي» (red, meme format): bouncy pop Eb major 110 BPM, seed 2612 (adapted from music_gift.py)
# hits on every cut (beats 0,5,12,19,26,33,40,48), slide-whistle on the hill roll-back, boings on the bumps, sizzle on the hot brake, car horn on the green light, pops on the chips
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2612)
sr=44100;BPM=110;B=60/BPM;NB=53;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,5,12,19,26,33,40,48]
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

def boing():t=tt(.35);f=180+260*np.exp(-t*9)+30*np.sin(2*np.pi*14*t);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*7)*.35
def slide(d=.9):t=tt(d);f=1400*np.exp(-t*1.6);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,t/.05)*np.exp(-t*1.5)*.18
def sizzle(d=2.2):t=tt(d);return hp(rng.standard_normal(len(t)),4000)*(0.5+0.5*np.sin(2*np.pi*9*t))*np.minimum(1,t/.4)*np.exp(-np.maximum(0,t-d+.5)*6)*.09
def horn(d=.55):t=tt(d);x=np.sign(np.sin(2*np.pi*415*t))+np.sign(np.sin(2*np.pi*523*t));return lp(x,2600)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)*.16
R=lambda s:2**(s/12)
root=155.56 # Eb3
major=[[0,4,7],[-3,0,4],[-7,-3,0],[-5,-1,2]]   # Eb Cm Ab Bb
minor=[[-3,0,4],[-7,-3,0],[-3,0,4],[-5,-1,2]] # (unused tense bar)
for b in range(NB-1):
    t0=b*B;tense=False;ch=(minor if tense else major)[(b//2)%4]
    if b>=1:add(kick(),t0,.9)
    if b%2==1:add(clap(),t0,.75)
    for h in range(2):add(hat(h==1),t0+h*B/2,.9,(-.3 if h else .3))
    if b%4==3:add(hat(True),t0+B*.75,.8)
    if b%2==0:add(chord([root*R(x) for x in ch],B*1.9),t0,.85)
    for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
    if not tense and b>=cuts[1]:
        mel=[0,7,4,9,12,9,7,4]
        for h in range(2):add(pluck(root*2*R(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.11,(.4 if h else -.4))
for k,c in enumerate(cuts):
    add(impact(.8 if c else .5),c*B,1);add(whoosh(),c*B-.28,1)
    if 1<=k<=4:add(ding(),c*B+0.05,.7)          # situation number badge
add(pop(),cuts[0]*B+1.0,1.1)                     # «بدون ما تقلّي» card
add(slide(),cuts[1]*B+1.0,1);add(pop(),cuts[1]*B+1.3,.8)   # roll-back + 🙏
t2=cuts[2]*B
for j in range(7):add(boing(),t2+0.5*j+0.02,.9,(.3 if j%2 else -.3))   # bounce on each bump
add(sizzle(),cuts[3]*B+0.9,1)                    # hot front brake
add(horn(.22),cuts[4]*B+1.5,1);add(horn(.55),cuts[4]*B+1.78,1)        # بيييب!
for j in range(3):add(pop(),cuts[5]*B+j*0.3,1)    # chips
add(buzz(),cuts[5]*B+1.0,.8);add(impact(.6),cuts[5]*B+1.3,1)
for j in range(5):add(whoosh(.3),cuts[6]*B+0.3+[0,.08,.9,.98,1.06][j],.6)
add(ding(),cuts[6]*B+2.2,.9)
add(riser(B*4),cuts[7]*B-B*4,.8)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_amman.wav',sr,(out*32767).astype(np.int16));print('ok',T)
