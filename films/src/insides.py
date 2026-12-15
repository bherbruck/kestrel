import numpy as np,re
parts=open("car.obj","rb").read().split(b'\no ')[1:];vcount=0;d={}
for idx,part in enumerate(parts):
 n=part.split(b'\n',2)[1].decode()[7:]
 nv=part.count(b'\nv ');lo=vcount;vcount+=nv
 if not (1042<=idx<=1071 or 1602<=idx<=1699 or 1530<=idx<1555):continue
 g=part.split(b'\nv ',1)[1]
 ps=g.split(b'\nvn ',1)[0].split(b'\nf ',1)[0].replace(b'\nv ',b' ')
 xyz=np.fromstring(ps,sep=' ',dtype=np.float32).reshape(-1,3)/1000
 fs=g.split(b'\nf ',1)[1].replace(b'\nf ',b' ')
 ids=np.fromstring(re.sub(b'//[0-9]+',b'',fs),sep=' ',dtype=np.int32).reshape(-1,3)-1-lo
 d[str(idx)+'v']=xyz;d[str(idx)+'f']=ids;print(idx,n,*np.round(xyz.min(0),3),*np.round(xyz.max(0),3))
np.savez('inside.npz',**d)
