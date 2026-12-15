from native import *
from math import *
import shutil,copy
U=base/'tubular';U.mkdir(exist_ok=True)
C=U/'components'
if not C.exists():shutil.copytree(D/'components',C,ignore=shutil.ignore_patterns('*.bak','.*'))
K=(base/'../../knuckle_study').resolve()
def run(tag,cmds,source=None,save=None):
 fn=U/(tag+'.json');log=U/(tag+'.log')
 fn.write_text(json.dumps(dict(commands=cmds)))
 argv=['solidcraft-cli','run',str(fn),'--results','--param-check','strict','--json-out',str(log)]
 if source:argv+=['--in',str(source)]
 if save:argv+=['--save',str(save)]
 r=sp.run(argv,capture_output=True,encoding='utf8',errors='replace')
 if r.returncode:
  print(tag,r.stderr[-440:])
  if log.exists():
   j=json.loads(log.read_text());print(str(j.get('error'))[:400]);print(str(j.get('results',[])[-1:])[:290])
  raise RuntimeError(tag)
 a=json.loads(log.read_text());return a['results'] if isinstance(a,dict) else a
def cmd(n,**kw):return dict(command=n,params=kw)
def arm(t,s):
 tag='33_wish_'+t.lower()+'_'+('l' if s==1 else 'r')
 src=json.loads((K/(tag+'.json')).read_text())['commands']
 z=450 if t=='Upper' else 210
 ops=[]
 def do(op,**kw):ops.append(cmd(op,**kw))
 def cyl(n,p,axis,r,l,b=None):
  do('solid.cylinder',name=n,base=p,axis=axis,radius=r,height=l,**(dict(operation='cut',targets=[b]) if b else dict(operation='new',body_name=n)))
 def cope(n,tool):
  do('solid.combine',name=n+' cope '+tool,target=n,tools=[tool],operation='cut',keep_tools=True)
 def colour(ns,cl,met=.74):
  do('appearance.assign',bodies=ns,color=cl,pbr=dict(metallic=met,roughness=.33,dielectric_ior=1.5))
 lead=t+' swept tube';trail=t+' straight tube';boss=t+' ball housing';cross=t+' damper bridge'
 x=[1,0,0];up=[0,0,1]
 barrels=[t+' pivot '+v for v in ('A','B')];inserts=[]
 for i,xx in enumerate([135,-210]):
  cyl(barrels[i],[xx,468,z],x,22,75)
 cyl(boss,[0,732,z-16],up,29,32)
 # Bend tangent to the two straight lands. Spring axis x = +/-82, y = 570.
 rr=86;begin=atan2(-102,95)+acos(rr/hypot(95,102));end=atan2(162,-82)-acos(rr/hypot(82,162))
 def point(a):return [s*(82+rr*cos(a)),570+rr*sin(a)]
 sketch=t+' bend path'
 do('sketch.create',plane='XY',offset=z,name=sketch)
 do('sketch.line',points=[[177*s,468],point(begin)],ids=['l1'],infer=False)
 do('sketch.arc.center_point',center=[s*82,570],start='l1.end',sweep=s*degrees(end-begin))
 do('sketch.line',points=['a1.end',[0,732]],ids=['l2'],infer=False)
 do('sketch.constraint.fix',entities=['l1','a1','l2'],fixed=True)
 do('sketch.solve');do('sketch.finish')
 def pipe(bore=False):
  do('solid.pipe',name=lead+(' bore' if bore else ''),path_sketch=sketch,path=['l1','a1','l2'],diameter=24 if bore else 30,**(dict(operation='cut',targets=[lead]) if bore else dict(operation='new',body_name=lead)))
 pipe()
 def straight(bore=False):cyl(trail+(' bore' if bore else ''),[-184*s,468,z],[184*s,264,0],12 if bore else 15,hypot(184,264),trail if bore else None)
 straight()
 if z==210:
  cyl(cross,[-111*s,570,z],[s,0,0],14,278)
  for b in (lead,trail):cope(cross,b)
  for op in copy.deepcopy(src[8:15]):
   p=op['params'];n=p['name']
   if op['command']=='solid.box':
    p.update(width=26,height=56);p['center'][2]=242
   elif op['command']=='solid.fillet':
    xx=p['edges'][0][0];p.update(edges=[[xx,557,270],[xx,583,270]],radius=12)
   ops.append(op)
   if n.endswith('bore'):cope(n[:-5],cross)
  cyl(cross+' bore',[-120*s,570,z],[s,0,0],11,300,cross)
  colour([cross],'#8798af')
 pipe(True);straight(True)
 for n,side in [(lead,s),(trail,-s)]:
  cope(n,barrels[0 if side==1 else 1]);cope(n,boss)
 for i,xx in enumerate([135,-210]):
  b=barrels[i];r=b+' liner';inserts.append(r)
  cyl(b+' bore',[xx-1,468,z],x,14,77,b)
  cyl(r,[xx,468,z],x,14,75)
  cyl(r+' bore',[xx-1,468,z],x,8.2,77,r)
 cyl(boss+' bore',[0,732,z-19],up,16,38,boss)
 colour(barrels+[boss],'#516378');colour(inserts,'#cc9650')
 colour([lead,trail],'#95abc0')
 for op in src[15 if z==210 else 9:]:
  if 'forging' not in str(op):ops.append(op)
 r=run(tag,ops,save=C/(tag+'.scprt'))
 print(tag,'closed',all(b['closed'] for b in r[-2]['bodies']),'bodies',len(r[-2]['bodies']),'clash',r[-1]['count'],str(r[-1]['interferences'])[:220],flush=True)
 return tag
if __name__=='__main__':
 for t in ['Upper','Lower']:
  for s in [1,-1]:arm(t,s)
