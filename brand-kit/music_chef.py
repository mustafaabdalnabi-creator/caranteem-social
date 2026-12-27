# «منيو الشيف 🍽️» (fine-dining oil pour trend): lounge jazz Db major 84 BPM, seed 2813 (adapted from music_hottake.py)
# glass clink at the start, warm pour sound while the can pours (3.45-8.25s), soft hits + whoosh on the caption cuts
# (3.4, 8.4, 11.2, 14.2s), menu pops, stamp thump + ding (12.8s), bells on the logo
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(2813)
sr=44100;BPM=84;B=60/BPM;T=16.6;n=int(sr*T);out=np.zeros((n,2))
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def bp(x,f1,f2):b,a=butter(2,[f1/(sr/2),f2/(sr/2)],'band');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def rhodes(f,d):t=tt(d);return (np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*f*t)*np.exp(-t*3))*np.exp(-t*1.6))*np.minimum(1,t/.01)*.16
def ubass(f,d):t=tt(d);return (np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*4)*np.minimum(1,t/.008)*.55
def brush(d=.18):t=tt(d);return bp(rng.standard_normal(len(t)),2000,9000)*np.exp(-t*14)*.10
def rim():t=tt(.06);return bp(rng.standard_normal(len(t)),1500,4000)*np.exp(-t*60)*.25
def softkick():t=tt(.3);return np.sin(2*np.pi*np.cumsum(45+70*np.exp(-t*30))/sr)*np.exp(-t*10)*.6
def clink():t=tt(1.4);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(3+i))/(1+i*.6) for i,f in enumerate([2637,3951,5274,6644]))*.18
def ding():t=tt(.9);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)/(i+1) for i,f in enumerate([1108.7,1661.2,2217.5]))*.22
def bell(f,d=1.3):t=tt(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*3)*.18
def pop():t=tt(.12);return np.sin(2*np.pi*np.cumsum(500+800*np.exp(-t*40))/sr)*np.exp(-t*30)*.4
def thump():t=tt(.5);return np.sin(2*np.pi*np.cumsum(55+90*np.exp(-t*20))/sr)*np.exp(-t*9)*.8
def whoosh(d=.5):t=tt(d);return lp(hp(rng.standard_normal(len(t)),400),3000)*np.sin(np.pi*t/d)**2*.2
def hit():t=tt(.9);return (np.sin(2*np.pi*np.cumsum(40+60*np.exp(-t*8))/sr)*np.exp(-t*4))*.6
def pour(d):
    t=tt(d);x=bp(rng.standard_normal(len(t)),300,1800)*.35
    env=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.35);y=x*env
    for k in range(int(d*14)):                       # glug bubbles
        st=rng.uniform(0,d-.1);f=rng.uniform(250,700);tb=tt(.06);b=np.sin(2*np.pi*f*(1+tb*8)*tb)*np.exp(-tb*60)*.25
        i=int(st*sr);y[i:i+len(b)]+=b*env[i]
    return lp(y,3000)
Rt=lambda s:2**(s/12)
root=138.59 # Db3
prog=[[0,4,7,11],[9,12,16,19],[2,5,9,12],[7,11,14,17]]   # Dbmaj7 Bbm7 Ebm7 Ab7
nb=int(T/B)
for b in range(nb):
    t0=b*B;ch=prog[(b//2)%4]
    if b%2==0:
        for k,x in enumerate(ch):add(rhodes(root*2*Rt(x),B*2.2),t0+k*.015,1,(k-1.5)*.15)
    add(ubass(root/2*Rt(ch[0]+(0 if b%2==0 else 7)),B*.9),t0,1)
    add(brush(),t0,1,.2);add(brush(.1),t0+B*2/3,.7,-.2)
    if b%2==1:add(rim(),t0,1)
    if b%4==0 and b>=4:add(softkick(),t0,1)
add(clink(),0.3,1,.2)
add(pour(4.8),3.45,1,-.1)
for c in [3.4,8.4,11.2,14.2]:add(whoosh(),c-.3,1);add(hit(),c,1)
for d in [0.3,0.65,1.0]:add(pop(),11.3+d,.8)
add(thump(),12.8,1);add(ding(),12.8,.9)
for i,f in enumerate([1108.7,1396.9,1661.2,2217.5]):add(bell(f),14.3+i*.1,.8,(i-1.5)*.2)
out=out/np.abs(out).max()*.9
fl=int(1.2*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write('music_chef.wav',sr,(out*32767).astype(np.int16));print('ok',T)
