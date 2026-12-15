from sequence import *
from brand import logo
import numpy as np
import imageio_ffmpeg
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(base.parent/'fxlib'))
import cv2 as cv
cv.setNumThreads(1)
ff=imageio_ffmpeg.get_ffmpeg_exe()
package=base/'revision';package.mkdir(exist_ok=True)
W,H=1920,1080
blue='#80b4ff';ink='#0d111c';white='#f3f6ff';muted='#aabbd7'
@lru_cache(None)
def font(k,size):
 return ImageFont.truetype('C:/Windows/Fonts/'+dict(b='seguisb.ttf',r='segoeui.ttf',m='consola.ttf',c='consolab.ttf')[k],size)
def txt(d,x,y,s,k,size,color=white,anchor='lm'):
 d.text((x,y),s,font=font(k,size),fill=color,anchor=anchor)
def mark(img,x,y,w):
 a=Image.new('RGBA',(w*4,w*4));d=ImageDraw.Draw(a)
 for p,c in zip(logo,['#598fee','#3e64bd','#9ec2ff','#6195ee','#5c8fde']):
  d.polygon([((u-92)*w*4/905,(v-52)*w*4/905) for u,v in p],fill=c)
 a=a.resize((w,w),Image.Resampling.LANCZOS);img.paste(a,(x,y),a)
def smooth(u):
 u=min(1,max(0,u));return u*u*(3-2*u)
chapters=[
 (0,'Underfloor & cradles','component.insert_design','01_underfloor.scprt'),
 (61,'Traction battery','component.insert_design','02_traction_pack.scprt'),
 (93,'Twin drive units','component.insert_design','04_edrive.scprt   × 2'),
 (122,'Steering & half shafts','joint.rack_pinion','Pinion  /  Rack'),
 (155,'Independent suspension','component.insert_design','33_spring_segment.scprt   × 64'),
 (212,'Rolling chassis','component.insert_design','05_wheel.scprt   × 4'),
 (242,'Floor & bulkhead','component.insert_design','25_floor.scprt'),
 (294,'Cockpit & seats','component.insert_design','15_interior.scprt'),
 (330,'Passenger cell','component.insert_design','19_passenger_cell.scprt'),
 (379,'Quarter panels & fenders','component.insert_design','30_quarters.scprt'),
 (423,'Glass & liftback','component.insert_design','13_canopy.scprt'),
 (473,'Four doors','joint.create','FL door hinge'),
 (504,'Hood badge','sketch.create','40_hood.scprt'),
 (600,'Hood installation','joint.create','Frunk hinge'),
 (636,'Closure check','motion.play','All open'),
 (733,'Kestrel GT','inspect.interference','0 pairs found   /   closed')]
def counter(f):
 return sum(sum(len(parts[o]) for o in g) for _,e,g,v,d in groups if f>=e)
def image_for(i,mode):
 f=i if i<504 else 504 if i<600 else i-96
 if 504<=i<600:
  j=i-504
  no,item,detail=next((p,c,l) for at,p,c,l in reversed([
   (0,'f_0001','sketch.line','Hood emblem'),
   (6,'f_0002','sketch.line','Hood emblem'),
   (12,'f_0003','sketch.line','Hood emblem'),
   (18,'f_0004','sketch.line','Hood emblem'),
   (24,'f_0005','sketch.line','Hood emblem'),
   (36,'f_0007','sketch.solve','5 profiles   /   0 DOF'),
   (54,'extrude_3','solid.extrude','All profiles   /   1.65 mm'),
   (72,'black','appearance.assign','#000000')]) if j>=at)
  a=cv.imread(f'fixed_cam/{no}.png')
  # The original SolidCraft sketch ribbon and modelling viewport stay on screen.
  raw=cv.resize(a[34:1240],(1920,905),interpolation=cv.INTER_AREA)
  im=np.full((H,W,3),[29,20,16],np.uint8)
  im[:905]=raw
  return im,item,detail
 f=535 if f in range(536,540) else min(636,f)
 if mode=='solidcraft':
  a=cv.imread(f'app/f_{f:04d}.png')
  if a is None:raise RuntimeError(f)
  # Reveal the actual SolidCraft controls as the agent tests the joints
  s=smooth(min((i-622)/24,(748-i)/20))
  if s==1:im=cv.copyMakeBorder(cv.resize(a,(1920,1044),interpolation=cv.INTER_AREA),18,18,0,0,cv.BORDER_CONSTANT,value=(24,18,13))
  elif s>0:
   w=round(1920+640*s);h=round(1080+312*s)
   x=(2560-w)//2;y=round(188*(1-s))
   im=cv.resize(a[y:y+h,x:x+w],(1920,1080),interpolation=cv.INTER_AREA)
  else:im=a[188:1268,320:2240].copy()
 else:
  im=cv.imread(f'bl_frames/f_{f:04d}.png')
  if im is None:raise RuntimeError(f)
 return im,None,None
