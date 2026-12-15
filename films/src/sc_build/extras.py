from module_prep import *
from travel import cam
from roadtest import ease
from concurrent.futures import ThreadPoolExecutor
extra=F/'closeups';extra.mkdir(exist_ok=True)
hardware=[
 ('01_underfloor',['LH battery mount 1 screw','LH battery mount 1 head'],[0,0,-1],82,[-442,-622,96],325,[.9,-.32]),
 ('26_front_cradle',['LH Front tie 192','LH Front bolt head 192','LH Front tie 252','LH Front bolt head 252'],[-1,0,0],156,[-895,-416,224],573,[2.21,.5]),
 ('06_upright',['Upper caliper bolt','Lower caliper bolt'],[0,-1,0],109,[118,-90,0],491,[.62,.43]),
 ('41_frunk',['LH mount screw','RH mount screw'],[0,0,1],94,[-1625,-457,719],367,[-.62,.22]),
 ('33_wish_lower_l',['Lower bolt'],[-1,0,0],100,[40,570,254],382,[.78,.49])]
def work(i):
 file,ns,v,d,center,dist,o=hardware[i]
 r=run('fixings_'+str(i),[cmd('component.from_bodies',bodies=ns+(['Clevis -1'] if i==4 else [])),cmd('explode.create',name='Fasten',moves=[dict(occurrence=n,translate=[x*d for x in v])for n in ns])],C/(file+'.scprt'),F/f'hardware_{i}.scasm')
def placements():
 children=json.loads((U/'modules.log').read_text())[-2]['components'][0]['children']
 return [c['id']for c in children]
def pose(k):
 vs=[]
 for i,b in enumerate(placements()):
  if i<12:
   # The seed module is suspended until the other eleven copies have been patterned.
   if k<11 and i>0:z=14000
   else:z=510*(1-ease(max(0,min(1,(k-18-4*(i//3)-1*(i%3))/19))))
  elif i==12:z=14000
  else:z=14000
  if z:vs.append(dict(occurrence=b,translate=[0,0,z]))
 return vs
def moduleviews():
 ops=[cmd('explode.create',name=f'Insert {k}',moves=pose(k)) for k in range(55)]
 for k in range(23):
  ops.append(cmd('explode.create',name=f'Bolts {k}',moves=[dict(occurrence=c,translate=[0,0,170*(1-ease(min(1,max(0,(k-(i%12)//2)/17))))])for i,c in enumerate(placements()[13:])]))
 r=run('drop_stage',ops,F/'modules.scasm',F/'drop.scasm')
 print('views',len(r),flush=True)
def ms(k):
 t=ease(k/54)
 return cam(.69+.12*t,.52+.18*t,4570-1110*t,0,0,495-359*t)
def view(i):
 file,ns,v,d,center,dist,o=hardware[i]
 return cam(o[0],o[1],dist,*center)
def headless(i):
 q=SC('hardware_view'+str(i),F/(f'hardware_{i}.scasm' if i>=0 else 'drop.scasm'))
 try:
  fs=list(range(2)) if i>=0 else [0,15,36,54,70]
  for k in fs:
   s='Fasten' if i>=0 else f'Insert {k}' if k<55 else 'Bolts 2'
   q.cmd('explode.show',**(dict(view=s)if i<0 or k==0 else {}))
   q.shot(extra/f'test_{i+1}_{k:02}.png',view(i) if i>=0 else ms(k) if k<55 else cam(.72,.42,735,-490,-564,367),w=768,h=432)
 finally:q.close()
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:
  list(pool.map(work,range(5)))
  moduleviews()
  list(pool.map(headless,range(-1,5)))
