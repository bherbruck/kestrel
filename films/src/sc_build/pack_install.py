from pack_screw import *
from hood_path import curve
from travel import cam
seat=P/'install.scasm'
def move(k):
 ns=['Pack lid']+[b[0] for b in fix]
 def rise(i):
  if i==0:return 850*(1-curve(k/22))
  if k<=22:return 3800
  j=(i-1)%12
  return 36*(1-curve((k-25-(j%4)*3)/21))
 return [dict(occurrence=n,translate=[0,0,rise(i)])for i,n in enumerate(ns)if rise(i)]
def make():
 ops=[cmd('component.from_bodies',bodies=['Pack lid']+[b[0]for b in fix])]
 for k in range(60):
  if move(k):ops.append(cmd('explode.create',name='Install '+str(k),moves=move(k)))
 res=run('install_m5',ops+[cmd('inspect.measure')],pack,seat)
 print(len(res[-1]['bodies']),flush=True)
def camera_at(k):
 if k<23:
  s=curve(k/22)
  return cam(.81,.7-.14*s,3460+340*(1-s),0,0,136+431*(1-s))
 t=curve((k-23)/36)
 return cam(.82-.56*t,.32+.30*t,252-90*t,-565,-574.5,308-23*t)
def test():
 q=SC('bolt_try',seat)
 try:
  for k in [10,22,23,35,44,57]:
   q.cmd('explode.show',**(dict(view='Install '+str(k)) if move(k)else {}))
   q.shot(P/f'f_{k:04}.png',camera_at(k),768,432)
 finally:q.close()
if __name__=='__main__':make();test()
