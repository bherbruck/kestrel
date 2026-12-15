from brand import *
sys.path.insert(0,'fxlib')
import cv2 as cv,numpy as np,imageio_ffmpeg as ff
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor
cv.setNumThreads(2)
O.mkdir(parents=True,exist_ok=True)
W,H=1920,816
takes=[(0,0,48),(9,5,72),(1,0,72),(2,0,48),(3,0,72),(4,0,48),(7,8,36),(5,0,60),(11,0,48),(6,0,48),(10,5,48),(8,0,96)]
plan=[(s,f) for s,start,n in takes for f in range(start,start+n)]
assert len(plan)==696
def marque(text,size,spacing,bold=True):
 f=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'arial')+'.ttf',size*4)
 lens=[f.getlength(c) for c in text];w=int(sum(lens)+4*spacing*(len(text)-1))+8
 m=Image.new('L',(w,size*6));d=ImageDraw.Draw(m);x=4
 for c,l in zip(text,lens):
  d.text((x,size*4),c,255,anchor='ls',font=f);x+=l+4*spacing
 m=m.crop(m.getbbox())
 return cv.resize(np.asarray(m),(round(m.width/4),round(m.height/4)),interpolation=cv.INTER_AREA)
def title():
 scale=4
 p=Image.new('L',(W*scale,H*scale));d=ImageDraw.Draw(p)
 for poly in logo:
  d.polygon([((960+(x-512)*.136)*scale,(238+(y-505.58)*.136)*scale) for x,y in poly],255)
 def rect(a,b,c,e):return [(a,b),(c,b),(c,e),(a,e)]
 letters={
 'K':[rect(0,0,23,100),[(20,41),(74,0),(107,0),(44,49),(109,100),(74,100),(20,58)]],
 'E':[[(0,0),(102,0),(102,19),(23,19),(23,40),(92,40),(92,59),(23,59),(23,81),(102,81),(102,100),(0,100)]],
 'S':[[(0,17),(17,0),(106,0),(106,19),(25,19),(23,21),(23,38),(25,40),(91,40),(107,56),(107,83),(90,100),(0,100),(0,81),(82,81),(84,79),(84,61),(82,59),(16,59),(0,43)]],
 'T':[rect(0,0,107,19),rect(42,18,65,100)],
 'R':[[(0,100),(0,0),(91,0),(107,16),(107,47),(90,64),(76,64),(112,100),(81,100),(47,64),(23,64),(23,100)],[(23,19),(81,19),(84,22),(84,42),(81,45),(23,45)]],
 'L':[rect(0,0,23,100),rect(22,81,99,100)]}
 word="KESTREL";x=-.5*(len(word)*123-19)
 for c in word:
  for j,poly in enumerate(letters[c]):
   d.polygon([((960+1.39*(x+u+.205*(50-v)))*scale,(365+1.14*v)*scale) for u,v in poly],0 if c=='R' and j else 255)
  x+=123
 mat=cv.resize(np.asarray(p),(W,H),interpolation=cv.INTER_AREA)
 small=marque('TANGENCY MOTORS',27,14)
 a,b=small.shape;mat[577:577+a,960-b//2:960-b//2+b]=small
 y,x=np.ogrid[-1:1:complex(H),-1:1:complex(W)]
 white=np.clip(249-8*(x*x+y*y)-3*y+np.random.default_rng(193).normal(0,1,(H,W)),0,250)
 bg=np.stack([white+4,white+1,white-1],axis=2)
 return np.uint8(bg*(1-mat[:,:,None]/255))
slate=title()
credit=marque('TANGENCY MOTORS',32,15)
sy,sx=np.ogrid[:310,:1920]
shade=np.float32(.55*np.exp(-((sy-126)/71)**2-((sx-960)/344)**4))[:,:,None]
y,x=np.ogrid[-1:1:204j,-1:1:480j]
vignette=cv.resize(np.float32(np.clip(1.019-.078*(x*x+y*y)**1.46,0,1)),(W,H))
vig=cv.merge([vignette]*3)
c=np.arange(256)
lut=np.uint8(np.stack([np.interp(c,[0,10,32,77,155,218,255],vs) for vs in [(4,12,34,85,172,235,255),(2,9,32,83,166,229,255),(2,7,30,80,164,231,255)]],axis=-1)[None,:,:])
def grade(im):
 im=cv.LUT(im,lut)
 small=cv.resize(im,(480,204),interpolation=cv.INTER_AREA).astype(np.float32)
 l=small.max(axis=2)
 hot=small*np.clip((l-124)/119,0,1)[:,:,None]
 halo=cv.GaussianBlur(hot,(0,0),3.25)*.34+cv.GaussianBlur(hot,(0,0),16)*.41
 flare=small*(np.clip((l-191)/58,0,1)**2)[:,:,None]
 halo+=cv.GaussianBlur(flare,(0,0),34,sigmaY=.68)*.62
 glow=cv.resize(np.uint8(halo.clip(0,255)),(W,H))
 neg=cv.multiply(255-im,255-glow,scale=1/255)
 return cv.multiply(255-neg,vig,dtype=cv.CV_8U)
def smooth(x):
 t=min(1,max(0,x));return t*t*(3-2*t)
def frame(i):
 if i>=696:return slate
 s,f=plan[i]
 im=grade(cv.imread(f'rush/shot_{s}_{f:03d}.png'))
 if i<13:im=cv.convertScaleAbs(im,alpha=smooth((i+1)/14))
 if 48<=i<120:
  a=smooth((i-48)/12)*smooth((117-i)/12)
  h,w=credit.shape;top=115;left=960-w//2
  im[:310]=im[:310]*(1-a*shade)
  rect=im[top:top+h,left:left+w]
  mask=credit[:,:,None].astype(np.float32)*(a/255)
  rect[:]=rect*(1-mask)+mask*253
 return im
def proof(frames,path='proof.jpg',cols=3,width=540):
 ims=[cv.resize(frame(i),(width,int(width*H/W)),interpolation=cv.INTER_AREA) for i in frames]
 cv.imwrite(path,np.vstack([np.hstack(ims[j:j+cols]) for j in range(0,len(ims),cols)]),[cv.IMWRITE_JPEG_QUALITY,95])
def build():
 video=O/'kestrel_night_run.mp4'
 pipe=sp.Popen([ff.get_ffmpeg_exe(),'-loglevel','warning','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','bgr24','-s','1920x816','-r','24','-i','-','-i','night_run.wav','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','15','-threads','10','-movflags','+faststart','-c:a','aac','-b:a','256k','-ar','48000','-shortest',str(video)],stdin=sp.PIPE)
 with ThreadPoolExecutor(4) as pool:
  for idx in range(0,768,24):
   for im in pool.map(frame,range(idx,idx+24)):pipe.stdin.write(memoryview(im))
   print(idx,flush=True)
 pipe.stdin.close();assert pipe.wait()==0
if __name__=='__main__':
 if 'build' in sys.argv:build()
 else:proof([23,80,142,216,276,333,377,422,464,481,490,500,529,571,611,651,688,720])
