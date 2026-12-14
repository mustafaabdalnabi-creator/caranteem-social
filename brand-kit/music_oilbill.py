# Oil bill reel (15 Dec): bright E major pop, 108 BPM, seed 1515, I-V-vi-IV.
# v2 (Mustafa: clearer story): chat pops, grade pills, then the bill.
# Cash-register chings on every price line and totals, stamp on «تحزير», wrong-buzz on the X marks, pops on bottles, ticks on checkmarks.
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(1515)
sr=44100;BPM=108;B=60/BPM;NB=52;T=NB*B+0.6;n=int(sr*T);out=np.zeros(n)
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));out[i:e]+=s[:e-i]*g
def kick():
    t=tt(.32);f=50+100*np.exp(-t*35);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*10)
def snare():
    t=tt(.2);return hp(rng.standard_normal(len(t)),1800)*np.exp(-t*25)*.5+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.4
def hat():
    t=tt(.04);return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*120)*.3
def keys(f,d):
    t=tt(d);s=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(3+2*k))/k for k in range(1,5));return s*(1-np.exp(-t*300))*.5
def bassn(f,d):
    t=tt(d);return lp(np.sin(2*np.pi*f*t)+.3*np.sign(np.sin(2*np.pi*f*t)),500)*np.exp(-t*3.5)
def ching():
    t=tt(.7);s=sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in ((2637,6),(3520,8),(4186,10)))
    cl=hp(rng.standard_normal(int(sr*.03)),3000)*.6;s[:len(cl)]+=cl;return s*.35
def stamp():
    t=tt(.45);th=np.sin(2*np.pi*np.cumsum(70+60*np.exp(-t*40))/sr)*np.exp(-t*14);return th+hp(rng.standard_normal(len(t)),900)*np.exp(-t*40)*.6
def wrong():
    t=tt(.35);return lp(np.sign(np.sin(2*np.pi*(180-60*t)*t)),900)*np.exp(-t*6)*.35
def pop():
    t=tt(.12);return np.sin(2*np.pi*np.cumsum(600+900*np.exp(-t*60))/sr)*np.exp(-t*30)*.4
def tick():
    t=tt(.15);return np.sin(2*np.pi*1760*t)*np.exp(-t*30)*.3
def riser(d):
    t=tt(d);return hp(rng.standard_normal(len(t)),800)*(t/d)**2*.25
def hit():
    t=tt(.8);return lp(rng.standard_normal(len(t)),3000)*np.exp(-t*8)*.35+np.sin(2*np.pi*55*t)*np.exp(-t*6)*.6
E2=82.41;r=lambda s:2**(s/12)
prog=[(0,[0,4,7]),(7,[7,11,14]),(9,[9,12,16]),(5,[5,9,12])]
CB=[0,5,11,16,21,26,31,35,43,47];CT=[b*B for b in CB]
for b in range(NB):
    t0=b*B;root,ch=prog[(b//4)%4]
    if b>=50:continue
    if b>=2:
        add(kick(),t0,.8 if b%2==0 else .5)
        if b%2==1:add(snare(),t0,.6)
    for h in range(2):add(hat(),t0+h*B/2,.6 if h else .35)
    if b%2==0:add(bassn(E2*r(root),B*1.9),t0,.5)
    if b%2==0:
        for s in ch:add(keys(E2*4*r(s),B*1.8),t0+(B/2 if b%4==2 else 0),.12)
for c in CT[1:]:add(hit(),c,.7)
add(riser(CT[1]-0.2),0.2,1)
add(pop(),CT[1]+0.5,1.2);add(pop(),CT[1]+1.4,1.2)
for d in (1.2,1.35,1.5):add(tick(),CT[2]+d,1)
add(pop(),CT[2]+2.0,1)
add(ching(),CT[3]+0.5,1);add(stamp(),CT[3]+1.4,1)
add(ching(),CT[4]+0.3,1);add(ching(),CT[4]+1.4,1)
for k in range(6):add(tick(),CT[5]+k*0.13,.8)
add(ching(),CT[5]+0.8,1.3)
add(wrong(),CT[6]+0.5,1);add(wrong(),CT[6]+1.0,1)
for d in (0.3,0.4,0.5,0.6):add(pop(),CT[7]+d,1)
for d in (0.9,1.2,1.6,1.9,2.2):add(tick(),CT[7]+d,1)
add(ching(),CT[7]+2.7,1.3)
for d in (0.9,1.1,1.25):add(pop(),CT[8]+d,1)
for s in (0,4,7,12):add(keys(E2*4*r(s),2.5),CT[9],.25)
out=out/np.abs(out).max()*.9
fade=np.ones(n);fl=int(1.3*sr);fade[-fl:]=np.linspace(1,0,fl);out*=fade
wavfile.write('music_oilbill.wav',sr,(out*32767).astype(np.int16))
print(T)
