import numpy as np
from scipy.io import wavfile
from scipy import signal as sg
from math import pi
sr=48000;n=sr*32;tv=np.arange(n)/sr*24;rng=np.random.default_rng(9002)
def wave(s):
 rate,d=wavfile.read(s+'.wav')
 assert rate==sr
 return d.astype(float)/32768
def filter(y,f,k='high',order=3):
 return sg.sosfilt(sg.butter(order,f,fs=sr,output='sos',btype=k),y,axis=0)
def noise(t,a,b):
 n=filter(rng.normal(size=len(t)),[a,b],'bandpass')
 return n/np.std(n)
def env(t,a,b):return np.clip(t/a,0,1)*np.clip((t[-1]-t)/b,0,1)
def shape(xs):return np.interp(tv,*zip(*xs))
def ts(sec):return np.arange(round(sec*sr))/sr
def phase(f):return np.sin(2*pi*np.cumsum(f)/sr)
def place(out,fr,y,pan=0):
 k=round(fr*2000)
 stk=np.stack([np.sqrt(1-pan)*y,np.sqrt(1+pan)*y],axis=1)
 out[max(k,0):min(n,k+len(y))]+=stk[max(-k,0):min(len(y),n-k)]
sfx=np.zeros((n,2));inst=np.zeros_like(sfx)
sounds=[wave('fx%d'%i).mean(axis=1) for i in range(5)]
def fly(sample,frame,start,end,peak,speed,gain,side,tunnel=False):
 dry=sounds[sample][round(start*sr):round(end*sr)]
 dry=filter(dry,48);t=ts((end-start)/speed)
 center=(peak-start)/speed
 # interpolate trajectory. Arrival angle, pressure wave and receding high cut
 dz=t-center;d=np.tanh(dz*7)
 f=np.maximum(0,(center+(dz-.017*np.log(np.cosh(dz*6.5))))*speed*sr)
 dry=np.interp(f,np.arange(len(dry)),dry)
 bright=filter(dry,3400,'low')
 if sample==3:dry=filter(dry,1170,'low')
 else:dry=dry*(.6-.36*d)+bright*(.4+.36*d)
 dry/=np.std(dry)+1e-8
 dry*=gain/(1+abs(dz)*(1.35 if sample==3 else 3.5))*env(t,.114,.197)
 pos=side*(.14+.79*d)
 place(sfx,frame-24*center,dry,pos)
 if tunnel:
  for j in range(1,6):place(sfx,frame-24*center+1.93*j,filter(dry,2900,'low')*.6**j,(-1)**j*.69)
# Different acoustic viewpoints
