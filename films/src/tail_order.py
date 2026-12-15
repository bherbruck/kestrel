import json,subprocess as sp,sys
from brand import logo
from overdrive_edit import take,Path
folder=Path('tail_renders');folder.mkdir(exist_ok=True)
Path('tail_brand.json').write_text(json.dumps(logo))
args={}
def add(key,s,a,b):
 for i in range(a,b):
  p=Path(take(i));j=int(p.stem[2:])
  tag='smooth' if p.parent.name=='smooth' else key
  args.setdefault(tag,[]).append((i,s,j))
add('district',12,36,48);add('district',3,72,84);add('district',3,108,120)
add('district',7,216,240);add('district',9,264,288);add('district',11,300,312)
add('lateland urban',8,684,720)
add('blackscene ramp',0,336,372);add('blackscene ramp',2,396,432);add('blackscene ramp',4,468,504)
add('blackscene urban',5,504,528)
add('burn urban',11,528,552);add('burn urban',8,584,600);add('burn urban',10,648,660)
add('alternate_scene',4,144,156)
Path('tail_orders.json').write_text(json.dumps({k.replace(' ',''):v for k,v in args.items()}))
for key in (sys.argv[1:] or args):
 name,*flags=key.split()
 print(key,flush=True)
 with open(folder/(key.replace(' ','_')+'.log'),'w') as log:
  status=sp.call([r'C:\Program Files\Blender Foundation\Blender 4.2\blender.exe','-b','-t','8','--python-exit-code','1','--python','tail_pass.py','--',name,*flags],stdout=log,stderr=sp.STDOUT)
 print(key,status,flush=True)
