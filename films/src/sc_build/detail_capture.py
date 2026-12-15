from native import *
import math,shutil,io
from PIL import Image
L=base/'detail'
L.mkdir(exist_ok=True)
cams={'02':(.78,.79,2850,211,0),'04':(1.01,.37,1580,380,-68),'05':(-2.68,.19,1720,0,0),'06':(-2.66,.33,720,0,15),'15':(.83,.40,5000,664,820)}
tests={'02':[10,121,284,310],'04':[8,24,55,115],'05':[4,18,34,41],'06':[15,85,104,129],'15':[28,86,141,208]}
def init(sc,n):
 path=next((base/'components').glob(n+'_*.scprt'))
 target=L/path.name
 if not target.exists():shutil.copy2(path,target)
 orig=sc.cmd('document.list')
 origin=orig['active_document_id']
 assert not any(x['path'] and Path(x['path']).resolve()==target for x in orig['documents'])
 print(str(sc.cmd('doc.open',path=str(target),new_tab=True))[:85],flush=True)
 sc.cmd('view.grid',on=False);sc.cmd('view.visual_style',style='shaded');sc.cmd('view.ground_shadow',mode='off')
 now=sc.cmd('document.list');active=next(d for d in now['documents'] if d['active'])
 assert Path(active['path']).resolve()==target
 return active['document_id'],origin
def close(sc,active,origin):
 sc.cmd('timeline.rollback',position='end')
 sc.cmd('document.close',document_id=active,then_activate=origin,discard=True)
def frame(sc,n,i,cam,path):
 sc.cmd('timeline.rollback',position=i)
 sc.cmd('view.apply',camera=camera(*cam))
 time.sleep(.075)
 blocks=sc.tool('screenshot',source='window')
 data=next(base64.b64decode(x['data']) for x in blocks if 'data' in x)
 pic=Image.open(io.BytesIO(data));assert pic.size==(2560,1392),pic.size
 (path/f'{n}_{i:03d}.png').write_bytes(data)
def process(n,steps,path):
 sc=SC('detail_session',None)
 active,origin=init(sc,n)
 try:
  st=time.time()
  for i,c in steps:frame(sc,n,i,c,path)
  print(n,round(time.time()-st,1),flush=True)
 finally:close(sc,active,origin);sc.close()
if __name__=='__main__':
 test=L/'test';test.mkdir(exist_ok=True)
 for n in (sys.argv[1:] or list(cams)):process(n,[(i,cams[n]) for i in tests[n]],test)
