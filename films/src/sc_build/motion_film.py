import timed_base as original
from timed_base import *
from film_parts import seq
import wave
out=O/'assembly'/'feature_timelapse'
out.mkdir(parents=True,exist_ok=True)
# First frame back in the assembly, insert duration, part, target x/y, maximum scale, title
cuts=[
 (75,105,'02',964,299,2.42,'Traction battery'),
 (105,105,'04',1247,394,3.14,'Electric drive unit'),
 (203,90,'06',1045,865,3.35,'Suspension upright'),
 (231,90,'05',1118,888,2.84,'Wheel & brake rotor'),
 (315,90,'15',1050,294,1.96,'Cockpit & seats')]
phases={
 '02':[(1,'Tray & cooling plate'),(9,'Cell modules'),(285,'Lid & fasteners')],
 '04':[(1,'Gear profiles'),(9,'Rotor & stator'),(25,'Cooling fins'),(49,'Reduction gear housing'),(70,'Inverter & connectors')],
 '05':[(1,'Revolved tire & rim'),(13,'Drilled brake rotor'),(21,'Hub & sockets'),(28,'Spoke pattern')],
 '06':[(1,'Upper joint'),(37,'Lower joint'),(70,'Steering arms'),(83,'Hub bearing'),(108,'Brake caliper')],
 '15':[(1,'Driver seat'),(44,'Passenger seats'),(141,'Console & controls')]}
raw=original.image_for
def zoom(im,x,y,z):
 return cv.warpAffine(im,np.float32([[z,0,W/2-z*x],[0,z,H/2-z*y]]),(W,H),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
def push(i,mode):
 im,op,desc=raw(i,mode)
 for k,l,n,x,y,z,title in cuts:
  if -13<i-k<14:
   delta=i-k
   s=smooth(1-abs(delta+.5)/13.5)
   scale=1+(z-1)*s
   if n=='05' and delta<=0:x+=min(352,-65*delta);y+=min(85,-19*delta)
   if n=='06' and delta<=0:x+=min(246,-63*delta);y+=min(77,-21*delta)
   if delta>0:
    if n=='05':x-=min(250,52*delta);y-=min(84,16*delta)
    if n=='06':x-=min(242,53*delta);y-=min(77,19*delta)
    if n=='15':y+=min(240,34*delta)
    if n=='02':y+=min(305,38*delta)
    if n=='04':y+=min(215,26*delta)
   xx=np.clip(960+(x-960)*s*z/scale,960/scale,W-960/scale)
   yy=np.clip(540+(y-540)*s*z/scale,540/scale,H-540/scale)
   return zoom(im,xx,yy,scale),op,desc
 return im,op,desc
original.image_for=push
@lru_cache(10)
def readpart(n,num):
 a=cv.imread(f'detail/build/{n}_{num:03}.png')
 if a is None:raise FileNotFoundError((n,num))
 bar=cv.resize(a[1336:1387,6:2554],(1780,36),interpolation=cv.INTER_AREA)
 return a[188:1268,320:2240].copy(),bar
def part(c,j):
 k,l,n,x,y,z,title=c
 a=seq[n]
 if n=='05':pos=min(40,max(0,round((j-6)*40/74)))
 elif n=='04':pos=min(len(a)-1,max(0,j-5))
 elif n=='02':pos=min(len(a)-1,max(0,j-3))
 else:pos=round((len(a)-1)*min(1,j/(l-11)))
 i=a[pos]
 basepic,bar=readpart(n,i)
 im=basepic.copy()
 im[1030:,1850:]=im[1029,1849]
 if n=='04' and j<15:
  s=1-smooth((j-3)/12)
  im=zoom(im,960+s*368,540+s*121,1+1.05*s)
 if n=='05' and j<7:
  s=1-smooth((j-1)/6)
  im=zoom(im,960,540-297*s,1+1.3*s)
 im[-230:]=plate(im[-230:],bottom)
 im[:193]=plate(im[:193],top)
 pic=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));d=ImageDraw.Draw(pic)
 mark(pic,68,48,58)
 txt(d,143,75,'SolidCraft','b',40)
 d.line((377,58,377,98),fill='#526784',width=2)
 txt(d,407,78,'KESTREL GT','c',27)
 txt(d,1852,76,f'{i:,} / {a[-1]} FEATURES','c',29,white,'rm')
 phase=next(b for q,b in reversed(phases[n]) if q<=i)
 txt(d,70,932,title,'b',45)
 txt(d,72,989,'PART HISTORY    /    SOLIDCRAFT MCP','c',24,muted)
 txt(d,1849,936,phase,'b',33,'#a8cdff','rm')
 txt(d,1849,988,files[n],'m',26,white,'rm')
 im=cv.cvtColor(np.asarray(pic),cv.COLOR_RGB2BGR)
 im[1018:1054,70:1850]=bar
 return im
files={n:next(Path('components').glob(n+'_*.scprt')).name for n in seq}
timeline=[]
for f in range(840):
 for c in cuts:
  if c[0]==f:timeline.extend((c,j) for j in range(c[1]))
 timeline.append((None,f))
def render(t,mode):
 c,j=timeline[t]
 if c is None:return original.shot(j,mode)
 return part(c,j)
def music():
 with wave.open('audio_1.wav') as w:
  assert w.getframerate()==48000
  x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)
 stop=30*48000;start=10*48000
 count=2400
 mix=np.concatenate([x[:stop],x[start:]])
 u=np.linspace(0,1,count)[:,None];u=u*u*(3-2*u)
 mix[stop-count:stop]=x[stop-count:stop]*(1-u)+x[start-count:start]*u
 assert len(mix)==len(timeline)*2000
 with wave.open('install_score.wav','wb') as w:
  w.setparams((2,2,48000,len(mix),'NONE','not compressed'))
  w.writeframes(mix.round().astype('<i2').tobytes())
def export(mode):
 path=out/f'kestrel_build_motion_{mode}.mp4'
 p=sp.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr24','-r','24','-i','-','-i','install_score.wav','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','16','-threads','10','-g','48','-c:a','aac','-b:a','256k','-movflags','+faststart','-metadata','title=SolidCraft / Kestrel GT / Black Current / '+mode.title(),str(path)],stdin=sp.PIPE)
 with ThreadPoolExecutor(5) as pool:
  for k in range(0,len(timeline),24):
   for im in pool.map(lambda i:render(i,mode),range(k,k+24)):p.stdin.write(memoryview(im))
   if k%120==0:print(mode,k,flush=True)
 p.stdin.close();assert p.wait()==0
 print(path.stat().st_size,flush=True)
def checkup(m):
 rows=[]
 for c in cuts[:m]:
  k,l,n,*_=c
  frames=[original.shot(k-1,'solidcraft'),part(c,4),part(c,l//2),part(c,l-2),original.shot(k+3,'solidcraft')]
  rows.append(np.hstack([cv.resize(im,(300,169),interpolation=cv.INTER_AREA) for im in frames]))
 cv.imwrite('transitions.jpg',np.vstack(rows),[cv.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':
 music()
 if sys.argv[1]=='test':checkup(int(sys.argv[2]))
 else:
  for m in sys.argv[1:]:export(m)
