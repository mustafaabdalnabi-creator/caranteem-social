import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1112)
sr=44100;BPM=116;B=60/BPM;T=28.53;n=int(sr*T);out=np.zeros((n,2))
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.3);return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*35))/sr)*np.exp(-t*10)
def clap():
    t=tt(.25);x=hp(rng.standard_normal(len(t)),1200);env=np.exp(-t*20)
    for d in (0.01,0.02):env[int(d*sr):]+=np.exp(-(t[int(d*sr):]-d)*60)*.6
    return x*env*.5
def hat(open_=False):t=tt(.18 if open_ else .05);return hp(rng.standard_normal(len(t)),7000)*np.exp(-t*(15 if open_ else 80))*.25
def saw(f,d):
    t=tt(d);s=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8));return s
def chord(fs,d):
    s=sum(saw(f,d)+saw(f*1.004,d) for f in fs)/len(fs);t=tt(d);env=np.minimum(1,t/.02)*np.exp(-t*2.2);return lp(s*env,2500)*.25
def bass(f,d):t=tt(d);s=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t)*np.exp(-t*8);return s*np.exp(-t*3)*.6
def pluck(f,d=.3):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(10+4*k))/k for k in range(1,5))
R=lambda s:2**(s/12)
root=110*R(-5) # E
prog=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]] # Em C G D
nb=int(T/B)
for b in range(nb):
    t0=b*B;bar=b//4;ch=prog[bar%4]
    if b>=2:add(kick(),t0,.9)
    if b%2==1 and b>=4:add(clap(),t0,.8)
    for h in range(2):add(hat(h==1),t0+h*B/2,.9,(-.3 if h else .3))
    if b%4==0:add(chord([root*2*R(x) for x in ch],B*3.8),t0,.9)
    if b>=4:
        for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
mel=[7,3,0,3,10,7,12,10]
for b in range(8,nb-4):
    ch=prog[(b//4)%4]
    for h in range(2):add(pluck(root*4*R(ch[0]+mel[(2*b+h)%8]-ch[0]+0)),b*B+h*B/2,.12,(.4 if h else -.4))
# whoosh on scene changes
ST=[6,12,19,26,33,40,46]
CUTS=[x*B for x in ST]
for tc in CUTS:
    t=tt(.4);w=hp(rng.standard_normal(len(t)),500)*np.sin(np.pi*t/.4)**2*.25;add(w,tc-.25,1)
def ping(f,d=.7):t=tt(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*3*t)*np.exp(-t*6))*np.exp(-t*5)*.35
def hit():t=tt(.5);return (np.sin(2*np.pi*np.cumsum(42+90*np.exp(-t*25))/sr)*np.exp(-t*7))*.7
for tc in CUTS:add(hit(),tc,.8)
for k in range(4):add(ping(root*4*R([0,3,7,12][k])),0.3+k*0.26,.6,(-.3+.2*k))
for tc in CUTS[1:7]:add(ping(root*8),tc+0.02,.5)
def tick(f):t=tt(.06);return np.sin(2*np.pi*f*t)*np.exp(-t*90)*.5
for c in CUTS[1:5]:
    for k in range(8):add(tick(2400 if k%2==0 else 1800),c+k*B/2,.7,(.2 if k%2 else -.2))
    add(ping(root*4*R(7)),c+4*B,.7)
# ignition: starter crank + engine rev under the needle sweep (3D version)
t=tt(2.4);f=38+30*np.clip((t-.25)/.8,0,1)-20*np.clip((t-1.1)/1.0,0,1)
rum=np.sin(2*np.pi*np.cumsum(f)/sr)*(0.6+0.4*np.sin(2*np.pi*np.cumsum(f/2)/sr))
rum+=lp(rng.standard_normal(len(t)),300)*.5
env=np.minimum(1,t/.15)*np.exp(-np.clip(t-1.3,0,None)*2.2)
crank=np.where(t<.3,np.sign(np.sin(2*np.pi*9*t))*.25,0)*lp(rng.standard_normal(len(t)),900)
add(lp(rum*env,500)*.9+crank,0.25,.9)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_dash_quiz.wav',sr,(out*32767).astype(np.int16));print('ok')
