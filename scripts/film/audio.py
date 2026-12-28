import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;DUR=90;N=SR*DUR;rng=np.random.default_rng(7);TAU=2*np.pi
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def filt(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
def put(b,x,t,g=1,pan=0):
    i=int(t*SR);j=0
    if i<0:j=-i;i=0
    n=min(len(x)-j,N-i)
    if n>0:
        x=x[j:j+n]*g;b[i:i+n,0]+=x*np.sqrt(.5*(1-pan));b[i:i+n,1]+=x*np.sqrt(.5*(1+pan))
hz=lambda m:440*2**((m-69)/12)
# --- 내레이션: 말의 쉼에서 잘라 장면에 맞춤 ---
v=rd('vo.mp3');v=filt(v,'highpass',75)
def quiet(t,w=.12):
    a=int((t-w)*SR);b=int((t+w)*SR);e=np.convolve(v[a:b]**2,np.ones(960)/960,'same');return (a+int(np.argmin(e)))/SR
C=[0,2.95,7,9.1,16.8,22.75,30.05,34.1,38.45,44.0,46.4,47.96,49.0,50.0,51.68,54.6,58.52,61.0,65.4,69.1,72.2]
C=[C[0]]+[quiet(c) for c in C[1:-1]]+[C[-1]]
AT=[1.0,4.25,9.0,11.3,20.0,26.0,34.3,38.7,43.3,49.3,51.95,54.45,57.0,59.35,62.4,65.5,69.85,73.3,79.0,83.3]
vo=np.zeros((N,2));open('vo_map.txt','w').write('\n'.join(f'{a} {b} {t}' for a,b,t in zip(C[:-1],C[1:],AT)))
for a,b,t in zip(C[:-1],C[1:],AT):
    x=v[int(a*SR):int(b*SR)].copy();f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);put(vo,x,t,1.414)
r=np.sqrt(np.convolve(vo[:,0]**2,np.ones(2400)/2400,'same'));g=np.minimum(1,(.11/np.maximum(r,1e-4))**.35);g=np.convolve(g,np.ones(1200)/1200,'same');vo*=g[:,None]
# --- 음악: 96 BPM, 한 마디 2.5초 ---
B=.625;M=np.zeros((N,2));bars=int(DUR/2.5)
PR=[[47,54,59,62,66],[43,50,55,59,66],[50,57,62,66,69],[45,52,57,61,64]]  # Bm G D A
def env(n,a,r):e=np.ones(n);a=int(a*SR);r=int(r*SR);e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def pad(ms,d,cut):
    t=np.arange(int(d*SR))/SR;x=sum(((t*hz(m)*(1+k*.0022)+rng.random())%1*2-1) for m in ms for k in(-1,0,1));return filt(filt(x,'lowpass',cut),'highpass',90)*env(len(t),.9,1.2)/len(ms)
def pluck(m,d=.9,b=5):
    t=np.arange(int(d*SR))/SR;return sum(np.sin(TAU*hz(m)*k*t)*np.exp(-t*(b+3*k))/k for k in(1,2,3,4))*np.minimum(1,t/.004)
