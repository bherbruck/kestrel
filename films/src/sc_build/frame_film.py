from finish_tubes import *
from build_struct import schedule,zones,parts,included,F
extra=F/'closeups'
import inspect
original.counter=counter
folderout=O/'assembly'/'frame_build';folderout.mkdir(parents=True,exist_ok=True)
film.out=folderout
# Map the edit onto the original 96 BPM take. Motion studies keep every source frame.
stage.clear()
def section(tag,n,st=0):
 stage.extend((tag,st,k)for k in range(n))
def linear(i,j,n):
 for k in np.linspace(i,j-1,n):stage.append(('original',0,round(float(k))))
def carshot(i,j,n):
 for k in np.linspace(i,j-1,n):stage.append(('outer',0,round(float(k))))
section('structure',135,0)
section('cells',165)
carshot(60,90,15)
linear(225,360,105)
carshot(90,150,45)
section('upper',60);section('lower',60)
carshot(150,180,20)
section('upright',80)
carshot(180,210,20)
section('motion',60,2)
section('wheel',75)
carshot(210,240,20)
section('motion',60,0);section('motion',60,1)
section('structure',60,1)
section('cabin',75)
carshot(300,327,20)
section('structure',210,2)
carshot(393,419,15)
carshot(419,434,30)
carshot(434,473,30)
section('door',90)
carshot(473,504,26)
carshot(504,600,96)
carshot(600,636,24)
carshot(636,840,204)
assert len(stage)==1860
def stamp(im,title,key,detail,meta,prog,left='AI AGENT REPLAY    /    SOLIDCRAFT MCP'):
 im=im.copy()
 im[-230:]=plate(im[-230:],bottom)
 im[:193]=plate(im[:193],top)
 p=Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB));d=ImageDraw.Draw(p)
 mark(p,68,48,58);txt(d,143,75,'SolidCraft','b',40)
 d.line((377,58,377,98),fill='#526784',width=2)
 txt(d,407,78,'KESTREL GT','c',27)
 txt(d,1852,76,meta,'c',29,white,'rm')
 txt(d,70,945,title,'b',45);txt(d,72,1009,left,'c',24,muted)
 txt(d,1849,948,key,'c',31,'#a8cdff','rm');txt(d,1849,1007,detail,'m',26,white,'rm')
 d.rectangle((70,1047,1850,1050),fill='#394354')
 d.rectangle((70,1047,70+round(1780*prog),1050),fill=blue)
 return cv.cvtColor(np.asarray(p),cv.COLOR_RGB2BGR)
@lru_cache(24)
def closeup(tag,k):
 src=legacy_read(str(extra/f'{tag}_{k:03}.png'))
 if src is None:raise Exception((tag,k))
 return src
def matte(im):
 # Composite the rendered viewport on the same navy used by the desktop shots.
 a=closeup('seed',0)[:,0:1,:]
 if im.shape[:2]!=(1080,1920):a=cv.resize(a,(1,len(im)),interpolation=cv.INTER_LINEAR)
 mask=cv.inRange(cv.absdiff(im,np.broadcast_to(a,im.shape).copy()),(0,0,0),(5,5,5))
 b=im.copy();b[mask>0]=[34,23,20]
 return b
def presentation(tag,k,caption,cmd,part,meta,prog):
 im=matte(closeup(tag,k))
 if im.shape[1]!=1920:im=cv.resize(im,(1920,1080),interpolation=cv.INTER_CUBIC)
 return stamp(im,caption,cmd,part,meta,prog,'SOLIDCRAFT MCP    /    PART STUDY')
def power(k):
 if k<9:return cut.detail(0,k)
 if k<45:
  m=round((k-9)*22/35)
  return presentation('seed',m,'Battery module','solid.box' if m<=12 else 'Module hardware','M01   /   12 cells','MODULE 01',k/164)
 if k<105:
  m=min(54,k-45)
  return presentation('pack',m,'Traction battery','solid.pattern.rectangular' if m<18 else 'explode.show','4 rows   ×   3 modules' if m<18 else 'Module installation','12 MODULES' if m>=11 else '01 MODULE',k/164)
 if k<135:
  return cut.detail(0,86+round((k-105)*32/29))
 return presentation('lidfix',min(22,round((k-135)*22/25)),'Battery lid','Lid fasteners','02_traction_pack.scprt','24 FIXINGS',k/164)
