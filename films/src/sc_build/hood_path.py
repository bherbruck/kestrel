import math
def curve(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def pose(k,bl=False):
 t=curve((k-9)/47)
 a=curve(k/51)
 s=curve((k-2)/16)
 lift=732*(1-curve((k-50)/21))
 gap=72*(1-s)
 z=.23545664
 n=.97188485
 y0=1.57079633;p0=1.333108
 yaw=y0+((math.pi/4+.026*math.sin(540*.012)if bl else .7854)-y0)*a
 pitch=p0+((.214+.012*math.cos(540*.009) if bl else .219)-p0)*curve((k-1)/51)
 h=curve(29/58)
 end=(7620+1050*h if bl else 7510+950*h)
 dis=(565 if bl else 601)*(1-t**1.94)+end*t**1.94
 # Camera follows the small badge until the full panel enters the shot.
 focal=curve((k-18)/38)**1.85
 target=[(-2055.445-gap*z)*(1-focal)+120*focal,0,(720+gap*n+lift)*(1-focal)+(698+350*h if bl else 691+365*h)*focal]
 return dict(yaw=yaw,pitch=pitch,distance=dis,target=target,fov=.5),[0,0,lift],[-gap*z,0,lift+gap*n]
