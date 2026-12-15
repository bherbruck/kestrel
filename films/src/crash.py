from slam_lab import *
# Use the same core as Signal Loss and bend its pitch before the transient has time to ring.
orig=wavfile.read(folder/'signal_loss.wav')[1]/32768
plate=wavfile.read(folder/'steel_crush.wav')[1]/32768
def falling(y,x):
 return np.interp(np.cumsum(x)/sr,t,y)
def fade(a,b):
 return np.clip((b-t)/(b-a),0,1)**2
def swell(a,b):
 return np.clip((t-a)/(b-a),0,1)
rate=.138+.831*tail(.163)+.23*tail(.019)
split=swell(.005,.185)
arcs=np.abs(noise(23,126))
core=np.sin(phase(296*rate)+.47*noise(75,477)*split)
out=[]
for i in range(2):
 hit=falling(orig[:,i],rate)
 crush=falling(plate[:,i],rate*.85)
 current=band(.88*hit+.6*crush,96,8500)
 # successive short tears in the same collapsing signal
 rip=0
 for onset,spd,dur in [(.013,.94,.035),(.049,.73,.031),(.088,.64,.027),(.126,.49,.023),(.16,.43,.018)]:
  rip+=delay(falling(current,spd)*env(.00045,dur),onset+.001*i)
 torn=current+.55*rip+.107*core+.14*noise(185,2050)
 fizz=band(noise(430,11900)*(.28+.59*arcs),720,10300)
 distortion=np.tanh(torn*(2.8+split*8)+fizz*split)
 clk=np.cumsum(1/(1+split**1.5*10))
 idx=np.searchsorted(clk,np.floor(clk)).clip(0,n-1)
 crushdown=distortion*(1-.74*split)+distortion[idx]*.74*split
 elec=band(crushdown,104,8100)*(.34+.125*split)
 rain=falling(fizz,.24+.91*tail(.218))*(.082+.18*split)
 fizz_env=env(.009,.183)*fade(.27,.57)
 fast=elec*env(.0014,.168)*fade(.25,.55)+rain*fizz_env
 thud=band(hit,32,177)*.52*env(.001,.126)*fade(.115,.29)
 y=fast+thud+.026*space(fast,.115,3500,.009)*fade(.156,.655)
 out.append(band(y,32,12100)*fade(.53,.69))
hit=np.stack(out,1)
hit*=10**(min(-1.9-loud(hit)[1],-15.2-loud(hit[:24000])[0])/20)
print(loud(hit[:24000]),[round(20*np.log10(np.std(z)+1e-8),1) for z in np.split(hit[:sr],10)])
k=32*sr
pcm=w.copy();pcm[k:]=encode(hit)
wavfile.write('crash_mix.wav',sr,pcm)
wavfile.write(folder/'signal_loss_crash.wav',sr,pcm[k:k+int(.7*sr)])
