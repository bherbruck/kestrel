from brand import O,sp,Path
import numpy as np,imageio_ffmpeg
from scipy import signal as sg
from scipy.io import wavfile
sr,pcm=wavfile.read('late_master.wav')
assert sr==48000 and pcm.shape==(1656000,2)
k=32*sr
rng=np.random.default_rng(7289)
t=np.arange(len(pcm)-k)/sr
def band(y,a,b):
 return sg.sosfilt(sg.butter(3,(a,b),fs=sr,btype='bandpass',output='sos'),y)
def noise(a,b):
 n=band(rng.normal(size=t.size),a,b)
 return n/np.std(n)
def osc(freq):return np.sin(np.cumsum(freq)*2*np.pi/sr)
def swell(a,d):return (1-np.exp(-t/a))*np.exp(-t/d)
# Single compressed impact and downward pitch sweep. All upper detail is aperiodic.
low=osc(32+16*np.exp(-t*3.2)+84*np.exp(-t*46)+126*np.exp(-t*260))
punch=osc(64+103*np.exp(-t*22)+171*np.exp(-t*150))
core=.74*low*swell(.0014,.43)+.44*punch*swell(.0006,.116)
fracture=noise(73,328)*swell(.0007,.205)
grit=noise(285,1500)*swell(.00034,.061)
base=np.tanh(1.7*(core+.325*fracture+.27*grit))
# Low-mid distortion carries the impact on smaller speakers
growl=band(np.tanh(3.6*(.76*low+.39*punch+.39*noise(72,250))),89,810)
base+=.33*growl*swell(.007,.36)
out=[]
for side in [-1,1]:
 air=noise(118,695)*swell(.008,.3)*.153+noise(77,300)*swell(.043,.51)*.128
 thwack=.136*noise(540,2680)*swell(.00038,.026)
 texture=band(np.tanh(1.8*noise(100,240)+.41*noise(228,751)),95,740)*.18*swell(.018,.38)
 ch=base+air+thwack+texture
 ch=band(np.tanh(1.18*ch),25,3900)
 out.append(ch)
hit=np.stack(out,axis=1)
hit*=.87/np.max(abs(hit))
hit*=np.clip((2.27-t)/.57,0,1)[:,None]
new=pcm.copy()
# Fade the last 4ms of the air rush before the old transient's 2ms stereo lead.
new[k-300:k]=np.rint(pcm[k-300:k]*np.clip(np.linspace(1,-.92,300),0,1)[:,None])
new[k:]=np.int16(hit*32767)
wavfile.write('heavy_master.wav',sr,new)
def report(p):
 y=p[k:].astype(float)/32768
 for u,v in [(0,.12),(.12,.38),(.38,.95),(.95,1.65),(1.65,2.5)]:
  a=y[round(sr*u):round(sr*v),0]
  print(u,*(round(20*np.log10(np.std(band(a,*f))+1e-8),1) for f in [(26,100),(100,600),(1500,10000)]))
print('seconds | sub | body | highs, dB');report(pcm);print('new');report(new)
ff=imageio_ffmpeg.get_ffmpeg_exe()
src=O/'kestrel_black_choir_final.mp4'
dest=O/'kestrel_black_choir_impact.mp4'
sp.run([ff,'-v','error','-y','-i',str(src),'-i','heavy_master.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',str(dest)],check=True)
def vhash(f):
 return sp.check_output([ff,'-v','error','-i',str(f),'-map','0:v:0','-c','copy','-f','hash','-hash','sha256','-'])
assert vhash(src)==vhash(dest)
print('video bitstream verified')
p=sp.run([ff,'-hide_banner','-xerror','-i',str(dest),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,encoding='utf8',errors='replace',check=True)
assert 'frame=  828' in p.stderr and 'Duration: 00:00:34.50' in p.stderr
print(p.stderr.split('Summary:')[-1][:330])
sp.run([ff,'-v','error','-y','-ss','28','-i',str(dest),'-map','0:v:0','-map','0:a:0','-c:v','libx264','-threads','10','-preset','fast','-crf','15','-c:a','aac','-b:a','320k','-movflags','+faststart',str(O/'kestrel_ending.mp4')],check=True)
