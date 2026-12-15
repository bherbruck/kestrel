import clean_end as ed
from clean_end import *
from gpu_filter import aa
A=U/'aa'
original_read=legacy_read
def viewport(im):
 if im is None:raise RuntimeError('missing capture')
 if im.shape[:2]==(1392,2560):
  im[188:1268,320:2240]=aa(im[188:1268,320:2240])
 return im
def read_timed(path,*args):
 return viewport(te.read(path,*args))
def read_still(path,*args):
 return viewport(original_read(path,*args))
def activate():
 cv.imread=read_timed
 ed.legacy_read=basefilm.legacy_read=read_still
 basefilm.closeup=from_app
 basefilm.matte=lambda x:x
@lru_cache(16)
def from_app(tag,k):
 im=original_read(str(A/'details'/f'{tag}_{k:03}.png'))
 if im is None:raise RuntimeError((tag,k))
 v=im[188:1268,320:2240].copy()
 # Match the backdrop of the other desktop passes, retaining rendered shading.
 # Continuous shadow grade to avoid a hard key at tray edges.
 grade=np.array([np.interp(np.arange(256),[0,pt,148,255],[0,val,145,255]) for pt,val in [(64,34),(52,23),(46,21)]]).T.round().astype('uint8')
 v=cv.LUT(v,np.ascontiguousarray(grade[:,None,:]))
 return aa(v)
def test(nums):
 frames=[cv.resize(ed.newframe(k,'solidcraft'),(346,195),interpolation=cv.INTER_AREA) for k in nums]
 cv.imwrite('aa_samples.jpg',np.vstack([np.hstack(frames[j:j+4])for j in range(0,len(nums),4)]),[cv.IMWRITE_JPEG_QUALITY,96])
def export():
 code=ed.src.replace("solidcraft_assembly_{mode}.mp4","solidcraft_assembly_aa_ao.mp4").replace("'16','-threads'","'14','-threads'").replace("Black Current / ","AA + AO / ")
 exec(code,film.__dict__)
 film.export('solidcraft')
if __name__=='__main__':
 activate()
 if 'test' in sys.argv:test([48,84,115,173,195,211,254,282,405,506,571,670,739,834,905,1221,1371,1445,1495,1648,1666,1712,1780,1859])
 else:export()
