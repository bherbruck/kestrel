from pack_screw import *
from travel import cam
import math
Q=U/'carrier_fix';Q.mkdir(exist_ok=True)
QC=Q/'components'
if not QC.exists():shutil.copytree(PC,QC)
lamp='14_lighting.scprt'
rear=QC/lamp
carrier=QC/'06_upright.scprt'
def badge():
 recipe=json.load(open('one_sketch.json'))['commands']
 fac=math.hypot(319,9)
 h=715.75; x=2567.985691419063+(h-512.0007868325824)*9/319+.09*fac/319
 recipe[0]['params'].update(name='Rear emblem',plane=dict(origin=[x,0,h],x_dir=[0,1,0],y_dir=[9/fac,0,319/fac]))
 for a in recipe[1:6]:
  t=a['params'];t['points']=[[.69*x,.69*y]for x,y in t['points']]
 recipe[-1]['params'].update(name='Tail emblem',body_name='Rear badge',sketch='Rear emblem',distance=1.65)
 bodies=['Rear badge']+['Rear badge ('+str(i)+')'for i in range(2,6)]
 recipe.extend([cmd('appearance.assign',bodies=bodies,color='#000000',pbr=dict(metallic=.23,roughness=.28,dielectric_ior=1.5)),cmd('inspect.measure'),cmd('inspect.interference'),cmd('inspect.clearance',pairs=[[b,'Rear closure']for b in bodies],clearance=1)])
 r=run('tail_build',recipe,PC/lamp,rear)
 print(r[-3]['bodies'][-1]['name'],r[-2]['count'],[round(v['distance_mm'],4)for v in r[-1]['near']])
 assert len(r[-1]['near'])==5 and all(abs(v['distance_mm']-.09)<.001 for v in r[-1]['near'])
if __name__=='__main__':badge()
