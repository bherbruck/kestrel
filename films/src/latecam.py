from pathlib import Path
cam=obj('Lens',b.data.cameras.new('Cine'));sc.camera=cam;cam.data.clip_end=780;cam.data.clip_start=.025
shots=[(336,372),(372,396),(396,432),(432,468),(468,504),(504,528),(660,708),(660,684),(684,720)]
def e(v):
 v=min(1.,max(0.,v));return v*v*(3-2*v)
def key(o,k,f):o.keyframe_insert(k,frame=f)
def transform(o,f,p,m):
 o.location=p;o.rotation_euler=m.to_euler();key(o,'location',f);key(o,'rotation_euler',f)
def easeint(x,l):
 t=max(0,min(1,x/l));return l*(t**3-.5*t**4)+max(0,x-l)
def distance(f):
 return (f-336)*1.91-.54*easeint(f-336,35)-.59*easeint(f-370,27)+.4*easeint(f-419,23)+1.35*easeint(f-454,42)
def slip(f):
 return .085*(e((f-351)/9)-e((f-360)/7))-(.59+.032*sin((f-396)*.127))*(e((f-362)/29)-e((f-431)/29))+.051*(e((f-454)/9)-e((f-463)/9))
def strength(f):return e((f-360)/25)*(1-e((f-427)/34))
def line(f):
 s=distance(f);p,m=arc(s)
 y=-.57*e((f-336)/25)+.92*e((f-369)/50)-.35*e((f-432)/34)
 return p+m@Vector((0,y,0)),m
def pose(f):
 p,m=line(f)
 d=m.transposed()@(line(f+.25)[0]-line(f-.25)[0])
 a=slip(f)-math.atan2(d.y,-d.x)
 return p,m@Matrix.Rotation(a,3,'Z')@Matrix.Rotation(-.019*strength(f),3,'X')
def angle(f):
 return -.14*(e((f-354)/8)-e((f-366)/7))-.86*slip(f-2)-.045*strength(f)+.024*math.sin(f*.44)*strength(f)
# rubber laid on the ramp in world coordinates
vapor=[]
if 'ramp' in A and 'cab' not in A:
 haze=mat('haze',(.34,.37,.43),.03,.95)
 nt=haze.node_tree;ln=nt.links.new
 coord=nd('TexCoord')
 length=nd('VectorMath');length.operation='DISTANCE';ln(coord.outputs['Generated'],length.inputs[0]);length.inputs[1].default_value=(.5,.5,0)
 # flat cards have generated z=0
 clouds=nd('TexNoise');clouds.inputs['Scale'].default_value=5.6;clouds.inputs['Detail'].default_value=4.2;ln(coord.outputs['Object'],clouds.inputs[0])
 radial=op('MAXIMUM',0,op('SUBTRACT',1,op('MULTIPLY',length.outputs['Value'],2.05)))
 alpha=op('MULTIPLY',op('POWER',radial,1.16),op('MULTIPLY',clouds.outputs[0],1.03))
 alpha=op('MULTIPLY',alpha,nd('ObjectInfo').outputs['Alpha'])
 blend=nd('MixShader');ln(alpha,blend.inputs[0]);ln(nd('BsdfTransparent').outputs[0],blend.inputs[1]);ln(nt.nodes.get('Principled BSDF').outputs[0],blend.inputs[2]);ln(blend.outputs[0],nt.nodes.get('Material Output').inputs[0])
 cc.transparent_max_bounces=36
 # z extent balances the texture center exactly
 for sign in (-1,1):
  for k in range(357,468,2):
   pp,mm=pose(k)
   pos=pp+mm@Vector((1.74,sign*.845,.156))
   for h in range(2):
    o=mesh('spray',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],haze)
    o.visible_shadow=False;o.visible_glossy=False
    # use generated XY only
    vapor.append((o,k+.99*h,pos,Vector((u(-.4,.44),u(-.33,.32),u(.29,.83))),u(-3,3),sign))
 sep=nd('SeparateXYZ');ln(coord.outputs['Generated'],sep.inputs[0])
 vec=nd('CombineXYZ');ln(sep.outputs['X'],vec.inputs['X']);ln(sep.outputs['Y'],vec.inputs['Y']);ln(vec.outputs[0],length.inputs[0])
def update_smoke(f):
 for o,k,p,v,a,s in vapor:
  age=f-k
  o.hide_render=age<0 or age>35
  if o.hide_render:continue
  t=age/35;size=.69+2.42*t**.61
  o.location=p+v*t+Vector((-.23*t,.18*t,.28*t))
  o.scale=(size*1.19,size,size)
  o.rotation_euler=((cam.location-o.location).to_track_quat('Z','Y')@Matrix.Rotation(a+t,3,'Z').to_quaternion()).to_euler()
  o.color=(1,1,1,(1-t)**1.2*strength(k)*.93)
