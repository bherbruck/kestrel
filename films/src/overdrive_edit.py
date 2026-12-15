from finish import *
from functools import lru_cache
from PIL import ImageDraw
import math
# All intervals are half open. Each quarter note = 12 frames.
shots=[
(0,12,'takes2',65,78),(12,24,'takes2',83,98),
(24,36,'brutal',14,30),(36,48,'takes2',609,634),
(48,60,'smooth',326,338),(60,72,'takes2',42,59),
(72,84,'takes2',117,137),(84,96,'beat_frames',84,96),
(96,108,'beat_frames',96,108),(108,120,'takes2',142,164),
(120,132,'brutal',115,133),(132,144,'beat_frames',132,144),
(144,156,'reshoot',181,204),(156,168,'mount',641,660),
(168,192,'reshoot',219,259),(192,216,'takes2',260,309),
(216,240,'takes2',350,390),(240,264,'takes2',393,449),
(264,288,'takes2',478,518),(288,312,'takes2',560,600),
(312,336,'brutal',320,352),(336,372,'choir_frames',336,372),
(372,396,'choir_frames',372,396),(396,432,'choir_frames',396,432),
(432,468,'choir_frames',432,468),(468,504,'choir_frames',468,504),
(504,528,'choir_frames',504,528),(528,552,'brutal',544,576),
(552,576,'brutal',576,608),(576,600,'brutal',608,640),
(600,648,'brutal',640,688),(648,660,'brutal',688,704),
(660,684,'late_frames',660,684),(684,720,'late_frames',684,720),(720,768,'choir_frames',660,708)]
def take(i):
 if 336<=i<372 or 396<=i<504:return f'deluge/f_{i:04d}.png'
 for l,r,p,a,b in shots:
  if l<=i<r:
   t=(i-l)/(r-l)
   j=i if a==l and b==r else a+round((i-l)*(b-a-1)/(r-l-1))
   if 581<=j<=587 and p=='takes2':p='smooth'
   return f'{p}/f_{j:04d}.png'
 raise ValueError(i)
