from sequence import *
from copy import deepcopy
from brand import S
repo=base/'single_replay';repo.mkdir(exist_ok=True)
shutil.copytree('components',repo/'components',dirs_exist_ok=True)
shutil.copy2(S/'components/40_hood.scprt',repo/'hood_blank.scprt')
build=deepcopy(cs)
for x in build:
 if x['command']=='component.insert_design':x['params']['path']='components/'+Path(x['params']['path']).name
def write(file,cc):
 (repo/file).write_text(json.dumps(dict(commands=cc),indent=2))
write('assemble.json',build)
write('hood_badge.json',json.load(open('one_sketch.json'))['commands'])
write('choreography.json',[dict(command='view.save',params=dict(name='Build camera',camera=camera(.7854,.219,7510,691,120))),*[step(i) for i in range(535)]])
def check(cmdline,file):
 ret=sp.run(['solidcraft-cli','run',*cmdline,'--param-check','strict','--results','--json-out',str(base/file)],cwd=repo,capture_output=True)
 if ret.returncode:print(ret.stderr[-450:],Path(file).read_text()[-350:],flush=True);raise RuntimeError
 return json.loads(Path(file).read_text())
badge=check(['hood_badge.json','--in','hood_blank.scprt','--save','components/40_hood.scprt'],'single_badge.log')
print('badge',len(badge),flush=True)
data=check(['assemble.json','--save','kestrel.scasm'],'single_car.log')
assert len(data[-2]['bodies'])==2185
print('complete',len(data),len(data[-2]['bodies']),data[-1]['count'],len(data[-1]['unchecked']),flush=True)
study=check(['choreography.json','--in','kestrel.scasm','--save','kestrel_build.scasm'],'single_staging.log')
print('stages',len(study)-1)
