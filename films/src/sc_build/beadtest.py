from tubular import *
B=U/'weld';B.mkdir(exist_ok=True)
def fil(*p):return cmd('weld.create',weld_type='fillet',size={'z':2.5},size_by_leg=True,picks={'line':list(p)},face='convex')
arm=C/'33_wish_upper_l.scprt'
if __name__=='__main__':
 a='Upper swept tube';b='Upper ball housing'
 for i,op in enumerate([fil(dict(body=a,index=0,face=[123.323441,631.73132,459.35238]),dict(body=b,index=0,face=[-28.3345,738.17696,459.22768])),fil(dict(body=a,index=0,edge=[28.93843,730.111284,450]))]):
  try:
   r=run('testbead'+str(i),[op,cmd('weld.status'),cmd('inspect.measure')],arm,B/f'bead_{i}.scprt')
   print(i,str(r[1])[:480],len(r[2]['bodies']))
  except Exception as e: print(str(e)[:140])