def setup(i,f):
 a,z=shots[i]
 for dt in [-1,0,1]:
  n=f+dt;k=(n-a)/(z-a);q=.55*k+.45*e(k);time0=n/24
  if i<=4:
   p,m=line(n);pos,rot=pose(n);s=distance(n);vel=distance(n+.5)-distance(n-.5)
  else:
   s=(n-504)*2.38 if i==5 else (n-708)*2.57
   p=pos=Vector((170-s if i==5 else 92.2-s,0,0));m=rot=Matrix.Identity(3)
  if i in (7,8):
   s=(n-660)*2.57
   p=pos=Vector((213.3-s,0,0))
  transform(car,n,pos,rot)
  for o in wheels:
   front=o.location.x<0
   spin=s+(.26*(easeint(n-366,19)-easeint(n-442,21)) if i<5 and not front else 0)
   o.rotation_euler=(0,-spin/.337,angle(n) if front and i<5 else 0);key(o,'rotation_euler',n)
  if 'cab' in A:
   steer.rotation_mode='AXIS_ANGLE';steer.rotation_axis_angle=(angle(n)*-6.8,.86,0,.51);key(steer,'rotation_axis_angle',n)
   read.data.body=str(round(127-9*e(k)))
  for ix,(frm,l,typ,root,tw,rad,L) in enumerate(fleet):
   if i<=4:root.location=(-.91*(n-336)-18*(ix//2)+23,-3.72*(1+ix%2),14.096)
   else:
    lanes=[(509,-1),(518,1),(543,-1),(553,1),(579,0)] if i==5 else [(656,1),(664,-1),(673,1),(680,-1),(694,1),(710,-1)]
    if i in (7,8):lanes=[(716,1),(724,-1),(733,1),(740,-1),(754,1),(770,-1),(675,-1),(692,1),(708,-1),(658,1)]
    if ix<len(lanes):
     near,side=lanes[ix];root.location=(p.x+(n-near)*(1.43 if i==5 else 1.74),side*3.72,0)
    else:root.location=(390+10*ix,20,-99)
   key(root,'location',n)
   for o in tw:o.rotation_euler[1]=-n*.91/rad;key(o,'rotation_euler',n)
  jitter=Vector((0,.008*sin(time0*24),.005*sin(time0*31)))
  clip=.024
  if i==0:
   c=Vector((6.62+4.39*q,-.74+1.41*q,1.22+7*q));target=Vector((-.1,0,.69));roll=.016+.19*q;lens=32-7*q;clip=max(.02,c.z-2.54)
  if i==1:
   c=rot@Vector((.31,-.102,1.135));target=rot@Vector((-1.97,-.29,.781))
   c=m.transposed()@c;target=m.transposed()@target
   lens=16.6;roll=-.056+.08*q;jitter*=.18
  if i==2:
   c=Vector((8.4-10.6*q,1.25+3.11*sin(2.11*q),7.33+2.73*sin(pi*q)));target=Vector((0,0,.12));roll=.25-.41*q;lens=29+2*q
   clip=max(1,c.z-1.8)
  if i==3:
   c=Vector((-6.75+1.59*q,-1.67+2.6*q,.63+.51*q));target=Vector((-.05,.09,.695));roll=-.09+.12*q;lens=32-1*q
  if i==4:
   c=Vector((4.93+1.8*q+19*q**3,1.26-1.25*q,.43+.42*q));target=Vector((1.1,0,.77+1.44*q));roll=.06-.083*q;lens=24.7+8*q
  if i==5:
   c=Vector((11.4-5.64*q,2.35-3.66*q,4.48-3.46*q));target=Vector((.1,0,.56));roll=-.153+.17*q;lens=27
  if i==6:
   c=Vector((-2.21+s,0,.53));target=Vector((0,0,.53));jitter*=max(0,1-k)*.37;roll=.012*(1-q);lens=167-127*q
   if n>=707:
    c.x=-2.21-min(2.57,(708-n)*.67);lens=34
  if i==7:
   c=Vector((1.89-.52*q,-1.57-.18*q,.37+.32*q));target=Vector((-1.27,-.83-.22*q,.58+.28*q))
   roll=-.069-.073*q;lens=21+4*q;jitter*=.45
  if i==8:
   c=Vector((9.72-5.2*q,1.31-2.07*q,5.12-4.37*q));target=Vector((.1+.91*q,0,.69))
   roll=.122-.179*q;lens=31-4*q
  cam.location=p+m@(c+jitter)
  quat=(m@(target-c)).to_track_quat('-Z','Y')@Matrix.Rotation(roll,3,'Z').to_quaternion()
  if dt!=-1 and prev.dot(quat)<0:quat.negate()
  prev=quat.copy();cam.rotation_mode='QUATERNION';cam.rotation_quaternion=quat;key(cam,'location',n);key(cam,'rotation_quaternion',n)
  if dt==0:cam.data.lens=lens;cam.data.clip_start=clip
 sc.frame_set(f);update_smoke(f)
 rr.motion_blur_shutter=.14 if i==6 and f>=704 else .43
path=Path('late_test' if test else 'late_frames');path.mkdir(exist_ok=True)
exec(open('hardcam.py').read().split("path.mkdir(exist_ok=True)")[1])
