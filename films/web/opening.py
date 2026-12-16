import os,sys
from pathlib import Path
wd=Path.cwd()
os.chdir('../motor_film/sc_build')
source=Path('tube_gallery.py').read_text()
exec(source.split("folder=Path(")[0].replace("(.022,.32,.73)","(.78,.99,.014)").replace('(.135,.46,1)','(.47,.75,1)').replace('(.54,.75,1)','(.7,.85,1)').replace('(.014,.019,.033)','(.018,.024,.033)'))
rr.resolution_x=1856;rr.resolution_y=1024
cc.samples=16
for i,f in enumerate([120,240,393,535]+list(range(542,590,2))):
 setup(f)
 for name,o in obs.items():
  if f<535:
   o.hide_render=next(e for _,e,n,_,_ in groups if name in n)>f or (f==393 and name=='Interior')
   o.location=(0,0,0)
  if name in ('FL door','FR door','RL door','RR door') and i==4:o.hide_render=False
 focal=Vector((.17,0,1.03))
 cam.location=focal+Vector((-.58,-.82,.46)).normalized()*8.89
 cam.data.lens=41.9
 aim(cam,focal)
 rr.filepath=str(wd/f'layer_{i}.png');b.ops.render.render(write_still=True)
