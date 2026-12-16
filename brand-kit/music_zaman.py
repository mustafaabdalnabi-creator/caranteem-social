# 17 Dec "قطع السيارة: زمان 🆚 هلأ" (red split screen): A major 104 BPM, seed 1218 (adapted from music_pop.py)
# each pair scene starts lo-fi (old radio + vinyl crackle) for the "زمان" line, then the full band drops in on "هلأ"; hits on every cut
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1218)
sr=44100;BPM=104;B=60/BPM;NB=47;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
cuts=[0,6,13,20,27,34,40]
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x,axis=0)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x,axis=0)
def add(s,st,g=1,pan=0,buf=None):
    buf=out if buf is None else buf;i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;buf[i:e,0]+=s*(1-max(pan,0));buf[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.3);return np.sin(2*np.pi*np.cumsum(47+112*np.exp(-t*34))/sr)*np.exp(-t*10)
def clap():
    t=tt(.25);x=hp(rng.standard_normal(len(t)),1250);env=np.exp(-t*20)
    for d in (0.01,0.021):env[int(d*sr):]+=np.exp(-(t[int(d*sr):]-d)*60)*.6
    return x*env*.5
def hat(o=False):t=tt(.17 if o else .05);return hp(rng.standard_normal(len(t)),7200)*np.exp(-t*(15 if o else 80))*.24
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8))
def chord(fs,d):s=sum(saw(f,d)+saw(f*1.004,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.02)*np.exp(-t*2.0),2600)*.25
def bass(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8))*np.exp(-t*3)*.6
def pluck(f,d=.3):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(10+4*k))/k for k in range(1,5))
def impact():t=tt(1.0);return np.sin(2*np.pi*np.cumsum(36+85*np.exp(-t*6))/sr)*np.exp(-t*3.2)+hp(rng.standard_normal(len(t)),300)*np.exp(-t*9)*.35
R=lambda s:2**(s/12);root=110 # A
prog=[[0,4,7],[7,11,14],[-3,0,4],[5,9,12]] # A E F#m D
mel=[0,4,7,11,12,7,4,2]
for b in range(NB):
    t0=b*B;ch=prog[(b//4)%4]
    if b>=1:add(kick(),t0,.9)
    if b%2==1:add(clap(),t0,.75)
    for h in range(2):add(hat(h==1),t0+h*B/2,.9,(-.3 if h else .3))
    if b%4==0:add(chord([root*2*R(x) for x in ch],B*3.8),t0,.9)
    for h in range(2):add(bass(root/2*R(ch[0]),B/2*.9),t0+h*B/2,.7)
    if b>=6 and b<NB-3:
        for h in range(2):add(pluck(root*4*R(ch[0]+mel[(2*b+h)%8]-ch[0])),t0+h*B/2,.11,(.4 if h else -.4))
for c in cuts:
    add(impact(),c*B,.8 if c else .5)
    t=tt(.4);add(hp(rng.standard_normal(len(t)),500)*np.sin(np.pi*t/.4)**2*.25,c*B-.3,1)
# lo-fi "old radio" layer for زمان windows (pair scenes: first ~1.5 s), crossfade to full on هلأ
lo=hp(lp(out,1100),250)*1.4
cr=np.zeros(n);idx=rng.integers(0,n,int(T*28));cr[idx]=rng.standard_normal(len(idx))*.6;cr=hp(cr,1500)
lo[:,0]+=cr*.5;lo[:,1]+=cr*.5
mix=np.zeros(n)
for c in cuts[1:5]+[0]:
    a=c*B+(0.05 if c else 0);bnd=c*B+(1.45 if c else 1.0)
    i0,i1=int(a*sr),int(bnd*sr);mix[i0:i1]=1;f=int(.12*sr);mix[i1:i1+f]=np.linspace(1,0,f)
mix=mix[:,None];out=out*(1-mix)+lo*mix
# "drop" hit when هلأ appears
for c in cuts[1:5]:add(impact(),c*B+1.5,.55)
out=out/np.abs(out).max()*.9;fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_zaman.wav',sr,(out*32767).astype(np.int16));print('ok',T)
