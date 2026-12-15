# Traffic fleet, local x points backwards
for n,c in [('amber',(.82,.295,.008)),('oyster',(.5,.5,.48)),('copper',(.32,.014,.008)),('indigo',(.019,.05,.117)),('van',(.35,.39,.41)),('coal',(.036,.039,.042)),('pearl',(.21,.26,.3))]:mat(n,c,.48,.27)
mat('marker',(1,.22,.012),.1,.17,7)
mat('brake',(1,.002,.003),.08,.2,5)
mat('beam',(.88,.84,.62),.1,.15,10)
mat('ty',(.009,.009,.011),.03,.53)
mat('blackout',(.002,.004,.008),.19,.22)
mat('chrome',(.37,.41,.46),.82,.24)
def face(n,*ps):
 vs,fs=data.setdefault(n,([],[]));j=len(vs);vs.extend(ps);fs.append(tuple(range(j,len(vs))))
def strip(n,a,b):
 for j in range(len(a)-1):face(n,a[j],a[j+1],b[j+1],b[j])
def cyl(n,x,y,z,r,d,N=32):
 rings=[[(x+r*cos(i*2*pi/N),y+k*d/2,z+r*sin(i*2*pi/N)) for i in range(N+1)] for k in [-1,1]]
 strip(n,*rings)
 for q in rings:face(n,*q[:-1])
def bundle(name,par,bevel=0):
 global data
 obj0=obj(name);obj0.parent=par
 for k,(v,f) in data.items():
  o=mesh(k,v,f,mats[k]);o.parent=obj0
  if bevel and k not in ['ty','chrome','blackout','beam','brake','marker','glass']:
   md=o.modifiers.new('edge','BEVEL');md.width=bevel;md.segments=3;md.harden_normals=True
 data={}
 return obj0
