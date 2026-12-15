from slam_lab import *
from scipy.interpolate import PchipInterpolator
fs,src=wavfile.read(folder/'signal_loss.wav')
assert fs==sr
src=src/32768.
def curve(nodes):return PchipInterpolator(*zip(*nodes))(t)
# Sweep smoothly through an octave, then down to a quarter-speed dying motor.
ratio=curve([(0,1),(.055,.986),(.24,.84),(.56,.63),(.89,.479),(1.35,.341),(1.88,.225),(2.5,.155)])
read=(np.cumsum(ratio)-1)/sr
drive=curve([(0,0),(.08,.11),(.25,.42),(.71,.84),(1.57,1),(2.5,1)])
def clip(x):return np.clip(x,0,1)
def normalize(x,secs=.025):
 energy=s.fftconvolve(x*x,s.windows.hann(int(sr*secs*2))/(sr*secs),'same')
 return x/np.sqrt(np.maximum(energy,0)+.000002)
# Granular electrical interruptions lock the original digital accent to the pitch glide.
splutter=np.minimum(abs(noise(8,41)),2.2)
pulses=(.79+.20*np.sin(phase(49*ratio))+.12*noise(4,19))
power=clip(1-drive*(.12+.34*splutter+.15*noise(43,91)))
env_arc=curve([(0,0),(.042,.44),(.144,.81),(.265,1),(.55,.8),(.955,.55),(1.4,.29),(1.86,.124),(2.26,.035),(2.46,0),(2.5,0)])
# Control the dry impact, removing the second kick as the transients stretch out.
direct=curve([(0,.60),(.065,.67),(.19,.59),(.45,.39),(.60,.27),(.73,.145),(.96,.069),(1.53,.028),(2.5,0)])
common=noise(90,1170)
out=[]
for i in range(2):
 sig=np.interp(read,t,src[:,i])
 body=band(sig,38,7900)*direct*clip(t/.0034)
 # Fold the original carrier into progressively more harmonics as its pitch falls.
 x=normalize(band(sig,48,1850))
 oscillator=phase((183.2+(-1 if i==0 else 1)*1.07)*ratio)
 carrier=.66*np.sin(oscillator+(.34+3.45*drive)*np.sin(oscillator*1.5+.18*common))
 carrier+=.34*s.sawtooth(oscillator*2,.21)+.41*x
 jitter=drive**1.4*(.34*common+.39*noise(400,3790))
 distorted=np.tanh((carrier+jitter)*(.8+6.0*drive))
 # Reduce sampling frequency continuously and let the signal crumble.
 clock=np.cumsum(1/(1+drive**2*11))
 ix=np.searchsorted(clock,np.floor(clock)).clip(0,n-1)
 broken=distorted*(1-drive)+distorted[ix]*drive
 buzz=band(broken,77,5100)*(.176+.078*drive)
 # Stereo micro-arcs and a shrinking high frequency band track the falling pitch.
 grains=rng.uniform(size=n)<(.065-.055*drive)
 sparks=grains*rng.normal(size=n)
 airy=noise(1400,10100)
 raw=.53*airy+3.6*sparks+.3*noise(750,3200)
 z=np.interp(read,t,raw)
 fizz=band(z,610,9750)
 fizz*=.108*(.3+.54*splutter+.31*abs(noise(20,91))) * (.68+.32*abs(x))
 # Keep a descending voiced core audible underneath the random sparks.
 glide=phase((275+(-1 if i==0 else 1)*1.35)*ratio*(1+.005*common))
 motor=np.tanh(1.7*(np.sin(glide+.29*drive*common)+.34*np.sin(2*glide+.53*drive*common)+.17*np.sin(3*glide)))
 arc=((buzz*.76+fizz)*(.81*power+.19)*pulses+.124*motor*(.59+.41*power))*env_arc
 wet=space(arc,.21,2850,.023)*.012
 y=band(body+arc+wet,28,10500)*clip((2.46-t)/.44)
 out.append(y)
hit=np.stack(out,axis=1)
def report(x):
 print('full/first',loud(x),loud(x[:24000]))
 for a,b in [(27,145),(155,1100),(1200,9000)]:
  q=band(x[:,0],a,b)
  print(a,np.round([20*np.log10(np.std(xx)+1e-8) for xx in np.split(q,10)],1))
report(src);report(hit)
wavfile.write(folder/'signal_loss_decay.wav',sr,encode(hit))
