# «تاركينها بـ 2026 🗑️ / ماخدينها معنا لـ 2027 ✅» (black, "leaving in 2026" year-end trend): moody-to-festive pop
# Bb minor -> Db major lift, 102 BPM, seed 3112 (adapted from music_countdown.py). Hits on all 11 cuts (beats 0,6,10,14,18,22,25,29,34,38,42),
# stamp thump at +0.95s and paper crumple + bin clang at +1.65s on each of the 4 habits, filtered/half-time verse in 2026,
# riser into the flip, confetti pop + sparkle on 2027 (22 +0.3s), full drums + major progression for the 2027 half,
# stamp thumps on «مطابق برقم الشاصي» (25 +1.3, 34 +1.3), dings when products land, bells on the end card.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(3112)
sr=44100;BPM=102;B=60/BPM;NB=48;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,6,10,14,18,22,25,29,34,38,42]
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
def crumple(d=.35):
    s=np.zeros(int(sr*d))
    for k in range(26):
        st=int(rng.uniform(0,d*.85)*sr);t=tt(.03);x=hp(rng.standard_normal(len(t)),1800)*np.exp(-t*120)*rng.uniform(.1,.3)
        e=min(len(s),st+len(x));s[st:e]+=x[:e-st]
    return s
def clang():t=tt(.7);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*7)/(i+1) for i,f in enumerate([310,467,733,1102]))*.25+np.pad(thump(),(0,len(t)-int(sr*.5)))*.4
root=116.54 # Bb2
minor=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]]   # Bbm Gb Db Ab
major=[[3,7,10],[-2,2,5],[-4,0,3],[3,7,10]]  # Db Ab Gb Db (lift for 2027)
for b in range(NB-1):
    t0=b*B;half=b>=22;ch=(major if half else minor)[(b//2)%4]
    hook=b<cuts[1];pre=20<=b<22;end=b>=cuts[10]
    if not pre:
        if half:
            if b%2==0 or b%4==3:add(kick(),t0,.95)
            if b%2==1:add(clap(),t0,.75)
            for h in range(4):add(hat(h==3),t0+h*B/4,.7,(-.3 if h%2 else .3))
        else:
            if b%2==0:add(kick(),t0,.55 if hook else .8)
            if b%4==2 and not hook:add(clap(),t0,.55)
            for h in range(2):add(hat(),t0+h*B/2,.5,(-.3 if h%2 else .3))
    if b%2==0:
        pd=pad([root*2*Rt(x) for x in ch],B*2.1)
        if not half:pd=lp(pd,900)
        add(pd,t0,.8)
    add(bass(root*Rt(ch[0]),B*.9),t0,.55 if not pre else .3)
    if half and not end:
        mel=[7,10,12,10,7,3,5,7]
        for h in range(2):add(pluck(root*4*Rt(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.07,(.4 if h else -.4))
for c in cuts:add(impact(.75 if c else .5),c*B,1);add(whoosh(),c*B-.26,1)
for c in [6,10,14,18]:add(thump(),c*B+.95,.8);add(crumple(),c*B+1.6,1,.2);add(clang(),c*B+2.05,.8,-.1)
add(riser(B*2),20*B,1)
add(pop(),22*B+.3,1);add(pop(),22*B+.35,.8,.4);add(pop(),22*B+.4,.8,-.4);add(sparkle(),22*B+.3,1)
add(thump(),25*B+1.3,1);add(thump(),34*B+1.3,1)
for c,ds in [(29,[.2,.45,.6]),(34,[.35,.5])]:
    for d in ds:add(pop(),c*B+d,.6,(d-.4));add(ding(1396.9),c*B+d+.05,.4,(.4-d))
add(sparkle(1.2),42*B+.1,.8)
for i,f in enumerate([554.4,698.5,830.6,1108.7]):add(bell(f,1.2),42*B+.4+i*.12,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_leaving2026.wav',sr,(out*32767).astype(np.int16));print('ok',T)
