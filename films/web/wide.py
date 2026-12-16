import os,sys,math
from pathlib import Path
wd=Path.cwd()
os.chdir('../motor_film')
night=Path('night.py').read_text()
exec(night.split('cool=(.31')[0].replace('(.32,.37,.46),.84,.251','(.31,.344,.388),.865,.26').replace('(.92,.27,.02)','(.85,1,.008)').replace('(.49,.83,1),.05,.17,14','(.68,.88,1),.05,.17,28'))
os.chdir(wd)
cc.samples=12 if test else 72
cc.sample_clamp_indirect=8
rr.resolution_x=2880;rr.resolution_y=1536;rr.resolution_percentage=50 if test else 100
rr.use_motion_blur=False
sc.view_settings.exposure=-.90
sc.view_settings.look='AgX - Medium High Contrast'
cam=obj('cam',b.data.cameras.new('hero'));sc.camera=cam;cam.data.clip_end=1800
cam.data.lens=48
def place(yaw,d,z,h,x):
 global right,far
 right=Vector((math.cos(yaw),-math.sin(yaw),0));far=Vector((math.sin(yaw),math.cos(yaw),0))
 at=Vector((.11,0,h))
 cam.location=at-far*d;cam.location.z=z;aim(cam,at);cam.data.shift_x=x
place(.944,10.38,1.22,.91,-.16)
bg.inputs[0].default_value=(.13,.17,.22,1);bg.inputs[1].default_value=.34
def box(loc,target,amount,color,w,h):
 f=light(loc,target,amount*.45,color,w,h);f.visible_glossy=True;f.data.spread=math.radians(122);return f
box((-.4,.8,5.2),(.3,0,.63),540,(.94,.97,1),6,.91)
box((-.4,-5,3.9),(.1,0,1),120,(.65,.82,1),6.8,.4)
box((3.4,4,2.4),(0,0,.73),240,(.85,.94,1),6.9,1.0)
box((3.8,-1.2,2.7),(.1,0,.9),80,(.84,.92,1),3,.22)
box((-5.1,1.9,2.5),(-.6,0,.57),620,(.66,.8,1),4.3,1.7)
box((1.6,-5,.41),(.3,0,.35),39,(.7,.76,.88),4.8,.22)
for s in (-1,1):
 light((-2.24,s*.71,.61),(-6.4,s*.94,.02),200,(.57,.76,1),.08,None,car,'SPOT')
 light((2.65,s*.68,.8),(3.4,s*.9,.04),22,(1,.002,.01),.62,.08,car)
exec(night[night.index("road=mat("):night.index('# Downtown')].replace('500,-15','500,-200').replace('500,15','500,200').replace('.0045','.0062').replace('.073,.073,.073','.188,.188,.188').replace('.38,.38,.38','.5,.5,.5'))
# Atmospheric backdrop: layered ridges cut into a luminous sky
def ribbon(n,dist,height,cols,span=1.65):
 vv=[];ff=[]
 for j,(arr,c) in enumerate(zip(height,cols)):
  for i,(xx,zz) in enumerate(zip(np.linspace(-span,span,len(arr)),arr)):
   pt=far*dist+right*float(xx*dist)+Vector((0,0,float(zz*dist)))
   vv.append(tuple(pt));k=len(vv)-1
   if j and i:ff.append((k-1-len(arr),k-1,k,k-len(arr)))
 ob=mesh(n,vv,ff)
 col=ob.data.color_attributes.new(name='Light',type='FLOAT_COLOR',domain='POINT')
 col.data.foreach_set('color',np.concatenate(cols).astype('f').ravel())
 s=b.data.materials.new(n);s.use_nodes=True;t=s.node_tree
 a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Light'
 e=t.nodes.new('ShaderNodeEmission');t.links.new(a.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],t.nodes.get('Material Output').inputs[0]);s.cycles.emission_sampling='NONE'
 ob.data.materials.append(s)
def rgba(x):return np.column_stack([x,np.ones(len(x))])
sky=[];cols=[]
xx=np.linspace(-1.65,1.65,601)
for h in [-.1,0,*np.linspace(.005,.4,64),2.0]:
 sky.append(xx*0+h)
 lum=(np.exp(-np.maximum(h,0)*13)*(.34+2.24*np.exp(-((xx-.135)/.24)**2)))
 cols.append(rgba(lum[:,None]*np.array([.53,.695,.89])+.05*np.array([.21,.38,.58])))
ribbon('winter',600,sky,cols)
rng=np.random.default_rng(47)
xx=np.linspace(-1.65,1.65,8001)
def ridge(seed):
 v=xx*0
 for j in range(12):
  size=int(26*1.87**j)
  v+=np.interp(xx,np.linspace(-1.65,1.65,size),rng.normal(size=size))*.009*.63**j
 return v
for i in range(2):
 dist=365-52*i
 profile=(.068-.011*i+ridge(i)+.016*np.cos(19*xx+1.32*i))*(1-.67*np.exp(-((xx-.085)/.145)**2))
 profile=np.maximum(profile,.004)
 lum=(.12+.88*(1-i/5)**2)*(.36+1.3*np.exp(-((xx-.135)/.26)**2))
 vals=lum[:,None]*np.array([.41,.55,.75]);fog=(.28+.21*i)*vals
 ribbon('ridge',dist,[xx*0-.1,xx*0+.001,profile],[rgba(vals),rgba(vals+fog),rgba(vals*.65)])
exec(Path('terrain.py').read_text())
exec(Path('light.py').read_text())
for k in A:
 if k in ['test','big']:continue
 if k=='side':place(.04,12.42,1.14,.93,-.139)
 if k=='back':place(-.875,11.12,1.28,.96,-.108)
 terrain.rotation_euler[2]=.944-{'side':.04,'back':-.875}.get(k,.944)
 rr.filepath=str(wd/(k+('_test' if test else '')+'.png'));b.ops.render.render(write_still=True)

rr.resolution_x=1440;rr.resolution_y=1920
for name,yaw,d,shift in [('front',.944,10.38,-.021),('back',-.875,11.12,.073),('side',.04,12.42,.018)]:
 place(yaw,d,1.34,1.0,shift)
 cam.data.lens=56
 terrain.rotation_euler[2]=.944-yaw
 rr.filepath=str(wd/(name+'_portrait.png'));b.ops.render.render(write_still=True)
