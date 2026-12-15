import bpy as b,numpy as np,math,sys,random,os,time
from mathutils import Vector,Matrix
from pathlib import Path
from math import sin,cos,pi
A=sys.argv[sys.argv.index('--')+1:]
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
test='test' in A
sc.render.engine='CYCLES';cc=sc.cycles;rr=sc.render
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.get_devices()
for d in prefs.devices:d.use=d.type=='OPTIX'
cc.device='GPU';cc.samples=16 if test else 12;cc.use_denoising=True;cc.denoiser='OPENIMAGEDENOISE';cc.denoising_use_gpu=True;cc.denoising_input_passes='RGB_ALBEDO_NORMAL'
cc.use_adaptive_sampling=False
cc.max_bounces=3;cc.glossy_bounces=2;cc.diffuse_bounces=1;cc.transmission_bounces=1;cc.transparent_max_bounces=2;cc.sample_clamp_indirect=4
rr.use_persistent_data=True
rr.resolution_x=1920;rr.resolution_y=816;rr.resolution_percentage=100 if "big" in A else 50 if test else 100
rr.fps=24;rr.image_settings.file_format='PNG';rr.image_settings.color_mode='RGB';rr.image_settings.compression=5
rr.film_transparent=False;rr.use_motion_blur=True;rr.motion_blur_shutter=.42
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.world=b.data.worlds.new('Night');sc.world.use_nodes=True
bg=sc.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.054,.106,.201,1);bg.inputs[1].default_value=.62
sc.view_settings.exposure=-.52
random.seed(84);u=random.uniform;pick=random.choice
def obj(n,data=None):
 o=b.data.objects.new(n,data);sc.collection.objects.link(o);return o
def mesh(name,v,f,m=None):
 me=b.data.meshes.new(name)
 me.from_pydata(v,[],f);me.update()
 ob=obj(name,me)
 if m:ob.data.materials.append(m)
 return ob
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
mats={}
def mat(n,c,metal=0,rough=.4,power=0,haze=False):
 m=b.data.materials.new(n);m.use_nodes=True;mats[n]=m
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough
 if power:
  bs.inputs['Emission Color'].default_value=(*c,1);bs.inputs['Emission Strength'].default_value=power
  m.cycles.emission_sampling='NONE'
 if haze:
  geo=nt.nodes.new('ShaderNodeCameraData')
  mp=nt.nodes.new('ShaderNodeMapRange');mp.inputs[1].default_value=6;mp.inputs[2].default_value=169;mp.inputs[3].default_value=0;mp.inputs[4].default_value=.96
  fog=nt.nodes.new('ShaderNodeEmission');fog.inputs[0].default_value=(.032,.063,.13,1)
  mix=nt.nodes.new('ShaderNodeMixShader');ln=nt.links.new
  ln(geo.outputs[1],mp.inputs[0]);ln(mp.outputs[0],mix.inputs[0]);ln(bs.outputs[0],mix.inputs[1]);ln(fog.outputs[0],mix.inputs[2]);ln(mix.outputs[0],nt.nodes.get('Material Output').inputs[0])
 return m
mat('paint',(.32,.37,.46),.84,.251)
mat('badge',(.001,.001,.001),.12,.41)
mat('disc',(.17,.157,.163),.68,.36)
mat('silver',(.44,.48,.5),.89,.18)
mat('gold',(.92,.27,.02),.4,.33)
mat('tire',(.012,.014,.018),.05,.54)
mat('trim',(.011,.013,.021),.23,.36)
mat('glass',(.003,.007,.014),.44,.126)
mat('gloss',(.01,.013,.019),.53,.19)
mat('head',(.49,.83,1),.05,.17,14)
mat('tail',(1,.005,.015),.11,.16,9)
car=obj('Kestrel')
wheels=[]
npz=np.load('car.npz')
for k in npz:
 if not k.endswith('_v'):continue
 name=k[:-2];cat=name[:-1];w=int(name[-1]);v=npz[k];f=npz[name+'_f']
 pivot=np.zeros(3)
 if w:
  pivot=np.array([-1.2 if w<3 else 1.6,-.845 if w%2 else .845,.33]);v=v-pivot
 ob=mesh(name,v.tolist(),f.tolist(),mats[cat]);ob.parent=car;ob.location=pivot
 if w:wheels.append(ob)
 if w or cat in ['paint','badge','gloss']:
  ob.data.set_sharp_from_angle(angle=math.radians(28));ob.data.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
 if cat=='badge':
  mod=ob.modifiers.new('satin radius','BEVEL');mod.width=.00022;mod.segments=3;mod.limit_method='ANGLE'
