# street level / the arcade
random.seed(393)
bg.inputs[0].default_value=(.155,.018,.118,1)
# industrial palette
for ob in sc.objects:
 if ob.type=='LIGHT' and ob.parent==car and ob.data.type=='AREA':
  if ob.location.y>1:ob.data.color=rgb('rose')
  elif ob.location.y<0:ob.data.color=rgb('cold')
for k in ['blueblack','tower','concrete','dark','streetglass','pane','oil','ink']:
 for sh in mats[k].node_tree.nodes:
  if sh.type=='EMISSION':sh.inputs[0].default_value=(.089,.018,.124,1)
def arcwire(a,b,sag,diam,col='ink'):
 def cp(j):return Vector(a).lerp(Vector(b),j)+Vector((0,0,-sag*4*j*(1-j)))
 for j in range(9):pipe(col,cp(j/9),cp((j+1)/9),diam,4)
def boardtext(label,pt,side,col,h,w,jp=False):
 letters(label,pt,(0,-side,0),(side,0,0),col,h,w,jp)
def eye(x,sg,h):
 # anamorphic advertising display, iris and radial LED segments
 y=sg*8.11
 box('ink',x,y+sg*.19,h,16.88,.34,7.41)
 for k in range(71):
  j=(k-35)*.068;r=math.sqrt(max(0,1-(j/2.45)**2))
  box('rose' if k<46 else 'sodium',x,y,h+j,13.9*r*r**.34,.028,.055)
  box('ink',x,y-.041*sg,h+j,4.7*r,.039,.057)
  if abs(j)<1.42:box('cold',x,y-.088*sg,h+j,2.8*math.sqrt(1-(j/1.42)**2),.032,.045)
  if abs(j)<.95:box('ink',x,y-.125*sg,h+j,1.81*math.sqrt(1-(j/.95)**2),.032,.05)
 for j in range(60):
  th=j*pi/30
  def ar(r):return (x+r*cos(th),y-.151*sg,h+r*sin(th))
  pipe('acid' if j%5==0 else 'teeth',ar(1.62),ar(2 if j%5 else 2.32),.031,4)
 box('line',x-.56,y-sg*.17,h+.56,.44,.04,.27)
 for d in [-1,1]:
  for j in range(3):
   box('rose',x+7.96*d,y-.11*sg,h-2+j*1.97,.14,.07,1.76,d*.5)
  box('rose',x,y-.11*sg,h+d*3.42,16.78,.07,.063)
# zebra stripes, concrete paint and cross drains
for z in [-1,1]:
 for x in range(-30,299,6):
  box('lane',x,z*1.86,-.004,2.96,.115,.004)
  for y in [5.79,5.97]:box('yellow',x,z*y,-.003,5.91,.062,.004)
  for y in [6.57,7.38]:box('concrete',x,y*z,.049,5.976,.8,.167)
  box('dark',x,6.73*z,.16,5.9,.13,.081)
  if x%24:
   box('dark',x,z*6.41,.494,.16,.16,1.03)
   box('sodium',x,z*6.41,.761,.17,.172,.114)
  if x%12==0:
   for j in range(5):
    box('dark',x+.37*j,z*6.048,.002,.156,.24,.004)
    box('dimwarm',x+.373*j,z*6.082,.006,.026,.19,.003)
for x in [34,88,148,221]:
 for j in range(-8,9):box('lane',x,j*.716,.002,3.7,.352,.004)
 box('lane',x+3,0,.003,.19,12.4,.006)
