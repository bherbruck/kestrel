from native import *
import shutil,collections
source=json.load(open('../a_car_results.json'))['results']
assembly=base/'kestrel_build.scasm'
parts={}
for c,b in zip(cs,source):
 cmd,p=c['command'],c.get('params',{})
 if cmd=='component.insert_design':parts[p['name']]=b['bodies']
 if cmd=='component.create':
  last=p['name'];parts[last]=[]
 if cmd in ('solid.cylinder','solid.sphere') and p.get('name')!='Slip sleeve bore':parts[last].append(p['name'])
lookup={x:k for k,group in parts.items() for x in group}
assert len(lookup)==2185
def command(s,**kw):return dict(command=s,params=kw)
def create(path,steps):
 if not Path('components').exists():shutil.copytree(D/'components','components',ignore=shutil.ignore_patterns('*.bak','.*'))
 Path('stage.json').write_text(json.dumps(dict(commands=steps)))
 r=sp.run(['solidcraft-cli','run','stage.json','--in',str(car),'--save',str(path),'--json-out','stage.log','--results'],capture_output=True,encoding='utf8')
 if r.returncode:print(r.stderr[:400],Path('stage.log').read_text()[-360:]);raise ValueError
if __name__=='__main__':
 create('setup.scasm',[command('explode.create',name='step'+str(i),moves=[dict(occurrence=k,translate=[0,0,10000 if k not in ('Chassis','Front cradle','Rear cradle','Traction Pack') else (i*260 if k=='Traction Pack' else 0)]) for k in names]) for i in range(5)])
 print('ready')
