import numpy as np, re, collections
parts=open("car.obj","rb").read().split(b'\no ')[1:]
vcount=0;wheel=-1
groups=collections.defaultdict(list)
for idx,part in enumerate(parts):
 name=part.split(b'\n',1)[0].decode()
 n=part.split(b'\n',2)[1].decode()[7:]
 nv=part.count(b'\nv ')
 lo=vcount;vcount+=nv
 if n.startswith("Semi_slick"): wheel+=1;first=idx
 w=wheel+1 if wheel>=0 and idx-first<42 else 0
 cat=None
 if w:
  cat='tire' if n.startswith(('Semi_slick','Mould')) else 'gloss' if n.startswith(('Blade','Flow','Socket','Centre','Hub_cap')) and 'polish' not in n else 'silver' if 'polish' in n or 'diamond' in n else 'disc'
 elif n.startswith('SolidCraft'):cat='badge'
 elif (n=='Hood' or n in ('Front_fascia','Hatch_panel','Rear_closure') or n.endswith(('_door','_shoulder','_brow','_Rear_outer','_Front_wing','_deck_border','_tail_return'))):cat='paint'
 elif n in ['Windshield','Backlight'] or n.endswith(('_lite','_reflector')):cat='glass'
 elif n.startswith(('Horizon','Corner_line','Optic')) or n.endswith('_blade'):cat='head'
 elif n.startswith(('Indicator','Stop_line')):cat='tail'
 elif n.startswith('Caliper'):cat='gold'
 elif n=='Blade_roof' or 'glass' in n or n.endswith(('_post','_mirror','_pull','_Top_rail')) or n in ['Tail_band','Deck_lip','Registration']:cat='gloss'
 elif (1522<=idx<1598 or 1701<=idx<=1714 or 1746<=idx<=1759 or idx>=2084 or 'wheel_tub' in n or 'sill_extension' in n or 'battery' in n.lower()):cat='trim'
 if not cat:continue
 g=part.split(b'\nv ',1)[1]
 ps=g.split(b'\nvn ',1)[0].split(b'\nf ',1)[0].replace(b'\nv ',b' ')
 xyz=np.fromstring(ps,sep=' ',dtype=np.float32).reshape(-1,3)/1000
 assert len(xyz)==nv
 fs=g.split(b'\nf ',1)[1].replace(b'\nf ',b' ')
 ids=np.fromstring(re.sub(b'//[0-9]+',b'',fs),sep=' ',dtype=np.int32).reshape(-1,3)-1-lo
 assert ids.min()>=0 and ids.max()<nv
 groups[cat+str(w)].append((xyz,ids))
out={}
for n,vs in groups.items():
 k=0;ps=[];fs=[]
 for v,f in vs:ps.append(v);fs.append(f+k);k+=len(v)
 out[n+'_v']=np.concatenate(ps);out[n+'_f']=np.concatenate(fs)
 print(n,len(vs),len(out[n+'_f']))
np.savez('car.npz',**out)