def bass(m,d):t=np.arange(int(d*SR))/SR;return np.tanh(1.6*(np.sin(TAU*hz(m)*t)+.35*np.sin(2*TAU*hz(m)*t)))*env(len(t),.01,.12)
tk=np.arange(int(.35*SR))/SR;kick=np.sin(TAU*(48*tk+22*(1-np.exp(-tk*32))))*np.exp(-tk*11)
nz=rng.standard_normal(SR);th=np.arange(int(.06*SR))/SR;hat=filt(nz[:len(th)],'highpass',7500)*np.exp(-th*70)
tc=np.arange(int(.22*SR))/SR;clap=filt(nz[:len(tc)],'bandpass',[900,4200])*np.exp(-tc*20)
def lv(t,P):return np.interp(t,[p[0] for p in P],[p[1] for p in P])
Lpad=[(0,0),(1,2.3),(8,2.2),(9,1.3),(19,1.5),(19.6,.7),(34,.6),(38,1),(48,1),(50,.6),(62,.5),(72,.7),(78,1.1),(87,1),(90,0)]
Lpl=[(0,0),(8.4,0),(8.7,2.3),(18.5,2.2),(19.6,1),(34,.8),(38,.45),(48,.6),(49,1),(62,.55),(73,.9),(78,.7),(85,.4),(88,0)]
Ldr=[(0,0),(19.5,0),(19.6,.9),(33.9,1),(34,.35),(38.2,.35),(38.3,0),(48.7,0),(49,1),(61.9,1),(62,.25),(73,.35),(73.1,.85),(78.1,.9),(78.2,0),(90,0)]
for b in range(bars):
    t=b*2.5;c=PR[(b//2)%4];
    if b%2==0:put(M,pad(c[1:],6.0,lv(t,[(0,700),(19,1200),(40,2200),(50,1600),(62,900),(80,2600),(90,900)])),t,.085*lv(t+1,Lpad));put(M,pad([m+12 for m in c[2:]],6.0,2400),t,.03*lv(t+1,Lpad),.4)
    arp=[c[1],c[2],c[3],c[4],c[3]+12,c[4],c[3],c[2]]
    for s in range(16):
        u=t+s*B/4;a=lv(u,Lpl)
        if a>.05 and (s%2==0 or a>.75):put(M,pluck(arp[(s*3+b)%8]+12,.7,6),u,.05*a*(1.2 if s%4==0 else .8),.55*np.sin(s*1.7+b))
    for s in range(4):
        u=t+s*B;a=lv(u,Ldr)
        if a>.05:
            if a>.5 or s%2==0:put(M,kick,u,.42*a)
            if s%2 and a>.5:put(M,clap,u,.10*a,.1)
            for h in range(2):put(M,hat,u+h*B/2+.0,.05*a*(1 if h else .6),-.25)
        if lv(u,Lpl)>.3 and u>19.5 and not 38.3<u<48.8 and u<78:put(M,bass(c[0]-12 if c[0]>45 else c[0],B*.92),u,.13)
    if u>78 or 38<t<48:put(M,bass(c[0]-12 if c[0]>45 else c[0],2.4),t,.10)
# --- 효과음 ---
X=np.zeros((N,2))
def whoosh(d,f0,f1):
    n=int(d*SR);x=rng.standard_normal(n);o=np.zeros(n);L=2048
    for i in range(0,n,L):o[i:i+L]=filt(x[max(0,i-512):i+L],'bandpass',[f0+(f1-f0)*i/n,(f0+(f1-f0)*i/n)*2.2])[-min(L,n-i):]
    return o*np.sin(np.pi*np.linspace(0,1,n))**2
def hit(m,d=1.6):t=np.arange(int(d*SR))/SR;return (np.sin(TAU*hz(m)*t*(1+.6*np.exp(-t*25)))+.3*filt(rng.standard_normal(len(t)),'lowpass',500))*np.exp(-t*3.2)
for t,d,a,b in[(3.6,.8,400,2500),(16.3,3.0,200,3500),(20.9,.9,600,3000),(26.4,1.0,300,2500),(35.0,.7,700,3200),(37.1,.7,700,3200),(47.6,1.5,300,4000),(53.7,.6,800,3000),(56.3,.6,500,2200),(58.7,.6,500,2200),(66.8,.7,700,3200),(70.4,.8,700,3500),(77.0,1.4,300,3500)]:put(X,whoosh(d,a,b),t,.11)
for t in(8.6,19.6,34.0,49.0,62.0,78.2):put(X,hit(35),t,.30)
put(X,hit(30,3),87.2,.22)
for i in range(83):   # 모형 여든세 개가 내려앉는 소리
    t=27.0+.35+4.6*(i/82)**.8;L=int(.16*SR);q=np.arange(L)/SR;k=(np.sin(TAU*(150+60*rng.random())*q)*np.exp(-q*38)+.5*filt(rng.standard_normal(L),'bandpass',[1200,5200])*np.exp(-q*75));put(X,k,t,.10,rng.uniform(-.7,.7))
def sea(t0,d,g):n=int(d*SR);x=filt(rng.standard_normal(n),'bandpass',[180,1400]);q=np.arange(n)/SR;put(X,x*(.6+.4*np.sin(TAU*.23*q))*env(n,.4,.4),t0,g)
sea(0,8.6,.03);sea(36.1,2.2,.06);sea(56.5,5.6,.08);sea(38.3,10.7,.02)
q=np.arange(int(5.0*SR))/SR;put(X,filt(sum(np.sign(np.sin(TAU*f*q*(1+.01*np.sin(3*q)))) for f in(182,187,366)),'bandpass',[300,2600])*env(len(q),.5,.5),49.0,.012)
q=np.arange(int(2.7*SR))/SR;put(X,filt(((q*(62+9*q))%1*2-1)+.6*rng.standard_normal(len(q))*.4,'lowpass',420)*env(len(q),.2,.3),53.95,.10)
q=np.arange(int(3.0*SR))/SR;put(X,filt(rng.standard_normal(len(q)),'lowpass',160)*env(len(q),.4,.4),59.0,.22)
ir=rng.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.2)[:,None];ir=filt(ir,'lowpass',5200);ir/=np.sqrt((ir**2).sum(0))
mus=M+X*.9;wet=np.stack([fftconvolve(mus[:,k],ir[:,k])[:N] for k in(0,1)],1);mus=mus+.22*wet
e=np.sqrt(np.convolve(vo[:,0]**2,np.ones(9600)/9600,'same'));dk=1-.5*np.clip(e/.035,0,1);dk=np.convolve(dk,np.ones(7200)/7200,'same')
f=np.ones(N);f[:int(.5*SR)]=np.linspace(0,1,int(.5*SR));f[-int(2.2*SR):]=np.linspace(1,0,int(2.2*SR))
mix=vo*1.35+mus*(dk*f)[:,None]*.95;assert np.isfinite(mix).all()
import scipy.io.wavfile as W
W.write('mix_raw.wav',SR,(mix/max(1,np.abs(mix).max()/.97)).astype(np.float32));W.write('me_raw.wav',SR,(mus*f[:,None]*.95/max(1,np.abs(mix).max()/.97)).astype(np.float32))
