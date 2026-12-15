cam=obj('Pursuit cam',b.data.cameras.new('35mm'));sc.camera=cam;cam.data.clip_end=830;cam.data.clip_start=.024
# Focal distance, local camera points and roll
shots=[
(0,32,(-6.21,-4.22,.88),(-4.4,-.91,.19),(-.2,0,.6),(-1.21,0,.56),32,23,-.14,.07),
(112,144,(.285,-.136,1.122),(.28,-.24,1.133),(-1.85,-.285,.822),(-2.88,-.425,.83),16,17,.018,-.038),
(320,352,(-.41,-.13,1.59),(-.53,0,1.48),(-6,0,.69),(-6.5,0,.77),20,26,.057,0),
(352,416,(6,.21,2.21),(14,10.1,15),(.2,0,.49),(-.13,.05,.49),31,27,0,.23),
(416,448,(.32,-.01,1.102),(.17,-.249,1.107),(-1.63,-.084,.812),(-1.86,.011,.957),17,16,.024,-.088),
(448,496,(-6.8,1.7,.335),(-5.13,-1.8,.49),(-.62,0,.625),(-.69,0,.67),32,30,.163,-.075),
(496,544,(13,1.6,8.4),(5.4,-1.86,.55),(-.14,0,.42),(.55,.05,.84),24,26,-.072,-.128),
(576,608,(-2.61,-2.32,.14),(.51,-3.37,.29),(-1.42,-.71,.366),(-1.1,-.62,.416),25,27,-.025,.17),
(608,640,(-18.4,5.52,.54),(15.8,5.52,.64),(.1,0,.87),(.18,0,.68),38,26,.072,-.11),
(640,688,(-6.03,-4.87,.426),(-6.17,-5.95,1.59),(-.23,0,.641),(-.19,0,.638),39,45,-.112,.036),
(688,704,(4.65,.24,.73),(23,1.4,.38),(1.65,0,.73),(.18,0,1.67),27,41,.037,-.013)]
shots.append((544,576,(-4.2,-2.62,.68),(18,-2.62,.72),(-.2,0,.66),(1,0,1.54),21,38,.06,-.08))
def key(o,f,rot=False):
 o.keyframe_insert('location',frame=f)
 if rot:o.keyframe_insert('rotation_euler',frame=f)
def ease(a):return max(0,min(1,a))**2*(3-2*max(0,min(1,a)))
def base(i,f):
 if 'ramp' in A:
  d=(f-352)*1.22
  if f<352:d=(f-352)*1.67
  p,m=arc(d)
  return p,m
 elif i==1:return Vector((133-(f-112)*1.98,-3.68*ease((f-104)/36),0)),Matrix.Identity(3)
 elif i==0:return Vector((112-f*2.18,0,0)),Matrix.Identity(3)
 return Vector((168-(f-shots[i][0])*1.88,3.32*ease((f-595)/17)*(1-ease((f-625)/18)) if i==8 else 0,0)),Matrix.Identity(3)
