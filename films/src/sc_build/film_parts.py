from detail_capture import *
seq={
'02':[1,2,3,4,6,8,10,11,13,15,17,19,21,24,27,30,32,33]+[33+23*j+t for j in range(11) for t in (1,5,10,15,20,23)]+[286,292,298,304,310],
'04':list(range(1,25))+list(range(26,49,2))+list(range(49,73))+list(range(73,100,2))+list(range(100,116)),
'06':list(range(1,23))+list(range(23,100,2))+list(range(100,130)),
'05':list(range(1,42)),
'15':list(range(1,32))+list(range(32,141,3))+list(range(141,161,2))+list(range(161,201,6))+[201,204,208]}
views={
'02':[(.62,.59,4660,216,0),(.81,.70,3460,136,0)],
'04':[(1.12,.24,1320,365,-68),(.86,.40,1560,382,-68)],
'05':[(-2.20,.31,2240,0,0),(-2.79,.17,1790,0,0)],
'06':[(-2.28,.28,810,0,-5),(-2.78,.22,692,0,20)],
'15':[(.63,.48,5700,358,820),(.99,.32,4960,510,820)]}
def take(n,test=False):
 path=L/('review' if test else 'build');path.mkdir(exist_ok=True)
 sc=SC('parts_session',None)
 active,origin=init(sc,n)
 try:
  sc.cmd('browser.visibility',folder='origin',visible=False)
  st=time.time()
  for j,i in enumerate(seq[n]):
   if test and j not in (0,len(seq[n])//3,len(seq[n])*2//3,len(seq[n])-1):continue
   t=j/(len(seq[n])-1)
   u=t*t*(3-2*t);v=1-(1-t)**4
   cam=[a+(b-a)*(v if k==2 else u) for k,(a,b) in enumerate(zip(*views[n]))]
   if n=='04':cam[2]=1560-540*max(0,1-j/20)**2
   frame(sc,n,i,cam,path)
  print(n,round(time.time()-st,1),flush=True)
 finally:close(sc,active,origin);sc.close()
if __name__=='__main__':
 for n in sys.argv[2:] or seq:take(n,sys.argv[1]=='test')