# crisp emulsion, dirty two-color threshold treatment for graphic hits
sx,sy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
grng=np.random.default_rng(229)
def grit():
 paper=grng.normal(size=(H,W)).astype('f')
 for k,v in [(3,.9),(14,.51),(47,.4),(112,.22)]:
  paper+=cv.resize(grng.normal(size=(H//k,W//k)).astype('f'),(W,H),interpolation=cv.INTER_CUBIC)*v
 for j in range(800):
  x0,y0=grng.integers(0,W),grng.integers(0,H)
  k=grng.pareto(1.98)*19
  cv.line(paper,(x0,y0),(x0+int(k),y0-int(k*grng.uniform(0,.25))),float(grng.choice([-5,5])),1)
 return paper
paper=grit()
dot=(np.sin((.68*sx+.39*sy)*1.35)+np.sin((-.39*sx+.68*sy)*1.35))*.5
motiongrains=[np.int16(cv.resize(grng.normal(size=(480,1080)).astype('f'),(W,H),interpolation=cv.INTER_LINEAR)*4.43) for j in range(9)]
neon=np.float32([6,246,223]);pink=np.float32([94,0,254]);ice=np.float32([255,229,14])
def duotone(im,color):
 gray=cv.cvtColor(im,cv.COLOR_BGR2GRAY).astype('f')
 edge=np.clip(1.65*gray-.76*cv.GaussianBlur(gray,(0,0),3.11)+paper*7+dot*32,0,255)
 v=np.clip((edge-54)*.020,0,1)
 return np.uint8((1-v[:,:,None])*np.float32([15,7,8])+v[:,:,None]*color)
def splash(img,i,amount):
 rng=np.random.default_rng(i)
 # a few split-signal strips
 for k in range(9):
  y=rng.integers(0,H-34);width=rng.integers(2,28)
  img[y:y+width]=np.roll(img[y:y+width],round(amount*rng.normal()*42),axis=1)
 dx=round(15*amount)
 img[:,:,2]=np.roll(img[:,:,2],dx,axis=1)
 img[:,:,0]=np.roll(img[:,:,0],-dx,axis=1)
 return img
def badge(i):
 f=i-704
 # distressed black ink branding
 alpha=np.clip((slate[:,:,0].astype('f')-22)/202,0,1)
 h=(sy-408)+.081*(sx-960)+paper*2.93
 r=(h<-318)|(h>318)
 alpha[r]=np.clip((paper[r]-1.7)*.17,0,1)
 stripes=(np.mod(sx+sy*.84,47)<21)&((abs(h)>296)&(abs(h)<314))
 alpha[stripes]=0
 a=paper*2+dot*2.6
 a+=np.where((paper>3.6)&(alpha<.15),89,0)
 a-=np.where((paper<-3.5)&(alpha>.5),97,0)
 color=np.uint8(np.clip(np.float32([10,7,9])+alpha[:,:,None]*(neon-[8,6,8])+a[:,:,None],0,255))
 z=.986+.125*math.exp(-.24*f)+.021*f/64
 if f<3:z+=.48*(3-f)/3
 color=cv.warpAffine(color,np.float32([[z,0,960*(1-z)],[0,z,408*(1-z)]]),(W,H))
 if f<5 or f==16:splash(color,i,.7 if f<4 else .28)
 if f>54:color=cv.convertScaleAbs(color,alpha=1-smooth((f-54)/8))
 return color
curve=np.uint8(np.stack([np.interp(np.arange(256),[0,13,28,52,89,156,222,255],q) for q in [[9,12,25,55,113,189,251,255],[4,6,21,52,103,179,241,255],[5,6,19,49,106,197,252,255]]],axis=-1)[None,:,:])
hits=[l for l,*_ in shots]
def scene(i):
 if i>=768:return badge(704+round((i-768)*63/59))
 im=cv.imread(take(i))
 if im is None:raise FileNotFoundError(take(i))
 im=cv.LUT(im,curve)
 im=cv.addWeighted(im,1.31,cv.GaussianBlur(im,(5,5),1.03),-.31,0)
 glow=cv.convertScaleAbs(lightleak(im),alpha=.78 if i>=496 else .87)
 im=255-cv.multiply(255-im,255-glow,scale=1/255)
 if not (216<=i<312 or 84<=i<96 or 120<=i<132):
  d=330 if (12<=i<24 or 48<=i<60 or 144<=i<192 or 528<=i<576 or 660<=i<684) else 741 if 96<=i<108 or 132<=i<144 or i<36 or 60<=i<72 or 192<=i<216 or 432<=i<468 or 600<=i<648 or i>=720 else 112
  if i>=12:drizzle(im,d+i%13)
 im=cv.multiply(im,vf,dtype=cv.CV_8U)
 # chromatic fringing toward the edge, rolling film grain
 im[:,:,0]=cv.resize(im[:,:,0],(W+4,H+2))[1:1+H,2:W+2]
 im[:,:,2]=cv.resize(im[:,:,2],(W+2,H))[0:H,1:W+1]
 im=cv.add(im,cv.merge([motiongrains[(i*7)%9]]*3),dtype=cv.CV_8U)
 dist=min((i-f for f in hits if i>=f))
 if i in [0,1,2,3,35,71,143,144,215,311,371,395,467,527,575,647,767]:
  color=neon if i in [0,1,2,3,71,143,144,311,395,467,575,767] else pink
  cover=duotone(im,color)
  im=cv.addWeighted(cover,.9,im,.1,0) if i<=3 or i in [143,395,767] else cv.addWeighted(cover,.57,im,.43,0)
  splash(im,i,.5)
 elif dist<=2 and i not in range(4,16):
  if dist==0:splash(im,i,.23)
 if dist<5 and i>=12:
  z=(5-dist)**2*.0021
  im=cv.warpAffine(im,np.float32([[1+z,0,-960*z],[0,1+z,-408*z]]),(W,H))
 # Lens judder just before contact, followed by the same safety-yellow cut.
 if i==766 or i==767:
  z=.038 if i==766 else .173
  a=-.018 if i==766 else .087
  m=cv.getRotationMatrix2D((W/2,H/2),a*57.2958,1+z)
  im=cv.warpAffine(im,m,(W,H),borderMode=cv.BORDER_REFLECT)
  splash(im,i,.26 if i==766 else 1.39)
 if i==767:
  im=cv.addWeighted(im,.63,np.full_like(im,[67,248,246]),.37,0)
 return im
def testprint(ids,w=408,n=3):
 imgs=[cv.resize(scene(i),(w,int(w*H/W)),interpolation=cv.INTER_AREA) for i in ids]
 cv.imwrite('contact_black.jpg',np.vstack([np.hstack(imgs[j:j+n]) for j in range(0,len(ids),n)]),[cv.IMWRITE_JPEG_QUALITY,95])
def renderfilm():
 ffmpeg=ff.get_ffmpeg_exe()
 dest=O/'kestrel_black_choir_overdrive.mp4'
 assert all(Path(take(j)).is_file() for j in range(768))
 pipe=sp.Popen([ffmpeg,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x816','-r','24','-i','-','-i','crash_mix.wav','-map','0:v:0','-map','1:a:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','15','-threads','12','-c:a','aac','-b:a','320k','-movflags','+faststart','-metadata','title=Tangency Motors / Kestrel / BLACK CHOIR',str(dest)],stdin=sp.PIPE)
 with ThreadPoolExecutor(5) as pool:
  for idx in range(0,828,24):
   for im in pool.map(scene,range(idx,min(idx+24,828))):pipe.stdin.write(memoryview(im))
   print(idx,flush=True)
 pipe.stdin.close();assert pipe.wait()==0
 p=sp.run([ffmpeg,'-hide_banner','-xerror','-i',str(dest),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,encoding='utf8',errors='replace')
 print(*[a.strip() for a in p.stderr.splitlines() if 'Duration:' in a or 'frame=  828' in a or 'Stream #0:1:' in a][:3],sep='\n');print(p.stderr.split('Summary:')[-1][-530:])
 assert 'frame=  828' in p.stderr and p.returncode==0
if __name__=='__main__':
 if 'build' in sys.argv:renderfilm()
 else:testprint([0,10,23,38,64,120,143,168,203,230,265,308,323,370,400,436,455,513,550,561,722])
