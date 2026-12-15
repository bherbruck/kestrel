from assemble_film import *
from scipy import signal as sg
from scipy.io import wavfile
import re
sr=48000
def read(p):
 return np.frombuffer(sp.check_output([ff,'-loglevel','error','-i',str(p),'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).copy()
def levels(x):
 y=sp.run([ff,'-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype('f4').tobytes(),capture_output=True,check=True).stderr.decode(errors='ignore').split('Summary:')[-1]
 return float(y.split('I:')[1].split()[0]),float(y.split('Peak:')[-1].split()[0])
def analyze(x):
 m=x.mean(axis=1)
 f,t,b=sg.stft(m[::2],24000,nperseg=1024,noverlap=964)
 flux=np.maximum(0,np.diff(np.log1p(np.abs(b)*500),axis=1)).sum(axis=0)
 a=flux-flux.mean();ac=sg.correlate(a,a)[len(a)-1:];pk=sg.find_peaks(ac[:600],distance=8)[0]
 print('BPM',[(round(24000/k,2),round(float(ac[k]/ac[0]),3)) for k in sorted([i for i in pk if i>110],key=lambda x:-ac[x])[:5]])
 p=sg.find_peaks(flux,distance=83,prominence=.19*max(flux))[0]
 print('attacks',np.round(t[p[:16]],3),'last',np.round(t[p[-6:]],3));print('energy',np.round([20*np.log10(np.std(u)+1e-6) for u in np.array_split(m,14)]))
if __name__=='__main__':
 for i in range(1,4):
  x=read(f'score_{i}.mp3');print(i,len(x)/sr,levels(x));analyze(x)
