import numpy as np, soundfile as sf, os
h=os.path.expanduser('~/w/');SR=48000;D=36.4;N=int(SR*D);R=np.random.default_rng(3)
mus=np.zeros(N);fx=np.zeros(N);vo=np.zeros(N)
def add(b,x,t,g=1.):
    i=int(t*SR);j=min(N,i+len(x)); 
    if j>i:b[i:j]+=x[:j-i]*g
T=lambda d:np.arange(int(SR*d))/SR
def lp(x,k): # one-pole-ish FFT lowpass
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(f/k)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
def pluck(m,d=1.1):
    f=440*2**((m-69)/12);t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.6+1.5*k))/k**1.3 for k in range(1,7))*np.minimum(1,t/.003)*.5
def drum(f0=95,d=.5):
    t=T(d);return np.sin(2*np.pi*(f0*t+30*(1-np.exp(-t*25))/25*3))*np.exp(-t*8)+.25*lp(R.standard_normal(len(t)),1800)*np.exp(-t*40)
def whoosh(d,a,b):
    t=T(d);n=R.standard_normal(len(t));return bp(n,a,b)*np.sin(np.pi*(t/d))**2*2.2
def tick(f=2300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*110)
def ding(f=1320,d=.8):
    t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*6)*.5
def wood(f=520):
    t=T(.18);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*32)
# hook
for i in range(9): add(mus,drum(92 if i%2 else 78),.05+i*.24,.75)
t=T(2.1);add(mus,lp(np.sign(np.sin(2*np.pi*(55*t+9*t*t))),900)*np.minimum(1,t)*.18,.05)
add(fx,whoosh(1.7,300,2500),.5,.8)
# slowdown
t=T(1.5);add(fx,np.sin(2*np.pi*(260*np.exp(-t*2.2)/2.2*-1))*np.exp(-t*1.6),2.2,.45);add(fx,whoosh(.9,80,500),2.2,.8)
# relaxed groove 108bpm pentatonic, bass+pluck
bt=60/108;ch=[(60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)];mel=[79,76,74,76,72,74,76,None,81,79,76,74,72,None,74,None]
def groove(a,b,g):
    k=0;t0=a
    while t0<b-.3:
        c=ch[(k//4)%4]
        add(mus,pluck(c[0]-12,1.3),t0,.42*g) if k%2==0 else [add(mus,pluck(n,.7),t0+.012*i,.17*g) for i,n in enumerate(c[1:])]
        m=mel[k%16]
        if m and k>=4:add(mus,pluck(m,.9),t0,.26*g)
        add(mus,tick(5200),t0+bt/2,.05*g);t0+=bt;k+=1
groove(5.3,28.0,1)
groove(34.4,36.4,.8)
# sfx
add(fx,tick(1900),3.8,.5);add(fx,tick(1500),4.05,.4)
for a in (6.6,9.4,12.0): add(fx,ding(),a,.22)
for a in (6.7,7.45): add(fx,whoosh(.35,700,5000),a,.35)
for i in range(4): add(fx,whoosh(.25,300,1500),9.35+i*.645,.3)
for i in range(3): add(fx,bp(R.standard_normal(int(.13*SR)),600,3500)*np.hanning(int(.13*SR)),12.02+i*.33,1.1)
t=T(1.7);add(fx,np.sin(2*np.pi*(200*t+130*t*t))*np.sin(np.pi*t/1.7)*(1+.4*np.sin(2*np.pi*11*t)),13.05,.13);add(fx,ding(1760),14.75,.2)
add(fx,whoosh(.35,200,1800),15.75,.5);add(fx,wood(300),17.6,.7);add(fx,wood(420),17.72,.5);[add(fx,wood(240),a,.5) for a in (9.0,11.6)]
t=T(1.2);n=bp(R.standard_normal(len(t)),700,2600)*(1+.6*np.sin(2*np.pi*(14*t+4*t*t)));add(fx,n*np.minimum(1,t*8)*np.minimum(1,(1.2-t)*8),19.6,.35)
t=T(.95);add(fx,(R.standard_normal(len(t))-lp(R.standard_normal(len(t)),10))*0+ (lambda n:n-lp(n,3500))(R.standard_normal(len(t)))*np.exp(-t*3.5),21.75,.3)
t=T(.35);add(fx,np.sin(2*np.pi*(700*t-600*t*t))*np.exp(-t*7),21.8,.25)
add(fx,wood(900),23.2,.3);t=T(.5);add(fx,bp(R.standard_normal(len(t)),900,2400)*np.sin(np.pi*t/.5)**2,24.1,.35);add(fx,wood(900),25.5,.3)
for i in range(4): add(fx,tick(2300 if i%2 else 1800),28.0+i*.38,.55)
# strike & finale
add(fx,whoosh(.6,300,3500),29.7,.9);add(fx,drum(60,.7),29.5,.5)
for i in range(4): add(fx,drum(130,.15),30.0+i*.22,.5)
add(fx,drum(55,.8),30.9,1.5);add(fx,wood(180),30.9,1.2);add(fx,whoosh(.7,1500,7000),31.0,.35)
t=T(.45);add(fx,np.sin(2*np.pi*(1500*t-1100*t*t))*np.sin(np.pi*t/.45),31.65,.15)
add(fx,wood(620),32.1,1.7);add(fx,drum(150,.2),32.1,.9);add(fx,wood(420),32.85,.4)
for k in range(5):
    t=T(.11);add(fx,np.sin(2*np.pi*(2700*t+(2500 if k%2 else -1800)*t*t*3))*np.hanning(len(t)),32.4+k*.17,.13)
# voices
def v(i): return sf.read(h+f'a/{i}.wav')[0]
for i,a,g in (('v1',.3,1),('t1',4.2,.95),('n1',7.1,1),('n2',9.7,1),('t2',16.4,.95),('n3',19.4,1),('v2',29.4,1.15),('v3',33.35,1)): add(vo,v(i),a,g)
x=v('v1');st=np.interp(np.arange(0,len(x),.42),np.arange(len(x)),x);add(vo,lp(st,1500)*np.linspace(1,.1,len(st)),2.25,.6)
env=lp(np.abs(vo),6);duck=1-.62*np.clip(env/.12,0,1)
mix=vo*.95+mus*.5*duck+fx*.42*(1-.65*np.clip(env/.12,0,1))
mix[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));mix=np.tanh(mix*1.1)*.9
sf.write(h+'mix.wav',mix,SR);sf.write(h+'mus.wav',mus*.5*duck+fx*.42,SR);print('peak',abs(mix).max())
