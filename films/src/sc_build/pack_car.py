from pack_screw import *
def updated(name,fn,target):
 r=run(name,[cmd('component.update_links',components=['Traction Pack']),cmd('component.links'),cmd('joint.list'),cmd('inspect.measure'),cmd('inspect.interference',budget_s=60)],fn,target)
 u,links,j,m,inf=r
 print(name,str(u)[:160],len(links['links']),len(j['joints']),len(m['bodies']),inf['count'],inf['pairs_not_checked'],flush=True)
 print('status',len(j['conflicts']),len(j['errors']),sum(int(not b['closed'])for b in m['bodies']),sum(int(not t['found'] or t.get('changed',False)) for t in links['links']),flush=True)
 assert len(u['updated'])==1 and not u['warnings'] and not u['failed'] and not j['errors'] and not j['conflicts'] and len(j['joints'])==136 and all(b['closed'] for b in m['bodies']) and len(m['bodies'])==2237 and not inf['count'] and not inf['pairs_not_checked']
if __name__=='__main__':
 for f in (D/'components').glob('*.scprt'):
  if f.name!=src.name:shutil.copy2(f,PC/f.name)
 for n in ('kestrel_gt_motors','body_motion'):
  fn=D/(n+'.scasm')
  assert (D/'components'/src.name).read_bytes()==src.read_bytes()
  point=P/('current_'+fn.name);shutil.copyfile(fn,point)
  if n=='kestrel_gt_motors':
   git=P/'from_head.scasm'
   git.write_bytes(sp.check_output(['git','-C',str(D.parent),'show','HEAD:gt_motors/'+fn.name]))
   updated('pack_git',git,P/fn.name)
  else:updated('pack_motion',point,P/fn.name)
