from parts import *
import math
# Times are 24 fps. A quarter note is 15 frames.
groups=[]
def add(label,finish,components,v=(0,0,3200),length=26):
 if isinstance(components,str):components=components.split('|')
 groups.append((label,finish,components,v,length))
def paired(label,finish,keys,length=27,width=3950):
 for j,side in enumerate('RL'):
  add(label,finish+(j-1)*5,[n for n in names if n[1:3]==side+' ' and any(n[3:].startswith(k) for k in keys)],(0,(1-2*j)*width,0),length)
add('Underfloor',30,'Chassis',(0,0,1600),30)
add('Front cradle',45,'Front cradle',(-3610,0,0))
add('Rear cradle',52,'Rear cradle',(4750,0,0))
add('Impact rails',60,'Impact rails')
add('Traction pack',90,'Traction Pack',(0,0,2700),32)
add('Rear motor',112,'Rear drive')
add('Front motor',120,'Front drive')
add('Steering rack',135,'Rack|Pinion')
paired('CV shafts',150,['shaft','stub','link','lever'],25)
add('Suspension towers',165,[n for n in names if n.endswith('tower')])
paired('Control arms',178,['lower arm','upper arm','king','toe'],22)
add('Coilovers',195,[n for n in names if 'spring arc' in n or 'damper' in n],(0,0,3150),26)
paired('Uprights',209,['carrier'],22)
paired('Wheels',240,['wheel'],33,4650)
add('Rockers',261,'Rockers')
add('Cabin floor',274,'Floor structure|Rear floor')
add('Front bulkhead',286,'Front bulkhead')
add('Steering column',300,'Intermediate shaft|Controls')
add('Cabin',327,'Interior',(0,0,2920),33)
add('Upper rails',345,'Upper rails')
add('Passenger cell',369,'Passenger cell|Front pillar boxes',(0,0,2950),32)
add('Hinge mounts',380,'Coachwork')
add('Perimeter',393,'Perimeter')
add('Quarter panels',405,'Fixed quarters|Shoulder returns')
add('Front fenders',418,'Front fenders|Left rocker|Right rocker')
add('Front storage',431,'Storage')
add('Glazing',450,'Canopy')
add('Liftback',465,'Liftback',(2100,0,2330))
add('Lighting',476,'Lighting')
paired('Doors',504,['door'],31,5000)
add('Hood',535,'Bonnet',(0,0,2450),31)
assert sorted(n for l,e,g,v,d in groups for n in g)==sorted(names),set(names)-set(n for l,e,g,v,d in groups for n in g)
def pos(f,e,v,d):
 u=max(0,min(1,(e-f)/d))
 s=u*u*(3-2*u)
 if u>=.98:return [0,0,16000]
 if v[0] or v[1]:s+=1.85*u**4
 return [round(x*s,3) for x in v]
def state(f):
 return {k:pos(f,e,v,d) for _,e,g,v,d in groups for k in g if f<e}
def step(f):return command('explode.create',name=f'Build {f:03}',moves=[dict(occurrence=k,translate=p) for k,p in state(f).items()])
if __name__=='__main__':
 print(len(parts),len(lookup),len(groups),flush=True)
 t=time.time()
 print('prep',flush=True)
 create(base/'kestrel_sequence.scasm',[step(i) for i in range(535)])
 print(assembly.stat().st_size,time.time()-t)
