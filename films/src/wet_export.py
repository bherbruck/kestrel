from pathlib import Path
src=Path('blackscene.py').read_text().replace("exec(open('sideslip.py').read())","exec(open('sideslip.py').read().split('path=Path')[0])")
exec(src)
rig={}
for i in [0,2,3,4]:
 for f in range(*shots[i]):
  setup(i,f)
  proj=cam.calc_matrix_camera(b.context.evaluated_depsgraph_get(),x=1920,y=816)
  rig['proj'+str(f)]=np.array(proj@cam.matrix_world.inverted())
  rig['cam'+str(f)]=np.array(cam.matrix_world)
  rig['body'+str(f)]=np.array(car.matrix_world)
  for o in wheels:rig[o.name+str(f)]=np.array(o.matrix_world)
  rig['lens'+str(f)]=np.array([cam.data.lens])
  rig['clip'+str(f)]=np.array([cam.data.clip_start])
print([o.name for o in wheels],flush=True)
# fixed infrastructure depth for railing, signage and lighting poles
for o in sc.objects:
 if o.type=='MESH' and o.parent==None and o.name.split('.')[0] in ['concrete','tower','acid','rose','cold','silver','ink','line','dark','pane','oil'] and len(o.data.vertices)>100:
  me=o.data;me.calc_loop_triangles()
  v=np.zeros(len(me.vertices)*3,dtype=np.float32);me.vertices.foreach_get('co',v)
  fi=np.zeros(len(me.loop_triangles)*3,dtype=np.int32);me.loop_triangles.foreach_get('vertices',fi)
  rig[o.name+'_v']=v.reshape(-1,3);rig[o.name+'_f']=fi.reshape(-1,3)
# sample poses and normals, 16 samples/frame
pts=[]
for k in np.arange(303,506,.0625):
 p,m=pose(k)
 a0,r0=arc(distance(k))
 pts.append([*p,*np.array(m).ravel(),*a0,*np.array(r0).ravel(),strength(k),distance(k)])
rig['samples']=np.array(pts)
np.savez('wet_rig.npz',**rig)
