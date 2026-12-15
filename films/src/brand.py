import os,sys,shutil,json,math,subprocess as sp
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
car=root.parent/'car'
D=car/'gt_motors'
S=car/'gt_seams'
O=root.parent.parent/'outputs/tangency_motors'
logo=[[[116.406,510.769],[116.406,303.529],[494,521.17],[494,957.8],[314.203,854.167],[314.203,624.777]],[[530,521.17],[691.797,427.912],[691.797,655.928],[907.594,531.545],[907.594,740.159],[530,957.8]],[[134.374,272.334],[512,53.364],[691.828,157.015],[476.117,282.846],[673.752,396.761],[512,489.993]],[[547.883,282.66],[709.797,188.211],[709.797,375.985]],[[727.797,593.626],[727.797,407.136],[889.571,500.381]]]
def run(tag,c,src=None,dst=None):
 p=root/(tag+'.json');p.write_text(json.dumps(dict(commands=c)))
 log=root/(tag+'.log')
 r=sp.run(['solidcraft-cli','run',str(p),'--results','--timings','--param-check','strict','--json-out',str(log)]+(['--in',str(src)] if src else [])+(['--save',str(dst)] if dst else []),capture_output=True,encoding='utf8',errors='replace')
 if r.returncode:
  print(r.stderr[:450],str(json.load(open(log)).get('error'))[:470],flush=True);raise ValueError(tag)
 print(tag,'done',flush=True);return json.load(open(log))['results']
def cmd(id,**params):return dict(command=id,params=params)
def badge():
 D.mkdir(exist_ok=True)
 shutil.copytree(S/'components',D/'components',ignore=shutil.ignore_patterns('.*','*.bak'),dirs_exist_ok=True)
 slope=141/582;u=1/math.hypot(1,slope);v=u*slope;offset=1.89
 x=-2055
 plane=dict(origin=[x-v*offset,0,684+(x+2192)*slope+u*offset],x_dir=[0,-1,0],y_dir=[u,0,v])
 c=[];ns=[]
 for i,loop in enumerate(logo):
  n='SolidCraft '+str(i+1);ns.append(n);sk=n+' profile'
  pts=[[(a-512)*.122,(505.58-b)*.122] for a,b in loop]
  ids=['l'+str(j+1) for j in range(len(pts))]
  c.extend([cmd('sketch.create',name=sk,plane=plane,offset=0),cmd('sketch.line',points=pts,closed=True,ids=ids,infer=False,connect=False),cmd('sketch.constraint.fix',entities=ids,fixed=True),cmd('sketch.solve'),cmd('sketch.finish'),cmd('solid.extrude',name=n,body_name=n,operation='new',sketch=sk,distance=1.65)])
 c.extend([cmd('appearance.assign',color='#000000',bodies=ns,pbr=dict(metallic=.12,roughness=.32,dielectric_ior=1.5)),cmd('sheet.flat_pattern',body='Hood',summary=True),cmd('inspect.measure'),cmd('inspect.clearance',pairs=[['Hood',n] for n in ns],clearance=5)])
 path=Path('components/40_hood.scprt')
 r=run('badge',c,S/path,D/path)
 print([a['distance_mm'] for a in r[-1]['near']],len(r[-3]['bends']),flush=True)
 assert len(r[-1]['near'])==5 and all(abs(a['distance_mm']-.09)<.001 for a in r[-1]['near'])
def assy(rig=False):
 name='body_motion' if rig else 'kestrel_gt_seams'
 dest=D/('body_motion.scasm' if rig else 'kestrel_gt_motors.scasm')
 cs=json.load(open(root.parent/'seam_study'/(name+'.json')))['commands']
 for c in cs:
  if c['command']=='component.insert_design':c['params']['path']=str(D/'components'/Path(c['params']['path']).name)
 r=run('a_motion' if rig else 'a_car',cs,None,dest)
 if not rig:print('interference',r[-1]['count'],len(r[-1]['unchecked']),flush=True)
def export():
 r=run('film_export',[cmd('file.export',path=str(root/'car.obj'),chord=.32,overwrite=True)],D/'kestrel_gt_motors.scasm')
 print(len(r[0].get('warnings',[])),flush=True)
if __name__=='__main__':
 for n in sys.argv[1:]:{'badge':badge,'car':assy,'rig':lambda:assy(True),'export':export}[n]()
