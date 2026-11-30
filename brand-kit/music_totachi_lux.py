import numpy as np,sys
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1130)
sr=44100;T=11.0;n=int(sr*T);out=np.zeros((n,2))
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1,pan=0):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));s=s[:e-i]*g;out[i:e,0]+=s*(1-max(pan,0));out[i:e,1]+=s*(1+min(pan,0))
def kick():t=tt(.25);return np.sin(2*np.pi*np.cumsum(42+80*np.exp(-t*35))/sr)*np.exp(-t*11)*.8
def hat():t=tt(.04);return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*90)*.18
def sub(f,d):t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,t/.01)*np.exp(-t*3)
def impact(g=1):
    t=tt(2.0);boom=np.sin(2*np.pi*np.cumsum(30+80*np.exp(-t*5))/sr)*np.exp(-t*2)
    return (boom+hp(rng.standard_normal(len(t)),160)*np.exp(-t*8)*.35)*g
def whoosh(d=.5):t=tt(d);return lp(hp(rng.standard_normal(len(t)),400),3500)*np.sin(np.pi*t/d)**2*.25
def riser(d):t=tt(d);return hp(rng.standard_normal(len(t)),1200)*(t/d)**2*.16
def tick():t=tt(.03);return hp(rng.standard_normal(len(t)),5000)*np.exp(-t*150)*.35
def pop():t=tt(.12);return np.sin(2*np.pi*(900+600*np.exp(-t*40))*t)*np.exp(-t*30)*.25
def cash():t=tt(.3);return (np.sin(2*np.pi*2093*t)+np.sin(2*np.pi*2637*t)*.7)*np.exp(-t*12)*.25
def pad(f,d):t=tt(d);s=sum(np.sin(2*np.pi*f*k*t+k)/k for k in (1,2,3,4));return lp(s,650)*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8)*.2
D=36.7;B=60/100
add(pad(D*2,11),0,1);add(riser(1.6),0.15,1)
add(impact(1.2),1.75);add(whoosh(),1.8,1,-.4);add(whoosh(),2.05,1,.4)
b=2.4
while b<10.6:
    add(kick(),b,.75);add(sub(D*2 if int((b-2.4)/B/4)%2==0 else D*2*1.335,B*.9),b,.5)
    add(hat(),b+B/2,1,.25);b+=B
add(whoosh(.4),3.4);add(tick(),4.3,2)
for k in range(9):add(tick(),4.9+k*.1,1.2,(-.3 if k%2 else .3))
add(impact(.9),4.8);add(cash(),5.8,1.2)
for i in range(4):add(pop(),6.3+i*.35,1,(-.3+.2*i))
add(impact(.7),8.0);add(whoosh(.5),8.6);add(cash(),8.95,.8)
out=out/np.abs(out).max()*.9;fl=int(.9*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'music_tot_lux.wav',sr,(out*32767).astype(np.int16));print('ok')
