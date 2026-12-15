from process_film import *
def door_build():
 ns=parts['FL door'][1:]
 def plan(n):
  if 'pull' in n and 'inside' not in n:return 15,[0,-800,0]
  if 'tab' in n:return 16,[0,-850,0]
  if 'mirror' in n or 'reflector' in n:return 23+min(ns.index(n)-5,4)*3,[0,-900,0]
  if 'lite' in n:return 29,[0,0,1300]
  if 'rail' in n:return 23,[0,0,1850]
  if 'leaf' in n or 'flange' in n or 'barrel' in n:return 38,[-1320,0,0]
  if 'beam' in n:return 25,[0,950,0]
  return 44,[0,950,0]
 q=doc(door,'door_build')
 print(str(q.cmd('component.from_bodies',bodies=ns))[:130])
 try:
  for k in range(49):
   moves=[]
   for n in ns:
    e,v=plan(n)
    if k>=e:continue
    s=ease(min(1,(e-k)/14))
    moves.append(dict(occurrence=n,translate=[x*s for x in v] if s<1 else [0,0,10000]))
   if moves:
    q.cmd('explode.create',name=f'Fit{k}',moves=moves)
    q.cmd('explode.show',view=f'Fit{k}')
   else:q.cmd('explode.show')
   s=ease(k/48);a=ease(min(1,k/22))
   snapq(q,'trim',k,cam(.50-.93*s,.15+.29*s,2615+684*a,-210,-1010+76*a,571+160*a))
 finally:q.close()
def bolt_close():
 q=doc(F/'drop.scasm','fix_detail')
 try:
  for k in range(23):
   q.cmd('explode.show',view=f'Bolts {k}')
   snapq(q,'lidfix',k,cam(-.55,.16,545,-541,-574,355),1440)
 finally:q.close()
def skin():
 q=doc(F/'door_skin.scprt','fold_zoom')
 try:
  for k in range(48):
   s=ease(k/47);a=ease(min(1,max(0,(k-8)/26)));z=ease(min(1,max(0,(k-31)/16)))
   params=door_bend(.1+a*(33.590384-.1))['params']
   r=q.cmd('timeline.redefine',**params)
   assert not r['rolled_back'],r
   snapq(q,'forming',k,cam(1.435-.935*z,.09+.06*z,1650+965*z,-316+106*z,-1020+10*z,695-124*z))
 finally:q.close()
with ThreadPoolExecutor(3) as pool:list(pool.map(lambda f:f(),[skin,bolt_close,door_build]))
