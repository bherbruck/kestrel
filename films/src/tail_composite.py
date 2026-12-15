from tail_match import *
import wet
dest=Path('tail_composite');dest.mkdir(exist_ok=True)
def comp(i):
 im,raw,patch,r,d=read(i)
 x,y,r,x0,y0,x1,y1,ref=json.loads((folder/f'{i}.json').read_text())
 dx,dy=(0,0)
 if 504<=i<528:dx,dy=(-1,1 if i<523 else 0)
 if i==684:dx,dy=(-2,5)
 crop=np.s_[y0+dy:y1+dy,x0+dx:x1+dx]
 delta=patch.astype('f')-im[crop].astype('f')
 mix=np.clip((r*1.31+1.3-d)/(.37*r+1.),0,1)
 if i>=504 and i<528 or i==684:
  mix=np.clip((r*1.08+.5-d)/(.33*r+.25),0,1)
 mix=mix*mix*(3-2*mix)
 if 'deluge' in edit.take(i):
  im=cv.imread(edit.take(i))
  mix*=np.exp(-1.06*wet.render(i)[crop][:,:,3].clip(0,60))
 im[crop]=np.uint8((im[crop]+delta*mix[:,:,None]+.5).clip(0,255))
 assert cv.imwrite(str(dest/f'{i}.png'),im,[cv.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
 for i in sorted([int(f.stem) for f in folder.glob('*.png')]):
  comp(i)
  if i%12==0:print(i,flush=True)
