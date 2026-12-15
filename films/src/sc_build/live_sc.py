from native import *
from PIL import Image
def snap(q,name):
 r=q.tool('screenshot',source='window')
 for x in r:
  if 'data' in x:
   Path(name+'.png').write_bytes(base64.b64decode(x['data']))
   a=Image.open(name+'.png')
   print(a.size)
   a.thumbnail((1000,600));a.save(name+'_small.png')
if __name__=='__main__':
 q=SC('live',None)
 print(str(q.cmd('document.list'))[:300])
 print(str(q.cmd('doc.open',path=str(car),new_tab=True))[:200])
 for cmd,args in [('view.grid',dict(on=False)),('view.visual_style',dict(style='shaded')),('view.apply',dict(camera=camera(pitch=.20,distance=7450))),('view.ground_shadow',dict(mode='projected'))]:
  print(str(q.cmd(cmd,**args))[:130])
 time.sleep(.65)
 snap(q,'live')
 q.close()
