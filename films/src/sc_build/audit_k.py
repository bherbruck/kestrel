from carrier import *
import csv
newlinks=['FL carrier','FR carrier','RL carrier','RR carrier','Lighting']
full=Q/car.name
motion=Q/'body_motion.scasm'
def build(tag,old,path):
 local=Q/('input_'+path.name)
 shutil.copy2(old,local)
 u,j,l,m,f=run(tag,[cmd('component.update_links',components=newlinks),cmd('joint.list'),cmd('component.links'),cmd('inspect.measure'),cmd('inspect.interference',budget_s=60)],local,path)
 print(tag,str(u)[:137],len(j['joints']),len(m['bodies']),len(j['conflicts']),f['count'],len(f['unchecked']),[(v['a'],v['b'])for v in f['interferences'][:15]],flush=True)
 assert len(l['links'])==144 and all(g['found'] and not g.get('changed')for g in l['links'])
 assert len(u['updated'])==5 and not u['warnings'] and not u['failed'] and not j['errors']and not j['conflicts'] and all(b['closed']for b in m['bodies']) and len(m['bodies'])==2242 and not f['count'] and not f['unchecked']
def check():
 settings=[(0,0),(250,7),(250,-7.5),(-250,7),(-250,-7.5),(250,0),(-250,0),(0,7),(0,-7.5)]
 keys=[dict(joint=n,points=[[i,a[0] if n=='Column' else a[1]] for i,a in enumerate(settings)]) for n in ['Column','FL bump','FR bump','RL bump','RR bump']]
 ops=[cmd('motion.study',name='Carrier travel',steps=len(settings)-1,keys=keys)]
 ns=['Knuckle','Knuckle (2)','Knuckle (3)','Knuckle (4)']
 for i,k in enumerate(settings):
  ops.extend([cmd('motion.play',study='Carrier travel',step=i,quiet=True),cmd('joint.list'),cmd('inspect.interference',budget_s=60,bodies=ns,against='*')])
 r=run('upright_travel',ops,full)[1:]
 CSV=[['column_deg','wishbone_deg','pairs','unchecked','interferences','errors','conflicts']]
 for pose,a,j,f in zip(settings,r[::3],r[1::3],r[2::3]):
  angles={t['name']:t['values'][0]['value'] for t in j['joints']if t.get('values')}
  row=[round(angles['Column'],4),round(angles['FL bump'],4),f['pairs_candidate'],len(f['unchecked']),f['count'],len(j['errors']),len(j['conflicts'])]
  print(pose,row,[(b['a'],b['b'])for b in f['interferences'][:10]],flush=True)
  assert abs(row[0]-pose[0])<.01 and abs(row[1]-pose[1])<.01
  CSV.append(row)
 with open(Q/'carrier_travel.csv','w',newline='')as file:csv.writer(file).writerows(CSV)
 assert not any(sum(row[3:]) for row in CSV[1:])
if __name__=='__main__':
 for flag in sys.argv[1:]:
  if flag=='main':build('redo_uprights',P/'revised.scasm',full)
  if flag=='motion':build('redo_motion',P/'body_motion.scasm',motion)
  if flag=='test':check()
