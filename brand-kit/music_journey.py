# Journey reel (13 Dec): bright Eb major pop, 118 BPM, seed 1313, I-vi-IV-V. Hits on cuts, VIN ticks, stamp, box drops, governorate pops, door knocks.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1313)
sr=44100;BPM=118;B=60/BPM;T=21.45;n=int(sr*T);out=np.zeros((n,2))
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
root=110*R(-6) # Eb major
prog=[[0,4,7],[-3,0,4],[5,9,12],[7,11,14]] # F C Dm Bb # A F#m D E # Dm Bb F C # Em Am C D # Dm Bb C A (minor, driving)
nb=int(T/B)
for b in range(nb):
    t0=b*B;bar=b//4;ch=prog[bar%4]
    add(kick(),t0,.9 if b>=2 else .5)
    if b%2==1 and b>=4:add(clap(),t0,.8)
    for h in range(4):add(hat(h==2),t0+h*B/4,(.9 if h==2 else .5),(-.3 if h%2 else .3))
    if b%4==0:add(chord([root*2*R(x) for x in ch],B*3.8),t0,.9)
    if b>=4:
        for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
mel=[7,12,16,14,12,9,7,4]
for b in range(12,nb-6):
    ch=prog[(b//4)%4]
    for h in range(2):add(pluck(root*4*R(ch[0]+mel[(2*b+h)%8]-ch[0]+0)),b*B+h*B/2,.12,(.4 if h else -.4))
# whoosh on scene changes
CUTS=[2.542,5.593,8.644,12.203,15.254,17.797]
def click():t=tt(.12);return (hp(rng.standard_normal(len(t)),900)*np.exp(-t*45)+np.sin(2*np.pi*180*t)*np.exp(-t*30))*.35
def tick():t=tt(.04);return np.sin(2*np.pi*2200*t)*np.exp(-t*120)*.25
def thud():t=tt(.35);return (np.sin(2*np.pi*np.cumsum(70+60*np.exp(-t*30))/sr)*np.exp(-t*12)+lp(rng.standard_normal(len(t)),600)*np.exp(-t*25)*.5)*.6
def knock():t=tt(.15);return (lp(rng.standard_normal(len(t)),900)*np.exp(-t*40)+np.sin(2*np.pi*160*t)*np.exp(-t*35))*.6
def bell():t=tt(.8);return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1975*t))*np.exp(-t*5)*.2
for i in range(17):add(tick(),2.542+0.9+i*0.06,1,(-.3 if i%2 else .3))
add(click(),2.542+2.2,1.5)                       # stamp
for d in (0.8,1.2,1.55):add(thud(),5.593+d+0.45,1)  # products land
add(thud(),5.593+2.1+0.3,1.3)                    # lid closes
for i in range(12):add(click(),8.644+0.6+i*0.17,.7,(-.4 if i%2 else .4))
add(bell(),8.644+0.6+11*0.17+0.1,1)
for d in (0.6,0.8):add(knock(),12.203+0.8+d,1.6)
add(bell(),12.203+1.8,1)
def hit():t=tt(.6);return (np.sin(2*np.pi*np.cumsum(40+90*np.exp(-t*25))/sr)*np.exp(-t*6)+hp(rng.standard_normal(len(t)),2000)*np.exp(-t*18)*.3)*.7
for tc in CUTS:add(hit(),tc,.8)
for tc in CUTS:
    t=tt(.4);w=hp(rng.standard_normal(len(t)),500)*np.sin(np.pi*t/.4)**2*.25;add(w,tc-.25,1)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_journey.wav',sr,(out*32767).astype(np.int16));print('ok')
