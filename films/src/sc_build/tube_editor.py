import install as cut
from install import *
from tubular import U
from deliver_arms import delivery
folder=U/'movie'
# Reuse earlier footage before the new running gear is visible. The outer body conceals it after the fenders arrive.
legacy_read=cv.imread
def read(path,*args):
 p=str(path).replace('\\','/')
 if p.startswith('app/f_') and int(p[-8:-4])>=150:p=str(folder/Path(p).name)
 elif p.startswith('bl_frames/f_') and 150<=int(p[-8:-4])<=370:p=str(U/p)
 elif p.startswith('travel/f_'):
  n=int(p[-8:-4])
  if 500<=n<660:p=str(folder/f'f_{n+200:04}.png')
  if 700<=n<760:p=str(U/'travel'/f'f_{round((n-700)*71/59):04}.png')
 return legacy_read(p,*args)
cv.imread=read
@lru_cache(None)
def met(j):
 if j<2:return json.loads((folder/f'motion_{j}.json').read_text())
 shots=json.loads((U/'travel/cycle_0.json').read_text())
 return [dict(info=shots[round(k*71/59)],step=round(round(k*71/59)*80/71)) for k in range(60)]
cut.data=met
original.counter=lambda f:counter(f)+26*(f>=173)+26*(f>=178)
import inspect
exec(inspect.getsource(original.shot).replace('2,185','2,237').replace('if 195<=i<212','if 195<=i<210').replace('if hood:cmd,part=op,detail',"""if 151<=i<180:cmd,part='component.insert_design','Tubular arms   × 8'
 if hood:cmd,part=op,detail"""),original.__dict__)
original.chapters[4]=(150,'Independent suspension','component.insert_design','33_spring_segment.scprt   × 64')
film.out=delivery
exec(inspect.getsource(film.export).replace('kestrel_build_motion_','kestrel_tubular_').replace('install_score.wav','tubular/score.wav').replace('range(k,k+24)','range(k,min(k+24,len(timeline)))'),film.__dict__)
def musicbed():
 with wave.open('install_score.wav') as w:x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)
 n=(len(stage)-1560)*2000
 i=20*48000
 out=np.concatenate([x[:i],x[i-n:i],x[i:]])
 u=np.linspace(0,1,1680)[:,None];u=u*u*(3-2*u)
 out[i-len(u):i]=x[i-len(u):i]*(1-u)+x[i-n-len(u):i-n]*u
 assert len(out)==len(stage)*2000
 with wave.open(str(U/'score.wav'),'wb') as w:
  w.setparams((2,2,48000,len(out),'NONE','not compressed'));w.writeframes(out.round().astype('<i2').tobytes())
def tube(j,k):
 end=[26,39][j]
 title=['Upper control arm','Lower control arm'][j]
 feature=round(1+(end-1)*min(1,k/53))
 im=cv.imread(str(folder/f'f_{1000+j*100+feature:04}.png'))
 bar=cv.resize(im[1336:1387,6:2554],(1780,36),interpolation=cv.INTER_AREA)
 im=im[188:1268,320:2240].copy()
 im[1030:,1840:]=im[1029,1839]
 im[-230:]=plate(im[-230:],bottom);im[:193]=plate(im[:193],top)
 p=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));d=ImageDraw.Draw(p)
 mark(p,68,48,58)
 txt(d,143,75,'SolidCraft','b',40);d.line((377,58,377,98),fill='#526784',width=2)
 txt(d,407,78,'KESTREL GT','c',27);txt(d,1852,76,f'{feature} / {end} FEATURES','c',29,white,'rm')
 txt(d,70,932,title,'b',45);txt(d,72,989,'PART HISTORY    /    SOLIDCRAFT MCP','c',24,muted)
 phases=[[(1,'Pivot sleeves & tubes'),(9,'Coped tube ends'),(14,'Bushings & ball joint')],[(1,'Pivot sleeves & tubes'),(7,'Damper bridge & clevis'),(19,'Coped tube ends'),(27,'Bushings & ball joint')]][j]
 txt(d,1849,936,next(n for l,n in reversed(phases) if feature>=l),'b',33,'#a8cdff','rm')
 txt(d,1849,988,'33_wish_'+['upper','lower'][j]+'_l.scprt','m',26,white,'rm')
 im=cv.cvtColor(np.asarray(p),cv.COLOR_RGB2BGR);im[1018:1054,70:1850]=bar
 return im
def render_frame(i,m):
 key,j,k=stage[i]
 if key=='arm':return tube(j,k)
 if key=='weld':return weld(k)
 return cut.render(i,m)
def setup(include):
 new=[('arm',0,k) for k in range(60)]
 if include:new+=[('weld',0,k) for k in range(60)]
 new+=[('arm',1,k) for k in range(60)]
 stage[420:420]=new
 film.timeline=stage;film.render=render_frame
 musicbed()
def test_frames(nums,mode):
 frames=[cv.resize(render_frame(i,mode),(321,181),interpolation=cv.INTER_AREA) for i in nums]
 cv.imwrite('tube_proof.jpg',np.vstack([np.hstack(frames[j:j+4]) for j in range(0,len(nums),4)]),[cv.IMWRITE_JPEG_QUALITY,95])
