cam=obj('lens',b.data.cameras.new('Camera'));sc.camera=cam;cam.data.clip_start=.025;cam.data.clip_end=640
# global frames, origin, camera relative to car x, *absolute* lane y, aim relative, lens roll
cuts=[
(0,60,154,(-25,-1.62,1.63),(-9.46,-1.3,.42),(0,0,1.08),(0,0,.7),65,53,.026,0),
(60,80,76,(-2.76,-.21,1.35),(-3.33,.22,1.17),(-2.05,0,.71),(-2.02,0,.716),54,50,.06,0),
(80,100,50,(-2.35,-2.1,.23),(-.9,-2.17,.33),(-1.33,-.89,.42),(-1.2,-.87,.37),23,28,-.13,.04),
(100,180,162,(6.21,1,.73),(9.21,-3.73,3.17),(.22,0,.77),(-.57,0,.83),32,29,.013,-.08),
(180,260,150,(6.42,-4.77,12.1),(-5.2,-1.84,14.7),(-.2,0,.25),(-.15,0,.41),19,22,-.16,.07),
(260,310,72,(-10,2.34,.59),(-5.65,4.6,.37),(-.76,0,.61),(-.83,0,.61),40,29,.057,-.066),
(310,350,80,(-2.17,5.95,.44),(1.71,5.65,.74),(-.72,.41,.59),(.36,.1,.64),22,29,-.105,.114),
(350,390,-8,(5.48,.33,.57),(9.12,-1.18,1.26),(.71,0,.78),(-1,0,1.11),32,31,.012,.07),
(390,460,-59,(-7.32,-3.99,1.06),(-6.16,-3.21,.32),(-.45,0,.68),(-.78,0,.61),31,37,-.127,.045),
(460,520,-73,(7.51,-4.6,1.21),(6.5,.44,.85),(-.43,0,.75),(.39,0,.71),33,32,.1,-.074),
(520,560,-76,(.03,-.45,16.3),(-.13,-.64,14.5),(-.12,0,.37),(-.04,0,.65),22,21,.25,-.08),
(560,600,-78,(-19,5.86,.52),(13,5.86,.52),(-.05,0,.97),(.14,0,.93),32,26,.032,-.063),
(600,640,-103,(3.37,2.87,.834),(4.04,-.16,.77),(2.47,.56,.82),(2.27,-.33,.81),39,31,-.08,.04),
(640,720,144,(5.72,1.45,.62),(11.1,-3.71,4.23),(-.32,0,.8),(-.53,0,.98),34,33,.07,-.045),
(720,770,122,(-6.05,-5.82,.71),(-6.12,-4.55,1.33),(-.38,0,.64),(-.33,0,.6),36,41,-.1,.018),
(770,800,47,(6.7,.92,.4),(32,1.85,.73),(.04,0,.92),(.3,0,3.1),37,55,.044,.0)]
cuts.append((640,680,144,(-3.14,-2.60,.66),(18.86,-2.60,.66),(-1.42,-.52,.61),(.02,0,1.35),20,44,-.045,.052))
keys=[(-100,95,0),(150,165,-1),(220,230,0),(282,298,1),(352,368,0),(420,438,-1),(500,508,0),(560,578,1),(636,645,0),(700,710,-1),(770,1000,0)]
def lateral(t):
 for i,(start,stop,Y) in enumerate(keys):
  if t<start:
   z=(t-keys[i-1][1])/(start-keys[i-1][1]);z=z**3*(10-15*z+6*z*z)
   return lane*(keys[i-1][2]*(1-z)+Y*z)
  if t<=stop:return lane*Y
def key(o,f,rot=False):
 o.keyframe_insert('location',frame=f)
 if rot:o.keyframe_insert('rotation_euler',frame=f)
def setup(i,fr):
 a,b0,x0,c0,c1,t0,t1,m0,m1,r0,r1=cuts[i]
 cam.data.dof.use_dof=i in [0,1,2,6,12,14];cam.data.dof.aperture_fstop=7 if i==1 else 2.2
 for j in (-1,0,1):
  f=fr+j;t=f/24;u=(f-a)/(b0-a);x=x0-speed*(f-a)/24; y=lateral(f)
  dv=(lateral(f+1)-lateral(f-1))*12;acc=(lateral(f+1)-2*y+lateral(f-1))*576
  car.location=(x,y,.003*sin(24*t));car.rotation_euler=(-.0026*acc,.0011*sin(t*17),-math.atan(dv/speed));key(car,f,True)
  for o in wheels:
   o.rotation_euler=(0,-speed*t/.34,-2.8*acc/speed**2 if o.location.x<0 else 0);o.keyframe_insert('rotation_euler',frame=f)
  for frm,l,k,root,tw,r,L in fleet:
   dx=closing*(f-frm)
   root.location=(x+dx,lane*l,.004*cos(12*t+l));key(root,f)
   for o in tw:
    o.rotation_euler[1]=-(speed-closing*24)*t/r;o.keyframe_insert('rotation_euler',frame=f)
  q=u if i in (11,15,16) else .61*u+.39*u*u*(3-2*u)
  pos=Vector(c0).lerp(Vector(c1),q);target=Vector(t0).lerp(Vector(t1),q)+Vector((x,y,0))
  bank=(1-q)*r0+r1*q
  if i in [3,5,7,8,9,13,14]:
   pos.y=(pos.y+y)*.5 if i!=14 else pos.y
   bank+=dv*.019
  if i==16:
   # hard rig on the right flank of the car being passed
   pos.x=.55*(f-649)+1.83
   target.x=x+min(1.73,max(-1.84, .615*pos.x))
   target.y=y-.68*(1-u)
   target.z=.66+.55*u
   bank=.023-.13*sin(3*pi*u)*math.exp(-u*3)
   m0=19+29*max(0,(u-.28)/.72)**1.37;m1=m0
  if i in [4,10]:
   pos.y=y+(-4.3 if i==4 else -.82)
   bank+=-.28*sin(pi*u)
  cam.location=pos+Vector((x,.008*sin(t*12),.006*sin(22*t)+.002*cos(43*t)))
  aim(cam,target);cam.rotation_euler.rotate_axis('Z',bank+.003*sin(t*9))
  if i==10:cam.rotation_euler=(.061,.035,-.52+u*.84)
  key(cam,f,True)
  if not j:cam.data.lens=m0+(m1-m0)*q;cam.data.dof.focus_distance=(cam.location-target).length
 sc.frame_set(fr)
 cam.data.clip_start=10.98-1.8*(fr-520)/40 if i==10 else 8.45 if i==4 else .025
path=Path('samples2' if test else 'mount');path.mkdir(exist_ok=True)
for arg in A:
 if arg in ('test','big'):continue
 i=int(arg.split(':')[0]);a,b0=cuts[i][:2]
 frames=[int(arg.split(':')[1])] if ':' in arg else [a+round((b0-a)*k) for k in (.15,.5,.86)] if test else range(a,b0)
 for f in frames:
  name=path/f'f_{f:04}.png'
  if name.is_file() and not test:continue
  setup(i,f)
  rr.filepath=str(name.resolve())
  st=time.time();b.ops.render.render(write_still=True);print('FRAME',i,f,round(time.time()-st,3),flush=True)
