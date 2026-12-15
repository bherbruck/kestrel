from edit import *
import re, time
# Lens response, flares, soft bloom across the wet sensor
xp=[0,8,17,31,63,96,144,190,229,255]
curves=[[4,8,16,32,72,113,165,215,241,255],[3,6,14,31,69,108,161,211,240,254],[3,5,12,29,68,111,169,221,249,255]]
film=np.uint8(np.stack([np.interp(np.arange(256),xp,v) for v in curves],axis=-1)[None,:,:])
rays=np.float32(np.maximum(0,(1.03-.1*(x*x+y*y)**1.8)).clip(.66,1))
vf=cv.resize(cv.merge([rays]*3),(W,H))
def lightleak(im):
 low=cv.resize(im,(480,204),interpolation=cv.INTER_AREA).astype(np.float32)
 m=low.max(axis=2);n=low.min(axis=2)
 s=low*np.clip((m-119)/110,0,1)[:,:,None]**2
 fog=cv.GaussianBlur(s,(0,0),15.4)*.39+cv.GaussianBlur(s,(0,0),2.34)*.35
 hot=low*(np.clip((m-176)/70,0,1)**2)[:,:,None]
 fog+=cv.GaussianBlur(hot,(0,0),28,sigmaY=.77)*.73
 lens=low*(np.clip((n-125)/104,0,1)**3)[:,:,None]
 fog+=cv.GaussianBlur(lens,(0,0),52,sigmaY=.51)*np.float32([1.68,1.01,.36])
 return cv.resize(np.uint8(fog.clip(0,255)),(W,H))
def drizzle(im,i):
 # streaks angle by lens direction and motion
 if 360<=i<640 or 60<=i<80:return
 seed=np.random.default_rng(834+i)
 rain=np.zeros((H//2,W//2),np.uint8)
 side=310<=i<350 or 80<=i<100 or 180<=i<260 or 640<=i<680
 reverse=i<60 or 260<=i<310 or 720<=i<770
 N=210 if side else 360
 for xx,yy,z in seed.integers((0,0,1),(960,408,18),size=(N,3)):
  if side:dx,dy=(z*3 if i<180 or i>=310 else -z*3),z*.78
  else:
   k=(-1 if reverse else 1)
   dx=k*(xx-480)*.0034*z
   dy=(.61+k*(yy-190)*.003)*z
  cv.line(rain,(int(xx),int(yy)),(int(xx+dx),int(yy+dy)),int(4+z*1.4),1,cv.LINE_AA)
 rain=cv.resize(cv.GaussianBlur(rain,(3,3),.59),(W,H))
 cv.add(im,cv.merge((rain,rain,rain)),dst=im)
def cutframe(i):
 p='reshoot' if 180<=i<260 else 'mount' if 640<=i<680 else 'smooth' if 326<=i<=338 or 581<=i<=587 else 'takes2'
 # use the tightest motion-sampled frame at each cut
 im=cv.imread(f'{p}/f_{i:04d}.png')
 if im is None: raise FileNotFoundError(i)
 im=cv.LUT(im,film)
 glow=lightleak(im)
 im=255-cv.multiply(255-im,255-glow,scale=1/255)
 drizzle(im,i)
 im=cv.multiply(im,vf,dtype=cv.CV_8U)
 if i<8: im=cv.convertScaleAbs(im,alpha=.05+.95*smooth(i/8))
 if 79<=i<=80 or i in [99,179,349,389,519,599,639,799]:
  im[:,:,2]=np.roll(im[:,:,2],4,axis=1);im[:,:,0]=np.roll(im[:,:,0],-4,axis=1)
 return im
# branded title. Black on vermilion with strobing grille opening
def closing(i):
 f=i-800
 ink=(slate[:,:,2]>80).astype(np.float32)
 v=np.clip(slate[:,:,2].astype(np.float32)/238,0,1)
 field=(v[:,:,None]*np.float32([12,37,254]))
 field[::4]*=.951
 if f<9:
  field[:164]=field[:164]*.2
  field[646:]*=.2
  wid=(f+1)**1.6*17
  y0=np.arange(H)[:,None]
  gate=np.clip((wid-np.abs(y0-411))/14,0,1)
  field*=gate[:,:,None]
  for j in range(6):
   a=(j*187+f*114)%770
   field[a:a+17]=np.roll(field[a:a+17],int((9-f)*np.sin(j*9+f)*14),axis=1)
 if f<18:
  zoom=1+.055*(1-f/18)**3
  field=cv.warpAffine(field,np.float32([[zoom,0,(1-zoom)*960],[0,zoom,(1-zoom)*408]]),(W,H))
 if f>=54:field*=1-smooth((f-54)/8)
 return np.uint8(field.clip(0,255))
def shot(i):
 return closing(i) if i>=800 else cutframe(i)
def board(frames,cols=3,width=480):
 ims=[cv.resize(shot(i),(width,round(width*H/W)),interpolation=cv.INTER_AREA) for i in frames]
 cv.imwrite('graded.jpg',np.vstack([np.hstack(ims[j:j+cols]) for j in range(0,len(ims),cols)]),[cv.IMWRITE_JPEG_QUALITY,95])
def render():
 exe=ff.get_ffmpeg_exe()
 pipe=sp.Popen([exe,'-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','bgr24','-s','1920x816','-r','24','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','15','-threads','10','-an','picture.mp4'],stdin=sp.PIPE)
 with ThreadPoolExecutor(4) as pool:
  for idx in range(0,864,24):
   if idx<=559 and idx+23>=520:
    for it in range(300):
     if Path('takes2/f_0559.png').exists():time.sleep(.6);break
     time.sleep(.5)
   for im in pool.map(shot,range(idx,idx+24)):pipe.stdin.write(memoryview(im))
   print(idx,flush=True)
 pipe.stdin.close();assert pipe.wait()==0
def mux():
 for name in ('pulse','higgsfield'):
  exe=ff.get_ffmpeg_exe()
  video=O/f'kestrel_redline_{name}.mp4'
  sp.run([exe,'-loglevel','error','-y','-i','picture.mp4','-i',name+'.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart','-metadata','title=Tangency Motors   /   KESTREL   /   REDLINE   /   '+name.upper(),str(video)],check=True)
  p=sp.run([exe,'-hide_banner','-xerror','-i',str(video),'-af','volumedetect','-f','null','-'],capture_output=True,encoding='utf8',errors='replace')
  print(name,*[a.strip() for a in p.stderr.splitlines() if 'Duration:' in a or 'volume:' in a or 'frame=  864' in a],sep='\n')
  assert 'frame=  864' in p.stderr and p.returncode==0
if __name__=='__main__':
 if 'build' in sys.argv:render();mux()
 elif 'mux' in sys.argv:mux()
 else:board([27,70,91,137,211,283,334,376,400,741,805,828])
