from slam_lab import *
keys=['brownout','arc_flash','dead_channel','tunnel_static']
base=wavfile.read('crash_mix.wav')[1]
old=base[32*sr:].astype(float)/32768
def fall(x,ratio):return np.interp(np.cumsum(ratio)/sr,t,x)
def end(at,length):return .5+.5*np.cos(pi*np.clip((t-at)/length,0,1))
def pad(x):return np.clip(x,0,1)
def hold(x,k):
 clk=np.cumsum(1/k)
 return x[np.searchsorted(clk,clk.astype(int)).clip(0,n-1)]
def room(x,i,j):
 d=[.177,.202,.169,.245][i]
 # dark space, damping faster above the mids
 pred=[.022,.017,.028,.045][i]
 ir=noise(115,2040)*env(.008,d)+.49*noise(2120,6710)*env(.003,.46*d)
 ir=delay(ir,pred+.0015*j)
 reflections=0
 for a in [.008,.016,.026,.054,.09]:
  reflections+=delay(band(x,104,4100),pred+a*rng.uniform(.72,1.2))*.14*np.exp(-a/.05)
 rev=s.fftconvolve(x,ir)[:n]
 rev=rev/np.std(rev[:sr//3])*[.136,.143,.125,.174][i]
 return rev+reflections
def build(i):
 shared=noise(130,3530)
 low=noise(15,73)
 spark=np.abs(noise(30,304))
 motion=pad(.76+.22*low+.13*noise(164,380))
 sides=[]
 for j in [-1,1]:
  rate=[.25+.8*tail(.104),.15+.87*tail(.148),.24+.86*tail(.069),.19+.89*tail(.142)][i]
  noise1=.4*shared+.6*noise(310,8200)
  static=fall(noise1,rate)*(.52+.45*spark)
  p=phase(([178,237,201,144][i]+.85*j)*rate*(1+.029*low))
  grit=noise(366,7312)
  if i==0:
   # Overloaded transformer sputtering out, line buzz survives last
   saw=s.sawtooth(p+.085*shared,.13)+.34*np.sin(p*3.02)
   motor=np.tanh(4.9*saw+1.54*static+.42*shared)
   z=(motor*.66+.33*static+.12*grit)*motion*env(.001,.228)*end(.25,.133)
   z+=.19*np.sin(p)*env(.002,.105)
  elif i==1:
   # Broad electric strike, irregular hot crackle through a shrinking band
   grain=rng.normal(size=n)*(rng.random(n)<.067)
   charge=np.sin(p+.75*np.sin(phase(451*rate))+.11*low)
   motor=band(np.tanh(3.1*charge+1.42*static+2*grain),124,5370)
   z=(.54*motor+.54*static+.27*band(grain,1230,10510)*3.1+.105*grit)*env(.0005,.131)*(.47+.67*motion)*end(.18,.164)
  elif i==2:
   # Aliased signal drops out in shorter and shorter bursts
   cut=1-.90*sum((1-end(a,.002))*end(b,.003) for a,b in [(.088,.102),(.159,.181),(.215,.232),(.252,.264),(.279,.289)])
   y=np.sin(p+.87*np.sin(phase(332*rate))+.24*shared)
   digital=hold(np.tanh(3.2*y+2.18*static+.27*grit),2+13*pad(t/.222))
   z=(.6*digital+.25*static+.15*grit)*cut*env(.00067,.242)*end(.30,.035)
  else:
   # A low, saturated FM buzz reflecting off tunnel walls
   tone=np.sin(p+1.08*np.sin(phase(298*rate))+.139*shared)+.56*np.cos(2*p)
   motor=np.tanh(3.8*tone+1.9*static+.21*grit)
   z=(.68*motor+.28*static+.14*grit)*env(.001,.176)*(.52+.56*motion)*end(.163,.161)
   z+=.27*np.sin(p)*env(.002,.12)
  z+=old[:,(j+1)//2]*[.77,.89,.71,1.08][i]*tail(.099)
  dry=band(np.tanh(z*1.21),[36,75,58,32][i],9600)
  sides.append(band(dry+room(dry,i,j),29,11300)*end(1.31,.37))
 out=np.stack(sides,1)
 out*=10**(min(-15.8-loud(out[:24000])[0],-2.2-loud(out)[1])/20)
 return out
if __name__=='__main__':
 for i,key in enumerate(keys):
  x=build(i)
  print(key,loud(x[:24000]),np.round([20*np.log10(np.std(q)+1e-9) for q in np.split(x[:sr*3//2],6)],1))
  wavfile.write(folder/(key+'.wav'),sr,encode(x[:int(sr*1.7)]))
