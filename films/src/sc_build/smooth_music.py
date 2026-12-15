from score_phrases import *
from pathlib import Path
path=Path('../../../outputs/tangency_motors/assembly/loop_build').resolve()
before=path/'solidcraft_loop.mp4'
after=path/'solidcraft_loop_remix.mp4'
previous=read('tubular/pack_fix/loop.wav')
master=read('audio_1.wav').astype('float64')
assert master.shape[0]==35*sr
# Take the pickup immediately before the drop. It lasts 15 frames.
start=15*2000
t=sr*10-start
intro=master[t:30*sr].copy()
assert len(intro)==495*2000
fade=np.linspace(0,1,round(sr*.42))[:,None]
intro[:len(fade)]*=fade*fade*(3-2*fade)
# Use a whole drum fill leading into the original powertrain break.
z=previous.astype('float64').copy()
z[:len(intro)]=intro
w=round(.135*sr)
u=np.linspace(0,1,w)[:,None]
u=u*u*(3-2*u)
st=len(intro)-w
second=master[270000-w:30*sr]
z[st:45*sr]=second
z[st:len(intro)]=intro[-w:]*np.cos(u*np.pi/2)+second[:w]*np.sin(u*np.pi/2)
# Leave the rest of the original mix, including the release, unchanged.
z[24*sr:]=previous[24*sr:]
assert len(z)==80*sr and np.max(np.abs(z))<1
print('mix',levels(z),'pickup',len(intro)/sr,'change after first break',abs(z[23*sr:]-previous[23*sr:]).max())
def write(file,audio):
 sp.run([ff,'-y','-v','error','-i',str(before),'-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart','-metadata','title=SolidCraft / Assembly loop / Black Current',str(file)],input=audio.astype('f4').tobytes(),check=True)
write(after,z)
def vhash(p):
 return sp.check_output([ff,'-v','error','-i',str(p),'-map','0:v','-c:v','copy','-f','hash','-hash','sha256','-'])
assert vhash(after)==vhash(before)
a=read(after)
print('samples',a.shape[0],'predicted',80*sr,'first peak in first second',np.argmax(abs(a[:sr]).max(1))/sr)
assert abs(len(a)-80*sr)<1024
print('previous',np.round([20*np.log10(np.std(i)) for i in np.split(previous[:25*sr],10)],1))
print('new     ',np.round([20*np.log10(np.std(i)) for i in np.split(a[:25*sr],10)],1))
result=sp.run([ff,'-nostats','-hide_banner','-xerror','-i',str(after),'-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace')
assert result.returncode==0,result.stderr[-600:]
print([l.strip()for l in result.stderr.splitlines()if any(v in l for v in ['Duration:', 'Audio: aac','Peak:', 'I:', 'frame='])][-5:])
