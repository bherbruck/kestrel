from sequence import *
from frame_weld import U,F,run
import re
zones=[(0,60,120),(240,300,60),(327,393,180)]
def included(j):
 lo,hi,n=zones[j]
 return [key for _,e,g,v,d in groups if lo<e<=hi for key in g]
def needed(j):
 return [key for _,e,g,v,d in groups if e>zones[j][1] for key in g]
def order(key,b,i):
 side=-1 if b.startswith(('LH','FL','RL')) else 1
 lag=(0 if side==1 else 3)
 v=(0,0,2980)
 if key=='Chassis':
  if i<44:
   z=i%22
   if z<2:return 11+lag+z*10,(0,side*5240,0) if not z else v
   return 54+(z-2)//5*4+(z-2)%5+lag,v if (z-2)%5 in (1,2) else (0,0,-2260)
  k=(i-44)%12
  return [26,35,45,48,37,42,39,44,37,42,39,44][k]+(6 if i>=56 else 0),v
 if key in ('Front cradle','Rear cradle'):
  off=6 if key=='Rear cradle' else 0
  return (73+off+[0,6,10,15,12,17,10,17,20][i%9]+lag if i<18 else 83+off),((-4760 if not off else 4760),0,0) if i%9==0 and i<18 else v
 if key=='Impact rails':return 97+(i//7)*6+[0,5,10,1,6,11,15][i%7],v
 if key=='Rockers':return 10+lag+[0,7,4,6,7][i%5],(0,side*3900,0)
 if key=='Floor structure':return (19 if i==0 else 21+i%6 if i<7 else 23+(i-7)%9*2 if 'bow' in b else 29+i%10),v
 if key=='Rear floor':return 19+i*2,v
 if key=='Front bulkhead':return 34+2*i,v
 if key in ('Controls','Intermediate shaft'):return 57 if key=='Controls' else 50,v
 if key=='Upper rails':
  s=b.lower()
  if 'upper ' in s:return 12+lag+('rear' in s)*4+i%3*3,v
  if 'wheel tub' in s:return 23+lag+('rear' in s)*4,v
  if 'apron' in s or 'tower' in s or 'riser' in s or 'cap foot' in s:return 29+lag+(i-7 if i<18 else (i%38)%16),v
  if 'boot' in s or 'deck' in s:return 36+i%9*2,v
  return 30+i%15+lag,v
 if key=='Front pillar boxes':
  t=i%6;return [49,56,61,98,105,114][t]+lag,v
 if key=='Passenger cell':
  if i>=116:return [126,132,136,140,144,151,112][i-116],v
  k=i%58
  if k<20:return [65,71,76,67,68,69,70,71,77,81,84,79,80,86,90,92,89,95,98,101][k]+lag,v
  if k==20:return 99+lag,v
  if k<50:return 87+lag+((k-21)//5)*4+(k%5),v
  return 115+lag+(k-50)*2,v
 if key=='Coachwork':return 128+(i//13)*4+(i%13)//2,(0,side*3900,0)
 if key=='Perimeter':
  k=i%41
  if k<10:return 42+k*2+lag,v
  if k<18:return 82+(k-10)*5+lag,v
  return 144+k-18+lag,(0,side*3750,0) if k in range(18,21) else v
 raise KeyError(key)
def schedule(j):
 return {b:order(key,b,i) for key in included(j) for i,b in enumerate([key] if key in ('Intermediate shaft','Controls') else parts[key])}
def offset(end,v,k):
 u=min(1,max(0,(end-k)/13))
 return [round(value*u*u*(3-2*u),2)for value in v]
def moves(j,k):
 return {b:offset(e,v,k) if k>e-13 else [0,0,17000] for b,(e,v) in schedule(j).items() if k<e}
def build(j):
 todo=[]
 for key in included(j):
  if key in ("Intermediate shaft","Controls"):continue
  todo+=[command('component.break_link',component=key),command('component.from_bodies',bodies=parts[key])]
 for k in range(zones[j][2]):
  m=moves(j,k)
  if m:todo.append(command('explode.create',name=f'Fit {k}',moves=[dict(occurrence=b,translate=t)for b,t in m.items()]))
 print('prepare',j,len(todo),len(schedule(j)),flush=True)
 out=run('split_stage_'+str(j),todo,U/'for_commit.scasm',U/f'stage_{j}.scasm')
 print('ready',j,len(out),flush=True)
if __name__=='__main__':
 from concurrent.futures import ThreadPoolExecutor
 with ThreadPoolExecutor(3) as pool:list(pool.map(build,[0,1,2]))
