from members import *
from build_struct import viewcam
prefix='tubular/structure/'
split={b for j in range(3) for b in schedule(j)}
for k in names:
 for b in parts[k]:lookup[b]=k
keysets=sorted({b if b in split else k for b,k in lookup.items() if k not in needed(2)})
(F/'keys.json').write_text(json.dumps(keysets))
code=Path('geometry.py').read_text().replace('../car.','tubular/car.').replace('==2185','==2237').replace('stage_mesh.npz',prefix+'stage_mesh.npz').replace('materials.json',prefix+'materials.json').replace('meshes[key].append','meshes[name if name in split else key].append')
if not (F/'stage_mesh.npz').exists():exec(code)
s=Path('gallery.py').read_text().replace('materials.json',prefix+'materials.json').replace('stage_mesh.npz',prefix+'stage_mesh.npz').replace('for key in names:',"for key in json.load(open('tubular/structure/keys.json')):")
s=s[:s.index('def setup(f):')]+"""from members import zones,moves,needed,included,schedule
from build_struct import viewcam
sets=[set(schedule(j))for j in range(3)]
folder=Path('tubular/structure/blender');folder.mkdir(exist_ok=True)
for j in range(3):
 hidden=set(needed(j))|set().union(*sets[j+1:])
 for k in range(zones[j][2]):
  path=folder/f'f_{j*1000+k:04d}.png'
  if path.exists():continue
  poses=moves(j,k)
  for key,o in obs.items():
   xyz=Vector(poses.get(key,[0,0,0]))*.001
   hide=key in hidden or xyz.length>15.95
   if o.hide_render!=hide:o.hide_render=hide
   if not hide and o.location!=xyz:o.location=xyz
  c=viewcam(j,k)
  yaw=c['yaw'];pitch=c['pitch'];focal=Vector(c['target'])*.001
  cam.location=focal+Vector((-math.sin(yaw)*math.cos(pitch),-math.cos(yaw)*math.cos(pitch),math.sin(pitch)))*(c['distance']*.001+0.11)
  aim(cam,focal);rr.filepath=str(path.resolve());b.ops.render.render(write_still=True)
  print('OUTPUT',j,k,flush=True)
"""
Path('struct_gallery.py').write_text(s)
p=sp.run([r'C:\Program Files\Blender Foundation\Blender 4.2\blender.exe','-b','-t','6','--python','struct_gallery.py','--'],stdout=open('structure_cycles.txt','w'),stderr=sp.STDOUT)
print(p.returncode)
