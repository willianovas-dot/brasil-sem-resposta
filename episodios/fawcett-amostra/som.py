import json,numpy as np,soundfile as sf
from numpy import pi
SR=48000; T=json.load(open('tempos.json')); D=T[-1]['fim']; N=int(D*SR); m=np.zeros(N); e=np.zeros(N); r=np.random.default_rng(4); ini={x['id']:x['ini'] for x in T}
def poe(b,t,s,v=1):
    i=int(t*SR); s=s[:max(0,N-i)]; b[i:i+len(s)]+=s*v
t_=lambda d:np.arange(int(d*SR))/SR
nota=lambda n:440*2**((n-69)/12)
def pizz(n,d=.5): t=t_(d); f=nota(n); return sum(np.sin(2*pi*f*k*t)*np.exp(-t*(7+4*k))/k for k in(1,2,3,4))*(1-np.exp(-t*900))
def marimba(n): t=t_(.45); f=nota(n); return (np.sin(2*pi*f*t)*np.exp(-t*9)+.35*np.sin(2*pi*f*3.93*t)*np.exp(-t*24))*(1-np.exp(-t*700))
def shaker(): t=t_(.06); x=r.normal(size=len(t)); return np.diff(x,prepend=0)*np.exp(-t*60)
def bumbo(): t=t_(.25); return np.sin(2*pi*(52*t+22*(1-np.exp(-t*30))/30*10))*np.exp(-t*14)
b=60/132; fim=ini['s7']; ac=[(45,[57,60,64]),(50,[57,62,65]),(52,[56,59,64]),(45,[57,60,64])]; mel=[69,None,72,71,69,None,64,None,65,None,69,68,64,None,None,None]
k=0
while k*b/2<fim-.05:
    t=k*b/2; c=ac[(k//8)%4]
    if k%4==0: poe(m,t,pizz(c[0],.6),.5); poe(m,t,bumbo(),.45)
    if k%4==2: poe(m,t,pizz(c[0]+7,.5),.35); [poe(m,t,pizz(n,.3),.13) for n in c[1]]
    if mel[k%16] and t<fim-.3: poe(m,t,marimba(mel[k%16]+(0 if (k//16)%2==0 else 12)),.3)
    poe(m,t,shaker(),.05 if k%2 else .025); k+=1
t=t_(D-fim); poe(m,fim,sum(np.sin(2*pi*nota(n)*t*(1+.0008*i)) for i,n in enumerate((45,52,57,60)))*np.exp(-t*.8)*(1-np.exp(-t*5)),.11)
for q in np.arange(ini['s6'],D-.3,.42): # grilos
    t=t_(.2); poe(e,q,np.sin(2*pi*4300*t)*(np.sin(2*pi*28*t)>0)*np.hanning(len(t)),.018)
def plop(f=520): t=t_(.11); return np.sin(2*pi*(f*t+f*3.2*t*t))*np.exp(-t*30)*(1-np.exp(-t*1500))
def vento(d=.22): t=t_(d); x=np.convolve(r.normal(size=len(t)),np.ones(14)/14,'same'); return x*np.sin(pi*t/d)**2
for x in T[1:]: poe(e,x['ini']-.1,vento(),.5)
for q,f in [(.08,420),(.55,520)]+[(ini['s2']+.1+i*.2,420+i*90) for i in range(4)]+[(ini[s]+.03,600) for s in('s3','s4','s5','s6')]+[(ini['s3']+1.4,380),(ini['s4']+.25,480),(ini['s4']+.45,560),(ini['s5']+.55,480),(ini['s6']+2.2,500),(ini['s7']+.25,300),(ini['s7']+.6,360)]: poe(e,q,plop(f),.3)
for i,q in enumerate((.5,.85,1.15,1.4,1.6,1.85)): t=t_(.12); poe(e,ini['s6']+q,np.sin(2*pi*(900+i*70)*t)*np.exp(-t*35),.13)
t=t_(.16); poe(e,ini['s4']+1.6,r.normal(size=len(t))*np.exp(-t*45)+.8*np.sin(2*pi*180*t)*np.exp(-t*30),.42)
t=t_(1.4); poe(e,ini['s4']+.2,np.sin(2*pi*(230*t+9*np.sin(2*pi*3.1*t)))*np.sign(np.sin(2*pi*230*t))*np.sin(pi*t/1.4),.028)
for q in np.arange(ini['s5']+.05,ini['s6']-.1,.115): t=t_(.05); poe(e,q,np.sin(2*pi*(260+60*r.random())*t)*np.exp(-t*80),.11)
v,s=sf.read('voz.wav'); v=np.interp(np.arange(N)/SR,np.arange(len(v))/s,v); v*=.82/np.abs(v).max()
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.45*np.clip(env/.08,0,1); x=v+m/np.abs(m).max()*.27*duck+e*.8; x*=min(1,.95/np.abs(x).max())
sf.write('mix.wav',np.stack([x,x],1),SR); print(D,int(round(D*30)))
