from build_struct import *
def setup(q,j):
 q.cmd('browser.visibility',folder='bodies',visible=True)
 for obj in ['origin','sketches','joints']:
  q.cmd('browser.visibility',folder=obj,visible=False)
 q.cmd('view.ground_shadow',mode='off')
 m=q.cmd('component.list')['components'][0]['children']
 targets=[[c['id']] for c in m if c['name'].rsplit(':',1)[0] in needed(j)]
 print(len(targets),len(needed(j)),flush=True)
 assert len(targets)==len(needed(j))
 q.cmd('browser.visibility',paths=targets,visible=False)
def speed(q,j,k):
 ti=time.time();q.cmd('explode.show',**(dict(view=f'Fit {k}') if moves(j,k) else {}));t1=time.time()
 q.cmd('view.apply',camera=viewcam(j,k));t2=time.time()
 take(q,app/f'f_{1000*j+k:04}.png')
 if k%10==0 or k==1:print(j,k,*[round(x,3) for x in [t1-ti,t2-t1,time.time()-t2]],flush=True)
def make(j,reuse=False):
 if reuse:
  q=SC('test_quick',None);docs=q.cmd('document.list')['documents']
  a=next(d['document_id']for d in docs if d['active'] and d['path'] and Path(d['path'])==U/'stage_0.scasm')
  p=next(d['document_id']for d in docs if d['path'] and Path(d['path'])==car)
 else:q,p,a=startdoc(U/f'stage_{j}.scasm')
 try:
  setup(q,j)
  for k in range(zones[j][2]):
   if k%12==0:assert q.cmd('document.list')['active_document_id']==a
   speed(q,j,k)
 finally:finish(q,p,a)
if __name__=='__main__':
 for j in sys.argv[1:]:
  if j=='weld':
   from weld_fresh import snaps
   snaps()
  else:make(int(j[0]),len(j)>1)
