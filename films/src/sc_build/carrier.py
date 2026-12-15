from tail_design import *
old=json.load(open('../../knuckle_study/06_upright.json'))['commands']
def design():
 ops=[]
 def add(a,**kwargs):ops.append(cmd(a,**kwargs))
 def profile(name,y,d,contours=[],circles=[],first=False):
  add('sketch.create',name=name,plane='XZ',offset=y)
  ids=[]
  for poly in contours:
   lines=['l'+str(j+1+len(ids))for j in range(len(poly))]
   add('sketch.line',points=[[x,-z] for x,z in poly],ids=lines,closed=True,connect=False,infer=False)
   ids.extend(lines)
  if ids:add('sketch.constraint.fix',entities=ids,fixed=True)
  for x,z,r in circles:
   add('sketch.circle.center',center=[x,-z],radius=r,id='p'+str(z+50))
   add('sketch.constraint.fix',entities=['p'+str(z+50)],fixed=True)
  add('sketch.solve');add('sketch.finish')
  add('solid.extrude',name=name+' extrusion',distance=d,profiles=[{'point':[0,0]}] if first else 'all',sketch=name,**(dict(body_name='Knuckle',operation='new')if first else dict(operation='join',targets=['Knuckle'])))
 side=[(15,97),(20,93),(24,81),(48,36),(53,19),(53,-19),(48,-36),(24,-81),(20,-93),(15,-97)]
 outside=side+[(-x,z)for x,z in side[::-1]]
 window=[(-12,81),(12,81),(15,78),(20,62),(16,57),(-16,57),(-20,62),(-15,78)]
 profile('Upright silhouette',-127,28,[outside,window,[(x,-z)for x,z in window]],first=True)
 profile('Bearing cartridge seat',-134,65,circles=[(0,0,55)])
 tie=[(43,-25),(74,-25),(82,-17),(82,17),(74,25),(43,25)]
 profile('Steering lands',-117,24,[tie,[(-x,z) for x,z in tie]])
 ear=[(32,24),(89,26),(116,23),(134,23),(141,28),(143,36),(138,45),(132,47),(108,47),(84,43),(50,46),(32,40)]
 profile('Caliper yoke',-87,17,[ear,[(x,-z) for x,z in ear]])
 profile('Caliper stand offs',-70,27.5,circles=[(130,35,12),(130,-35,12)])
 for i in (31,94,55,118,134,135,143,144,145,146,147):ops.append(old[i])
 n=len(ops)
 # Reuse fitted purchased hardware and bearing geometry.
 for lo,hi in [(32,46),(56,64),(95,109),(119,127),(148,len(old))]:
  for v in old[lo:hi]:
   if v['command']=='solid.combine' and v['params']['operation']=='join':
    tool=v['params']['tools'][0]
    ext=next(t for t in reversed(ops)if t['params'].get('name')==tool)
    ext['params'].pop('body_name',None);ext['params'].update(operation='join',targets=[v['params']['target']])
   else:ops.append(v)
 return ops,n
if __name__=='__main__':
 ops,n=design()
 r=run('upright_profiles',ops,None,carrier)
 print('results',len(r[-2]['bodies']),r[-1]['count'],len(r[-1]['unchecked']),[b['name']for b in r[-2]['bodies']if not b['closed']],flush=True)
 print('tree',len(features(carrier)),[(i['name'],i['type'])for i in features(carrier)[:10]])
 print([(i.get('dof'),i.get('status')) for v,i in zip(ops,r)if v['command']=='sketch.solve'])
 print(str(r[-1]['interferences'])[:240])
