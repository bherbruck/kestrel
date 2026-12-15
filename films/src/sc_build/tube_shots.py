from travel import *
from tubular import U
from roadtest import ease
from sequence import state
root=U/'proof';root.mkdir(exist_ok=True)
def begin():
 file=U/car.name
 q=SC('tube_shots_live',None)
 docs=q.cmd('document.list');prev=docs['active_document_id']
 assert not any(d['path'] and Path(d['path']).resolve()==file for d in docs['documents'])
 print(str(q.cmd('doc.open',path=str(file),new_tab=True))[:110],flush=True)
 now=next(d for d in q.cmd('document.list')['documents'] if d['active'])
 assert Path(now['path']).resolve()==file
 q.cmd('view.grid',on=False);q.cmd('view.visual_style',style='shaded');q.cmd('view.ground_shadow',mode='projected')
 return q,prev,now['document_id']
def expose(q,wheels=False):
 omit=[k for _,e,g,v,d in groups if e>(240 if wheels else 209) for k in g]
 q.cmd('browser.visibility',visible=False,items=[b for k in omit for b in parts[k]])
def shoot():
 q,p,a=begin()
 try:
  expose(q)
  for j,view in enumerate([cam(.84,.3,1550,-1200,-600,414),cam(.01,.29,1500,-1200,-600,425),cam(.29,.8,1410,-1200,-585,412),cam(2.77,.39,1390,-1200,-590,428)]):
   q.cmd('view.apply',camera=view)
   for k in (0,20,60):
    q.cmd('motion.play',study='Cross articulation',step=k,preview=True)
    take(q,root/f'f_{j*100+k:04}.png')
 finally:finish(q,p,a)
if __name__=='__main__':shoot()
