from module_prep import *
from pathlib import Path
import shutil
P=U/'pack_fix';P.mkdir(exist_ok=True)
PC=P/'components';PC.mkdir(exist_ok=True)
pack=PC/src.name
top=287.5
fix=[(f['name'],f['base'][0],574.5*(-1 if f['base'][1]<0 else 1)) for f in features(src)[286:]]
def bolt(n,x,y):
 return [
 cmd('solid.cylinder',name=n,body_name=n,base=[x,y,287.5],radius=4.25,height=5,operation='new'),
 cmd('solid.cylinder',name='M5 x 20 shank',base=[x,y,267.5],radius=2.5,height=20,operation='join',targets=[n]),
 cmd('solid.chamfer',body=n,edges=[[x+2.5,y,267.5]],distance=.45,name='Lead chamfer'),
 cmd('solid.chamfer',body=n,edges=[[x+4.25,y,292.5]],distance=.35,name='Head chamfer'),
 cmd('sketch.create',name='Socket',plane='XY',offset=290),
 cmd('sketch.polygon.circumscribed',center=[x,y],sides=6,radius=2),
 cmd('sketch.finish'),cmd('solid.extrude',sketch='Socket',profiles='all',operation='cut',targets=[n],distance=3,name='4 mm hex socket')]
def screwset():
 n,x,y=fix[0]
 return bolt(n,x,y)+[cmd('solid.pattern.rectangular',bodies=[n],dir1=[1,0,0],count1=12,spacing1=125,dir2=[0,1,0],count2=2,spacing2=1149)]
def tap(fs,inside):
 return cmd('solid.thread',faces=[dict(body=('Flange '+str(-1 if y<0 else 1) if inside else n),point=[x+2.5,y,276 if inside else 279])for n,x,y in fs],designation='M5x0.8',modeled=False,name='M5 tapped lands' if inside else 'M5 lid screws',**{'class':'6H' if inside else '6g'})
if __name__=='__main__' and 'trial' in sys.argv:
 r=run('sc_try',screwset()+[cmd('inspect.measure')],save=P/'trial.scprt')
 print([(a['name'],a['bbox']['min'][:2])for a in r[-1]['bodies'][:3]])
