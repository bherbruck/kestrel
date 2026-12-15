from extras import *
import traceback
def snapq(q,tag,k,c,w=1920):
 q.shot(extra/f'{tag}_{k:03}.png',c,w,round(w*9/16))
def doc(fn,tag):
 q=SC('make_'+tag,fn)
 q.cmd('view.visual_style',style='shaded')
 return q
def seed():
 run('module_cell',[cmd('timeline.delete',features=list(range(1,9))+list(range(32,311)))],src,F/'module.scprt')
 q=doc(F/'module.scprt','seed')
 try:
  for k in range(23):
   q.cmd('timeline.rollback',position=k+1)
   t=ease(k/22)
   snapq(q,'seed',k,cam(.91-.22*t,.68-.16*t,1120+75*t,-528,-362,185))
 finally:q.close()
def battery():
 q=doc(F/'drop.scasm','pack')
 try:
  for k in range(55):
   s=ease(min(k/12,1))
   q.cmd('explode.show',view=f'Insert {k}')
   c=ms(k)
   c['target']=[-528*(1-s),-362*(1-s),695+(c['target'][2]-695)*s]
   c['distance']=1195+(c['distance']-1195)*s
   snapq(q,'pack',k,c)
  for k in range(23):
   q.cmd('explode.show',view=f'Bolts {k}')
   snapq(q,'lidbolt',k,cam(-.36,.32,875,-484,-564,364),1440)
 finally:q.close()
def doorpanel():
 q=doc(F/'door_skin.scprt','door')
 try:
  for k in range(49):
   s=ease(k/48); t=ease(min(1,max(0,(k-5)/34)))
   params=door_bend(.1+t*(33.590384-.1))['params']
   r=q.cmd('timeline.redefine',**params)
   assert not r['rolled_back'],r
   yaw=1.33-.83*ease(max(0,(k-26)/22))
   snapq(q,'door',k,cam(yaw,.24-.09*s,2270+345*s,-210,-1010,571))
 finally:q.close()
def hardware_frames(i):
 file,ns,v,d,center,dist,o=hardware[i]
 q=doc(F/f'hardware_{i}.scasm',f'attach_{i}')
 try:
  for k in range(19):
   scale=1-ease(k/18)
   if k==18:q.cmd('explode.show')
   else:
    q.cmd('explode.create',name=f'Fit {k}',moves=[dict(occurrence=n,translate=[x*d*scale for x in v])for n in ns])
    q.cmd('explode.show',view=f'Fit {k}')
   c=view(i)
   if i==1:c=cam(.95,.22,503,-869,-401,220)
   if i==3:c=cam(-.61,.28,402,-1625,-473,728)
   if i==0:c=cam(.9,-.45,349,-442,-622,82)
   snapq(q,'hardware'+str(i),k,c,1344)
 finally:q.close()
def runone(j):
 try:
  if j==5:seed()
  elif j==6:battery()
  elif j==7:doorpanel()
  else:hardware_frames(j)
  print('rendered',j,flush=True)
 except Exception:traceback.print_exc()
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(runone,[7,5,6,0,1,2,3,4]))
