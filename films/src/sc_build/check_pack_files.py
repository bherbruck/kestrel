from pack_car import *
def verify():
 from zipfile import ZipFile
 f=lambda p:json.loads(ZipFile(p).read('document.json'))
 for tag,i,o in [('pack_motion',P/'current_body_motion.scasm',P/'body_motion.scasm'),('pack_saved',P/'current_kestrel_gt_motors.scasm',P/'revised.scasm')]:
  u,l,j,m,r=json.load(open(U/(tag+'.log')))
  assert u['updated']==['Traction Pack'] and not u['failed'] and not u['warnings']
  assert len(f(i)['assembly']['joints'])==len(j['joints'])==len(f(o)['assembly']['joints'])
  assert not j['conflicts'] and not j['errors'] and len(m['bodies'])==2237 and all(b['closed'] for b in m['bodies']) and r['count']==r['pairs_not_checked']==0
  assert all(t['found'] and not t.get('changed')for t in l['links'])
  print(tag,len(j['joints']),r['pairs_candidate'])
if __name__=='__main__':
 updated('pack_saved',P/'current_kestrel_gt_motors.scasm',P/'revised.scasm')
 verify()
