src=open('night.py',encoding='utf8').read()
early=src.split('for s in [-1,1]:\n for x in range(-240')[0]
early=early.replace('16 if test else 12','5 if test else 10').replace('else 50 if test','else 36 if test').replace('(.032,.063,.13,1)','(.024,.065,.088,1)').replace('=169;','=110;').replace('(.054,.106,.201,1)','(.034,.081,.11,1)').replace('=.62\nsc.view','= .36\nsc.view').replace('(.31,.63,1)','(.038,.58,.94)').replace('(1,.032,.225)','(1,.009,.004)').replace('(.69,.84,1)','(.35,.88,1)').replace('410,cool','235,cool').replace('390,','255,').replace('145,ice','92,ice').replace('(.32,.37,.46),.84,.251','(.31,.36,.4),.83,.21').replace('.42\nsc.view','.51\nsc.view').replace('(.008,.65,1)','(.002,.85,1)').replace('(1,.007,.14)','(1,.003,.001)').replace('(.436,.04,1)','(1,.009,.003)').replace('(.012,.59,1)','(.006,.57,.75)').replace('(.62,.88,1)','(.4,.92,1)').replace('(.22,.48,.81),.69','(.087,.41,.49),.38').replace('(.6,.83,1),1','(.6,.83,1),.7').replace('(1,.5,.22),1.2','(1,.44,.16),.76')
exec(early)
cc.transparent_max_bounces=14
exec(open('commuters.py').read())
exec(src[src.index('font=b.data'):src.index('for s in [-1,1]:\n for i,x in enumerate(range(-216')])
# Each traffic row has its own timed overtake. Drivers to the left and right are staggered.
lane=3.72;speed=31.;closing=.55
rows=[(-36,-1,2),(3,1,3),(27,-1,1),(69,1,0),(94,-1,4),(155,0,5),(169,1,2),(216,-1,3),(231,1,6),(281,0,0),(302,-1,6),(355,1,1),(369,-1,0),(423,0,6),(442,1,4),(499,-1,2),(513,1,5),(555,0,3),(573,-1,1),(634,1,0),(649,-1,4),(701,0,1),(713,1,2),(792,-1,6),(776,1,0),(832,1,4),(861,-1,3),(896,0,1)]
variants=[('sedan','amber'),('suv','oyster'),('hatch','copper'),('sedan','indigo'),('hatch','pearl'),('van','van'),('sedan','coal')]
fleet=[]
for idx,(frm,l,k) in enumerate(rows):
 # build at most once per variant, instance linked geometry
 model=next((m for m in fleet if m[2]==k),None)
 if model:
  old,ow,r,L=model[3:]
  root=obj('traffic');tw=[]
  # recursive duplicate while retaining mesh data
  def duplicate(child,par):
   copy=child.copy();sc.collection.objects.link(copy);copy.parent=par
   if child in ow:tw.append(copy)
   for ch in child.children:duplicate(ch,copy)
  for v in old.children:duplicate(v,root)
 else:root,tw,r,L=makefleet(*variants[k])
 fleet.append((frm,l,k,root,tw,r,L))
print('fleet',len(fleet),flush=True)
for frm,l,k,root,tw,r,L in fleet:
 for s in (-1,1):
  light((-L-.18,s*.63,.59),(-L-4,s*.94,0),84,(1,.83,.58),.069,None,root,'SPOT')
  light((L+.2,s*.64,.63),(L+.78,s*.63,.05),14,(1,.002,.002),.195,None,root,'SPOT')
# street rain / atmospheric mist under the cars
spray=mat('mist',(.14,.24,.28),0,1)
nt=spray.node_tree;ln=nt.links.new
def nd(s):return nt.nodes.new('ShaderNode'+s)
geo=nd('TexCoord');vec=nd('SeparateXYZ');ln(geo.outputs['Generated'],vec.inputs[0])
def op(typ,a,b):
 o=nd('Math');o.operation=typ
 for i,k in enumerate([a,b]):
  if isinstance(k,(float,int)):o.inputs[i].default_value=k
  else:ln(k,o.inputs[i])
 return o.outputs[0]
