from recapture import startdoc,take,finish
from frame_weld import U,run,cmd
from sequence import *
from hood_path import pose
folder=U/'hood_take';folder.mkdir(exist_ok=True)
fn=U/'hood_take.scasm'
def make():
 todo=[command('component.break_link',component='Bonnet'),command('component.from_bodies',bodies=parts['Bonnet'])]
 for k in range(71):
  if 18<k<=50:continue
  c,x,z=pose(k)
  todo.append(command('explode.create',name='Seat '+str(k),moves=[dict(occurrence=b,translate=(z if b.startswith('SolidCraft')else x)) for b in parts['Bonnet']]))
 r=run('badge_shot',todo,U/'for_commit.scasm',fn)
 print('Ready',len(r),flush=True)
def capture():
 q,p,a=startdoc(fn)
 try:
  for f in ['origin','joints','sketches']:q.cmd('browser.visibility',folder=f,visible=False)
  old=None
  for k in range(72):
   if k%6==0:assert q.cmd('document.list')['active_document_id']==a
   m=18 if 18<=k<=50 else k
   c=pose(k)[0]
   ops=[]
   if old!=m:ops.append(command('explode.show',**(dict(view='Seat '+str(m)) if m!=71 else {})))
   old=m
   ops.append(command('view.apply',camera=c))
   res=q.tool('batch',commands=ops)
   if k==0:print(str(res)[:240],flush=True)
   take(q,folder/f'f_{k:04}.png')
   if k%8==0: print(k,flush=True)
 finally:finish(q,p,a)
if __name__=='__main__':
 if 'make' in sys.argv:make()
 if 'capture' in sys.argv:capture()
