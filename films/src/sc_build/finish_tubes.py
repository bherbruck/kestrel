import tube_editor as te
from tube_editor import *
import shutil
from beadtest import B
import numpy as np
def weld(k):
 number=900 if k<17 else 910
 im=extra_weld(number,k)
 return im
def extra_weld(number,k):
 im=legacy_read(str(folder/f'f_{number:04}.png'))[188:1268,320:2240].copy()
 im[1031:,1842:]=im[1030,1841]
 im=zoom(im,960,540,1+.12*smooth(k/59))
 im[-230:]=plate(im[-230:],bottom)
 im[:193]=plate(im[:193],top)
 p=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));d=ImageDraw.Draw(p)
 mark(p,68,48,58);txt(d,143,75,'SolidCraft','b',40);d.line((377,58,377,98),fill='#526784',width=2)
 txt(d,407,78,'KESTREL GT','c',27)
 txt(d,1850,76,'UPPER ARM   /   PIVOT A','c',29,white,'rm')
 txt(d,70,945,'Pivot weld study','b',45)
 txt(d,72,1009,'SAMPLE PART    /    SOLIDCRAFT MCP','c',24,muted)
 txt(d,1849,948,'weld.create' if k>=17 else 'Tube fit','c',31,'#a8cdff','rm')
 txt(d,1849,1007,'W1   /   Fillet' if k>=17 else 'Before welding','m',26,white,'rm')
 return cv.cvtColor(np.asarray(p),cv.COLOR_RGB2BGR)
te.weld=weld
def compare():
 shutil.copyfile(B/'bead_4.scprt',delivery/'upper_arm_weld_test.scprt')
 for j in range(3):
  a,b=[legacy_read(str(folder/f'f_{900+j+10*k:04}.png'))[188:1220,320:2240] for k in [0,1]]
  d=cv.absdiff(a,b).max(axis=2);y,x=np.where(d>20)
  print(j,len(x),[x.min(),y.min(),x.max(),y.max()] if len(x) else 0,flush=True)
  if j==0:
   pic=Image.new('RGB',(1920,646),ink);g=ImageDraw.Draw(pic)
   for i,v in enumerate([a,b]):
    title=['Coped tube','W1    /    Native fillet weld'][i]
    txt(g,i*960+46,62,title,'b',36,white)
    pic.paste(Image.fromarray(cv.cvtColor(cv.resize(v,(960,516),interpolation=cv.INTER_AREA),cv.COLOR_BGR2RGB)),(i*960,115))
   pic.save(delivery/'pivot_comparison.jpg',quality=97)
if __name__=='__main__':
 if 'compare' in sys.argv:compare()
 else:
  incl='weld' in sys.argv
  setup(incl)
  if 'proof' in sys.argv:
   test_frames([427,449,464,478,490,512,530,545,571,599,641,684,733,790,928,973],'blender')
  else:
   for mode in [v for v in sys.argv[1:] if v!='weld']:film.export(mode)
