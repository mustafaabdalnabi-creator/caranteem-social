# «كل عام وإنتو بخير 2027 🎆» (white, midnight NYE greeting): festive pop E major 96 BPM, seed 3101 (adapted from music_countdown.py)
# clock ticks + filtered pad under «آخر ثواني», riser into the roll, odometer clicks then big drop + sparkle + pops on 2027 (6B+0.7s),
# full groove with bells for the greeting, hits on all 5 cuts (0,6,12,18,23), bell arpeggio on the end card.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(3101)
sr=44100;BPM=96;B=60/BPM;NB=30;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,6,12,18,23]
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
root=82.41 # E2
prog=[[0,4,7],[-3,0,4],[5,9,12],[7,11,14]]   # E C#m A B
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4];intro=b<6;pre=b==5
    if intro:
        add(tick(),t0,1,.2);add(tick(),t0+B/2,.6,-.2)
        if b%2==0:add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.45)
        add(bass(root*Rt(ch[0]),B*.9),t0,.25)
        continue
    if b%2==0 or b%4==3:add(kick(),t0,.95)
    if b%2==1:add(clap(),t0,.75)
    for h in range(4):add(hat(h==3),t0+h*B/4,.7,(-.3 if h%2 else .3))
    if b%2==0:add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.8)
    add(bass(root*Rt(ch[0]),B*.9),t0,.55)
    mel=[7,11,12,11,7,4,7,12]
    for h in range(2):add(pluck(root*8*Rt(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.06,(.4 if h else -.4))
    if b%4==0:add(bell(root*16*Rt(ch[0]+7),1.0),t0,.5,.3)
for c in cuts:add(impact(.7 if c else .4),c*B,1);add(whoosh(),c*B-.26,1)
add(riser(B*2),4*B,1)
# odometer roll click + big drop at 6B+0.7
for k in range(6):add(tick(),6*B+.2+k*.08,1.2,0)
add(impact(1.2),6*B+.7,1);add(sparkle(2.0),6*B+.7,1)
for d in [.75,.9,1.05,1.3,1.55]:add(pop(),6*B+d,.8,(d-1.1))
add(sparkle(1.4),12*B,.7);add(ding(1318.5),18*B+.35,.6)
add(sparkle(1.2),23*B+.1,.8)
for i,f in enumerate([659.3,830.6,987.8,1318.5]):add(bell(f,1.4),23*B+.4+i*.12,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_newyear2027.wav',sr,(out*32767).astype(np.int16));print('ok',T)
