# distance axis, tangent, crossfall
R=124;end=151
def arc(s):
 a=max(0,min(s,end))/R
 grd=min(1,max(0,s/end));z=14.1-13.9*grd**2*(3-2*grd)
 ex=min(0,s)+max(0,s-end)
 p=Vector((-R*sin(a)-ex*cos(a),R*(1-cos(a))+ex*sin(a),z))
 m=Matrix.Rotation(-a,3,'Z')@Matrix.Rotation(-6*13.9/end*grd*(1-grd),3,'Y')@Matrix.Rotation(-.085*sin(grd*pi),3,'X')
 return p,m
def wide(s):
 k=max(0,min(1,(s-5)/39))
 return 1+.47*k*k*(3-2*k)
def pt(s,y=0,z=0):
 y*=wide(s)
 p,m=arc(s)
 return p+m@Vector((0,y,z))
def surf(n,s,t,y1,y2,z1,z2):
 pane(n,[pt(s,y1,z1),pt(s,y2,z2),pt(t,y2,z2),pt(t,y1,z1)])
def static(n,s,y,z,a,d,h):
 p,m=arc(s)
 ps=[p+m@Vector((j*a/2,y*wide(s)+k*d/2,z+l*h/2)) for j,k,l in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]]
 for verts in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:pane(n,[ps[j] for j in verts])
skyline(range(-206,140,22),range(-132,-27,23))
skyline(range(-252,-149,21),range(-24,182,22))
skyline(range(-92,93,22),range(96,215,22))
skyline(range(51,126,25),range(18,90,23))
for k in range(90):
 x=u(-236,65);y=u(-105,182)
 box('tower',x,y,-6,8,8,10)
# non-diverging freeway
box('concrete',-75,-5.98,13.39,480,8.9,1.3)
box('rain',-75,-5.98,14.026,480,8.9,.113)
for s in range(-139,291,7):
 for y in [-9.4,-5.58,-1.86]:box('lane',-s,y,14.096,3.2,.1,.01)
 for y in [-10.06,-1.73]:
  if y==-1.73 and s<30:continue
  box('concrete',-s,y,14.47,7,.47,.79);box('sodium',-s,y,14.912,6.9,.56,.067)
 if s%28==0:
  box('tower',-s,-5.91,6.9,3.5,4,13)
  box('dark',-s,-9.8,17.8,.35,.35,7.6);box('line',-s,-8,21.54,.18,4.1,.14)
 if s%14==0:
  for j in range(4):box('dimwhite',-s-j*1.13,-10.31,13.67,.72,.4,.16)
for s in range(-115,374):
 surf('rain',s,s+1,-2.57,2.57,-.01,-.01);surf('dark',s,s+1,-2.57,2.57,-1.22,-1.22)
 for j in [-1,1]:
  # noise strips
  if j==1 or s>21:
   surf('lane',s,s+1,1.86*j,2.01*j,.004,.004)
   surf('concrete',s,s+1,2.28*j,2.56*j,.79,.79)
   surf('tower',s,s+1,2.56*j,2.56*j,-1.21,.79)
   surf('concrete',s,s+1,2.28*j,2.28*j,-.01,.79)
   surf('acid' if j>0 else 'rose',s,s+1,2.266*j,2.266*j,.56,.606)
   if s%3==0:static('line',s,2.25*j,.24,.356,.036,.083)
   if s%5==0:static('ink',s,j*2.39,.92,.084,.087,.43)
   if s%1==0:pipe('silver',pt(s,j*2.39,1.12),pt(s+1,j*2.39,1.12),.051)
  if s%12==0 and (j==1 or s>=30):
   col='rose' if j<0 else 'cold'
   pipe('tower',pt(s,2.47*j,.72),pt(s,2.63*j,6.48),.112)
   pipe(col,pt(s,2.35*j,1.44),pt(s,2.5*j,5.83),.034)
   static('line',s,2*j,6.51,.13,1.55,.124)
   light(pt(s,2.16*j,5.9),pt(s,0,.1),462,rgb(col),.8,2.2)
 if s in range(35,150,8):
  for k in range(2):
   for t in [-1,1]:
    pane('acid',[pt(s+k*.65-v,-2.19,z) for v,z in [(.0,1.78),(.1,1.78),(.48,1.78+.64*t),(.33,1.78+.64*t)]])
 if s%23==0:static('concrete',s,0,-9,1.63,2.89,15.7)
for y in [-9.8,2.65]:box('chrome',13,y,17.45,.23,.23,7)
box('tower',13,-3.64,20.49,.47,13.2,2.27)
for y,tx,wid,col in [(-5.74,'NORTH    ↑',6.3,'line'),(.06,'07   ↗',3.37,'acid')]:
 box('ink',13.27,y,20.49,.14,wid+.5,2.1)
 letters(tx,(13.42,y,20.49),(1,0,0),(0,1,0),col,1.38,wid)
# arrows on exit lane
for s in [-42,-21,-6,14,37,94,120]:
 for k in [-1,1]:
  pane('lane',[pt(s+a,b*k,.006) for a,b in [(1,0),(0,.77),(-.64,.77),(.32,0)]])
for s in [161,178,195,214,238,257,286,305]:
 static('dark',s,0,9,4,48,1.92)
 for j in [-1,1]: static('rose',s+j*2.1,0,8.61,.16,43,.13)
# connecting undercity deck
for x in range(-189,59,14):
 for y in [-21,39,77]:
  box('tower',x,y,-3,14,8,1.6);box('sodium',x,y+3.95,-2.55,13.62,.14,.1)
# light grid under the flyover
box('oil',0,0,-10.72,780,780,2)
for q in range(-126,94,13):
 for j in range(-24,116,14):
  h=u(1.5,8.7)
  box('tower',q,j,-10+h/2,10.5,11.7,h)
  box('dark',q+1,j,-10+h,5.1,8.3,.86)
  box(pick(['rose','frost','sodium','cold']),q,j+5.74,-10+h,9.73,.17,.11)
  for k in [-4,-2,0,2,4]:
   box(pick(['dimwarm','night','dimblue','dimwhite']),q+k,j+1,-9.93+h,1.14,8,.071)
for q in [-5,16,47,69]:
 box('concrete',-14,q,-1.15,306,6.3,1.28)
 for j in [-1,1]:
  box('rose' if q<27 else 'cold',-14,q+3.13*j,-.38,309,.12,.26)
  for k in range(-131,65,6):
   box(pick(['lemon','dimblue','ruby','line']),k,q+1.31*j,-.41,u(1,5),.24,.14)
for q in range(-94,59,14):
 for z in [2,5,8,11,14,17,20,23]:
  box('dimblue',q,88,z,9.8,.21,.12)
  box('tower',q,89,15,11.4,1.69,30)
for q in range(-197,-170,12):
 for t in [-1,1]:
  box('tower',q,58+23*t,20,10,9,47)
  for z in range(1,42,2):
   box(pick(['dimwhite','night','dimblue']),q+5.1,58+23*t,z,.14,7,.348)
finish_geo()