print('CAR',len(wheels),flush=True)
def light(loc,target,energy,color,w,h=None,parent=None,kind='AREA'):
 l=b.data.lights.new('source',kind);o=obj('source',l);o.location=loc;aim(o,target);l.energy=energy;l.color=color
 if kind=='AREA':l.shape='RECTANGLE';l.size=w;l.size_y=h or w
 else:l.shadow_soft_size=w;l.spot_size=1.08;l.spot_blend=.8
 if parent:o.parent=parent
 return o
cool=(.31,.63,1);pink=(1,.032,.225);hot=(1,.32,.087);ice=(.58,.84,1)
light((0,3.6,5),(0,0,.6),410,cool,6.1,1.5,car)
light((-1,-4,3.7),(0,0,.9),390,(.69,.84,1),5.4,1.1,car)
light((2,4,1.8),(.1,0,.7),300,pink,4,.6,car)
light((-4.9,.9,2),(-1,0,.75),145,ice,2.5,.45,car)
light((3.9,-1.4,3.7),(1,0,.8),160,hot,3,.45,car)
for s in (-1,1):
 light((-2.24,s*.71,.61),(-6.4,s*.94,0),245,ice,.08,None,car,'SPOT')
 light((2.65,s*.68,.8),(3.4,s*.9,.04),39,(1,.002,.01),.62,.08,car)
