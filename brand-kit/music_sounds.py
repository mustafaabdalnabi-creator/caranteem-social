# «أصوات خلل السيارات» (black sound quiz): dark pulse E minor 92 BPM, seed 1219 (adapted from music_dark_cinematic.py)
# 5 synthesized ILLUSTRATIVE fault sounds in the windows S0..S1 of each quiz scene (music ducked), hit on each reveal and cut
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1219)
sr=44100;BPM=92;B=60/BPM;NB=45;T=NB*B+0.6;n=int(sr*T)
mus=np.zeros((n,2));fx=np.zeros((n,2))
cuts=[0,4,11,18,25,32,39];S0,S1,REV=0.45,2.75,2.95
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x,axis=0)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x,axis=0)
def bp(x,f1,f2):b,a=butter(2,[f1/(sr/2),f2/(sr/2)],'band');return lfilter(b,a,x)
def add(buf,s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;buf[i:e,0]+=s*(1-max(pan,0));buf[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.25);return np.sin(2*np.pi*np.cumsum(42+75*np.exp(-t*35))/sr)*np.exp(-t*12)*.8
def tick():t=tt(.03);return hp(rng.standard_normal(len(t)),5000)*np.exp(-t*150)*.3
def sub(f,d):t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,t/.01)*np.exp(-t*3.5)
def impact(g=1):t=tt(1.6);return (np.sin(2*np.pi*np.cumsum(32+72*np.exp(-t*5))/sr)*np.exp(-t*2.2)+hp(rng.standard_normal(len(t)),180)*np.exp(-t*8)*.35)*g
def pad(fs,d):t=tt(d);s=sum(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.003*t) for f in fs)/len(fs);return lp(s,900)*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5)*.22
def whoosh(d=.5):t=tt(d);return lp(hp(rng.standard_normal(len(t)),400),3000)*np.sin(np.pi*t/d)**2*.25
Rr=lambda s:2**(s/12);E=41.2 # E1
prog=[0,0,-4,-2] # Em Em C D
for b in range(NB-1):
    t0=b*B;r=E*Rr(prog[(b//4)%4])
    add(mus,kick(),t0,.8);add(mus,sub(r*2,B*.9),t0,.6)
    for k in range(2):add(mus,tick(),t0+k*B/2,1,(-.4 if k else .4))
    if b%4==0:add(mus,pad([r*4,r*4*Rr(3),r*4*Rr(7)],B*4),t0,1)
for c in cuts:add(mus,impact(.9 if c else .6),c*B,1);add(mus,whoosh(),c*B-.3,1)
# ---- illustrative fault sounds ----
def squeal(d):t=tt(d);f=3150+60*np.sin(2*np.pi*5.5*t);ph=2*np.pi*np.cumsum(f)/sr;return (np.sin(ph)*.5+np.sin(2*ph)*.12)*(0.6+0.4*np.sin(2*np.pi*3*t))*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.1)*.55+lp(rng.standard_normal(len(t)),200)*.25
def clicks(d):
    t=tt(d);s=lp(rng.standard_normal(len(t)),150)*.25;tc=0.05
    while tc<d-.05:
        c=tt(.025);add_=bp(rng.standard_normal(len(c)),1500,4500)*np.exp(-c*220)*1.2;i=int(tc*sr);s[i:i+len(c)]+=add_[:len(s)-i];tc+=1/(5+tc*2.5)
    return s
def hum(d):t=tt(d);f=85+40*t/d;ph=2*np.pi*np.cumsum(f)/sr;return (np.sin(ph)+.5*np.sin(2*ph))*(0.6+0.4*np.sin(2*np.pi*(4+3*t/d)*t))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.15)*(.4+.4*t/d)+lp(rng.standard_normal(len(t)),300)*.3*(t/d)
def belt(d):
    t=tt(d);s=lp(rng.standard_normal(len(t)),120)*.4  # engine
    for k in range(4):
        st=.1+k*.62;c=tt(.45);f=1900+500*np.exp(-c*6);ph=2*np.pi*np.cumsum(f)/sr
        sq=(np.sign(np.sin(ph))*.3+np.sin(2*ph)*.3)*np.exp(-c*4)*np.minimum(1,c/.02)*(1-k*.18);sq=bp(sq,900,6000);i=int(st*sr);s[i:i+len(c)]+=sq[:len(s)-i]
    return s
def battery(d):
    t=tt(d);s=np.zeros(len(t));tc=.15
    while tc<d-.1:
        c=tt(.03);i=int(tc*sr);s[i:i+len(c)]+=bp(rng.standard_normal(len(c)),900,3500)*np.exp(-c*160)*1.3;tc+=1/7
    return s
gens=[squeal,clicks,hum,belt,battery]
duck=np.ones(n)
for k,g in enumerate(gens):
    st=cuts[k+1]*B+S0;d=S1-S0;s=g(d);s=s/np.abs(s).max()*.85;add(fx,s,st,1)
    i0,i1=int(st*sr),int((st+d)*sr);f=int(.15*sr);duck[i0:i1]=.18;duck[i0-f:i0]=np.linspace(1,.18,f);duck[i1:i1+f]=np.linspace(.18,1,f)
    add(mus,impact(.7),cuts[k+1]*B+REV,1)
out=mus*duck[:,None]/np.abs(mus).max()*.75+fx*.9
out=out/np.abs(out).max()*.9;fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_sounds.wav',sr,(out*32767).astype(np.int16));print('ok',T)
