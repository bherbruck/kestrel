from travel import *
from detail_capture import init,close
import math
def ease(t):return t*t*(3-2*t)
def covers(test=False):
 for n,startpos,nms,height,count in [('02',286,['Pack lid'],970,32),('04',71,['Inverter cover'],273,23)]:
  q=SC('cover_session',None);active,prev=init(q,n)
  try:
   q.cmd('browser.visibility',folder='origin',visible=False)
   q.cmd('timeline.rollback',position=startpos)
   print(n,'lid',flush=True)
   old=0
   for i in ([0,count//2,count] if test else range(count+1)):
    t=ease(i/count)
    h=height*t
    if i:
     r=q.cmd('solid.move',bodies=nms,translate=[0,0,h-old]);old=h
     if i==count:print(str(r)[:135],flush=True)
    c=camera(.81,.70-.29*t,3460+1380*t,136+404*t,0) if n=='02' else camera(.86,.40-.12*t,1560+500*t,382+118*t,-68)
    q.cmd('view.apply',camera=c)
    take(q,folder/f'f_{int(n)*1000+i:04}.png')
  finally:close(q,active,prev);q.close()
def proof():
 q,prev,active=start()
 try:
  hide(q,True)
  for j,(view,study,ks) in enumerate([(cam(1.45,.245,3480,-1120,0,444),'Turn and compress',[0,24,36,72]),(cam(.80,.24,1500,-1200,-623,411),'Cross articulation',[0,20,60])]):
   if j==1:q.cmd('browser.visibility',visible=False,items=[b for k in parts if k.endswith(' wheel') for b in parts[k]])
   q.cmd('view.apply',camera=view)
   for s in ks:
    q.cmd('motion.play',study=study,step=s,preview=True)
    take(q,folder/f'f_{300+j*100+s:04}.png')
 finally:finish(q,prev,active)
if __name__=='__main__':
 if 'proof' in sys.argv:proof()
 covers('proof' in sys.argv)
