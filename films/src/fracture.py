from slam_lab import *
from pathlib import Path
out=O/'neon_run_impacts';out.mkdir(exist_ok=True)
lab=Path('long_impacts');lab.mkdir(exist_ok=True)
pcm=wavfile.read('brownout_final.wav')[1]
base=pcm.astype(float)/32768.
hit=base[:24000]
names=['01_dead_signal','02_buffer_crash','03_choir_freeze','04_voltage_drop']
def smooth(t):
 a=np.clip(t,0,1);return a*a*(3-2*a)
def up(start,d):return smooth((t-start)/d)
def gated(start,end,d):return up(start,d)*(1-up(end,d))
def normal(x,level=1):return x*level/(np.std(x)+1e-10)
def comb(src,at,width,rate,jitter):
 loc=(at+np.mod(np.cumsum(rate)/sr+jitter,width))*sr
 # Crossfade the final samples of every repeating buffer into an earlier lead-in.
 blend=smooth((loc/sr-at-width+.003)/.003)
 return np.interp(loc,np.arange(len(src)),src)*(1-blend)+np.interp(loc-width*sr,np.arange(len(src)),src)*blend
def finish(i):
 gen=np.random.default_rng(1984+i)
 ch=[]
 # hard sync with the 120 BPM kick, straight from the approved opening mix
 p0=hit.mean(1)
 grain=normal(noise(64,288))
 err=noise(10,27)
 def glitch(x,amount):
  clock=np.cumsum(1/amount)
  return x[np.searchsorted(clock,clock.astype('i8')).clip(0,n-1)]
 gate=np.ones(n)
 for a,d in [[(.30,.015),(.456,.028),(.72,.04),(.812,.014),(1.13,.043),(1.52,.052),(1.80,.02),(1.94,.055)],[(.355,.054),(.61,.04),(.918,.055),(1.295,.03),(1.55,.06),(1.76,.031)],[(.49,.025),(.547,.019),(.85,.086),(1.44,.018),(1.497,.028),(1.67,.065),(2.01,.036)],[(.202,.011),(.259,.007),(.406,.013),(.535,.018),(.627,.015),(.818,.072),(1.078,.033),(1.24,.07),(1.54,.041),(1.64,.021),(1.75,.09)]][i]:
  gate*=1-gated(a,a+d,.003)*.97
 for j,side in enumerate([-1,1]):
  b=hit[:,j]
  dry=np.pad(b,(0,n-len(b)))
  low=band(dry,30,150)
  # Preserve the main kick, compress the broken midrange separately from the sub.
  sample=normal(s.sosfilt(s.butter(3,112,fs=sr,btype='high',output='sos'),b))
  depth=up(.085,.30)
  if i==0:
   speed=(.94-.56*up(.12,.29)-.205*up(.46,1.4))*(1+.013*err)
   a=comb(sample,.08,.054,speed,.00038*err)
   x=comb(sample,.109,.018,speed*.79,.00018*grain)
   freq=phase(158*speed+41)
   z=np.tanh(1.25*a+.43*x+.66*np.sin(freq+.13*grain)+.14*noise(1150,10400))
   z=.49*z+.51*glitch(z,1+up(.12,.96)*15)
   g=up(.092,.125)*tail(.85)
   reverb=.52
  elif i==1:
   z=np.zeros(n)
   # Retap successively shorter portions of the same onset on the beat grid.
   for h,(a,d)in enumerate([(.25,.192),(.50,.11),(.625,.096),(.75,.073),(.8125,.054),(.875,.047),(.9375,.046),(1,.141),(1.25,.073),(1.3125,.041),(1.375,.035),(1.40625,.025),(1.4375,.023),(1.46875,.021),(1.5,.135),(1.75,.07),(1.875,.058)]):
    time=t-a
    index=(.006+time*max(.205,1-h*.046))*sr
    z+=np.interp(index,np.arange(len(sample)),sample)*gated(a,a+d,.002)*np.exp(-np.maximum(0,time)/d)*(.93+.21*side*(-1)**h)
   z=np.tanh(1.65*z+.12*comb(sample,.12,.045,.98-.71*depth,0))
   z=glitch(z,1+up(.3,1)*11)
   g=up(.122,.114)*tail(.86)
   reverb=.44
  elif i==2:
   # Sustain a cloud from the harmonic part of the first beat with overlapping windows.
   z=np.zeros(n)
   for h in range(82):
    onset=.031*h+gen.uniform(-.011,.011)
    dur=gen.uniform(.11,.238)
    k=int(onset*sr);l=int(dur*sr)
    a=max(0,k);end=min(n,k+l)
    if end<=a:continue
    v=np.arange(a-k,end-k)
    p=gen.uniform(.05,.21)*sr+v*(1+.007*side)*(.86-.50*smooth(onset/1.5))*[1,.5,1,1.5][h%4]
    z[a:end]+=np.interp(p,np.arange(len(sample)),sample)*np.sin(pi*v/l)**2
   z=np.tanh(z+.18*grain)
   z=.58*z+.42*glitch(z,2+5*depth+7*up(.8,1.1))
   g=up(.059,.223)*tail(.91)
   reverb=.65
  else:
   speed=(.12+.88*tail(.34))*(1+.013*err)
   z=comb(sample,.04,.032,speed,.0001*grain)
   field=phase(265*speed+18+side*.57)
   buzz=s.sawtooth(field+.165*grain,.21)
   tear=normal(band(noise(335,11800)*np.abs(noise(30,158)),402,8250))
   z=np.tanh(1.60*buzz+.81*z+.38*tear)
   z=.37*z+.63*glitch(z,1+up(.13,1.19)*18)
   z+=.19*tear*depth
   g=up(.043,.114)*tail(.82)
   reverb=.48
  z=band(z,98,7500)
  z=normal(z[slice(None)],.148 if i!=2 else .124)*g*gate
  fp=[.31,.31,.28,.18][i]
  present=dry*(1-up(fp-.105,.132))+low*up(fp-.105,.132)*(1-up(.315,.13))
  sub=.122*sine(42-12*up(.31,.82))*up(.215,.13)*tail(.55)
  broken=z+sub
  echo=space(z+.2*band(dry,129,6350),reverb,3600,.028+j*.008)*[.032,.026,.048,.031][i]
  echo*=up(.069,.085)*(.52+.48*gate)
  y=present+broken+echo
  y=present+band(broken+echo,25,17770)
  y=dry*(1-up(.04,.045))+y*up(.04,.045)
  ch.append(y*(1-up(1.78,.67)))
 x=np.stack(ch,1)
 x*=10**(min(-1.45-loud(x)[1],-12.7-loud(x[:24000])[0])/20)
 return x
if __name__=='__main__':
 for i,name in enumerate(names):
  x=finish(i)
  print(name,loud(x[:24000]),loud(x),np.round([20*np.log10(np.std(a)+1e-9)for a in np.split(x,10)]))
  raw=pcm.copy()
  raw[-n:]=encode(x)
  wavfile.write(lab/(name+'.wav'),sr,raw)
  wavfile.write(out/(name+'.wav'),sr,raw[-n:])
