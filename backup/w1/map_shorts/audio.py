import numpy as np,json,sys,wave
sr=44100
sfx=json.load(open(sys.argv[1]));dur=float(sys.argv[2]);out=sys.argv[3];key=float(sys.argv[4]);bpm=float(sys.argv[5])
N=int(sr*(dur+0.5));mix=np.zeros(N)
rng=np.random.default_rng(1)
def env(n,a,d):t=np.arange(n)/sr;return np.minimum(t/a,1)*np.exp(-t/d)
def tone(f,l,d=0.2,a=0.003,w='sin'):
    t=np.arange(int(sr*l))/sr;ph=2*np.pi*f*t
    x=np.sin(ph) if w=='sin' else (2*(t*f%1)-1 if w=='saw' else np.sign(np.sin(ph)))
    return x*env(len(t),a,d)
def add(x,t,g=1.0):
    i=int(t*sr);
    if i>=N:return
    x=x[:N-i];mix[i:i+len(x)]+=x*g
# BGM
beat=60/bpm;prog=[0,-4,-7,-2] # I vi IV V-ish relative semitones (major)
base=key
chords=[[0,4,7],[-3,0,4],[5,9,12],[7,11,14]]
t=0;bar=0
while t<dur-2.2:
    for b in range(4):
        tb=t+b*beat
        kick=tone(55,0.3,0.09)*1.0;kick*=np.exp(-np.arange(len(kick))/sr*3);add(tone(60*np.exp(0),0.25,0.08),tb,0.55)
        if b in(1,3):n=int(sr*0.18);add(rng.standard_normal(n)*env(n,0.001,0.05),tb,0.22)
        for h in(0,0.5):n=int(sr*0.05);add(rng.standard_normal(n)*env(n,0.001,0.012),tb+h*beat,0.06)
        ch=chords[bar%4]
        add(tone(base/2*2**(ch[0]/12),beat*0.9,0.25,w='saw')*0.5,tb,0.10)
        for k,s in enumerate([0,1,2,1]):
            add(tone(base*2*2**(ch[s]/12),beat*0.45,0.12,w='sq'),tb+k*beat/4,0.035)
    t+=4*beat;bar+=1
# SFX
def sweep(f0,f1,l,g=0.5,noise=False):
    n=int(sr*l);tt=np.arange(n)/sr;f=np.linspace(f0,f1,n)
    x=rng.standard_normal(n)*0.6 if noise else np.sin(2*np.pi*np.cumsum(f)/sr)
    return x*np.sin(np.pi*tt/l)*g
lib={'whoosh':lambda:sweep(300,1200,0.45,0.25,True),'pop':lambda:sweep(500,1300,0.09,0.5),
 'thud':lambda:np.concatenate([tone(70,0.35,0.12)*1.2]) + 0,'swish':lambda:sweep(800,2000,0.18,0.10,True),
 'blip':lambda:np.concatenate([tone(880,0.07,0.05),tone(1320,0.1,0.06)])*0.35,
 'boom':lambda:(rng.standard_normal(int(sr*1.0))*env(int(sr*1.0),0.002,0.25)*0.7+tone(45,1.0,0.35)),
 'tick':lambda:tone(1500,0.08,0.03)*0.5,'ding':lambda:(tone(1046,0.9,0.35)+tone(1568,0.9,0.3)*0.6+tone(2093,0.9,0.25)*0.4)*0.45,
 'quiz':lambda:np.concatenate([tone(660,0.12,0.08),tone(880,0.12,0.08),tone(1100,0.25,0.12)])*0.4,
 'hook':lambda:sweep(200,900,0.6,0.35,True),'outro':lambda:np.concatenate([tone(784,0.15,0.1),tone(988,0.15,0.1),tone(1175,0.5,0.25)])*0.4}
for t,k in sfx:add(lib[k](),t,1.0)
# stamp extra punch
mix/=max(1,np.abs(mix).max()/0.9)
# fade out
f=int(sr*1.0);mix[-f:]*=np.linspace(1,0,f)
d=(mix*32767).astype(np.int16)
w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(d.tobytes());w.close()
