from audit_k import *
from recapture import startdoc,finish,take,expose
from hood_path import curve
from sequence import command
import time
photos=Q/'shoot';photos.mkdir(exist_ok=True)
video=Q/'video.scasm'
bolt=Q/'brake_screws.scasm'
def prepare():
 links=newlinks[:4]+['Traction Pack']
 shutil.copyfile(U/'kestrel_tubular.scasm',Q/'film_in.scasm')
 r=run('carrier_film',[cmd('component.update_links',components=links),cmd('inspect.measure')],Q/'film_in.scasm',video)
 assert len(r[-1]['bodies'])==2237 and not any(b['name'].startswith('Rear badge')for b in r[-1]['bodies'])
 ns=['Upper caliper bolt','Lower caliper bolt']
 op=[cmd('component.from_bodies',bodies=ns)]
 for k in range(18):op.append(cmd('explode.create',name='Mount '+str(k),moves=[dict(occurrence=b,translate=[0,-109*(1-curve(k/18)),0])for b in ns]))
 run('caliper_mount',op,carrier,bolt)
def ft(k):
 return round(1+9*k/23)if k<=23 else round(11+77*curve((k-24)/55))
def go(j):
 q,p,a=startdoc([carrier,bolt,video][j])
 try:
  for n in ['origin','sketches','joints']:q.cmd('browser.visibility',folder=n,visible=False)
  q.cmd('view.ambient_occlusion',enabled=True)
  if j!=2:q.cmd('view.ground_shadow',mode='off')
  def shoot(k,view,op):
   path=photos/f'f_{k:04}.png'
   if path.exists():return
   if k%7==0:assert q.cmd('document.list')['active_document_id']==a
   res=json.loads(q.tool('batch',commands=[op,command('view.apply',camera=view)])[0]['text'])
   assert res['ok'],res
   take(q,path)
   if k%20==0:print(k,flush=True)
  if j==0:
   for k in range(80):
    u=curve(k/79);c=cam(.04+.89*u,.025+.24*u,554+195*u,12+29*u,-102,0)
    shoot(k,c,command('timeline.rollback',position=ft(k)))
  if j==1:
   for k in range(19):shoot(100+k,cam(.62,.43,530,118,-90,0),command('explode.show',**(dict(view='Mount '+str(k))if k<18 else {})))
  if j==2:
   for k in range(180,241):
    shoot(1000+k,cam(.7854,.219,7510,120,0,691),command('explode.show',view=f'Build {k:03}'))
   q.cmd('explode.show')
   expose(q,True)
   for i,study in enumerate(['Steering sweep','Turn and compress','Cross articulation']):
    if i==2:expose(q)
    for k in range(60):
     u=k/59 if i!=2 else round(k*71/59)/71;t=curve(u)
     c=[cam(1.445+.103*t,.26-.056*t,3650-180*t,-1120,0,444),cam(1.19-.38*t,.32+.045*t,4000+1540*t,-1040+564*t,0,442+108*t),cam(.93-.64*t,.51+.26*t,1520-130*t,-1200,-607,416)][i]
     shoot(500+i*100+k,c,command('motion.play',study=study,step=round((96 if i==1 else 80)*u),preview=True))
 finally:finish(q,p,a)
def do():
 for j in sys.argv[1:]:
  if j!='prepare':go(int(j))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if sys.argv[1:]!=['prepare']:exec(Path('loop_shots.py').read_text().split('if __name__')[1].split('import ctypes as ct')[1].join(['if True:\n import ctypes as ct','']))
