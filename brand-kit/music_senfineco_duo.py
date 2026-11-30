import numpy as np,sys
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1201)
sr=44100;T=13.0;n=int(sr*T);out=np.zeros((n,2))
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
D=41.2;B=60/92
add(pad(D*2,13),0,1)
def glitch(f):t=tt(.07);return np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*40)*.12
for q in (0.3,2.1,3.9):add(impact(.8),q);add(whoosh(.3),q-.25)
for k in range(16):add(glitch(300+k*60),0.4+k*.1,.8,(-.4 if k%2 else .4))
for k in range(30):add(tick(),2.3+k*.053,1.4,(-.5 if k%2 else .5))
for k in range(12):add(sub(D*4*(1-k*.04),.12),4.1+k*.09,.5)
add(riser(.9),4.85,1.2);add(impact(1.3),5.72)
add(impact(1.0),7.0);add(whoosh(),6.6,1,-.3);add(whoosh(),6.9,1,.3)
b=7.0
while b<12.6:
    add(kick(),b,.75);add(sub(D*2 if int((b-7)/B/4)%2==0 else D*2*1.335,B*.9),b,.5);add(hat(),b+B/2,1,.25);b+=B
add(pop(),7.8);add(pop(),8.1);add(whoosh(.4),8.7);add(pop(),9.4);add(pop(),9.75);add(cash(),10.45,1)
out=out/np.abs(out).max()*.9;fl=int(.9*sr);out[-fl:]*=np.linspace(1,0,fl)[:,None]
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'music_tot_lux.wav',sr,(out*32767).astype(np.int16));print('ok')