def band(h,upper):
 # Film graphics sit on a shallow dark gradient.
 w=np.linspace(0,1,h)
 if upper:w=w[::-1]
 return np.float32(np.clip((w*1.13)**1.68,0,1)*.93)[:,None,None]
top=band(193,True);bottom=band(230,False)**.56
def plate(a,opacity):
 return np.uint8(a*(1-opacity)+np.array([26,15,9],np.float32)*opacity)
def shot(i,mode):
 if i>=780:return card(i)
 im,op,detail=image_for(i,mode)
 hood=504<=i<600;full=mode=='solidcraft' and 622<i<748
 f=i if i<504 else 504 if hood else i-96
 k=max(j for j,r in enumerate(chapters) if r[0]<=i)
 start,name,cmd,part=chapters[k]
 if 195<=i<212:cmd,part='component.insert_design','06_upright.scprt   × 4'
 if hood:cmd,part=op,detail
 if full and 630<=i<742:
  # preserve the native title, timeline and tabs in this short shot
  return im
 if not hood:
  im[-230:]=plate(im[-230:],bottom)
  im[:193]=plate(im[:193],top)
 pic=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));d=ImageDraw.Draw(pic)
 if not hood:
  mark(pic,68,48,58)
  txt(d,143,75,'SolidCraft','b',40)
  d.line((377,58,377,98),fill='#526784',width=2)
  txt(d,407,78,'KESTREL GT','c',27)
  n=counter(f)
  txt(d,1852,76,f'{n:,} / 2,185 BODIES','c',29,white,'rm')
 if i>=733:
  txt(d,70,953,'Kestrel GT','b',54)
  txt(d,71,1018,'TANGENCY MOTORS     /     DUAL MOTOR AWD','c',26,blue)
  txt(d,1850,959,'51 PART FILES     136 JOINTS','c',28,white,'rm')
  txt(d,1850,1014,'0 interferences in the closed assembly','r',27,muted,'rm')
 else:
  txt(d,70,949,str(k+1).zfill(2),'c',35,blue)
  txt(d,132,945,name,'b',45)
  tag='SOLIDCRAFT MCP' if hood else 'BLENDER' if mode=='blender' else 'SOLIDCRAFT MCP'
  txt(d,72,1009,'AI AGENT REPLAY    /    '+tag,'c',24,muted)
  txt(d,1849,948,cmd,'c',31,'#a8cdff','rm')
  txt(d,1849,1007,part,'m',26,white,'rm')
 for j in range(15):
  x=70+j*119
  d.rectangle((x,1047,x+109,1050),fill=blue if j<=k else '#394354')
 return cv.cvtColor(np.asarray(pic),cv.COLOR_RGB2BGR)
@lru_cache(None)
def logo_card():
 p=Image.new('RGB',(W,H),'#101521');d=ImageDraw.Draw(p)
 mark(p,622,414,139)
 txt(d,783,477,'SolidCraft','b',104)
 txt(d,960,628,'KESTREL GT     /     BUILT BY AN AI AGENT VIA MCP','c',28,'#a4c6ff','mm')
 return cv.cvtColor(np.asarray(p),cv.COLOR_RGB2BGR)
def card(i):
 return cv.convertScaleAbs(logo_card(),alpha=1-smooth((i-826)/13))
def encode(mode):
 path=package/f'kestrel_build_{mode}.mp4'
 p=sp.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr24','-r','24','-i','-','-i','audio_1.wav','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','17','-threads','9','-g','48','-c:a','aac','-b:a','256k','-movflags','+faststart','-metadata','title=SolidCraft / Kestrel GT / '+mode.title(),str(path)],stdin=sp.PIPE)
 with ThreadPoolExecutor(4) as pool:
  for k in range(0,840,24):
   for a in pool.map(lambda i:shot(i,mode),range(k,k+24)):p.stdin.write(memoryview(a))
   if k%120==0:print(k,flush=True)
 p.stdin.close();assert p.wait()==0
 print(path.stat().st_size)
def check(mode,nums):
 frame=[cv.resize(shot(i,mode),(496,279),interpolation=cv.INTER_AREA) for i in nums]
 cv.imwrite('review_'+mode+'.jpg',np.vstack([np.hstack(frame[j:j+2]) for j in range(0,len(frame),2)]),[cv.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':
 if sys.argv[1]=='test':check('solidcraft',[20,180,240,405,540,599,661,703,760,801])
 else:encode(sys.argv[1])
