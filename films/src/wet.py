from pathlib import Path
import os,sys,numpy as np, time
sys.path[:0]=['waterlib','fxlib']
import moderngl as gl, cv2 as cv
cv.setNumThreads(3)
W,H=1920,816
rig=np.load('wet_rig.npz');samples=rig['samples']
source=np.load('car.npz')
ctx=gl.create_standalone_context(require=330)
depth=ctx.program(vertex_shader="""#version 330
uniform mat4 T;
in vec3 p;
void main(){gl_Position=T*vec4(p,1);}
""", fragment_shader="""#version 330
out vec4 F;
void main(){F=vec4(0);}
""")
def matrix(prog,name,v):prog[name].write(np.array(v.T,dtype='f4').tobytes())
def group(src,static=False):
 a={}
 for k in src.files:
  if not k.endswith('_v'):continue
  vs,fs=src[k],src[k[:-2]+'_f']
  tag='' if static else k[:-2] if k[-3]!='0' else 'body'
  if tag and tag!='body':
   j=int(tag[-1])
   vs=vs-np.array([-1.20 if j<3 else 1.60,-.845 if j%2 else .845,.33],dtype=np.float32)
  if tag not in a:a[tag]=[]
  a[tag].append((vs,fs))
 vas=[]
 for tag,parts in a.items():
  ps=[];faces=[];n=0
  for v,f in parts:ps.append(v);faces.append(f+n);n+=len(v)
  bv=ctx.buffer(np.array(np.vstack(ps),dtype='f4').tobytes());bf=ctx.buffer(np.array(np.vstack(faces),dtype='u4').tobytes())
  vas.append((tag,ctx.vertex_array(depth,[(bv,'3f','p')],index_buffer=bf)))
 return vas
