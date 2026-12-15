import motion_film as film
from motion_film import *
dest=O/'assembly'/'build_then_install';dest.mkdir(exist_ok=True)
film.out=dest
moves=Path('travel')
stage=[]
for f in range(840):
 if f in (60,90,180,210,300):
  if f==210:stage.extend(('motion',2,k) for k in range(60))
  p=[60,90,180,210,300].index(f)
  stage.extend(('detail',p,k) for k in range(135 if p<=1 else 90))
 if f==240:
  for test in (0,1):stage.extend(('motion',test,k) for k in range(60))
 stage.append(('assembly',0,f))
assert len(stage)==1560
def score():
 with wave.open('audio_1.wav') as w:
  x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)
 mix=np.concatenate((x[:1440000],x))
 n=380
 u=np.linspace(0,1,n)[:,None]
 mix[1440000-n:1440000]*=np.cos(np.pi/2*u)
 mix[1440000:1440000+120]*=np.sin(np.pi/2*np.linspace(0,1,120)[:,None])
 with wave.open('install_score.wav','wb') as w:
  w.setparams((2,2,48000,len(mix),'NONE','not compressed'))
  w.writeframes(mix.round().astype('<i2').tobytes())
def master(i,mode):
 im,op,desc=raw(i,mode)
 # Push toward the open mount before each part. Move with the installed upright.
 for left,right,x,y,maxz in [(48,60,960,654,1.64),(79,90,1232,566,1.84),(168,180,759,705,1.81),(196,210,802,727,2.62),(231,240,850,656,1.32),(287,300,1015,650,1.57)]:
  if left<=i<right:
   u=smooth((i-left)/(right-left-1))
   z=1+(maxz-1)*u
   cx=960+(x-960)*u*maxz/z
   cy=540+(y-540)*u*maxz/z
   return zoom(im,cx,cy,z),op,desc
 return im,op,desc
original.image_for=master
original.chapters[2]=(90,*original.chapters[2][1:])
original.chapters[5]=(210,*original.chapters[5][1:])
@lru_cache(3)
def data(j):return json.loads((moves/f'motion_{j}.json').read_text())
def extra(num,label,command,detail,caption,units,progress,vals=None):
 im=cv.imread(str(moves/f'f_{num:04}.png'))[188:1268,320:2240].copy()
 im[1032:,1842:]=im[1030,1841]
 im[-230:]=plate(im[-230:],bottom)
 im[:193]=plate(im[:193],top)
 pic=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));d=ImageDraw.Draw(pic)
 mark(pic,68,48,58);txt(d,143,75,'SolidCraft','b',40)
 d.line((377,58,377,98),fill='#526784',width=2)
 txt(d,407,78,'KESTREL GT','c',27)
 txt(d,1852,76,units,'c',29,white,'rm')
 txt(d,70,945,label,'b',45)
 txt(d,72,1009,caption+'    /    SOLIDCRAFT MCP','c',24,muted)
 txt(d,1849,948,command,'c',31,'#a8cdff','rm')
 txt(d,1849,1007,detail,'m',26,white,'rm')
 d.rectangle((70,1047,1850,1050),fill='#394354')
 d.rectangle((70,1047,70+int(1780*progress),1050),fill=blue)
 if vals:
  for idx,(name,val,maximum) in enumerate(vals):
   cy=944+61*idx
   txt(d,787,cy,name,'c',24,muted)
   txt(d,1100,cy,f'{val:+.1f}°','c',26,white,'rm')
   d.rounded_rectangle((1128,cy-4,1376,cy+4),4,fill='#354762')
   d.line((1252,cy-10,1252,cy+10),fill='#8fa6ca',width=2)
   x=1252+round(val/maximum*124)
   d.line((1252,cy,x,cy),fill=blue,width=6)
   d.ellipse((x-7,cy-7,x+7,cy+7),fill=white)
 return cv.cvtColor(np.asarray(pic),cv.COLOR_RGB2BGR)
def rig(j,k):
 d=data(j)[k];joint=[s['values'][0]['value'] for s in d['info']['values']]
 assert len(joint)==5
 vals=[('FL arm',joint[0],7.5),('FR arm',joint[1],7.5)]
 if j==0:vals=[('Column',joint[4],250)]
 labels=['Front steering','Turn & compress','Suspension travel']
 desc=['Steering sweep','Turn and compress','Cross articulation']
 return extra(500+j*100+k,labels[j],'motion.play',desc[j],'MOTION STUDY',f"STEP {d['step']:02d} / {96 if j==1 else 80}",k/59,vals)
def detail(j,k):
 c=cuts[j]
 if j==0:
  if k<86:return part(c,k)
  if k<119:return extra(2032-(k-86),'Traction battery','solid.move','Pack lid','COVER INSTALLATION','02_traction_pack.scprt',(k-86)/32)
  return part(c,87+min(17,k-119))
 if j==1:
  if k<64:return part(c,min(61,k))
  if k<88:return extra(4023-(k-64),'Electric drive unit','solid.move','Inverter cover','COVER INSTALLATION','04_edrive.scprt',(k-64)/23)
  return part(c,63+round((k-88)*41/46))
 return part(c,k)
def render(t,mode):
 key,j,k=stage[t]
 if key=='motion':return rig(j,k)
 if key=='detail':return detail(j,k)
 return original.shot(k,mode)
film.timeline=stage;film.render=render
def review():
 frames=[(58,142,149,174,193,211),(224,285,294,310,325,344),(449,506,562,569,585,615),(646,695,744,765,795,827),(847,869,929,975,1018,1039)]
 out=[]
 for row in frames:
  out.append(np.hstack([cv.resize(render(i,'solidcraft'),(245,138),interpolation=cv.INTER_AREA) for i in row]))
 cv.imwrite('edit_check.jpg',np.vstack(out),[cv.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
 score()
 if sys.argv[1]=='test':review()
 else:
  for m in sys.argv[1:]:film.export(m)
