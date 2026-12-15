import overdrive_edit as edit
from overdrive_edit import cv,np,Path
import json
folder=Path('tail_renders')
def read(i):
 x,y,r,x0,y0,x1,y1,ref=json.loads((folder/f'{i}.json').read_text())
 im=cv.imread(edit.take(i).replace('deluge','choir_frames'))
 patch=cv.imread(str(folder/f'{i}.png'))
 raw=im[y0:y1,x0:x1]
 assert raw.shape==patch.shape,(i,raw.shape,patch.shape)
 Y,X=np.indices(raw.shape[:2])
 d=np.hypot(X+.5+x0-x,Y+.5+y0-y)
 return im,raw,patch,r,d
def check(i):
 im,raw,patch,r,d=read(i)
 e=cv.absdiff(raw,patch)
 return [i,round(r,1),round(e[d>r*1.25+2].mean(),2),round(e[d<r].mean(),2)]
if __name__=='__main__':
 ids=sorted([int(f.stem) for f in folder.glob('*.png')])
 data=[check(i) for i in ids]
 print(len(ids),sorted(data,key=lambda t:-t[2])[:12])
 print([(i,j) for i,j in zip([-1]+ids,ids+[900]) if j!=i+1])
 pics=[]
 for i in [36,40,42,46,78,114,227,275,309,346,400,473,516,545,597,650,699,716]:
  if i not in ids:continue
  im,raw,patch,r,d=read(i)
  pic=cv.resize(np.hstack([raw,patch]),(340,170))
  cv.putText(pic,str(i),(4,19),0,.55,(255,255,255),1,cv.LINE_AA)
  pics.append(pic)
 while len(pics)%3:pics.append(pics[-1]*0)
 cv.imwrite('patchmatch.jpg',np.vstack([np.hstack(pics[k:k+3]) for k in range(0,len(pics),3)]))