# road
road=mat('rain',(.019,.023,.032),.34,.24)
nt=road.node_tree;bs=nt.nodes.get('Principled BSDF');ln=nt.links.new
def node(t):return nt.nodes.new('ShaderNode'+t)
coord=node('TexCoord');mul=node('VectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=(1,2.3,1);ln(coord.outputs['Object'],mul.inputs[0])
def noise(scale,detail):
 n=node('TexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;ln(mul.outputs[0],n.inputs[0]);return n
patch=noise(.82,4);ramp=node('ValToRGB');ramp.color_ramp.elements[0].position=.32;ramp.color_ramp.elements[0].color=(.073,.073,.073,1);ramp.color_ramp.elements[1].position=.66;ramp.color_ramp.elements[1].color=(.38,.38,.38,1)
ln(patch.outputs[0],ramp.inputs[0]);ln(ramp.outputs[0],bs.inputs['Roughness'])
bump=node('Bump');bump.inputs['Strength'].default_value=.34;bump.inputs['Distance'].default_value=.0045
ln(noise(32,3).outputs[0],bump.inputs['Height']);ln(bump.outputs[0],bs.inputs['Normal'])
mesh('rain street',[(-500,-15,-.01),(500,-15,-.01),(500,15,-.01),(-500,15,-.01)],[(0,1,2,3)],road)

# Downtown
for n,c,m,r in [('blueblack',(.009,.018,.035),.57,.32),('tower',(.018,.033,.054),.65,.215),('concrete',(.07,.081,.1),.23,.53),('dark',(.025,.026,.034),.3,.32),('streetglass',(.014,.039,.061),.79,.12),('pane',(.057,.086,.131),.75,.22)]:mat(n,c,m,r,0,True)
for n,c,p in [('cyan',(.008,.65,1),5),('sign',(.012,.59,1),2.4),('ruby',(1,.007,.14),4),('red',(1,.007,.035),8),('purple',(.436,.04,1),3),('lemon',(1,.44,.105),5),('line',(.62,.88,1),4),('dimblue',(.22,.48,.81),.69),('dimwhite',(.6,.83,1),1),('dimwarm',(1,.5,.22),1.2),('night',(.04,.16,.3),.6)]:mat(n,c,.2,.24,p,True)
mat('lane',(.42,.53,.56),.21,.4);mat('yellow',(.89,.34,.04),.25,.42)
data={}
def box(n,x,y,z,w,d,h,skew=0):
 vs,fs=data.setdefault(n,([],[]));i=len(vs)
 for a,b0,c in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
  vs.append((x+a*w/2+skew*c/2,y+b0*d/2,z+c*h/2))
 fs.extend([tuple(i+j for j in face) for face in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]])
for s in [-1,1]:
 for x in range(-240,246,8):
  for y in [1.92,5.75]:box('lane',x,s*y,-.007,3,.103,.003)
  for y in [7.43,7.65]:box('yellow',x,s*y,-.006,7.97,.087,.004)
  box('concrete',x,s*8.9,.13,7.98,1.99,.28)
  box('blueblack',x,8.08*s,.39,7.93,.27,.36)
  box('dimblue',x,7.934*s,.48,7.65,.035,.028)
  box('lemon',x-3.6,7.9*s,.42,.26,.02,.08)
  for k in [-2,2]:
   box('dark',x+k,8.2*s,.69,.12,.17,.59)
   box('pane',x+k,8.2*s,.97,3.99,.18,.08)
 for x in range(-244,244,16):
  z=u(7,11)
  box('tower',x,s*13,z*.5,15.93,6,z)
  box('streetglass',x,s*9.94,2.75,15.65,.14,4.65)
  box('dark',x,s*9.53,5.36,15.81,1.74,.72)
  hue=pick(['cyan','ruby','purple','lemon','line','sign'])
  box(hue,x,s*8.61,5.18,15.38,.062,.105)
  for j in range(6):
   box('dark',x-7.68+j*2.62,s*9.735,2.65,.17,.51,4.9)
   if u(0,1)<.46:box(hue,x-7.3+j*2.62,s*9.83,2.46,.054,.045,3.8)
  for j in range(10):box('pane',x-7.1+j*1.58,s*9.92,6.84,1.49,.2,2.0)
  if u(0,1)<.54:
   for j in range(6):box(hue,x,s*9.72,5.94+j*.28,13.89,.086,.065)
  else:box('dimwarm',x,s*9.67,7.7,15.6,.03,.23)
 # office towers
 for tier in [0,1,2]:
  x=-250
  while x<240:
   w=u(10,21);h=u(20,86)+tier*13;dep=u(9,16);y=10.2+tier*16+u(0,4)
   if tier==0 and abs(x)<74 and s>0:h=u(18,35)
   box(pick(['blueblack','tower','pane']),x,s*(y+dep/2),h/2,w,dep,h)
   box('dark',x,s*(y+dep/2),h+1,w*.7,dep*.76,2)
   hue=pick(['night','dimblue','dimblue','dimwhite','dimwarm','night'])
   if tier<2:
    for floor in range(7,int(min(h,48)),3):
     box('dark',x,s*y,floor,w,.28,.35)
     for j in range(int(w/2)):
      if u(0,1)<.42: box(pick([hue,hue,'night','dimwhite']),x-w/2+1+2*j,s*(y-.05),floor+1.36,1.72,.1,u(.7,1.77))
     for side in [-1,1]:
      if u(0,1)<.8:box(pick(['dimblue','night',hue]),x+side*w*.5,s*(y+dep*.5),floor+1,.055,dep*u(.4,.94),u(.12,.82))
   if tier==0:
    col=pick(['ruby','cyan','lemon','purple','sign'])
    for a in [-1,1]:
     box('dark',x+a*(w*.5-.55),s*y,h*.5,1.0,1.0,h)
     if u(0,1)<.75:box(col,x+a*(w*.5-.5),s*(y-.54),h*.5,.092,.07,h*.97)
    if u(0,1)<.5:
     for j in range(3):box(col,x,s*(y-.64),h-j*.6,w+.12,.17,.18)
   box('red',x+w/2,s*y,h,.24,.24,.27)
   x+=w+u(4,10)
# lightboxes
font=b.data.fonts.load('C:/Windows/Fonts/bahnschrift.ttf')
jp=b.data.fonts.load('C:/Windows/Fonts/YuGothB.ttc')
def letters(label,pos,normal,right,col,height,maxwidth,japan=False,parent=None):
 cu=b.data.curves.new('Typography','FONT');cu.body=label;cu.font=jp if japan else font;cu.align_x='CENTER';cu.align_y='CENTER';cu.space_line=1.05;cu.space_character=1.16;cu.size=1
 ob=obj('marquee',cu);cu.materials.append(mats[col]);ob.location=pos
 ob.rotation_euler=Matrix((right,(0,0,1),normal)).transposed().to_euler()
 b.context.view_layer.update()
 pts=np.array(ob.bound_box);size=pts.max(0)-pts.min(0)
 k=min(maxwidth/max(size[0],.001),height/max(size[1],.001))
 ob.scale=(k,k,k)
 if parent:ob.parent=parent
 return ob
for s in [-1,1]:
 for i,x in enumerate(range(-216,232,23)):
  yy=s*u(9.21,9.54);height=u(9,18);w=u(2.4,4.5);z=height*.5+5.6
  hue=pick(['cyan','ruby','purple','lemon','line'])
  box('blueblack',x,yy,z,w,.64,height)
  box(hue,x-w*.44,yy-.36*s,z,.07,.06,height*.96)
  box(hue,x+w*.44,yy-.36*s,z,.07,.06,height*.96)
  label=pick(['未来都市','電光','夜間走行','光速','軌道','空港','高速道路','東雲','銀河','星雲','中央区'])
  letters('\n'.join(label),(x,yy-.4*s,z),(0,-s,0),(s,0,0),hue,height*.82,w*.69,True)
  box(hue,x,yy-.39*s,z-height*.456,w*.77,.1,.19)
  letters(pick(['N O V A','ORBIT   09','RELAY','V E C T O R','NIGHT LINE','S Y N C','ATLAS','METRO   7']), (x+7.7,s*9.28,6.45),(0,-s,0),(s,0,0),pick(['line','cyan','ruby','lemon']),1.38,9.24)
# overpasses, portal lights
for j,x in enumerate(range(-210,247,44)):
 z=8.15+(j%3)*.26
 hue=['ruby','cyan','purple','lemon'][j%4]
 box('concrete',x,0,z,6.3,41,1.1)
 for d in [-1,1]:
  box('blueblack',x+d*3.08,0,z+.36,.55,41,1.54)
  box(hue,x+d*3.41,0,z+.2,.09,33,.19)
  box('dimblue',x+d*3.41,0,z-.16,.075,33,.061)
  box('dark',x+1.3*d,0,z-.72,.36,34,.65)
  box('concrete',x,d*8.93,z*.5,2.7,1.05,z)
  for k in range(3):box(hue,x+1-k*.9,d*8.36,z*.5,.15,.04,z-1.4)
  box('line',x+d*2.32,0,z-.58,.35,14,.08)
 if j%2==0:
  for d in [-1,1]:
   box('blueblack',x+3.46*d,0,z+2.36,.35,10,2.1)
   letters('CENTRAL    /    08',(x+3.665*d,0,z+2.36),(d,0,0),(0,d,0),'line',1.24,9.32)
for i,x in enumerate(range(-212,219,13)):
 for s in [-1,1]:
  box('blueblack',x,7.94*s,3.7,.144,.17,7.4)
  box('pane',x,6*s,7.33,.22,4.14,.29)
  box('line',x,5*s,7.17,.19,2.08,.08)
  hue=['cyan','ruby','ruby','cyan','lemon','purple'][((i//2)+(s>0)*3)%6]
  box(hue,x,s*7.84,4.43,.11,.08,4.12)
  if abs(x)<158:
   light((x,s*7.54,4.8),(x,0,.8),pick([480,700,980]),{'cyan':(.01,.56,1),'ruby':(1,.01,.126),'lemon':(1,.32,.06),'purple':(.41,.035,1)}[hue],1.1,4.2)
# illuminated covered expressway to the west
for i,x in enumerate(range(-164,-85,4)):
 col='cyan' if i%6<4 else 'ruby'
 for s in [-1,1]:
  box('dark',x,s*7.3,4.5,.55,.8,9,1.2);box(col,x,s*6.87,4.6,.16,.1,8,1.2)
 box('dark',x,0,8.4,.8,15,.85);box(col,x,0,7.91,.32,13,.1)
 if i%2==0:light((x,0,7.62),(x,0,0),390,cool if col=='cyan' else pink,.73,9).visible_glossy=False
# Upper deck. offset enough to clear the gantries
if 'deck' in A:
 mesh('upper deck',[(-330,-7.8,11.99),(330,-7.8,11.99),(330,7.8,11.99),(-330,7.8,11.99)],[(0,1,2,3)],road)
 for side in [-1,1]:
  for x in range(-246,249,6):
   box('concrete',x,side*7.32,12.29,5.96,.73,.61)
   box('dimblue',x,side*6.91,12.55,5.88,.08,.044)
   box('lemon',x,side*6.89,12.34,.34,.08,.1)
   box('lane',x,side*2,11.995,2.42,.1,.005)
   box('lane',x,side*6.37,11.994,6,.15,.004)
  for x in range(-240,244,16):
   box('dark',x,side*7.32,16,.18,.16,8,1.76)
   box('line',x+.89,side*6.16,19.8,.31,2.91,.088)
   box('line',x,side*7.21,16.27,.1,.125,6.76,1.5)
   light((x,side*6.8,17),(x,0,12.3),740,pick([pink,cool,ice,hot]),2,4)
  # skyline spine
  for x in range(-234,242,37):
   w=u(6,12); y=side*8.77
   box('tower',x,y,32,w,1.45,40)
   hue=pick(['cyan','ruby','line','purple'])
   for k in range(2):box(hue,x+w*.5-1.3+k*.41,side*7.98,31,.09,.05,34)
   for j in range(44):
    box(pick(['night','dimblue','dimblue','dimwhite','dimwarm']),x-.65,y-side*.77,12.95+j*.86,w-2.7,.054,.23)
    box('dimblue',x-w*.5,y,12.95+j*.86,.1,1.35,.18)
# fine mullions, railings, windows and distant skyline
for s in [-1,1]:
 for x in range(-230,244,16):
  for z in [1.1,1.3,3.64,3.72,4.84]:
   box('pane',x,9.58*s,z,15.99,.15,.051)
  for a in range(8):
   box('dimblue',x-7+2*a,9.56*s,3.93,1.47,.05,.025)
  for j in range(12):
   box('tower',x-7.45+1.28*j,s*9.65,14,.054,.11,12)
  for z in [1,2,3]:
   box('night',x,9.54*s,8+z*3,15.92,.045,.105)
 for xx in range(-220,234,38):
  for j in range(2):
   x=xx+5*j-.7
   box('pane',x,8.5*s,6.5,.29,.46,13,.7)
   box('lemon',x,8.23*s,4,.052,.06,4,.216)
 # skyline far horizon
 for j in range(45):
  x=s*u(248,306);y=u(-82,82);z=u(25,123);w=u(3,12)
  box('tower',x,y,z*.5,6,w,z)
  box(pick(['dimblue','sign','dimwarm','ruby']),x-s*3.06,y-w*.37,z*.54,.1,.22,z*.92)
  for k in range(5,int(z),3):
   box(pick(['dimblue','night','night','dimwarm']),x-s*3.02,y,k,.066,w*.71,.19)
  box('red',x,y,z+.2,.26,.26,.48)
 if 'deck' in A:
  for x in range(-193,207,52):
   for z in (25,31):
    box('dark',x,0,z,3.6,40,1.5)
    box('cyan' if z==25 else 'ruby',x,0,z-.79,.52,28,.11)
    for j in [-1,1]:box('dimblue',x+j*1.82,0,z,.1,34,.18)
  for x in range(-206,226,13):
   for j in range(18):
    for k in range(5):
     if u(0,1)<.42:box(pick(['dimblue','dimwhite','night']),x+k*1.2,s*9.41,15+j*1.1,1.04,.1,.46)
for k,(v,f) in data.items():mesh(k,v,f,mats[k])
letters('KESTREL',(2.587,0,.593),(1,0,0),(0,1,0),'dimwhite',.072,.39,parent=car)
print('SCENE',len(sc.objects),flush=True)
cam=obj('Lens',b.data.cameras.new('Anamorphic'));sc.camera=cam;cam.data.clip_start=.025;cam.data.clip_end=650
# duration, initial x, speed, initial camera, final camera, initial target, final target, focal mm, tilt
shots=[
(48,146,8,(-2.33,-.109,1.28),(-2.98,.083,1.33),(-2.055,0,.72),(-2.018,0,.725),68,0),
(72,126,15,(-9.9,1.9,.38),(-6.9,-4.38,.86),(-.9,0,.62),(-.29,0,.61),48,0),
(48,78,20,(-2.83,-2.5,.21),(-.82,-2.83,.44),(-1.48,-.93,.407),(-1.04,-.93,.375),32,-.075),
(72,39,19,(6.7,-4.3,1.1),(8.83,-.77,.61),(.4,0,.84),(.57,0,1.28),37,.025),
(48,-41,15,(2.8,-6.4,10.4),(-2.6,-5.2,8.7),(.4,0,.5),(-.01,0,.6),43,0),
(60,-87,24,(-5.5,3.5,.43),(-6.9,-1.93,.32),(-.6,0,.68),(-.7,0,.7),36,.035),
(48,106,21,(1.26,-5.97,.94),(-1.65,-6.25,.7),(.04,0,.64),(.29,0,.61),32,0),
(48,-79,23,(5.55,2.53,1.05),(11.51,1.33,1.3),(.83,0,.65),(.08,0,1.62),32,.04),
(96,18,14,(-6.62,-4.71,1.26),(-5.97,-6.79,1.27),(-.04,0,.65),(.12,0,.64),44,0),
(84,129,18,(-16,-5.2,1.64),(-6.32,-5.95,1.04),(.65,0,3.63),(-.11,0,1.15),28,-.028),
(60,-10,19,(6.8,-5.12,.59),(5.15,-4.89,1.05),(.45,0,1.76),(0,0,.87),31,0),
(48,43,18,(-22,-4.4,.48),(10,-4.4,.48),(0,0,1.9),(0,0,.94),32,.03),
(3,10,0,(1.03,-2.6,1.83),(1.03,-2.6,1.83),(1.086,-.77,1.24),(1.086,-.77,1.24),83,0)]
def setup(i,fr):
 n,x,speed,c0,c1,t0,t1,lens,tilt=shots[i]
 k0=fr/(n-1);cam.data.lens=lens;cam.data.dof.use_dof=i in [2]
 cam.data.dof.aperture_fstop=11 if i==0 else 3.2
 for delta in [-1,0,1]:
  t=(fr+delta)/24;k=(fr+delta)/(n-1);u=k*.76+.24*(k*k*(3-2*k))
  car.location=(x-speed*t,0,12 if i in (9,10) else 0);car.keyframe_insert('location',frame=fr+delta)
  for o in wheels:
   o.rotation_euler[1]=-speed*t/.34;o.keyframe_insert('rotation_euler',frame=fr+delta)
  cam.location=Vector(c0).lerp(Vector(c1),u)+car.location+Vector((0,0,.002*sin(9*t)))
  target=Vector(t0).lerp(Vector(t1),u)+car.location;aim(cam,target);cam.rotation_euler.rotate_axis('Z',tilt)
  cam.keyframe_insert('location',frame=fr+delta);cam.keyframe_insert('rotation_euler',frame=fr+delta)
  if delta==0:cam.data.dof.focus_distance=(cam.location-target).length
 sc.frame_set(fr)
path=Path('proof' if test else 'rush');path.mkdir(exist_ok=True)
for arg in A:
 if arg in ('test','deck','big'):continue
 i=int(arg.split(':')[0]);n=shots[i][0]
 frames=[int(arg.split(':')[1])] if ':' in arg else [n//2] if test else range(n)
 for fr in frames:
  name=path/f'shot_{i}_{fr:03}.png'
  if name.is_file() and not test:continue
  setup(i,fr)
  rr.filepath=str(name.resolve())
  t=time.time();b.ops.render.render(write_still=True);print('FRAME',i,fr,round(time.time()-t,3),flush=True)