def panel(k):
 if k<44:
  m=round(k*47/43)
  a=.1+33.490384*smooth((m-8)/26)
  return presentation('forming',m,'Front door skin','sheet.fold','FL door belt',f'BEND   {a:05.2f}°',k/89)
 m=round((k-44)*48/45)
 return presentation('trim',m,'Door assembly','explode.show','Glass, mirror & hinges','18_fl_door.scprt',k/89)
@lru_cache(None)
def pathdata(which):
 pre,after,*_=sample(which)
 delta=cv.absdiff(pre,after).max(axis=2)
 y,x=np.where((delta>16)&(after[:,:,2].astype(int)-after[:,:,0]>35))
 if which==2: # The sleeve has a curved fillet
  c=(np.arctan2(y-364,x-576)+np.pi)%(np.pi*2)
 else:c=x.astype(float)
 return pre,after,y,x,c
def seam(which,k):
 pre,after,y,x,c=pathdata(which)
 u=smooth((k-.16)/.56)
 if u==0:return pre
 if u==1:return after
 z=c.min()+u*(c.max()-c.min())
 reveal=c<=z
 im=pre.copy()
 im[y[reveal],x[reveal]]=after[y[reveal],x[reveal]]
 close=np.abs(c-z)<.012*(c.max()-c.min())
 if close.any():
  point=round(np.median(x[close])),round(np.median(y[close]))
  cv.circle(im,point,9,(119,192,254),-1,cv.LINE_AA)
  cv.circle(im,point,5,(245,254,255),-1,cv.LINE_AA)
 return im
@lru_cache(None)
def sample(which):
 i,x,y,w,h,a,b,yy0,yy1={0:(1002,471,272,960,540,243,734,91,385),1:(2201,317,215,960,540,289,803,286,455),2:(900,367,186,1250,703,396,1078,268,421),3:(2500,433,212,960,540,250,779,312,222)}[which]
 def load(k):
  path=(F/'joints' if which!=2 else U/'movie')/f'f_{k:04}.png'
  return legacy_read(str(path))[188+y:188+y+h,320+x:320+x+w].copy()
 return load(i),load(i+10),a,b,(yy0,yy1)
def inset(im,t,duration,name,kind,n):
 if not 0<=t<duration:return im
 u=t/(duration-1);e=smooth(min(t,duration-1-t)/5)
 if e==0:return im
 ww=598;hh=336
 if kind=='weld':frame=seam(n,u)
 else:frame=closeup('hardware'+str(n),round(18*min(1,max(0,(u-.18)/.53))))
 panel=cv.resize(frame,(ww,hh),interpolation=cv.INTER_AREA)
 y0=159
 start=1850-ww
 box=Image.new('RGB',(ww+4,hh+91),'#111d30');d=ImageDraw.Draw(box)
 d.rectangle((0,0,ww+3,hh+90),outline='#6988ac',width=2)
 d.rectangle((2,2,7,72),fill=blue)
 txt(d,27,36,name,'b',29,white)
 txt(d,ww-18,37,'WELD' if kind=='weld' else 'FIT','c',22,blue,'rm')
 box.paste(Image.fromarray(cv.cvtColor(panel,cv.COLOR_BGR2RGB)),(2,73))
 d.rectangle((2,hh+80,2+int(ww*u),hh+84),fill=blue)
 overlay=cv.cvtColor(np.asarray(box),cv.COLOR_RGB2BGR)
 x0=start+round((1-e)*75);hh,ww=overlay.shape[:2]
 rows=im[y0:y0+hh,x0:min(W,x0+ww)]
 cv.addWeighted(rows,1-e,overlay[:,:rows.shape[1]],e,0,dst=rows)
 return im
