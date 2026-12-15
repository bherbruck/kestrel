import frame_film as basefilm
from frame_film import *
import types
release=O/'assembly'/'solidcraft_finish';release.mkdir(parents=True,exist_ok=True)
film.out=release
# Remove the secondary header, including its divider, in each of the existing shot templates.
def cleantext(d,x,y,s,*a,**kw):
 if s!='KESTREL GT':txt(d,x,y,s,*a,**kw)
for mod in (basefilm,original,cut,te,film):mod.txt=cleantext
line=ImageDraw.ImageDraw.line
def cleanline(d,xy,*a,**kw):
 if tuple(xy)!=(377,58,377,98):return line(d,xy,*a,**kw)
ImageDraw.ImageDraw.line=cleanline
def badge(k,m):
 # Go from one sketch to the seated, black badge at the same screen size.
 im=original.shot(504+round(k*95/59),m)
 return im
def nativecrop(a,u):
 if u<=0:return a[188:1268,320:2240].copy()
 if u>=1:return cv.copyMakeBorder(cv.resize(a,(1920,1044),interpolation=cv.INTER_AREA),18,18,0,0,cv.BORDER_CONSTANT,value=(24,18,13))
 # Expand the frame to the application without a change in aspect ratio.
 w=round(1920+640*u);h=round(w*9/16)
 x=(2560-w)//2;y=round(188*(1-u)-24*u)
 return cv.resize(cv.copyMakeBorder(a,24,24,0,0,cv.BORDER_CONSTANT,value=(24,18,13))[24+y:24+y+h,x:x+w],(1920,1080),interpolation=cv.INTER_AREA)
@lru_cache(2)
def bgdiff():
 a=legacy_read(str(U/'hood_take'/'f_0071.png'))[188:1268,320:2240]
 b=cv.imread('app/f_0540.png')[188:1268,320:2240]
 return cv.subtract(a,b)
def hood(k,mode):
 if mode=='solidcraft':
  im=legacy_read(str(U/'hood_take'/f'f_{k:04}.png'))[188:1268,320:2240].copy()
  # Match the viewport background to the earlier recording while the car rests at home.
  if k>=56:
   mask=im.max(axis=2)<=65
   change=cv.convertScaleAbs(bgdiff(),alpha=smooth((k-56)/14))
   im[mask]=cv.subtract(im,change)[mask]
  s=1-smooth((k-4)/14)
  if s>0:im=zoom(im,960,540+19*s,1+.098*s)
 else:
  im=legacy_read(str(U/('hood_match' if k<24 else 'hood_bl')/f'f_{k:04}.png'))
  if k<17:im=zoom(im,960,540+35*(1-smooth(k/17)),1+.096*(1-smooth(k/17)))
 if k<18:
  y=smooth(k/4)
  if y<1:
   a=original.shot(599,mode)
   im=cv.addWeighted(a,1-y,im,y,0)
 return im
@lru_cache(2)
def closed(mode):
 return nativecrop(cv.imread('app/f_0636.png'),0) if mode=='solidcraft' else cv.imread('bl_frames/f_0636.png')
@lru_cache(None)
def lockup():
 p=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(p)
 size=114;w=font('b',size).getlength('SolidCraft')
 x=round(960-(w+179)/2)
 mark(p,x,461,159)
 txt(d,x+181,534,'SolidCraft','b',size,white)
 rgba=np.asarray(p)
 return cv.cvtColor(rgba,cv.COLOR_RGBA2BGR),rgba[:,:,3]
def ending(k,mode):
 im=closed(mode)
 u=smooth((k+9)/28)
 w=smooth((k+1)/17)
 if u<=0:return im
 small=cv.resize(im,(480,270),interpolation=cv.INTER_AREA)
 blur=cv.GaussianBlur(small,(0,0),max(.45,u*6.2))
 blur=cv.resize(blur,(1920,1080),interpolation=cv.INTER_LINEAR)
 im=cv.addWeighted(im,1-min(1,u*4),blur,min(1,u*4),0)
 im=cv.addWeighted(im,1-.53*u,np.full_like(im,[30,16,8]),.53*u,0)
 if w>0:
  fg,alpha=lockup()
  a=alpha[438:642,:,None].astype('float32')*(w/255)
  im[438:642]=np.uint8(fg[438:642]*a+im[438:642]*(1-a))
 return im
def newframe(t,mode):
 if t<1536:return basefilm.render(t,mode)
 if t<1596:return badge(t-1536,mode)
 if t<1668:return hood(t-1596,mode)
 if t<1765:
  k=t-1668
  if mode=='solidcraft':
   return nativecrop(cv.imread(f'app/f_{540+k:04}.png'),smooth(min(k,96-k)/15))
  return cv.imread(f'bl_frames/f_{540+k:04}.png')
 return ending(t-1800,mode)
film.render=newframe
src=Path('motion_film.py').read_text()
src=src[src.index('def export(mode):'):src.index('def checkup(')].replace('kestrel_build_motion_','solidcraft_assembly_').replace('SolidCraft / Kestrel GT / Black Current','SolidCraft / Assembly / Black Current').replace('install_score.wav','tubular/score.wav').replace('range(k,k+24)','range(k,min(k+24,len(timeline)))')
exec(src,film.__dict__)
def verify(m):
 im=[cv.resize(newframe(i,m),(330,186),interpolation=cv.INTER_AREA) for i in (53,277,512,767,998,1535,1567,1593,1598,1610,1618,1626,1636,1644,1651,1658,1666,1669,1677,1722,1768,1799,1809,1859)]
 cv.imwrite('last_'+m+'.jpg',np.vstack([np.hstack(im[j:j+4]) for j in range(0,len(im),4)]),[cv.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':
 if 'test' in sys.argv:
  for m in ('solidcraft','blender'):verify(m)
 else:
  for m in sys.argv[1:]:film.export(m)
