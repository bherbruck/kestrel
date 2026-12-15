import loop_cut as edit
from loop_cut import *
from take_knuckle import ft,photos,Q
def filtered(p):
 raw=original_read(str(p));assert raw is not None,p
 v=raw[188:1268,320:2240]
 bg=(64,52,46)
 if 500<=int(p.stem[-4:])<660:
  # Exclude the small disconnected remnant of the hidden bodywork from rig-only shots.
  _,lab,stats,_=cv.connectedComponentsWithStats(255-cv.inRange(v,bg,bg))
  for ix,(x,y,w,h,sz) in enumerate(stats[1:],1):
   if 900<x<1650 and y<300 and 16<w<30 and 16<h<32 and 230<sz<500:
    v[y:y+h,x:x+w][lab[y:y+h,x:x+w]==ix]=bg
 return viewport(raw)
def keyed(k):
 raw=original_read(str(photos/f'f_{k:04}.png'))
 im=raw[188:1268,320:2240].copy()
 mask=cv.inRange(im,(64,52,46),(64,52,46))
 im=cv.LUT(im,np.interp(np.arange(256),[0,24,60,126,210,255],[0,34,78,139,214,255]).round().astype('uint8'))
 im[mask!=0]=[34,23,21]
 im[1030:,1840:]=im[1029,1839]
 return aa(im)
def use_read(path,*args):
 p=str(path).replace(chr(92),'/')
 if p.startswith('app/f_')and 180<=int(p[-8:-4])<=240:return filtered(photos/('f_%04d.png'%(int(p[-8:-4])+1000)))
 if p.startswith('travel/f_')and 500<=int(p[-8:-4])<760:return filtered(photos/Path(p).name)
 return read_timed(path,*args)
def closeup2(tag,k):
 if tag=='hardware2':return keyed(100+k)
 return from_app(tag,k)
basefilm.closeup=closeup2
cv.imread=use_read
def upright(k):
 k=max(k,2)
 pos=ft(k)
 desc=next(txt for step,txt in reversed([(1,'Upright silhouette'),(4,'Bearing seat'),(6,'Steering lands'),(8,'Caliper yoke'),(10,'Caliper stand-offs'),(11,'Mounting bores'),(19,'Bearing fit'),(22,'Ball joints & hardware'),(44,'Bearing races'),(51,'Bearing assembly'),(65,'Brake caliper')]) if pos>=step)
 im=keyed(k)
 im=stamp(im,'Suspension upright',desc,'06_upright.scprt',f'{pos} / 88 FEATURES',k/79,'SOLIDCRAFT MCP    /    '+('5 EXTRUDED PROFILES' if pos<=10 else 'PART HISTORY'))
 return inset(im,k-46,34,'Caliper bolts','bolt',2)
def show(t,mode='solidcraft'):
 if 665<=t<745:return upright(t-665)
 im=loop(t,mode)
 if 52<=t<60:
  # Empty stage changes to the darker floor of the assembly view.
  v=smooth((t-52)/7)
  im=cv.subtract(im,tuple(round(x*v)for x in (30,29,25)))
 return im
def render_loop():
 sound()
 assert np.array_equal(show(0),show(1919))
 film.render=show;film.timeline=range(1920)
 code=ed.src.replace("solidcraft_assembly_{mode}.mp4","solidcraft_loop.mp4").replace("'16','-threads'","'14','-threads'").replace('tubular/score.wav','tubular/pack_fix/loop.wav').replace("Black Current / ","Assembly loop / ")
 exec(code,film.__dict__)
 film.export('solidcraft')
def review(nums):
 imgs=[cv.resize(show(i),(308,174),interpolation=cv.INTER_AREA)for i in nums]
 cv.imwrite('updated_k.jpg',np.vstack([np.hstack(imgs[j:j+4])for j in range(0,len(nums),4)]),[cv.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':render_loop()
