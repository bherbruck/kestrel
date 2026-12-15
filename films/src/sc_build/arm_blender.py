from tubular import *
from sequence import lookup
path=U/'car.obj'
if not path.exists():run('car_obj',[cmd('file.export',path=str(path),chord=.32,overwrite=True)],U/'for_commit.scasm')
for j,c in enumerate(['FL','FR','RL','RR']):
 for t in ['Upper','Lower']:
  for key in ['swept tube','straight tube','pivot A','pivot B','pivot A liner','pivot B liner','ball housing','damper bridge']:
   lookup[t+' '+key+(' ('+str(j+1)+')' if j else '')]=c+' '+t.lower()+' arm'
code=Path('geometry.py').read_text().replace('../car.','tubular/car.').replace('==2185','==2237').replace('stage_mesh.npz','tubular/stage_mesh.npz').replace('materials.json','tubular/materials.json')
exec(code)
s=Path('gallery.py').read_text().replace('materials.json','tubular/materials.json').replace('stage_mesh.npz','tubular/stage_mesh.npz').replace("'bl_frames'","'tubular/bl_frames'").replace('range(536),*range(540,637)','range(150,371)')
Path('tube_gallery.py').write_text(s)
p=sp.run([r'C:\Program Files\Blender Foundation\Blender 4.2\blender.exe','-b','-t','6','--python','tube_gallery.py','--'],stdout=open('tube_cycles.txt','w'),stderr=sp.STDOUT)
print(p.returncode)
