from burst import folder,stagefile
from pack_install import camera_at,seat,move,P
from compare_ao import window,startdoc,finish,take,wide
from sequence import *
B=P/'bolts';B.mkdir(exist_ok=True)
def shoot(j):
 q,p,a=startdoc(seat if j==0 else stagefile)
 try:
  for n in ('origin','joints','sketches'):q.cmd('browser.visibility',folder=n,visible=False)
  q.cmd('view.ambient_occlusion',enabled=True)
  if j==0:q.cmd('view.ground_shadow',mode='off')
  for k in range(60 if j==0 else 45):
   if k%6==0:assert q.cmd('document.list')['active_document_id']==a
   path=(B if j==0 else folder)/f'f_{k:04}.png'
   if path.exists():continue
   if j==0:
    c=camera_at(k)
    c['distance']*=1.093
    state='Install '+str(k) if move(k) else None
   else:
    c=wide
    state='Burst '+str(k) if k else None
   ops=[command('explode.show',**(dict(view=state) if state else {})),command('view.apply',camera=c)]
   r=q.tool('batch',commands=ops)
   assert json.loads(r[0]['text'])['ok'],r
   take(q,path)
   if k%10==0:print(j,k,flush=True)
 finally:finish(q,p,a)
def do():
 for j in sys.argv[1:]:shoot(int(j))
if __name__=='__main__':
 import ctypes as ct
 u=ct.windll.user32
 w=u.FindWindowW(None,'kestrel_gt_motors * — SolidCraft')
 assert w
 minimized,full=u.IsIconic(w),u.IsZoomed(w)
 if not full:u.ShowWindowAsync(w,3)
 try:
  time.sleep(.65)
  do()
 finally:
  if not full and u.IsZoomed(w):u.ShowWindowAsync(w,9)
  if minimized:time.sleep(.12);u.ShowWindowAsync(w,6)
