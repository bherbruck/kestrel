exec(open('district.py').read().split('# road lines and shoulder')[0].replace('s*s*.68','s*.68').replace('else 10','else 8'))
# Underground grade
cc.samples=5 if test else 11
if 'cab' in A:fleet[0],fleet[5]=fleet[5],fleet[0]
rr.motion_blur_shutter=.46
bg.inputs[0].default_value=(.085,.014,.098,1)
for n,c,k in [('acid',(.74,1,.004),4.1),('sodium',(1,.135,.001),8),('ultra',(.167,.007,1),5.4),('rose',(1,.001,.26),6.9),('cold',(.014,.78,1),6.4),('frost',(.29,.55,1),2.4),('oil',(.018,.019,.026),0),('ink',(.005,.002,.015),0),('teeth',(.57,.9,1),1.6)]:
 mat(n,c,.32,.32,k,True)
def rgb(n):
 return {'acid':(.62,.99,.002),'rose':(1,.003,.16),'ultra':(.19,.009,1),'sodium':(1,.18,.008),'cold':(.002,.8,1),'frost':(.12,.19,1)}[n]
def pipe(n,a,b,r=.057,sides=6):
 a=Vector(a);b=Vector(b);d=(b-a).normalized()
 v=d.orthogonal().normalized()*r;w=d.cross(v)
 q=[v*cos(2*pi*j/sides)+w*sin(2*pi*j/sides) for j in range(sides+1)]
 strip(n,[a+k for k in q],[b+k for k in q])
def pane(n,pts):face(n,*[tuple(p) for p in pts])
data={}
def finish_geo():
 global data
 for k,(v,f) in data.items():mesh(k,v,f,mats[k])
 data={}
def skyline(xs,ys):
 for x in xs:
  for y in ys:
   h=u(24,136);w=u(8,17);d=u(8,18)
   box(pick(['blueblack','tower','concrete','pane']),x,y,h*.5-10,w,d,h)
   shade=pick(['night','dimblue','dimwarm','dimwhite','frost'])
   for j in range(1,int(h-10),3):
    for s in (-1,1):
     if u(0,1)<.7:box(shade,x,y+s*d*.5,j,w*u(.28,.91),.1,u(.11,.61))
     if u(0,1)<.59:box(shade,x+s*w*.5,y,j,.1,d*u(.4,.94),u(.12,.44))
   col=pick(['cold','rose','ultra','sodium'])
   box(col,x+w*.5,y-d*.5,h*.5-10,.13,.15,h*.97)
   box(col,x,y,h-9.74,.45,.36,.57)
   if u(0,1)<.53:
    for k in range(3):
     box(col,x,y,h-11-k*.73,w+.12,d+.12,.12)
    box('ink',x,y,h-7,1,1,6)
def cabin():
 global data
 for o in car.children:
  if o.name.startswith('glass'):o.hide_render=True
 parts=np.load('inside.npz')
 steer=obj('driver control');steer.parent=car;steer.location=(-.177,-.39,.781)
 for j in [*range(1043,1070),*range(1671,1680),1687,1688]:
  n='trim'
  if j in (1045,1047,1051,1059,1065,1676):n='silver'
  if j in (1048,1054,1056,1062,1064):n='acid'
  if j in (1050,1058,1677,1679,1688):n='gloss'
  v=parts[str(j)+'v']
  if j<1068:v=v-np.array(steer.location)
  o=mesh('cockpit'+str(j),v.tolist(),parts[str(j)+'f'].tolist(),mats[n]);o.parent=steer if j<1068 else car
  if j==1043:o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
 # display route linework and instrument illumination
 for y in [-.7,.7]:box('trim',-.601,y,.747,.59,.453,.112)
 box('trim',-.965,0,.81,.48,1.93,.12)
 box('trim',-.483,0,.423,.11,1.855,.61)
 box('trim',-.07,0,.228,1.77,1.899,.074)
 for j in range(44):
  box('cold' if j<31 else 'rose' if j<39 else 'pane',-.362,-.465+.00591*j,.888,.002,.003,.009)
 for j in range(14):
  box('pane',-.341,-.1+.027*j,.81,.001,.00085,.201)
 for j in range(8):box('pane',-.341,.08,.711+j*.028,.001,.365,.0009)
 for j in range(24):
  box('cold' if j<16 else 'dimblue',-.338,.174+.003*j,.754,.001,.002,.025+.017*sin(j*.32))
 for j in range(28):
  box('rose',-.34,.004+.026*sin(j*.27),.735+.005*j,.001,.003,.0052)
 for i in range(14):
  box('dimblue',-.34,.101+.068*sin(i*.125),.733+.0108*i,.001,.031,.001)
 box('cold',-.411,0,.728,.004,1.71,.003)
 for j in range(38):
  box('trim',-.408,.31+j*.008,.792,.015,.002,.021)
 bundle('interior',car)
 for tx,x,y,z,h,w,col in [('AWD',-.36,-.44,.842,.015,.045,'line'),('K E S T R E L',-.338,.189,.881,.015,.132,'line'),('07',-.338,.198,.819,.049,.111,'acid'),('TANGENCY',-.338,-.048,.888,.012,.086,'cold'),('D',-.36,-.235,.846,.029,.025,'acid'),('KM/H',-.361,-.285,.852,.011,.041,'cold')]:
  letters(tx,(x,y,z),(1,0,0),(0,1,0),col,h,w,parent=car)
 read=letters('156',(-.36,-.341,.848),(1,0,0),(0,1,0),'line',.047,.084,parent=car)
 for s in [-1,1]:
  light((.11,s*.6,1.18),(-.34,0,.74),4.1,rgb('rose' if s<0 else 'cold'),.39,.05,car)
 return steer,read
if 'cab' in A:steer,read=cabin()
for k in car.children:
 if k.name.startswith('water'):k.hide_render=True
def place(p,rot=0):
 for k in p:k.hide_render=False
if 'ramp' in A:exec(open('choirroad.py').read())
elif 'urban' in A:exec(open('basin.py').read())
else:
 street=open('district.py').read().split('# road lines and shoulder')[1].split("exec(open('pursuit.py')")[0]
 exec(street.replace("'ruby'","'rose'").replace("'cyan'","'cold'"))
if 'cab' not in A:letters('KESTREL',(2.587,0,.593),(1,0,0),(0,1,0),'dimwhite',.072,.39,parent=car)
exec(open('sideslip.py').read())
