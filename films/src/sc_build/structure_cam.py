from members import *
def cam(y,p,d,x,t,z):
 c=camera(y,p,d,z,x);c['target'][1]=t;return c
def ease(t):return t*t*(3-2*t)
def viewcam(j,k):
 u=k/(zones[j][2]-1)
 if j==0:
  f=ease(u);return cam(1.01-.225*f,.54-.321*f,5220+2290*f,150-30*f,0,355+336*f)
 if j==1:return cam(.785+.095*math.sin(math.pi*u),.219+.20*math.sin(math.pi*u),7510-520*math.sin(math.pi*u),120,0,691)
 return cam(.785-.355*math.sin(math.pi*u),.219+.143*math.sin(2*math.pi*u),7510-515*math.sin(math.pi*u),120,0,691+128*math.sin(math.pi*u))
