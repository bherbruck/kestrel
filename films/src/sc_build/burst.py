from build_struct import *
from pack_screw import P
import numpy as np,random
folder=P/'burst';folder.mkdir(exist_ok=True)
carfile=P/'kestrel_gt_motors.scasm'
stagefile=P/'fan.scasm'
# world-space planes parallel to the last full-car shot
y=.7854;p=.219
eye=np.array([-math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p)])
right=np.array([math.cos(y),-math.sin(y),0])
up=np.cross(eye,right)
def plan():
 op=[];r=random.Random(8451)
 split=['Chassis','Canopy','Fixed quarters','Front fenders','Floor structure','Lighting','Upper rails','Passenger cell','Interior','Bonnet','FL door','FR door','Liftback','Front drive','Rear drive','Traction Pack']
 bbox={b['name']:np.array([b['bbox']['min'],b['bbox']['max']]) for b in json.load(open(U/'pack_git.log'))[-2]['bodies']}
 for key in split:op.extend([command('component.break_link',component=key),command('component.from_bodies',bodies=parts[key])])
 result={}
 for key in names:
  for m in (parts[key] if key in split else [key]):
   bb=np.vstack([bbox[n] for n in ([m]if key in split else parts[key])])
   center=(bb.min(0)+bb.max(0))*.5-np.array([100,0,600])
   l=np.linalg.norm(bb.max(0)-bb.min(0))
   angle=math.atan2(np.dot(center,up)*1.73,np.dot(center,right))
   angle+=r.uniform(-1,1)*(.74 if l<1800 else .4)
   z=max(-.8,min(.84,np.dot(center,eye)/2450+r.uniform(-.45,.45)))
   vec=right*math.cos(angle)+up*math.sin(angle)+z*eye
   delay=r.uniform(0,7) if key not in ('Canopy','FR door','FL door','Lighting','Bonnet','Fixed quarters','Front fenders') else r.uniform(0,2)
   if key=='Traction Pack':delay+=3
   d=r.uniform(.75,1.26)
   result[m]=vec,delay,d
 print(len(result),'moving groups',flush=True)
 for k in range(1,45):
  moves=[]
  for m,(v,delay,d)in result.items():
   a=max(0,(k-delay)/(44-delay))
   dis=d*(1250*(1-(1-min(1,2.6*a))**2)+11900*a**3.42)
   if dis>0:moves.append(dict(occurrence=m,translate=[float(round(t,2))for t in v*dis]))
  op.append(command('explode.create',name='Burst '+str(k),moves=moves))
 return op
if __name__=='__main__':
 ops=plan()
 res=run('make_fan',ops,carfile,stagefile)
 print(len(res),flush=True)
