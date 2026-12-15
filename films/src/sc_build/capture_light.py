from fast_struct import *
from weld_fresh import snaps
def rec(j,start=0):
 fn=U/f'light_{j}.scasm'
 q,p,a=startdoc(fn)
 try:
  for obj in ['origin','sketches','joints']:q.cmd('browser.visibility',folder=obj,visible=False)
  q.cmd('view.ground_shadow',mode='off')
  for k in range(start,zones[j][2]):
   if k%12==0:assert q.cmd('document.list')['active_document_id']==a
   st=time.time()
   op=command('explode.show',**(dict(view=f'Fit {k}') if moves(j,k) else {}))
   z=q.tool('batch',commands=[op,command('view.apply',camera=viewcam(j,k))])
   if k==start:print(str(z)[:170],flush=True)
   take(q,app/f'f_{1000*j+k:04}.png')
   if k%10==0 or k==start:print(j,k,round(time.time()-st,3),flush=True)
 finally:finish(q,p,a)
if __name__=='__main__':
 q=SC('closeold',None);docs=q.cmd('document.list')['documents']
 a=next(d['document_id']for d in docs if d['active'] and d['path'] and Path(d['path'])==U/'stage_0.scasm')
 p=next(d['document_id']for d in docs if d['path'] and Path(d['path'])==car)
 finish(q,p,a)
 snaps()
 for j in range(3):rec(j,38 if j==0 else 0)
