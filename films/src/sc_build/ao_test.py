from recapture import *
from PIL import Image,ImageChops
import numpy as np
folder=U/'aa';folder.mkdir(exist_ok=True)
def test():
 q=SC('probe_ao',file)
 try:
  print(q.cmd('view.visual_style',style='shaded'))
  for c in ['origin','sketches','joints']:q.cmd('browser.visibility',folder=c,visible=False)
  for k in [0,1]:
   if k:q.cmd('explode.show',view='Build 300')
   for flag in (False,True):
    print(q.cmd('view.ambient_occlusion',enabled=flag),flush=True)
    st=time.time()
    path=folder/f'test_{k}_{int(flag)}.png'
    q.shot(path,wide,3840,2160)
    print(round(time.time()-st,2),flush=True)
    im=Image.open(path).convert('RGB')
    im.resize((620,349),Image.Resampling.LANCZOS).save(path.with_suffix('.jpg'),quality=95)
    if not flag:prev=im
    else:print('diff',np.asarray(ImageChops.difference(prev,im)).mean())
 finally:q.close()
if __name__=='__main__':test()
