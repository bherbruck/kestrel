from pathlib import Path
import subprocess as sp,sys
s=Path('tube_gallery.py').read_text()
s=s[:s.index('for key in names:')]+"""from hood_path import pose
for key in names+['Logo']:
 me=b.data.meshes.new(key);vs,fs,mi=[model[('Bonnet' if key=='Logo' else key)+x] for x in 'vfm']
 if key in ('Bonnet','Logo'):
  sel=(mi==28) if key=='Logo' else (mi!=28)
  fs=fs[sel];mi=mi[sel]
  idx,remap=np.unique(fs,return_inverse=True);vs=vs[idx];fs=remap.astype('i4').reshape((-1,3))
"""+s[s.index(' me.vertices.add'):]
s=s[:s.index('def setup(f):')]+"""folder=Path('tubular/hood_bl');folder.mkdir(exist_ok=True)
cam.data.clip_start=.01
for k in ([0,8,16,24,32,38,45,52,61,71] if test else range(72)):
 c,l,g=pose(k,True)
 for key,offset in [('Bonnet',l),('Logo',g)]:obs[key].location=Vector(offset)*.001
 yaw=c['yaw'];pitch=c['pitch'];focal=Vector(c['target'])*.001
 cam.location=focal+Vector((-math.sin(yaw)*math.cos(pitch),-math.cos(yaw)*math.cos(pitch),math.sin(pitch)))*(c['distance']*.001)
 aim(cam,focal)
 rr.filepath=str((folder/f'f_{k:04d}.png').resolve());b.ops.render.render(write_still=True)
 print('OUTPUT',k,flush=True)
"""
Path('hood_gallery.py').write_text(s)
p=sp.run([r'C:\Program Files\Blender Foundation\Blender 4.2\blender.exe','-b','-t','6','--python','hood_gallery.py','--',*sys.argv[1:]],stdout=open('hood_cycles.txt','w'),stderr=sp.STDOUT)
print(p.returncode)
