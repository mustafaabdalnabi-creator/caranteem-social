# «خطة سيارتك لـ 2027 📅» (red, 1 Jan, doodle calendar): bright pop Ab major 110 BPM, seed 101 (adapted from music_newyear2027.py)
# pencil scribbles on the red-ink circles, page-flip whoosh + hit on all 8 cuts (0,6,11,18,24,30,37,44), stamp thud on the VIN stamp,
# pluck melody over Ab-Fm-Db-Eb, bell arpeggio on the end card.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(101)
sr=44100;BPM=110;B=60/BPM;NB=49;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,6,11,18,24,30,37,44]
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
def scribble(d=.45):
    t=tt(d);x=hp(rng.standard_normal(len(t)),2500);am=(0.5+0.5*np.abs(np.sin(2*np.pi*9*t)))*np.sin(np.pi*t/d)
    return lp(x,7000)*am*.16
def flip(d=.3):t=tt(d);return lp(hp(rng.standard_normal(len(t)),900),6000)*np.exp(-t*14)*np.minimum(1,t/.01)*.35
Rt=lambda s:2**(s/12)
root=103.83 # Ab2
prog=[[0,4,7],[-4,-1,3],[-7,-3,0],[-5,-1,2]]   # Ab Fm Db Eb
mel=[12,11,7,4,7,12,14,12]
for b in range(NB-1):
    t0=b*B;ch=prog[(b//2)%4];intro=b<2
    if b%2==0:add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.6)
    add(bass(root*Rt(ch[0]),B*.9),t0,.5)
    if intro:add(tick(),t0,.8);continue
    add(kick(),t0,.9 if b%2==0 else .6)
    if b%2==1:add(clap(),t0,.7)
    for h in range(2):add(hat(h==1),t0+h*B/2,.6,(-.25 if h else .25))
    for h in range(2):add(pluck(root*4*Rt(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.07,(.35 if h else -.35))
for c in cuts:add(impact(.6 if c else .35),c*B,1);add(flip(),c*B-.05,1)
# scribbles where red ink circles draw (scene start + local delay)
for c,d in [(0,.55),(0,1.5),(6,1.2),(6,1.38),(6,1.56),(6,1.74),(6,1.92),(11,.45),(18,.45),(24,.45),(24,.8),(30,.45),(37,.2),(37,.32),(37,.44),(37,.56),(37,.68),(44,.3)]:
    add(scribble(),c*B+d,1,rng.uniform(-.4,.4))
for c,d in [(11,.8),(11,1.05),(11,1.25),(24,1.5),(24,1.7),(24,1.85),(30,1.0),(30,1.2)]:add(pop(),c*B+d,.5,rng.uniform(-.3,.3))
add(ding(1661.2),18*B+2.3,.5);add(ding(1244.5),11*B+2.0,.4)
add(thump(),37*B+1.75,1.1);add(impact(.8),37*B+1.75,1)
for i,f in enumerate([830.6,1046.5,1244.5,1661.2]):add(bell(f,1.4),44*B+.6+i*.12,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_calendar2027.wav',sr,(out*32767).astype(np.int16));print('ok',T)
