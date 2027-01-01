# «كانون الثاني = شهر الباكج 🛢️» (black, 3D glass, 2 Jan 2027): dark premium pop G minor -> Bb major lift 104 BPM, seed 201,
# hits on all 10 cuts (beats 0,6,13,16,19,22,25,28,31,38), glass clinks as the 3 package items land, a low hit + glass shimmer
# on each of the 6 brand cards, riser into the grid, stamp thump on «مطابق برقم الشاصي» (31 +1.6s), soft bells on the end card
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(201)
sr=44100;BPM=104;B=60/BPM;NB=44;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,6,13,16,19,22,25,28,31,38]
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
root=98.0 # G2
progA=[[0,3,7],[8,12,15],[3,7,10],[10,14,17]]   # Gm Eb Bb F
progB=[[3,7,10],[10,14,17],[0,3,7],[8,12,15]]   # Bb F Gm Eb (lift for the grid/end)
def glass(f=2093):t=tt(1.0);return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(4+2*i))/(i+1) for i,m in enumerate([1,2.32,4.25]))*.18
for b in range(NB-1):
    t0=b*B;ch=(progB if b>=31 else progA)[(b//2)%4]
    hook=b<cuts[1];pre=29<=b<31;end=b>=cuts[9]
    if not pre:
        if (not hook and b%2==0) or (hook and b%4==0):add(kick(),t0,.9 if not hook else .55)
        if b%2==1 and not hook:add(clap(),t0,.7)
        k=2 if (hook or end) else 4
        for h in range(k):add(hat(h==3),t0+h*B/k,.6,(-.3 if h%2 else .3))
    if b%2==0:add(pad([root*2*Rt(x) for x in ch],B*2.1),t0,.9)
    add(bass(root*Rt(ch[0]),B*.9),t0,.6 if not pre else .3)
    if not hook and not pre:
        mel=[7,3,0,3,10,7,3,12]
        for h in range(2):add(pluck(root*4*Rt(ch[0]+mel[(2*b+h)%8])),t0+h*B/2,.06,(.4 if h else -.4))
for c in cuts:add(impact(.75 if c else .5),c*B,1);add(whoosh(),c*B-.26,1)
for i in range(3):add(glass([1568,1976,2349][i]),6*B+.25+i*.35,.9,(i-1)*.3)
add(pop(),6*B+1.5,.6)
for j,c in enumerate([13,16,19,22,25,28]):add(impact(1.0),c*B,.5);add(glass(1568*Rt([0,3,5,7,10,12][j])),c*B+.35,.8,(.3 if j%2 else -.3))
add(riser(B*2),29*B,1)
for i in range(6):add(glass(2349*Rt(i%3*2)),31*B+i*.09,.35,(i%3-1)*.4)
add(thump(),31*B+1.6,1)
add(sparkle(1.2),38*B+.1,.7)
for i,f in enumerate([932.3,1174.7,1396.9,1864.7]):add(bell(f,1.2),38*B+.4+i*.12,.7,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_packages2027.wav',sr,(out*32767).astype(np.int16));print('ok',T)
