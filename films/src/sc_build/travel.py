from sequence import *
import shutil
from PIL import Image
import io
folder=base/'travel';folder.mkdir(exist_ok=True)
def take(q,path):
 time.sleep(.045)
 a=q.tool('screenshot',source='window')
 data=next(base64.b64decode(k['data']) for k in a if 'data' in k)
 assert Image.open(io.BytesIO(data)).size==(2560,1392)
 path.write_bytes(data)
def cam(y,p,d,x,t,z):
 c=camera(y,p,d,z,x);c['target'][1]=t;return c
wide=cam(.7854,.219,7510,120,0,691)
axle=cam(1.17,.34,3990,-1050,0,435)
spring=cam(.63,.32,1410,-1200,-554,491)
def start():
 file=base/'suspension_check.scasm'
 q=SC('suspension_session',None)
 docs=q.cmd('document.list');prev=docs['active_document_id']
 assert not any(d['path'] and Path(d['path']).resolve()==file for d in docs['documents'])
 if not file.exists():shutil.copyfile(base/'kestrel_sequence.scasm',file)
 print(str(q.cmd('doc.open',path=str(file),new_tab=True))[:120],flush=True)
 now=next(d for d in q.cmd('document.list')['documents'] if d['active'])
 assert Path(now['path']).resolve()==file
 q.cmd('view.grid',on=False);q.cmd('view.visual_style',style='shaded');q.cmd('view.ground_shadow',mode='projected')
 return q,prev,now['document_id']
def hide(q,wheels):
 omit=[k for _,e,g,v,d in groups if e>(240 if wheels else 209) for k in g]
 print('omit',len(omit),flush=True)
 print(str(q.cmd('browser.visibility',visible=False,items=[b for k in omit for b in parts[k]]))[:100],flush=True)
def finish(q,prev,active):
 q.cmd('document.close',document_id=active,then_activate=prev,discard=True)
 q.close()
if __name__=='__main__':
 q,prev,active=start()
 try:
  hide(q,True)
  for j,c in enumerate([wide,axle,spring]):
   if j==2:q.cmd('browser.visibility',visible=False,items=[b for k in parts if k.endswith(' wheel') for b in parts[k]])
   q.cmd('view.apply',camera=c)
   for s in (0,24,36,72):
    r=q.cmd('motion.play',study='Turn and compress',step=s,preview=True)
    if s==24:print(str(r)[:155],flush=True)
    take(q,folder/f'f_{100*j+s:04}.png')
 finally:finish(q,prev,active)
