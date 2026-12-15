from brand import O,sp,Path
import numpy as np,imageio_ffmpeg as ff
from scipy.io import wavfile
sr,y=wavfile.read('late_mix.wav');x=wavfile.read('choir_mix.wav')[1]
k=26*sr;end=k+sr//2
r=np.linspace(0,1,end-k)[:,None]
r=r*r*(3-2*r)
y[:k]=x[:k];y[k:end]=np.rint(x[k:end]*(1-r)+y[k:end]*r)
wavfile.write('late_master.wav',sr,y)
