from aa_cut import *
from publish_battery import P,deliver
activate()
film.out=deliver
oldpower=basefilm.power
@lru_cache(24)
def take_native(d,k):
 path=P/d/f'f_{k:04}.png'
 raw=original_read(str(path))
 if raw is None:raise FileNotFoundError(path)
 im=raw[188:1268,320:2240].copy()
 im[1030:,1840:]=im[1029,1839] if d=='bolts'and k<23 else im[1030:,1840:]
 return aa(im)
def fit(k):
 if k<105:return oldpower(k)
 f=k-105
 im=take_native('bolts',f)
 if f<23:
  return stamp(im,'Traction battery','Pack lid','24 clearance holes','COVER INSTALLATION',f/22,'SOLIDCRAFT MCP    /    PART STUDY')
 return stamp(im,'Battery lid','M5 × 20','4 mm hex socket','24 SCREWS',(f-23)/36,'SOLIDCRAFT MCP    /    FASTENER INSTALLATION')
basefilm.power=fit
@lru_cache(None)
def parked(mode):
 return take_native('burst',0)
previous=ed.closed
ed.closed=parked
def start(t):
 if t<=15:
  return ed.ending(20-30*t/15,'solidcraft')
 return take_native('burst',t-15)
def loop(t,mode='solidcraft'):
 if t<60:return start(t)
 i=t-60
 if 1765<=i<1784:
  u=smooth((i-1765)/18)
  return cv.addWeighted(previous(mode),1-u,parked(mode),u,0)
 return ed.newframe(i,mode)
def sound():
 with wave.open(str(U/'score.wav')) as w:
  x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype('float64')
 # Extend a four beat phrase in the existing score, keeping the opening downbeat and the final release.
 n=120000
 k=48000*10
 z=np.concatenate([x[:k],x[k-n:]])
 u=np.linspace(0,1,1920)[:,None];u=u*u*(3-2*u)
 z[k-len(u):k]=(1-u)*x[k-len(u):k]+u*x[k-n-len(u):k-n]
 z[:960]*=np.linspace(0,1,960)[:,None]
 assert len(z)==1920*2000
 with wave.open(str(P/'loop.wav'),'wb')as w:
  w.setparams((2,2,48000,len(z),'NONE','not compressed'))
  w.writeframes(z.round().astype('<i2').tobytes())
def master():
 sound()
 assert np.array_equal(loop(0),loop(1919))
 film.render=loop;film.timeline=range(1920)
 code=ed.src.replace("solidcraft_assembly_{mode}.mp4","solidcraft_loop.mp4").replace("'16','-threads'","'14','-threads'").replace('tubular/score.wav','tubular/pack_fix/loop.wav').replace("Black Current / ","Assembly loop / ")
 exec(code,film.__dict__)
 film.export('solidcraft')
def panelcheck():
 nums=[0,5,8,14,16,19,21,23,25,29,33,38,41,44,48,51,54,57,59,61,315,326,334,339,344,348,353,359]
 imgs=[cv.resize(loop(i),(310,174),interpolation=cv.INTER_AREA)for i in nums]
 cv.imwrite('loop_check.jpg',np.vstack([np.hstack(imgs[j:j+4])for j in range(0,len(nums),4)]),[cv.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
 if 'check' in sys.argv:panelcheck()
 else:master()
