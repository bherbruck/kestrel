from weld_views import *
from sequence import lookup
labels=['Passenger cell','Front pillar boxes','Rockers']
def make():
 ops=[cmd('component.insert_design',name=n,path=str(C/(k+'.scprt'))) for n,k in zip(labels,['19_passenger_cell','22_pillar_boxes','24_rockers'])]
 ops.extend(cmd('component.break_link',component=n) for n in labels)
 for i in (0,1):
  r=run('trim_weld'+str(i),ops+([*joints[2:],cmd('weld.status')] if i else []),save=U/f'pillars_{i}.scasm')
  if i: print(str(r[-1])[:450],flush=True)
def snaps():
 for num in (0,1):
  q,p,a=startdoc(U/f'pillars_{num}.scasm')
  try:
   q.cmd('view.ground_shadow',mode='off')
   q.cmd('browser.visibility',folder='origin',visible=False)
   allnames=[b for n in labels for b in parts[n]]
   for i in [2,3,5,6]:
    center,dist,views=select[i]
    bs=[v['body'] for v in joints[i]['params']['picks']['line']]
    q.cmd('browser.visibility',items=[b for b in allnames if b not in bs],visible=False)
    q.cmd('browser.visibility',items=bs,visible=True)
    for k,(yaw,pitch) in enumerate(views):
     q.cmd('view.apply',camera=cam(yaw,pitch,dist*1.31,*center))
     time.sleep(.235)
     take(q,pics/f'f_{2000+100*i+10*num+k:04}.png')
  finally:finish(q,p,a)
if __name__=='__main__':
 if 'build' in sys.argv:make()
 if 'snap' in sys.argv:snaps()