turb=nd('TexNoise');turb.inputs['Scale'].default_value=4;turb.inputs['Detail'].default_value=3;ln(geo.outputs['Object'],turb.inputs[0])
mask=op('MULTIPLY',op('POWER',op('SUBTRACT',1,vec.outputs[0]),1.6),op('POWER',op('SUBTRACT',1,vec.outputs[2]),2.3))
mask=op('MULTIPLY',op('MULTIPLY',mask,turb.outputs[0]),.78)
mix=nd('MixShader');ln(mask,mix.inputs[0]);ln(nd('BsdfTransparent').outputs[0],mix.inputs[1]);ln(nt.nodes.get('Principled BSDF').outputs[0],mix.inputs[2]);ln(mix.outputs[0],nt.nodes.get('Material Output').inputs[0])
for s in [-1,1]:
 for j in range(1):
  x=1.69;y=s*.84
  vs=[(x,y,.012),(x+.29,y,.24),(x+5,y+s*s*.68,1.11),(x+5,y+s*s*.68,.008)]
  m=mesh('water',vs,[(0,1,2,3)],spray);m.parent=car;m.visible_shadow=False
# road lines and shoulder
data={}
for s in [-1,1]:
 for x in range(-248,249,8):
  box('lane',x,s*lane*.5,-.005,3.32,.122,.003);box('lane',x,s*5.67,-.005,7.98,.14,.003)
  box('yellow',x,s*6.12,-.004,7.95,.067,.004)
  box('concrete',x,s*6.8,.35,7.93,.66,.74);box('dark',x,s*6.76,.747,7.98,.63,.113)
  for z in [.28,.57,.91]:box('pane',x,s*6.48,z,7.93,.13,.066)
  for a in [-3,0,3]:
   box('dark',x+a,s*6.55,.809,.11,.17,.416)
   box('lemon' if x>-57 else 'red',x+a,s*6.396,.485,.189,.033,.097)
  box('dimblue' if x>-57 else 'ruby',x,s*6.411,.587,7.6,.036,.022)
  box('line',x,1.86*s,.003,.139,.071,.011)
 # distance canyon, balconies
 for x in range(-240,235,12):
  h=u(22,68);y=10+u(0,3)
  box('tower',x,s*(y+5),h*.5,11.4,10,h)
  box('blueblack',x,s*9,3,11.99,2,6)
  col=pick(['dimblue','dimwhite','night','dimwarm'])
  for j in range(3,int(h),2):
   box('pane',x,s*(y-.1),j,11.68,.29,.191)
   if j%4==1:box('dark',x+5.77,s*(y+5),j,.18,10,.18)
   for q in range(6):
    if u(0,1)<.43:box(pick([col,col,'night']),x-5+q*1.83,s*(y-.23),j+.6,1.43,.06,u(.15,.94))
   if u(0,1)<.68:box(col,x+5.72,s*(y+4),j+.6,.11,7,.42)
  for j in range(4):
   y0=7.96
   box('streetglass',x-4.5+3*j,s*y0,3.2,2.87,.21,5.7)
   q=x-4.5+3*j
   box('tower',q-1.41,s*7.78,3.3,.21,.47,5.8)
   tint=pick(['dimwarm','dimblue','night'])
   for z in [1.32,1.56,2.71,3.31,4.07,4.27]:
    box(tint,q,s*7.82,z,2.71,.09,.07)
   if j in (1,2):
    box('red' if x%48 else 'line',q,s*7.81,2.11,2.66,.09,.17)
    box('dimwhite',q,s*7.81,2.35,2.68,.09,.041)
   if j==0:box('dimblue',q,s*7.82,3.43,1.72,.1,.78)
   box('cyan' if (x//24)%3 else 'ruby',x-4.5+3*j,s*7.83,4.72,2.8,.04,.053)
  box('dark',x,s*7.79,6,11.94,1.4,.77)
  if x%24==0:
   col=pick(['cyan','red','line','ruby'])
   box('tower',x,s*8.65,13,5,1.5,14)
   box(col,x-2.34,s*7.84,13,.133,.05,13.9)
   letters('\n'.join(pick(['電光','疾走','深夜','光速','未来','東京','高速'])),(x,s*7.79,13),(0,-s,0),(s,0,0),col,11.72,3.8,True)
   for k in range(2):box(col,x+2.27-k*.21,s*7.78,13,.034,.08,12.95)
  if x%24==12:
   letters(pick(['SECTOR   07','UNDERCITY','N E X U S','AXIOM','02   /   EAST']),(x,s*7.54,3.53),(0,-s,0),(s,0,0),pick(['line','ruby']),1.79,10.1)
  if x%36==0:
   for k in range(5):box('ruby',x+5.16,s*8,1.2+.49*k,5.13,.043,.14)
  box('red',x,s*y,h,.2,.16,.35)
# elevated transit lines and approaching light
for s in [-1,1]:
 for i,x in enumerate(range(-224,230,14)):
  if -182<x<-44:continue
  hue='ruby' if (i+(s==1))%4==1 else 'cyan'
  box('dark',x,s*6.76,5.12,.36,.49,10.25,1.71)
  box(hue,x,s*6.49,5.25,.086,.066,7.9,1.32)
  box('concrete',x+.7,s*5.54,8,.36,3.03,.36)
  box('line',x+.7,s*4.88,7.8,.31,1.57,.095)
  if abs(x)<176:
   light((x,s*6.25,4.6),(x,0,.1),770,pink if hue=='ruby' else cool,1.05,4.6)
  if i%3==0:
   box('tower',x,0,11,3.9,33,1.26)
   for j in [-1,1]:
    box('concrete',x+2*j,0,11,.37,33,1.74);box('cyan',x+2.2*j,0,10.66,.14,27,.069)
    for h in [9.68,9.82,10]:box('dark',x+j,0,h,.213,28,.14)
    box('line',x+1.63*j,0,10.17,.157,12,.135)
   for k in [-1,0,1]:box('ruby',x+2.33,3.72*k,10.92,.91,.1,.095)
# vermilion tunnel
for i,x in enumerate(range(-184,-47,4)):
 col='red' if i%10<7 else 'line'
 box('dark',x,0,6.43,4,16,.44)
 for s in [-1,1]:
  box('dark',x,s*6.87,3.26,4,.53,6.49)
  box('pane',x,s*6.58,2.74,3.91,.1,4.15)
  for z in [1.04,1.29,3.16,4.86]:box('tower',x,s*6.47,z,3.97,.18,.09)
  box('red',x,s*6.38,1.34,3.92,.075,.069)
  box('concrete',x,s*6.45,3.69,.76,.62,5.21,1.4)
  box(col,x,s*6.1,3.63,.19,.09,4.96,1.34)
  box(col,x,s*3.92,6.06,3.67,.27,.26)
  box('tower',x,s*2.41,6.03,3.99,.34,.36)
  for k in range(4):box('dimwarm',x+k*.71-1.65,s*6.36,2.59,.212,.081,1.81,.84)
  if i%2==0:light((x,s*5.86,4),(x,0,.1),762,(1,.009,.003) if col=='red' else (.066,.82,1),.86,4.1)
 if i%3==0:
  box('concrete',x,0,5.98,.88,15,.37)
  box(col,x,0,5.72,.28,12,.1)
for x in [138,59,19,-38,-121]:
 for l in (-1,0,1):
  y=l*lane
  for s in (-1,1):
   face('lane',(x-1.83,y,.004),(x-.95,y+s*.79,.004),(x-.38,y+s*.79,.004),(x-1.22,y,.004))
  box('lane',x+.63,y,.003,3.14,.234,.004)
# sun disk and distant city
mat('flare',(1,.014,.003),0,.5,6)
for s in [-1,1]:
 for j in range(65):
  y=u(-75,75);h=u(12,114)*min(1,.13+abs(y)/35);x=s*u(249,302)
  box('tower',x,y,h*.5,9,u(4,10),h)
  for z in range(3,int(h),3):box(pick(['night','dimwarm','dimblue']),x-s*4.56,y,z,.072,u(1,4),.28)
  box('red',x,y,h+.51,.2,.18,1)
 for j in range(130):
  a=(j-64.5)/65
  box('flare',s*342,1,26+a*19,.161,38*math.sqrt(1-a*a),.258 if j<75 else .3)
for k,(v,f) in data.items():mesh(k,v,f,mats[k])
letters('KESTREL',(2.587,0,.593),(1,0,0),(0,1,0),'dimwhite',.072,.39,parent=car)
print('CITY',len(sc.objects),flush=True)
exec(open('alternate_cam.py').read())
