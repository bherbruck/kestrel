from pathlib import Path
import time,os,json,sys,subprocess as sp,base64
base=Path.cwd()
sys.path.insert(0,str(base.parent))
from brand import D,O
car=D/'kestrel_gt_motors.scasm'
cs=json.loads(Path('../a_car.json').read_text())['commands']
names=[c['params']['name'] for c in cs if c['command'] in ['component.insert_design','component.create']]
def camera(yaw=.785,pitch=.41,distance=7650,z=658,x=120):
 return dict(yaw=yaw,pitch=pitch,distance=distance,target=[x,0,z],fov=.50)
class SC:
 def __init__(self,tag='worker',path=car):
  self.seq=0
  self.p=sp.Popen(['solidcraft-cli','mcp',*(['--headless','--in',str(path)] if path else ['--connect','127.0.0.1:27878']),'--allow-path',str(base),'--allow-path',str(D)],stdin=sp.PIPE,stdout=sp.PIPE,stderr=open(tag+'.err','w'))
  a=self.rpc('initialize',dict(protocolVersion='2025-03-26',capabilities={},clientInfo=dict(name='kestrel',version='1')))
  self.p.stdin.write(b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
 def rpc(self,method,params):
  self.seq+=1
  self.p.stdin.write((json.dumps(dict(jsonrpc='2.0',id=self.seq,method=method,params=params))+'\n').encode());self.p.stdin.flush()
  while 1:
   line=self.p.stdout.readline()
   if not line:raise RuntimeError(self.p.poll())
   r=json.loads(line)
   if 'id' in r:break
  if 'error' in r:raise RuntimeError(str(r['error'])[:470])
  return r['result']
 def tool(self,name,**args):
  r=self.rpc('tools/call',dict(name=name,arguments=args))
  if r.get('isError'):raise RuntimeError(str(r)[:460])
  return r['content']
 def cmd(self,id,**params):
  a=self.tool('call_command',id=id,params=params)
  return json.loads(a[0]['text'])
 def shot(self,file,cam=None,w=960,h=540):
  blocks=self.tool('screenshot',source='model',width=w,height=h,grid=False,axes=False,camera=cam or camera())
  for b in blocks:
   if 'data' in b:
    Path(file).write_bytes(base64.b64decode(b['data']));return
  raise ValueError(str(blocks)[:220])
 def close(self):self.p.stdin.close();self.p.wait(timeout=10)
if __name__=='__main__':
 t=time.time()
 def lap(tag):
  global t
  print(tag,round(time.time()-t,3),flush=True);t=time.time()
 q=SC();lap('open')
 for j in range(4):
  m=[dict(occurrence=k,translate=[0,0,9500 if k not in ['Chassis','Front cradle','Rear cradle','Traction Pack'] else (j*250 if k=='Traction Pack' else 0)]) for k in names]
  a=q.cmd('explode.create',name='test',moves=m);lap('create')
  b=q.cmd('explode.show',view='test');lap('show')
  q.shot(f'native{j}.png',w=1600,h=900);lap('image')
  q.cmd('explode.show');q.cmd('explode.delete',view='test');lap('delete')
 q.shot('native4.png');q.close()
