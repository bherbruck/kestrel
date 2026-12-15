from sequence import *
from PIL import Image
def openfile(path):
 q=SC('live',None)
 name=str(path.resolve())
 print(str(q.cmd('doc.open',path=name,new_tab=True))[:95],flush=True)
 q.cmd('view.grid',on=False);q.cmd('view.visual_style',style='shaded');q.cmd('view.ground_shadow',mode='projected')
 q.cmd('view.apply',camera=camera(.7854,.219,7510,691,120))
 time.sleep(2.8)
 return q
def snap(q,f,file):
 if f>=511:
  a=max(0,min(1,(f-511)/58,(636-f)/45))
  a=a*a*(3-2*a)
  q.cmd('view.apply',camera=camera(.7854,.219,7510+950*a,691+365*a,120))
 if f<535:q.cmd('explode.show',view=f'Build {f:03}')
 else:
  if f==535:q.cmd('explode.show')
  if 540<=f<=636:q.cmd('motion.play',study='All open',step=f-540,preview=True)
 a=q.tool('screenshot',source='window')
 data=next(base64.b64decode(k['data']) for k in a if 'data' in k)
 file.write_bytes(data)
 if Image.open(file).size!=(2560,1392):raise ValueError('Window resized')
def run(q,fs,folder):
 t=time.time();path=Path(folder);path.mkdir(exist_ok=True)
 for i,f in enumerate(fs):
  out=path/f'f_{f:04d}.png'
  if not out.exists():snap(q,f,out)
  if i%20==0:print(f,round(time.time()-t,2),flush=True)
 q.close()
if __name__=='__main__':
 q=openfile(base/'kestrel_sequence.scasm')
 if 'test' in sys.argv:run(q,[0,30,66,135,235,255,315,368,423,495,535,586],'proof')
 else:run(q,[*range(536),*range(540,637)],'app')
