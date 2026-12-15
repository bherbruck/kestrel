from sequence import *
import numpy as np,re
mat={};alias={}
for l in open('../car.mtl'):
 if l.startswith('newmtl '):tag=l.strip()[7:]
 if l.startswith('Kd '):alias[tag]=tuple(float(q) for q in l.split()[1:])
out={};cats={};file=Path('../car.obj').read_bytes().split(b'\no ')[1:]
meshes=collections.defaultdict(list)
total=0
for piece in file:
 name,m,g=piece.split(b'\n',2)
 name=name.decode()
 key=lookup[name]
 if m.startswith(b'usemtl '):col=alias[m[7:].decode()]
 else:g=m+b'\n'+g
 na=name.lower()
 typ='steel'
 if name.startswith('SolidCraft'):typ='black'
 elif name in ('Windshield','Backlight','Blade roof') or na.endswith(' lite'):typ='glass'
 elif name in ['Front fascia','Hood','Rear closure','Hatch panel'] or name.endswith((' door',' shoulder',' brow',' Rear outer',' Front wing',' deck border',' tail return')):typ='skin'
 elif name.startswith(('Horizon','Corner line','Optic')) or na.endswith(' blade'):typ='led'
 elif name.startswith(('Indicator','Stop line')):typ='red'
 elif na.startswith(('semi slick','mould ring')):typ='rubber'
 elif 'wheel' in key and na.startswith(('blade','socket','hub cap','flow','centre')):typ='rim' if 'polish' not in na else 'alloy'
 elif na.startswith('caliper'):typ='amber'
 elif key=='Interior':typ='cabin'
 elif na.endswith((' mirror',' post',' top rail',' seal',' pull',' lip')):typ='trim'
 elif 'spring arc' in key:typ='spring'
 elif key in ('Front drive','Rear drive') and not any(k in na for k in ('bolt','bearing','stator','rotor')):typ='drive'
 elif max(col)<.225:typ='trim'
 cat=typ if typ!='steel' else (typ,col)
 mid=cats.setdefault(cat,len(cats))
 vs=g[2:].split(b'\nvn ',1)[0].split(b'\nf ',1)[0].replace(b'\nv ',b' ')
 v=np.fromstring(vs,sep=' ',dtype='f4').reshape(-1,3)/1000
 f=np.fromstring(re.sub(b'//[0-9]+',b'',g.split(b'\nf ',1)[1].replace(b'\nf ',b' ')),sep=' ',dtype='i4').reshape(-1,3)-1-total
 assert f.min()>=0 and f.max()<len(v)
 total+=len(v)
 meshes[key].append((v,f,np.full(len(f),mid,'i4')))
assert len(file)==2185
for key,rows in meshes.items():
 count=0
 for a,b,c in rows:
  b+=count;count+=len(a)
 for i,j in enumerate('vfm'):out[key+j]=np.concatenate([x[i] for x in rows])
print(total,len(meshes),len(cats))
np.savez('stage_mesh.npz',**out)
Path('materials.json').write_text(json.dumps(list(cats)))
