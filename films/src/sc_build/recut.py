from recapture import *
from beadtest import B
from PIL import Image,ImageChops
from tubular import C
def reshoot():
 q,p,a=startdoc(file)
 try:
  q.cmd('browser.visibility',folder='joints',visible=False)
  for f in range(150,230):
   if f%12==0:assert q.cmd('document.list')['active_document_id']==a
   snap(q,f,app/f'f_{f:04}.png')
 finally:finish(q,p,a)
def shade():
 for j,f in enumerate([C/'33_wish_upper_l.scprt',B/'bead_4.scprt']):
  q,p,a=startdoc(f)
  try:
   q.cmd('view.ground_shadow',mode='off')
   q.cmd('browser.visibility',folder='origin',visible=False)
   for k,(yaw,pitch) in enumerate([(2.63,.58),(-2.41,.4),(2.15,.89)]):
    view=cam(yaw,pitch,174,175,491,450)
    q.cmd('view.apply',camera=view)
    time.sleep(.48)
    take(q,app/f'f_{900+j*10+k:04}.png')
  finally:finish(q,p,a)
 for k in range(3):
  xs=[Image.open(app/f'f_{900+j*10+k:04}.png').convert('RGB').crop((320,188,2240,1240)) for j in [0,1]]
  print(k,ImageChops.difference(*xs).getbbox(),flush=True)
def parts_film():
 for j,t in enumerate(['upper','lower']):
  q,p,a=startdoc(C/f'33_wish_{t}_l.scprt')
  try:
   q.cmd('view.ground_shadow',mode='off');q.cmd('browser.visibility',folder='origin',visible=False)
   end=[26,39][j]
   for k in range(1,end+1):
    if k%10==0:assert q.cmd('document.list')['active_document_id']==a
    q.cmd('timeline.rollback',position=k)
    u=ease(k/end)
    view=cam(3.62-.65*u,.98-.25*u,918-95*u,0,588,450 if j==0 else 232)
    q.cmd('view.apply',camera=view)
    take(q,app/f'f_{1000+100*j+k:04}.png')
  finally:finish(q,p,a)
if __name__=='__main__':
 if 'shade' in sys.argv:shade()
 if 'parts' in sys.argv:parts_film()
 if 'retake' in sys.argv:reshoot()
