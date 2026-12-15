from recapture import startdoc,take,finish,cam
from frame_weld import *
from sequence import parts
pics=F/'joints';pics.mkdir(exist_ok=True)
select={
 0:([-764,-588,142],172,[(3.36,-.64),(2.91,-.43),(3.14,-.85)]),
 2:([426,-755,270],138,[(-.87,.52),(-2.19,.41),(-1.61,.30)]),
 3:([-1147,-755,862],140,[(1.33,.45),(1.93,.48),(1.57,.48)]),
 4:([146,-430,1290],147,[(2.14,.19),(2.28,.5),(2.59,-.18)]),
 5:([-754,-755,270],142,[(1.95,.51),(1.09,.36),(1.57,.35)]),
 6:([310,-608,1290],135,[(-.37,.14),(-.84,.04),(-.68,.52)])}
def takeviews(passnum):
 q,p,a=startdoc(U/('weld_trials.scasm' if passnum else 'for_commit.scasm'))
 try:
  q.cmd('browser.visibility',folder='joints',visible=False)
  q.cmd('view.ground_shadow',mode='off')
  q.cmd('browser.visibility',folder='bodies',visible=False)
  for i,(center,dist,views) in select.items():
   assert q.cmd('document.list')['active_document_id']==a
   bs=[v['body'] for v in joints[i]['params']['picks']['line']]
   q.cmd('browser.visibility',items=bs,visible=True)
   for j in [passnum]:
    if False: print(i,str(q.cmd('weld.create',**joints[i]['params']))[:80],flush=True)
    for k,(yaw,pitch) in enumerate(views):
     q.cmd('view.apply',camera=cam(yaw,pitch,dist,*center))
     take(q,pics/f'f_{100*i+10*j+k:04}.png')
   q.cmd('browser.visibility',items=bs,visible=False)
 finally:finish(q,p,a)
if __name__=='__main__':takeviews(0);takeviews(1)
