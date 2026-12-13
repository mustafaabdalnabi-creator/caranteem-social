# Car messages reel (14 Dec): dark thriller pulse, F# minor, 100 BPM, seed 1414.
# Hits on cuts, phone buzz + notification ping on every message card, stamp on "— سيارتك", whooshes on products.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1414)
sr=44100;BPM=100;B=60/BPM;NB=47;T=NB*B+0.6;n=int(sr*T);out=np.zeros(n)
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));out[i:e]+=s[:e-i]*g
def kick():
    t=tt(.4);f=45+110*np.exp(-t*28);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*8)
def clap():
    t=tt(.22);return hp(rng.standard_normal(len(t)),1200)*np.exp(-t*22)*.55
def hat(o=False):
    t=tt(.12 if o else .04);return hp(rng.standard_normal(len(t)),7000)*np.exp(-t*(30 if o else 110))*.3
def pad(f,d):
    t=tt(d);s=sum(np.sin(2*np.pi*f*m*t+rng.random()*6)/m for m in (1,1.003,2,2.997));env=np.minimum(1,t/0.6)*np.minimum(1,(d-t)/0.5)
    return lp(s,1400)*env*.25
def bassn(f,d):
    t=tt(d);s=np.sign(np.sin(2*np.pi*f*t))*.5+np.sin(2*np.pi*f*t);return lp(s,380)*np.exp(-t*3)
def pluck(f,d=.4):
    t=tt(d);s=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3*k))/k for k in range(1,5));return s*(1-np.exp(-t*500))
def buzz():
    t=tt(.38);s=np.sin(2*np.pi*150*t)*(np.sin(2*np.pi*22*t)>0)*np.exp(-t*3);return lp(s,500)*.9
def ping():
    t=tt(.6);return (np.sin(2*np.pi*1568*t)+.6*np.sin(2*np.pi*2349*t))*np.exp(-t*7)*.35
def stamp():
    t=tt(.5);th=np.sin(2*np.pi*np.cumsum(65+70*np.exp(-t*40))/sr)*np.exp(-t*13);sl=hp(rng.standard_normal(len(t)),900)*np.exp(-t*40)
    return th*1.1+sl*.6
def whoosh(d=.45):
    t=tt(d);s=hp(rng.standard_normal(len(t)),500);return lp(s,3000)*np.sin(np.pi*t/d)**2*.45
def hit():
    t=tt(1.2);return lp(rng.standard_normal(len(t)),2500)*np.exp(-t*6)*.5+np.sin(2*np.pi*46*t)*np.exp(-t*4)*.8
Fs=92.5;r=lambda s:2**(s/12)
prog=[0,-4,-2,-5]   # F#m - D - E - C#
CUTB=[0,6,12,18,24,30,34,41];CUTS=[b*B for b in CUTB]
for b in range(NB):
    t0=b*B;bar=b//4;root=Fs*r(prog[bar%4])
    if b<2 or 30<=b<34: 
        if b%2==0: add(hat(),t0,.5)
        continue
    add(kick(),t0,.85 if b%2==0 else .55)
    if b%2==1: add(clap(),t0,.6)
    for h in range(4): add(hat(h==2),t0+h*B/4,.7 if h%2==0 else .4)
    if b%2==0: add(bassn(root/2,B*1.9),t0,.5)
    if b%4==0 and b<41: add(pad(root*2,4*B),t0,1)
mot=[0,3,7,3,10,7,3,2]
for bar in range(1,8):
    root=Fs*r(prog[bar%4])
    for k,s in enumerate(mot): add(pluck(root*4*r(s)),bar*4*B+k*B/2,.13)
for c in CUTS[1:]: add(hit(),c,.8)
# hook: 4 notification buzzes
for k in range(4): add(buzz(),1.0+k*0.3,.7);add(ping(),1.0+k*0.3,.5)
# message scenes
for sb in CUTB[1:5]:
    t0=sb*B;add(buzz(),t0+0.05,.8);add(ping(),t0+0.05,.6);add(stamp(),t0+1.2,.9);add(whoosh(),t0+1.45,1)
# punch: build + stamp
for k in range(8): add(hat(),30*B+k*B/4,.5+k*.05)
add(stamp(),30*B+0.75,1.1)
# reply: product drops
for d in (0.25,0.35,0.45,0.7,0.85): add(whoosh(.35),34*B+d-0.1,.8);add(kick(),34*B+d+0.3,.35)
# end chord
for s in (0,3,7,12): add(pluck(Fs*2*r(s),2.2),41*B,.22)
out=out/np.abs(out).max()*.9
fade=np.ones(n);fl=int(1.4*sr);fade[-fl:]=np.linspace(1,0,fl);out*=fade
wavfile.write('music_carmsg.wav',sr,(out*32767).astype(np.int16))
print(T)
