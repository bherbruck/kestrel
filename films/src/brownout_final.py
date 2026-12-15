from slam_lab import *
fs,a=wavfile.read('crash_mix.wav')
hz,b=wavfile.read(folder/'brownout.wav')
assert fs==hz==48000 and a.shape==(1656000,2) and b.shape==(81600,2)
start=32*fs
a[start:]=0
a[start:start+len(b)]=b
wavfile.write('brownout_final.wav',fs,a)
