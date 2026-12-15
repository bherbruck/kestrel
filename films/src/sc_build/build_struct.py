from members import *
from recapture import startdoc,take,finish,cam
from roadtest import ease
app=F/'native';app.mkdir(exist_ok=True)
def actual():
 for j,c in enumerate(['FL','FR','RL','RR']):
  for t in ['upper','lower']:
   a='l' if c=='FL' else 'r'
   parts[c+' '+t+' arm']=[b['name']+(' ('+str(j+1)+')' if j else '')for b in json.load(open(U/f'33_wish_{t}_{a}.log'))[-2]['bodies']]
actual()
def viewcam(j,k):
 u=k/(zones[j][2]-1)
 if j==0:
  f=ease(u);return cam(1.01-.225*f,.54-.321*f,5220+2290*f,150-30*f,0,355+336*f)
 if j==1:return cam(.785+.095*math.sin(math.pi*u),.219+.20*math.sin(math.pi*u),7510-520*math.sin(math.pi*u),120,0,691)
 return cam(.785-.355*math.sin(math.pi*u),.219+.143*math.sin(2*math.pi*u),7510-515*math.sin(math.pi*u),120,0,691+128*math.sin(math.pi*u))
def capture_stage(j,trial=False):
 q,p,a=startdoc(U/f'stage_{j}.scasm')
 try:
  q.cmd('browser.visibility',folder='joints',visible=False)
  q.cmd('browser.visibility',items=[b for key in needed(j) for b in parts[key]],visible=False)
  print('started',j,flush=True)
  L=zones[j][2]
  for k in ([14,L//2,L-2] if trial else range(L)):
   if k%12==0:assert q.cmd('document.list')['active_document_id']==a
   q.cmd('explode.show',**(dict(view=f'Fit {k}') if moves(j,k) else {}))
   q.cmd('view.apply',camera=viewcam(j,k))
   take(q,app/f'f_{1000*j+k:04}.png')
   if k%30==0:print(j,k,flush=True)
 finally:finish(q,p,a)
if __name__=='__main__':
 for j in sys.argv[1:]:capture_stage(int(j))
