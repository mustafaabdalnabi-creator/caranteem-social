# 6 Dec v2 "بدّي بواجي لسيارتي" chat reel: playful minor pop, G minor, 116 BPM, seed 1207 (adapted from music_mechanic.py / music_pop.py)
# hits on every cut + soft message "pop" blips when chat bubbles appear
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1207)
sr=44100;BPM=116;B=60/BPM;NB=49;T=NB*B+0.6;n=int(sr*T);out=np.zeros((n,2))
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.3);return np.sin(2*np.pi*np.cumsum(46+105*np.exp(-t*35))/sr)*np.exp(-t*10)
def clap():
    t=tt(.25);x=hp(rng.standard_normal(len(t)),1300);env=np.exp(-t*20)
    for d in (0.01,0.022):env[int(d*sr):]+=np.exp(-(t[int(d*sr):]-d)*60)*.6
    return x*env*.45
def hat(o=False):t=tt(.16 if o else .05);return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*(16 if o else 85))*.22
def saw(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,7))
def chord(fs,d):
    s=sum(saw(f,d)+saw(f*1.005,d) for f in fs)/len(fs);t=tt(d);return lp(s*np.minimum(1,t/.02)*np.exp(-t*1.8),2200)*.22
def bass(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*2*f*t)*np.exp(-t*8))*np.exp(-t*3)*.6
def marimba(f,d=.35):t=tt(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*4*f*t)*np.exp(-t*30))*np.exp(-t*9)
def blip(f):t=tt(.12);return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t*40)))/sr)*np.exp(-t*30)*.5
def whoosh(d=.4):t=tt(d);return hp(rng.standard_normal(len(t)),600)*np.sin(np.pi*t/d)**2*.22
def impact():t=tt(1.2);return np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t*7))/sr)*np.exp(-t*3)*.9
R=lambda s:2**(s/12)
root=98.0 # G2
prog=[[0,3,7],[-4,0,3],[-7,-4,0],[-5,-2,2]] # Gm Eb Cm D(m)
CUTB=[0,5,27,33,42];CUTS=[b*B for b in CUTB]
for b in range(NB):
    t0=b*B;ch=prog[(b//4)%4]
    end=b>=42
    if b>=1 and not (end and b>=48):add(kick(),t0,.85 if not end else .5)
    if b%2==1 and b>=5 and b<42:add(clap(),t0,.7)
    for h in range(2):add(hat(h==1),t0+h*B/2,.8,(-.3 if h else .3))
    if b%4==0:add(chord([root*2*R(x) for x in ch],B*3.8),t0,.9)
    if b>=5:
        for h in range(2):add(bass(root*R(ch[0]%12-12 if ch[0]>0 else ch[0]),B/2*.9),t0+h*B/2,.6)
mel=[7,3,0,3,10,7,5,2]
for b in range(5,42):
    ch=prog[(b//4)%4]
    if b%2==0:add(marimba(root*4*R(ch[0]+mel[b%8]-ch[0])),b*B+B/2,.16,(.35 if b%4 else -.35))
for tc in CUTS[1:]:add(whoosh(),tc-.3,1);add(impact(),tc,.55)
add(impact(),0.02,.6)
# chat pops at message times (match MSG in reel_plugs_chat.html), riser under the rapid answers, drop on the VIN request
C1=CUTS[1]
for k,(tm,sd) in enumerate([(0.25,'y'),(1.75,'c'),(3.25,'y'),(4.15,'y'),(5.05,'y'),(5.95,'y'),(6.85,'y'),(9.0,'c')]):
    add(blip(880 if sd=='c' else 660+40*k),C1+tm,.5,(.3 if sd=='c' else -.3))
t=tt(8.6-3.2);rs=hp(rng.standard_normal(len(t)),800)*(t/t[-1])**2*.18;add(rs,C1+3.2,1)
for k in range(16):add(clap(),C1+7.2+k*(1.6/16),.15+.02*k)
add(impact(),C1+9.0,.8)
for tm in (0.1,1.45):add(blip(700 if tm<1 else 880),CUTS[3]+tm,.5)
add(chord([root*2,root*2*R(3),root*2*R(7),root*4],7*B+.6),42*B,1.3)
out=out/np.abs(out).max()*.9;fl=int(1.0*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_plugs_chat.wav',sr,(out*32767).astype(np.int16));print('ok',T)