def setup(i,fr):
 a,b0,c0,c1,t0,t1,m0,m1,r0,r1=shots[i]
 for j in [-1,0,1]:
  f=fr+j;u=(f-a)/(b0-a);w=.84*u+.16*ease(u);tm=f/24
  p,m=base(i,f);pa=base(i,f+.5)[0];pb=base(i,f-.5)[0]
  vel=pa-pb;dv=m.transposed()@vel
  yaw=-math.atan2(dv.y,-dv.x)
  turn=math.sin(pi*u) if i in [3,4] else 0
  roll=-turn*.013
  car.location=p;car.rotation_euler=(m@Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(roll,3,'X')).to_euler();key(car,f,True)
  for o in wheels:
   o.rotation_euler=(0,-(f-a)*vel.length/.34,-turn*.024 if o.location.x<0 else 0);o.keyframe_insert('rotation_euler',frame=f)
  if 'cab' in A:
   val=-.37 if i==4 else .59*math.sin(u*6.283+.8)
   steer.rotation_mode='AXIS_ANGLE';steer.rotation_axis_angle=(val,.86,0,.51);steer.keyframe_insert('rotation_axis_angle',frame=f)
   read.data.body=str(round(vel.length*86.4))
  for ix,(frm,l,k,root,tw,r,L) in enumerate(fleet):
   if 'ramp' in A:
    root.location=(-1.22*(f-352)+.48*(f-338)-17*(ix//2)+46,-3.72*(1+ix%2),14.096)
   else:
    if i==1:
     z=[(129,0),(141,1),(158,-1),(166,1),(177,0),(185,-1),(206,1),(236,0)]
    elif i==11:z=[(551,-1),(588,1),(612,0)]
    elif i==8:z=[(620,-1),(626,0),(651,1),(680,0)]
    elif i in [6,7,9,10]:
     z={6:[(505,-1),(526,1),(570,-1),(567,1),(617,0)],7:[(590,1),(635,-1),(652,0)],9:[(656,1),(679,1),(714,-1),(748,0)],10:[(698,-1),(714,1),(739,0)]}[i]
    else:z=[(4,1),(21,-1),(63,1),(73,-1),(79,0)]
    if ix<len(z):
     near,ln=z[ix];root.location=(p.x+1.01*(f-near),ln*lane,0)
    else:root.location=(400+ix*9,20,-60)
   key(root,f)
   for o in tw:
    o.rotation_euler[1]=-.866*f/r;o.keyframe_insert('rotation_euler',frame=f)
  pos=Vector(c0).lerp(Vector(c1),w);tar=Vector(t0).lerp(Vector(t1),w)
  bank=r0+(r1-r0)*w
  if i==1:tar.y+=yaw*tar.x
  if i==3:
   pos.z+=3.1*sin(w*pi);pos.y-=1.93*sin(1.57*pi*w)
  if i==6:pos.z+=1.41*sin(pi*w)
  if i==8:pos.y-=p.y
  if i==11:
   pos.x=1.01*(f-551)+2;pos.z=.68+.031*u
   tar.x=max(-1.8,min(1.71,pos.x*.67));tar.y=-.65*(1-u)
   m0=18+36*max(0,(u-.32)/.68)**1.22;m1=m0
  if i==2:tar.y+=.34*ease(u)
  micro=.003 if i in [1,2,4] else .011
  cam.location=p+m@(pos+Vector((0,micro*sin(23*tm),micro*cos(26*tm)+micro*.51*sin(54*tm))))
  aimvec=m@(tar-pos)
  qq=aimvec.to_track_quat('-Z','Y')@Matrix.Rotation(bank+.0031*sin(13*tm),3,'Z').to_quaternion()
  if j!=-1 and qq.dot(prev)<0:qq.negate()
  prev=qq.copy();cam.rotation_mode='QUATERNION';cam.rotation_quaternion=qq;key(cam,f);cam.keyframe_insert('rotation_quaternion',frame=f)
  if not j:cam.data.lens=m0+(m1-m0)*w
 sc.frame_set(fr)
 if i==3:cam.data.clip_start=max(.025,pos.z-3.7)
path=Path('btests' if test else 'brutal');path.mkdir(exist_ok=True)
for arg in A:
 if arg in ('test','big','cab','ramp','urban'):continue
 i=int(arg.split(':')[0]);a,b0=shots[i][:2]
 frames=[int(arg.split(':')[1])] if ':' in arg else [a+round((b0-a)*k) for k in (.09,.35,.61,.9)] if test else range(a,b0)
 for f in frames:
  name=path/f'f_{f:04}.png'
  if name.is_file() and not test:continue
  setup(i,f);rr.filepath=str(name.resolve())
  st=time.time();b.ops.render.render(write_still=True);print('FRAME',i,f,round(time.time()-st,3),flush=True)