def framecount(j,k):
 before=[0,original.counter(240),original.counter(327)][j]
 return before+sum(len(parts[n])if n in ('Intermediate shaft','Controls') else 1 for n,(end,v) in schedule(j).items() if end<=k)
def struct(j,k,mode):
 n=[135,60,210][j]
 m=round(k*([119,59,179][j])/(n-1))
 if j==0:m=8+round(k*111/(n-1))
 path=F/('native' if mode=='solidcraft' else 'blender')/f'f_{1000*j+m:04}.png'
 im=legacy_read(str(path))
 if im is None:raise RuntimeError(str(path))
 if mode=='solidcraft':im=im[188:1268,320:2240].copy()
 cuts=[[(0,'Underfloor rails','01_underfloor.scprt'),(24,'Crossmembers','Fore & aft bulkheads'),(49,'Battery mounts','Mounts & fasteners'),(71,'Drive cradles','Front & rear carriers'),(97,'Impact structures','Crash cans & beams')],[(0,'Rocker panels','24_rockers.scprt'),(17,'Cabin floor','Seat runners & floor bows'),(36,'Front bulkhead','23_bulkhead.scprt'),(49,'Steering column','Intermediate shaft & controls')],[(0,'Upper rails','21_upper_rails.scprt'),(20,'Wheel housings','Wheel tubs & aprons'),(34,'Suspension towers','Tower webs & caps'),(47,'Pillar boxes','22_pillar_boxes.scprt'),(65,'Door openings','B pillars & rear jambs'),(91,'Windscreen pillars','A pillars & cowl tie'),(114,'Roof rails','Cant rails & fishplates'),(126,'Roof structure','Headers & roof bows'),(148,'Body perimeter','Pillar caps & apron returns'),(169,'Passenger cell','19_passenger_cell.scprt')]][j]
 title,desc=next((a,b)for p,a,b in reversed(cuts) if p<=m)
 im=stamp(im,title,'explode.show',desc,f'{framecount(j,m):,} / 2,237 BODIES',k/(n-1),'AI AGENT REPLAY    /    '+('SOLIDCRAFT MCP' if mode=='solidcraft' else 'BLENDER'))
 if j==0:
  inset(im,k-31,38,'Rail to crossmember','weld',0)
  inset(im,k-69,30,'Battery mount','bolt',0)
  inset(im,k-99,34,'Cradle bolts','bolt',1)
 if j==2:
  inset(im,k-77,35,'A-pillar foot','weld',3)
  inset(im,k-113,44,'B-pillar to sill','weld',1)
 return im
def render(t,mode):
 key,j,k=stage[t]
 if key=='structure':return struct(j,k,mode)
 if key=='cells':return power(k)
 if key=='outer':
  im=original.shot(k,mode)
  if 419<=k<434:inset(im,t-frunkstart,30,'Frunk mount','bolt',3)
  return im
 if key=='door':return panel(k)
 if key=='original':return cut.detail(1,k-225)
 if key=='upper':return inset(tube(0,k),k-23,37,'Pivot sleeve','weld',2)
 if key=='lower':return inset(tube(1,k),k-25,35,'Damper pin','bolt',4)
 if key=='upright':return inset(cut.detail(2,round(k*89/79)),k-46,34,'Caliper bolts','bolt',2)
 if key=='motion':return cut.rig(j,k)
 if key=='wheel':return cut.detail(3,round(k*89/74))
 if key=='cabin':return cut.detail(4,round(k*89/74))
 raise ValueError(key)
frunkstart=stage.index(('outer',0,419))
film.render=render;film.timeline=stage
def proof(nums,mode):
 fs=[cv.resize(render(i,mode),(318,179),interpolation=cv.INTER_AREA) for i in nums]
 cv.imwrite('strcheck.jpg',np.vstack([np.hstack(fs[j:j+4]) for j in range(0,len(fs),4)]),[cv.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
 musicbed()
 for m in sys.argv[1:]:film.export(m)
