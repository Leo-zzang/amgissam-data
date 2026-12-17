import numpy as np,json,sys,wave
sr=44100;sfx=json.load(open(sys.argv[1]));dur=float(sys.argv[2]);out=sys.argv[3];root=float(sys.argv[4]);bpm=float(sys.argv[5])
N=int(sr*(dur+0.5));mix=np.zeros(N);rng=np.random.default_rng(3)
def add(x,t,g=1.0):
    i=int(t*sr)
    if i<0 or i>=N:return
    x=x[:N-i];mix[i:i+len(x)]+=x*g
def env(n,a,d):tt=np.arange(n)/sr;return np.minimum(tt/max(a,1e-4),1)*np.exp(-tt/d)
def ks(f,l=1.2,damp=0.996):  # 가야금 느낌 Karplus-Strong
    n=int(sr*l);p=max(2,int(sr/f));buf=rng.uniform(-1,1,p);o=np.zeros(n)
    for i in range(n):
        o[i]=buf[i%p];buf[i%p]=damp*0.5*(buf[i%p]+buf[(i+1)%p])
    # 농현(vibrato 느낌) 대신 살짝 벤드
    return o*env(n,0.002,0.6)
def kick():n=int(sr*0.4);tt=np.arange(n)/sr;f=50+120*np.exp(-tt*30);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*7)
def snare():n=int(sr*0.25);return rng.standard_normal(n)*env(n,0.001,0.06)*0.6+np.sin(2*np.pi*190*np.arange(n)/sr)*env(n,0.001,0.04)*0.5
def hat():n=int(sr*0.05);return rng.standard_normal(n)*env(n,0.001,0.01)
def janggu_kung():n=int(sr*0.5);tt=np.arange(n)/sr;f=95+40*np.exp(-tt*20);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*5)
def janggu_tta():n=int(sr*0.12);return (rng.standard_normal(n)*0.5+np.sin(2*np.pi*900*np.arange(n)/sr))*env(n,0.0005,0.02)
penta=[0,2,4,7,9,12,14,16]
beat=60/bpm
riff=[0,2,3,4,3,2,0,-1, 0,2,4,5,4,3,2,1]  # index into penta, -1 rest
cache={}
def note(k):
    if k not in cache:cache[k]=ks(root*2**(penta[k%len(penta)]/12)*(2 if k>=len(penta) else 1))
    return cache[k]
t=0;bar=0;end=dur-2.5
bass_seq=[0,0,-5,-3]
while t<end:
    for b in range(4):
        tb=t+b*beat
        if b in(0,2):add(kick(),tb,0.9)
        if b==2 and bar%2: add(kick(),tb+beat*0.5,0.6)
        if b in(1,3):add(snare(),tb,0.5)
        for h in range(2):add(hat(),tb+h*beat/2,0.12)
        add(janggu_tta(),tb+beat*0.75,0.25)
        if b==0:add(janggu_kung(),tb,0.4)
        bs=bass_seq[bar%4];n=int(sr*beat*0.9);tt=np.arange(n)/sr;add(np.sin(2*np.pi*root/4*2**(bs/12)*tt)*env(n,0.005,0.35),tb,0.45)
    if bar>=1:
        for i in range(8):
            k=riff[(bar%2)*8+i]
            if k>=0:add(note(k),t+i*beat/2,0.28)
    t+=4*beat;bar+=1
# drone
tt=np.arange(N)/sr;mix+=0.04*np.sin(2*np.pi*root/2*tt)*(0.6+0.4*np.sin(tt*0.7))
def sweep(f0,f1,l,g,noise=False):
    n=int(sr*l);x=rng.standard_normal(n) if noise else np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/sr);return x*np.sin(np.pi*np.arange(n)/n)*g
def boom():n=int(sr*1.6);tt=np.arange(n)/sr;lp=np.convolve(rng.standard_normal(n),np.ones(40)/40,'same');return (lp*3*np.exp(-tt*2.5)+np.sin(2*np.pi*np.cumsum(45+60*np.exp(-tt*8))/sr)*np.exp(-tt*3))*0.9
def slam():return boom()*0.8+np.concatenate([sweep(2000,200,0.25,0.3,True),np.zeros(int(sr*1.35))])
def hit():n=int(sr*0.6);tt=np.arange(n)/sr;return np.sin(2*np.pi*np.cumsum(60+80*np.exp(-tt*25))/sr)*np.exp(-tt*6)*0.8
def tank():n=int(sr*2.0);tt=np.arange(n)/sr;return np.convolve(rng.standard_normal(n),np.ones(200)/200,'same')*4*(0.6+0.4*np.sin(2*np.pi*9*tt))*np.sin(np.pi*tt/2.0)*0.5
def jet():return sweep(200,90,2.0,0.35,True)
def horn():n=int(sr*1.4);tt=np.arange(n)/sr;return (np.sin(2*np.pi*110*tt)+0.5*np.sin(2*np.pi*220*tt))*np.sin(np.pi*tt/1.4)*0.25
lib={'whoosh':lambda:sweep(200,1500,0.5,0.28,True),'pop':lambda:sweep(700,1400,0.08,0.3),'thud':hit,'swish':lambda:sweep(900,2500,0.2,0.1,True),
 'boom':boom,'slam':slam,'hit':hit,'tank':tank,'jet':jet,'horn':horn,'type':lambda:np.concatenate([janggu_tta()*0.6,np.zeros(int(sr*0.1))]),
 'tick':lambda:janggu_tta()*0.8,'ding':lambda:ks(1046,1.0)*0.8+ks(1568,1.0)*0.5,'quiz':lambda:ks(660,0.6)*0.6,'outro':lambda:ks(523,1.5)*0.7+ks(784,1.5)*0.5}
for tt0,k in sfx:add(lib[k](),tt0,0.9)
mix/=max(1e-6,np.abs(mix).max()/0.92);f=int(sr*1.0);mix[-f:]*=np.linspace(1,0,f)
w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
