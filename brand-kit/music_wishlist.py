# Wishlist reel: light festive pop, D major, 112 BPM, seed 31. Hits on the ticks/cuts (beats in HITS).
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter,butter
rng=np.random.default_rng(31)
sr=44100;B=60/112;NB=50;T=NB*B+1.5;n=int(sr*T);out=np.zeros(n)
def tt(d):return np.arange(int(sr*d))/sr
def lp(x,fc):b,a=butter(2,fc/(sr/2));return lfilter(b,a,x)
def hp(x,fc):b,a=butter(2,fc/(sr/2),'high');return lfilter(b,a,x)
def add(s,st,g=1):
    i=int(st*sr)
    if i<0 or i>=n:return
    e=min(n,i+len(s));out[i:e]+=s[:e-i]*g
def kick():
    t=tt(.3);f=48+80*np.exp(-t*32);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*10)
def clap():
    t=tt(.2);x=hp(rng.standard_normal(len(t)),1200);env=np.exp(-t*30)+.5*np.exp(-((t-.012)*300)**2);return x*env*.55
def hat(o=False):
    t=tt(.12 if o else .04);return hp(rng.standard_normal(len(t)),7000)*np.exp(-t*(25 if o else 110))*.3
def bell(f,d=1.0):
    t=tt(d);s=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12)
    return s*np.exp(-t*3.2)*(1-np.exp(-t*800))
def pad(fs,d):
    t=tt(d);s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.3*t))+.3*np.sin(2*np.pi*2*f*t) for f in fs)
    env=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3);return lp(s,1800)*env/len(fs)
def bassn(f,d):
    t=tt(d);s=np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t);return lp(s,500)*np.exp(-t*2.5)
def tick():  # pen tick / check
    t=tt(.25);ping=np.sin(2*np.pi*1760*t)*np.exp(-t*18);snap=hp(rng.standard_normal(len(t)),3000)*np.exp(-t*80)
    thump=np.sin(2*np.pi*np.cumsum(90+80*np.exp(-t*40))/sr)*np.exp(-t*20)
    return ping*.35+snap*.5+thump*.8
def stampfx():
    t=tt(.5);thump=np.sin(2*np.pi*np.cumsum(65+60*np.exp(-t*40))/sr)*np.exp(-t*12);slap=hp(rng.standard_normal(len(t)),800)*np.exp(-t*40)
    return thump*1.2+slap*.7
def key():
    t=tt(.05);return hp(rng.standard_normal(len(t)),2500)*np.exp(-t*90)*.45
D=146.83;st=lambda k:D*2**(k/12)
# progression D - Bm - G - A (one chord per 4 beats)
prog=[[0,4,7],[-3,0,4],[-7,-3,0],[-5,-1,2]];roots=[0,-3,-7,-5]
for bar in range(NB//4+1):
    t0=bar*4*B;c=prog[bar%4]
    if bar>=1 and bar<11: add(pad([st(k) for k in c],4*B),t0,.32)
    if 1<=bar<11:
        for h in range(4): add(bassn(st(roots[bar%4]-12),B*.95),t0+h*B,.45)
for b in range(NB):
    t0=b*B
    if b<6:  # hook: just bells+keys, sparse
        if b%2==0: add(hat(),t0,.6)
        continue
    if b>=44: continue
    add(kick(),t0,.85 if b%2==0 else .6)
    if b%4 in (1,3): add(clap(),t0,.6)
    add(hat(),t0+B/2,.7); add(hat(b%4==3),t0+3*B/4,.4)
# bell melody (D major pentatonic) bars 2..10, skip bar 8 for breath
mel=[(12,0),(16,.5),(19,1),(16,1.5),(14,2),(12,3),(9,3.5)]
mel2=[(19,0),(21,.5),(19,1),(16,1.5),(14,2),(16,3)]
for bar in range(2,11):
    if bar==8: continue
    for k,o in (mel if bar%2==0 else mel2): add(bell(st(k),.9),bar*4*B+o*B,.16)
# hook: music-box intro + typing
for i,k in enumerate([12,16,19,24,19,16]): add(bell(st(k),1.2),i*B*0.5+.1,.2)
t=0
while t<1.7: add(key(),t,.5);t+=.06+rng.random()*.05
# hits
HITS=[6,10,13,17,20,24,27,31,35,39,44]
for h in HITS:
    if h==35: add(stampfx(),h*B+0.33,1.0)  # VIN stamp lands ~0.35s after beat 35
    elif h in (13,20,27): add(tick(),h*B+.05,1.0)
    else: add(stampfx()*.6,h*B,.8); add(bell(st(24),1.0),h*B,.18)
add(tick(),35*B+.05,.5)  # checkbox tick on item 4
# ending chord
for k in (0,4,7,12): add(bell(st(k+12),2.4),44*B,.2)
add(pad([st(0),st(4),st(7)],5*B),44*B,.3)
out=out/np.abs(out).max()*.9
fade=np.ones(n);fl=int(1.4*sr);fade[-fl:]=np.linspace(1,0,fl);out*=fade
wavfile.write('music_wishlist.wav',sr,(out*32767).astype(np.int16))
print(T)