obstacles=group(source)+group(rig,True)
texture=ctx.texture((W,H),4,dtype='f2')
zbuf=ctx.depth_renderbuffer((W,H))
fb=ctx.framebuffer([texture],zbuf);fb.use()
particle=ctx.program(vertex_shader="""#version 330
uniform mat4 P,Q;
uniform float F;
in vec3 emission, launch, up, co;
in vec4 seed;
in vec2 corner;
out vec2 uv;
flat out vec4 color;
void main(){
 float age=(F-seed.w)/24.;
 float decay=exp(-age*1.84);
 vec3 center=emission+launch*(1.-decay)/1.84+up*(seed.x*age-5.55*age*age);
 vec3 velocity=launch*decay+up*(seed.x-11.1*age);
 vec4 head=P*vec4(center,1);
 vec4 last=Q*vec4(center-velocity/24.,1);
 vec2 pixels=vec2(960,408);
 vec2 trail=(head.xy/head.w-last.xy/last.w)*pixels;
 float rad=seed.y*1520./max(head.w,2.);
 float mist=step(.023,seed.y);
 float halfwidth=clamp(rad,0.62,43.);
 float motion=min(22.,length(trail)*.104);
 float extent=halfwidth+motion;
 vec2 dx=normalize(trail+vec2(.001,0));
 vec2 delta=corner.x*extent*dx+corner.y*halfwidth*vec2(-dx.y,dx.x);
 gl_Position=head;
 gl_Position.xy+=delta/pixels*head.w;
 uv=corner;
 float height=.04+seed.x*age-5.55*age*age;
 float opacity=seed.z*min(1.,rad/.72)*smoothstep(-.03,.065,height);
 opacity*=1.-smoothstep(.24,.81,age);
 opacity*=smoothstep(0.,.032,age);
 if(head.w<=.15 || height<=-.03 || age<0.)gl_Position=vec4(2,2,2,1);
 color=vec4(co,1)*opacity;
}
""",fragment_shader="""#version 330
flat in vec4 color;
in vec2 uv;
out vec4 frag;
void main(){
 float q=1.-dot(uv,uv);
 if(q<0.)discard;
 frag=color*(q*q);
}
""")
# deterministically advect each parcel from the original tire pose
def emit():
 rng=np.random.default_rng(612)
 count=145
 index=np.repeat(np.arange(16*(324-303),16*(504-303)),count*2)
 value=samples[index]
 side=np.tile(np.repeat([-1.,1.],count),len(index)//(2*count))
 N=len(index)
 r=lambda:rng.random(N)
 v=lambda:rng.standard_normal(N)
 col=lambda a:a[:,None]
 frame=index/16+303+r()/16
 forward=value[:,15:24].reshape(-1,3,3)[:,:,0];vertical=value[:,15:24].reshape(-1,3,3)[:,:,2]
 lateral=value[:,15:24].reshape(-1,3,3)[:,:,1]
 bx=value[:,3:12].reshape(-1,3,3)[:,:,0];by=value[:,3:12].reshape(-1,3,3)[:,:,1]
 strength=value[:,24]
 speed=(samples[index+1,25]-samples[index-1,25])*192
 intensity=np.interp(frame,[324,336,348,356,368,386,424,440,457,467,473,481,493,504],[0,.06,.18,.42,1,1,1,.97,.69,.40,.39,.26,.11,0])
 start=value[:,:3]+bx*col(1.672+r()*.125)+by*col(side*(.872+.055*v()))+vertical*col(.03+.056*r())
 # turbulent streams, low sheets of lateral water, high ballistic drops and backlit air
 kind=r();mist=kind<.116; sheet=(kind>=.116)&(kind<.58)
 gust=np.sin(frame*1.71+side*4)*.38+np.sin(frame*4.7+side)*.23
 back=np.clip(9.55+v()*4.3+gust,1,19)
 widen=(.06+1.04*r())*(.79+.34*strength)
 out=side*(1.55+8.66*widen+1.41*v()+gust)
 vel=forward*col(-speed+back)+lateral*col(out-1.94*strength)
 vz=(np.where(mist,3.36+1.1*v(),np.where(sheet,1.08+1.8*r()-.37*gust,3.45+v()*1.53))+gust).clip(.56,7.11)
 # water peels sideways off rotating tread as well as down the road
 split=(.24+.76*r())*strength
 vel+=col(split)*(col(back)*(bx-forward)+col(out)*(by-lateral))
 vz*=.78+.36*intensity
 radius=np.where(mist,.058+.137*r(),np.clip(np.exp(v()*.46)*.0066,.0015,.019))
 # highlights pick up cyan and rose from the active barrier lights
 phase=np.cos(value[:,25]*2*np.pi/12)
 light=.72+.30*phase+.11*gust
 tint=np.clip(.5+side*.31+v()*.16,.0,1.)
 color=np.column_stack([.89-.42*tint,.47+.42*tint,.72+.23*tint])
 color+=col(.19*r())
 glint=r()
 alpha=np.where(mist,.016*(.71+.6*r()),np.where(glint>.971,1.12,.127+.18*r()))
 alpha*=light*intensity
 data=np.column_stack([start,vel,vertical,color,vz,radius,alpha,frame]).astype('f4')
 return data
particles=emit()
quad=ctx.buffer(np.float32([[-1,-1],[1,-1],[-1,1],[1,1]]).tobytes())
buf=ctx.buffer(reserve=160000*16*4)
va=ctx.vertex_array(particle,[(quad,'2f','corner'),(buf,'3f 3f 3f 3f 4f /i','emission','launch','up','co','seed')])
def render(f):
 key=str(f);P=rig['proj'+key]
 prev=rig['proj'+str(f-1)] if f not in (336,396,432,468) else 2*P-rig['proj'+str(f+1)]
 fb.clear(0,0,0,0,depth=1)
 ctx.enable_only(gl.DEPTH_TEST)
 for tag,a in obstacles:
  matrix(depth,'T',P@rig[tag+key] if tag else P)
  a.render()
 ctx.enable(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE
 fb.depth_mask=False
 matrix(particle,'P',P);matrix(particle,'Q',prev);particle['F']=float(f)
 start,end=np.searchsorted(particles[:,15],[f-20,f],side='right')
 buf.write(particles[start:end].tobytes())
 va.render(mode=gl.TRIANGLE_STRIP,vertices=4,instances=int(end-start))
 fb.depth_mask=True
 raw=np.frombuffer(fb.read(components=4,dtype='f4'),np.float32).reshape(H,W,4)[::-1].copy()
 return raw
def combine(im,raw):
 a=raw[:,:,3:4].clip(0,60)
 mix=1-np.exp(-a*1.06)
 water=(raw[:,:,2::-1]*259/(a+.00001)).clip(0,255)
 rgb=im*(1-mix)+water*mix
 halo=cv.GaussianBlur(cv.resize(water*mix,(W//4,H//4)),(0,0),1.7)
 return np.uint8(np.clip(rgb+cv.resize(halo,(W,H))*.13,0,255))
def make(f):
 p=Path('deluge');p.mkdir(exist_ok=True)
 im=cv.imread(f'choir_frames/f_{f:04d}.png')
 spray=render(f)
 out=combine(im,spray)
 cv.imwrite(str(p/f'f_{f:04d}.png'),out,[cv.IMWRITE_PNG_COMPRESSION,2])
if __name__=='__main__':
 for f in ([int(x) for x in sys.argv[1:]] or [348,361,371,396,409,423,432,440,454,468,477,487]):make(f)