# Industrial buildings
for s in [-1,1]:
 skyline(range(-56,323,21),[s*31,s*59])
 for x in range(-30,306,12):
  ii=(x+30)//12
  h=u(23,69);col=pick(['rose','ultra','acid','sodium','cold','rose'])
  box('tower',x,s*14.9,h*.5,11.94,10,h)
  if ii%6!=3:
   box('concrete',x,s*9.83,4.6,11.92,2.76,9.42)
   # shutters / shop
   for k in [-1,1]:
    sh=pick(['night','frost','dimwarm','ruby','night','night'])
    box('ink',x+k*2.94,s*8.34,1.9,5.69,.43,3.55)
    box(sh,x+k*2.94,s*8.09,1.7,5.42,.12,2.85)
    for m in range(5):box('ink',x+k*2.94+(m-2)*1.04,s*7.997,1.7,.121,.12,3.14)
    for j in range(7):box('pane',x+k*2.94,s*7.91,.42+j*.416,5.49,.1,.051)
   box('dark',x,s*7.7,3.54,11.96,1.95,.52)
   box(col,x,s*6.67,3.53,11.89,.162,.117)
   for j in range(12):
    box('dark',x-5.5+j,s*7.64,3.18,.107,1.9,.19)
    if ii%4==1:
     box('red',x-5.51+j,s*7.1,2.68,.433,.51,.688);box('ink',x-5.51+j,s*7.1,2.98,.296,.31,.19);box('dark',x-5.51+j,s*7.1,2.19,.106,.106,.24)
   box('ink',x,s*8.17,5,11.91,1.1,2.32)
   boardtext(pick(['深夜食堂','電脳市場','不夜城','地下鉄','東京電力','自動車','発電所','中央区','疾走','高電圧']),(x,s*7.54,4.95),s,col,1.94,10.48,True)
  for j in range(8,int(min(50,h)),2):
   box('ink',x,s*9.71,j,11.97,.58,.312)
   for k in range(6):
    if u(0,1)<.77:box(pick(['night','dimblue','dimwhite','dimwarm','night']),x-5+2*k,s*9.69,j+1,1.73,.53,u(.29,1.16))
  # piping and utility gantries
  for a in [-5.55,-5.23,5.73]:
   pipe('silver',(x+a,s*8.81,4),(x+a,s*8.81,h*.85),.12)
   for z in [6,9,13,16,19]:box('dark',x+a,s*8.84,z,.38,.31,.17)
  if ii%4==1:eye(x+2,s,11.03)
  else:
   for k in range(2):
    width=u(1.42,3.1);ym=s*(7.37+k*.52);xs=x-4.9+k*4.1;height=u(9.2,19.7)
    hue=pick(['rose','acid','cold','ultra','sodium'])
    box('ink',xs,ym,6.36+.5*height,width,.91,height)
    box(hue,xs-width*.461,ym-s*.48,6.36+.5*height,.069,.055,height-.24)
    boardtext('\n'.join(pick(['電光','夜明け','超高速','中央市場','ネオン','空中都市','未来','機械','音楽','雷鳴','地獄'])),(xs,ym-.59*s,6.36+.46*height),s,hue,height*.79,width*.84,True)
   for j in range(5):box(col,x+3,s*8.48,9.23+j*.741,3.92,.61,.206)
  if ii%2==0:
   for n in range(4):arcwire((x-3+n*.051,7.1*s,8.1+n*.137),(x+21+n*.12,7.1*s,9+n*.28),1+.23*n,.053)
  # hard shadows and floodlights, curbs
  pipe('ink',(x,s*6.55,0),(x,s*6.55,10),.111)
  pipe('oil',(x,s*6.55,6),(x,s*5.55,6.61),.127)
  box('teeth',x,s*5.14,6.63,.31,1.01,.1)
  light((x,6.19*s,3.89),(x-.46,0,.55),u(530,1200),rgb(col),1.92,3.1)
  box('ink',x,s*6.55,1.12,.51,.51,2.21)
  for z in [.54,1.34]:box('acid',x,s*6.55,z,.543,.54,.21)
 for x in range(-20,286,27):
  for j in range(6):
   arcwire((x+j*.28,-7,11.41+j*.18),(x+j*.52,7,10.52+j*.3),1.46+.38*cos(j*1.82),.049)
for x in [26,77,116,187,242]:
 box('ink',x,0,13.5,3.5,29,2.5)
 for j in [-1,1]:
  box('rose',x+j*1.81,0,12.71,.13,25,.093)
  box('frost',x+j*1.78,0,14,.18,25,.32)
  for k in range(14):box('tower',x+j*1.92,k*1.4-9.1,13.31,.37,.205,2,1.2)
 for y in [-6.51,6.51]:box('tower',x,y,6.09,.91,.61,12.21,2.6)
for x in [56,138,203]:
 pipe('ink',(x,-6.66,5.79),(x,6.66,5.79),.086)
 for y in [-3.72,0,3.72]:
  box('ink',x,y,5.43,.29,1.25,.43)
  box('cold',x,y+.421,5.43,.33,.31,.31)
  box('dimblue',x,y-.421,5.43,.33,.31,.31)
 for s in [-1,1]:
  box('ink',x,6.1*s,4.94,.15,.15,1.87)
# horizon
for s in [-1,1]:
 for i in range(25):
  x=-51-u(0,24) if s<0 else 315+u(0,24);y=u(-68,68);h=u(24,140)
  box('dark',x,y,h*.5,8,8,h);box('rose',x-4*s,y,h*.5,.2,.26,h)
finish_geo()