def makefleet(style,col):
 global data
 van=style=='van';hatch=style in ['hatch','suv'];suv=style=='suv';taxi=col=='amber'
 root=obj(style);data={}
 w=.978 if van else .937 if suv else .88
 L=2.55 if van else 2.33 if suv else 2.09 if hatch else 2.39
 H=2.19 if van else 1.74 if suv else 1.53 if hatch else 1.462
 r=.36 if van or suv else .32;R=r+.046
 a=-L+.88;b0=L-(.76 if van or hatch else 1.02)
 c=.99 if van else .893 if suv else .826
 # rounded fascia, shoulders and populated wheel arches
 xx=[-L,-L+.082,-L+.24,a-R-.025,a-R]+[a+R*cos(j*pi/16) for j in range(15,-1,-1)]+[a+R+.025,b0-R-.025,b0-R]+[b0+R*cos(j*pi/16) for j in range(15,-1,-1)]+[b0+R+.025,L-.22,L-.055,L]
 def waist(x):return c+.09*(x+L)/(2*L)-.125*max(0,(-x-1.58)/.79)**1.35-.04*max(x-2,0)
 def width(x):return w-.105*max(0,1-(L-abs(x))/.24)**2-.023*max(0,(-x-1.5))
 for s in [-1,1]:
  prev=None
  for x in xx:
   dist=min(abs(x-a),abs(x-b0))
   floor=r+math.sqrt(max(0,R**2-dist**2)) if dist<=R+.00001 else .168
   k=s*width(x);z=waist(x)
   pts=[(x,k*.972,floor),(x,k,floor+(z-floor)*.39),(x,k*.985,z-.043),(x,k*.89,z+.007),(x,0,z+.038)]
   if prev:strip(col,prev,pts)
   prev=pts
  for x in (a,b0):
   for j in range(16):
    face('trim',*[(x+(R+rr0)*cos(t*pi/16),s*(w-.008),r+(R+rr0)*sin(t*pi/16)) for t,rr0 in [(j,0),(j+1,0),(j+1,.021),(j,.021)]])
  box('trim',(a+b0)/2,s*(w-.031),.17,b0-a-2*R,.065,.095)
  for x in [-.91,.13,b0-.5]:
   box('trim',x,s*(w-.004),.515,.012,.011,.617)
  for x in [-.06,b0-.63]:
   box('chrome',x,s*w,waist(x)-.135,.179,.044,.032)
  box('trim',-.97,s*w,c+.11,.16,.26,.036)
  box(col,-.98,s*(w+.113),c+.154,.177,.176,.103)
  box('glass',-.89,s*(w+.116),c+.155,.01,.164,.083)
 # cabin greenhouse loft, perimeter pillars and inset belt
 x0=-L+(.69 if van else 1.1);x1=x0+(.55 if van else .825);x3=L-(.058 if van else .17 if hatch else .54);x2=x3-(.18 if van else .41 if hatch else .85)
 def sq(x,z,k):return [(x,-k,z-.083),(x,-k*.94,z-.025),(x,-k*.74,z),(x,k*.74,z),(x,k*.94,z-.025),(x,k,z-.083)]
 xa=sq(x0,waist(x0)+.09,w*.955);xb=sq(x1,H-.03,w*.794);xc=sq(x2,H-.031,w*.81);xd=sq(x3,waist(x3)+.09,w*.94)
 strip('glass',xa,xb);strip('glass',xc,xd)
 strip(col,xb,sq((x1+x2)*.5,H,w*.804));strip(col,sq((x1+x2)*.5,H,w*.804),xc)
 for j,s in [(0,-1),(-1,1)]:
  p,q,l,g=[np.array(a0[j]) for a0 in [xa,xb,xc,xd]]
  face('glass',p,q,l,g)
  face(col,p,q,q+[.064,s*.018,.023],p+[.097,s*.018,0])
  face(col,l,g,g+[-.18,s*.014,.016],l+[-.125,s*.012,.023])
  face(col,q,l,l+[0,s*.012,.04],q+[0,s*.012,.04])
  face(col,p,g,g+[0,-s*.011,-.078],p+[0,-s*.011,-.073])
  box('blackout',.11,s*w*.88,(c+H)*.5,.121,w*.18,H-c-.125)
  if van:box(col,1.29,s*w*.886,1.51,2.29,.173,.955)
  if suv:box('trim',.38,s*.55,H+.014,1.63,.047,.06)
  if taxi:box('blackout',.28,s*w,.665,1.32,.022,.085)
 for s in [-1,1]:
  x=s*L;z=waist(x);w0=width(x)
  box(col,x-s*.025,0,(z+.15)/2,.051,1.93*w0,z-.15)
  box('trim',x+s*.014,0,.258,.065,w0*1.83,.119)
  box('blackout',x+s*.021,0,.397,.043,.55,.177)
  box('dimwhite',x+s*.044,0,.4,.012,.423,.113)
  for j in range(6):box('trim',x+s*.052,-.135+.054*j,.401,.01,.026,.06)
  if s<0:
   box('blackout',x-.014,0,z-.167,.056,.836,.201)
   for j in range(4):box('chrome',x-.046,0,z-.22+j*.039,.012,.797,.011)
  for side in [-1,1]:
   y=side*(w0-.185)
   box('blackout',x+s*.028,y,z-.128,.071,.406,.202)
   if s<0:
    for v in [-1,1]:cyl0=box('beam',x-.071,y+.071*v,z-.125,.016,.106,.071)
    box('beam',x-.076,y,z-.066,.01,.337,.017)
    box('marker',x-.057,y+side*.178,z-.122,.042,.027,.123)
   else:
    for dz in [-.059,.046]:box('brake',x+.071,y,z-.128+dz,.019,.353,.036)
    box('brake',x+.069,y+side*.16,z-.14,.031,.035,.142)
    box('brake',x-.076,side*(w0+.064),z-.14,.174,.068,.087)
    box('brake',x+.042,y,.299,.025,.196,.027)
 if taxi:
  box('blackout',.19,0,H+.019,.385,.627,.075);box('marker',.19,0,H+.109,.241,.56,.133)
  for j in range(5):box('trim',.318,(j-2)*.075,H+.109,.012,.036,.065)
 box('ty',.02,0,.32,2*L-.46,w*1.56,.312)
 bundle('coach',root,.025)
 tires=[]
 for x in (a,b0):
  for s in [-1,1]:
   cyl('ty',0,0,0,r,.205);cyl('chrome',0,.098*s,0,r*.725,.022);cyl('blackout',0,.113*s,0,r*.63,.013)
   for j in range(8):
    def spoke(t,R):return (R*r*cos(t*pi/4),s*.123,R*r*sin(t*pi/4))
    face('chrome',spoke(j,.09),spoke(j+.43,.124),spoke(j+.14,.69),spoke(j-.11,.69))
   cyl('chrome',0,.13*s,0,.058,.022,12)
   tire=bundle('hub',root);tire.location=(x,s*(w-.123),r-.01);tires.append(tire)
 return root,tires,r,L
