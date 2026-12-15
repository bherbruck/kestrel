from frame_weld import *
from sequence import parts
import zipfile
src=C/'02_traction_pack.scprt'
door=C/'18_fl_door.scprt'
features=lambda p:json.loads(zipfile.ZipFile(p).read('document.json'))['features']
m01=[t['name'] for t in features(src)[8:31]]
lid=[t['name'] for t in features(src)[286:]]
fold=features(door)[2]
def door_bend(v):
 return cmd('timeline.redefine',feature=fold['id'],command='sheet.fold',params=dict(body='FL door',points=[fold['a'],fold['b']],angle=str(v)+' deg',flip=True,stays='right',position='centerline',name='FL door belt'))
def prep():
 r=run('doorbase',[cmd('timeline.delete',features=[t['id'] for t in features(door)[3:]]),door_bend(2),cmd('inspect.measure')],door,F/'door_skin.scprt')
 print('door',str(r[1])[:205],len(r[-1]['bodies']),flush=True)
 ops=[cmd('timeline.delete',features=list(range(32,285))),cmd('component.create',name='Module',activate=False),cmd('component.move_bodies',component='Module',bodies=m01),cmd('solid.pattern.rectangular',components=['Module'],dir1=[1,0,0],count1=4,spacing1=352,dir2=[0,1,0],count2=3,spacing2=362),cmd('component.from_bodies',bodies=['Pack lid']+lid),cmd('component.list'),cmd('inspect.measure')]
 r=run('modules',ops,src,F/'modules.scasm')
 print('pattern',str(r[3])[:160],str(r[-2])[:175],len(r[-1]['bodies']))
if __name__=='__main__':prep()
