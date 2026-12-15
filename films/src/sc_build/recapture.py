from tube_shots import *
from capture import snap
file=U/'kestrel_tubular.scasm'
app=U/'movie';app.mkdir(exist_ok=True)
def startdoc(file):
 q=SC('new_capture',None)
 docs=q.cmd('document.list');prev=docs['active_document_id']
 assert not any(d['path'] and Path(d['path']).resolve()==file for d in docs['documents'])
 print(str(q.cmd('doc.open',path=str(file),new_tab=True))[:118],flush=True)
 now=next(d for d in q.cmd('document.list')['documents'] if d['active'])
 assert Path(now['path']).resolve()==file
 q.cmd('view.grid',on=False);q.cmd('view.visual_style',style='shaded');q.cmd('view.ground_shadow',mode='projected')
 q.cmd('view.apply',camera=wide)
 time.sleep(1.95)
 return q,prev,now['document_id']
def capture():
 q,p,a=startdoc(file)
 try:
  for f in [*range(150,536),*range(540,637)]:
   target=app/f'f_{f:04}.png'
   if target.exists():continue
   if f%12==0:assert q.cmd('document.list')['active_document_id']==a
   snap(q,f,target)
   if f%40==0:print(f,flush=True)
  q.cmd('motion.play',study='All open',step=0,preview=True)
  expose(q,True)
  for j,study in enumerate(['Steering sweep','Turn and compress']):
   info=[]
   for k in range(60):
    u=k/59;t=ease(u)
    if k%12==0:assert q.cmd('document.list')['active_document_id']==a
    view=cam(1.445+.103*t,.26-.056*t,3650-180*t,-1120,0,444) if not j else cam(1.19-.38*t,.32+.045*t,4000+1540*t,-1040+564*t,0,442+108*t)
    step=round((80 if not j else 96)*u)
    q.cmd('view.apply',camera=view)
    z=q.cmd('motion.play',study=study,step=step,preview=True)
    assert not z['conflicts'] and not z['unmoved']
    info.append(dict(step=step,info=z))
    take(q,app/f'f_{700+j*100+k:04}.png')
   (app/f'motion_{j}.json').write_text(json.dumps(info))
   print(study,flush=True)
 finally:finish(q,p,a)
if __name__=='__main__':capture()
