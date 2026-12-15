from process_film import *
from compare_ao import window,startdoc,finish,take
import sys,shutil
out=U/'aa'/'details';out.mkdir(exist_ok=True)
exec(Path('process_film.py').read_text().split('def seed():')[1].split('def runone(')[0].replace(" run('module_cell'", "def seed():\n if False:run('module_cell'",1).replace('for k in range(23):\n   q.cmd(\'explode.show\'','for k in range(0):\n   q.cmd(\'explode.show\''))
exec(Path('door_shot.py').read_text().split('with ThreadPoolExecutor')[0].replace('from process_film import *',''))
class Session:
 def __init__(self,fn,tag):
  self.q,self.prev,self.a=startdoc(fn)
  try:
   for b in ['joints','sketches','origin']:self.q.cmd('browser.visibility',folder=b,visible=False)
   self.q.cmd('view.ground_shadow',mode='off')
   assert self.q.cmd('view.ambient_occlusion',enabled=True)['enabled']
  except: self.close();raise
  self.cmd=self.q.cmd
 def close(self):finish(self.q,self.prev,self.a)
def doc(fn,tag):
 p=out/Path(fn).name
 if not p.exists():shutil.copy2(fn,p)
 return Session(p,tag)
def snapq(q,tag,k,c,w=1920):
 if k%6==0:assert q.cmd('document.list')['active_document_id']==q.a
 c['distance']*=1.08
 q.cmd('view.apply',camera=c)
 take(q.q,out/f'{tag}_{k:03}.png')
 if k%15==0:print(tag,k,flush=True)
def main():
 for i,f in enumerate([seed,battery,bolt_close,skin,door_build]+[lambda i=i:hardware_frames(i) for i in range(5)]):
  if sys.argv[1:] and str(i) not in sys.argv[1:]:continue
  f()
if __name__=='__main__':window(main)
