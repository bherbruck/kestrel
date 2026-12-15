from brand import O,sp,Path
import numpy as np,imageio_ffmpeg
from scipy import signal as s
from scipy.io import wavfile
ff=imageio_ffmpeg.get_ffmpeg_exe()
sr,w=wavfile.read('heavy_master.wav')
n=int(2.5*sr); t=np.arange(n)/sr; pi=np.pi
folder=O/'ending_slams';folder.mkdir(exist_ok=True)
rng=np.random.default_rng(7192)
def band(x,a,b):
 return s.sosfilt(s.butter(3,(a,b),fs=sr,btype='bandpass',output='sos'),x)
def noise(a,b):
 z=band(rng.normal(size=n),a,b)
 return z/z.std()
def phase(f):return np.cumsum(np.broadcast_to(f,t.shape))*2*pi/sr
def sine(f):return np.sin(phase(f))
def tail(d):return np.exp(-t/d)
def env(a,d):return (1-tail(a))*tail(d)
def delay(x,d):
 k=round(d*sr)
 return np.pad(x,(k,0))[:n]
def space(x,decay,hi,pre):
 # Dark, diffuse early reflections turn into a stereo decay
 ir=noise(100,hi)*env(.015,decay)
 ir=delay(ir,pre)
 y=s.fftconvolve(x,ir)[:n]
 return y/(np.std(y[:sr//2])+1e-9)
def mode(f,drop,d):
 return sine(f*(1+drop*tail(.032)))*env(.00065,d)
def steel():
 # Dense midrange crumple, resonant chassis, close-up undercarriage thump
 piston=sine(42+39*tail(.089)+118*tail(.017)+327*tail(.003))*env(.0005,.28)
 body=np.tanh(2.7*piston+.69*noise(60,277)*env(.001,.116))
 plate=sum(mode(f,.075,d)*amp for f,d,amp in [(98,.25,.49),(153,.109,.4),(227,.175,.25),(361,.08,.37),(521,.048,.22),(785,.027,.13)])
 onset=plate+.69*noise(346,4120)*env(.0002,.027)+.46*noise(1200,7190)*env(.0001,.006)
 collapse=delay(.64*noise(93,613)*env(.001,.129)+.45*mode(78,.64,.13),.048)
 slam=body+onset+collapse
 pairs=[]
 for _ in range(2):
  crunch=0.
  for j in range(38):
   d=rng.uniform(.001,.021)
   f=rng.uniform(201,1860)
   dt=rng.exponential(.086)
   crunch+=delay(.47*noise(f*.5,f*2.4)*env(.0002,d)*np.exp(-dt*5),dt)
  bolt=delay(.51*mode(115,.42,.065)+.43*noise(251,2700)*env(.0003,.036),.171+rng.uniform(0,.007))
  pairs.append(np.tanh(1.14*(slam+crunch+bolt))+.129*space(slam,.31,1510,.021))
 return pairs
def glitch():
 # FM foldback with a detuned saw pair. Granular repeats lock to the final 120 BPM bar.
 f=45.8+95*tail(.033)+306*tail(.003)+8*tail(.15)
 sub=np.sin(phase(f))*env(.00068,.42)
 bass=np.tanh(3.45*sub+.66*noise(60,227)*env(.001,.095))
 crunch=.74*noise(590,4880)*env(.00014,.033)+.76*noise(128,655)*env(.00055,.081)
 pairs=[]
 for side in [-1,1]:
  r=45.8+26*tail(.062)+2*tail(.31)
  p=phase(r)
  fm=np.sin(2*p+np.sin(phase(3.017*r+side*1.3))*(6.2*tail(.14)+1.3))
  reese=s.sawtooth(phase(2*r+side*2.4))+.7*s.sawtooth(phase(2*r-side*1.75))
  grain=band(np.tanh(2*fm+reese),128,1710)
  synth=(grain+.24*noise(90,430))*env(.003,.27)
  cut=np.clip((.228-t)/.009,0,1)
  packets=0
  for a,d,g,rate in [(.25,.102,.62,1.03),(.375,.047,.53,.74),(.4375,.036,.47,.61),(.50,.235,.47,.5)]:
   sample=np.interp(t*rate,t,synth+.48*crunch)
   sample=sample[np.arange(n)//11*11]
   packets+=g*delay(sample*env(.00032,d)*np.clip((d-t)/.006,0,1),a)
  reboot=delay(np.tanh(2*sine(33+59*tail(.048))*env(.004,.123))*.46,.5)
  y=bass*.92+crunch+.94*synth*cut+packets+reboot
  pairs.append(np.tanh(1.34*y)+.058*space(y,.24,1130,.047))
 return pairs
def abyss():
 # Wide tunnel hit over a mono pressure wave. Formants sustain the last bass fifth.
 wave=sine(34.35+11.45*tail(.62)+61*tail(.076)+224*tail(.008))
 sub=np.tanh(2.3*wave*env(.001,.5))
 shock=1.03*noise(66,293)*env(.001,.137)+.54*noise(270,3210)*env(.0002,.062)
 core=np.tanh(1.47*(sub+shock+mode(86,.97,.185)))
 vowel=0
 for f0 in [91.6,137.4,183.2]:
  for j in range(4):
   f=f0*(1+rng.normal()*.004+.005*np.sin(2*pi*t*rng.uniform(3,5)+j)+.028*tail(.16))
   vowel+=s.sawtooth(phase(f)+rng.uniform(0,6.28),.86)
 voice=sum(amp*band(vowel,lo,hi) for lo,hi,amp in [(140,299,.29),(410,580,1.65),(771,969,1.17),(1600,2400,.45)])
 voice=voice/voice.std()*env(.24,.68)
 pairs=[]
 for i in range(2):
  rumble=noise(70,351)*env(.049,.54)
  reflections=space(shock+.25*voice,.57,1640,.043)
  cloud=space(voice,.43,1430,.087)
  y=core+.31*rumble+.20*reflections+.14*voice+.158*cloud
  pairs.append(np.tanh(1.15*y))
 return pairs
def encode(x):return np.int16(np.clip(np.round(32767*x),-32767,32767))
def loud(x):
 y=sp.run([ff,'-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype('f4').tobytes(),capture_output=True,check=True).stderr.decode(errors='ignore').split('Summary:')[-1]
 return float(y.split('I:')[1].split()[0]),float(y.split('Peak:')[-1].split()[0])
names=['steel_crush','signal_loss','abyss']
if __name__=='__main__':
 old=w[-n:]/32768
 print('original',loud(old),loud(old[:24000]))
 for i,fn in enumerate([steel,glitch,abyss]):
  x=np.stack([band(y,23,7800)*np.clip((2.42-t)/.33,0,1)*np.clip(t/.00028,0,1) for y in fn()],1)
  x/=abs(x).max()
  first=loud(x[:24000])[0]
  gain=min(-1.42-loud(x)[1],-11.75-first)
  x*=10**(gain/20)
  print(names[i],loud(x),loud(x[:24000]),'rms',np.round([20*np.log10(np.std(b)+1e-8) for b in np.split(x,10)],1))
  wavfile.write(folder/(names[i]+'.wav'),sr,encode(x))
