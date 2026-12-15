from seam_map import *
def f(b,i,p):return dict(body=b,index=i,face=p)
def w(a,b,z):return cmd('weld.create',weld_type='fillet',size_by_leg=True,face='flat',size={'z':z},picks={'line':[a,b]})
joints=[
 w(f('LH pack rail trough',17,[-765,-588,175]),f('Fore bulkhead beam',0,[-765,-500,142]),2),
 w(f('LH Front seat fin 1532',4,[-1334,-360,248]),f('LH Front drive seat',5,[-1370,-350,258]),3),
 w(f('LH B pillar seam',1,[426,-750,300.5]),f('LH side sill',0,[459,-755,270]),1.8),
 w(f('LH pillar core',3,[-1144,-755,862]),f('LH A upper',0,[-1117.075,-755,872.15]),2),
 w(f('LH roof corner',2,[162,-430,1290]),f('Windscreen header',11,[146,-408,1290]),2),
 w(f('LH pillar core',9,[-754,-755,286]),f('LH side sill',0,[-758,-755,270]),3),
 w(f('LH roof corner',5,[310,-590,1290]),f('LH cant rail',15,[350,-608,1290]),2)]
if __name__=='__main__':
 s=run('weld_pass',[*joints,cmd('weld.status')],U/'for_commit.scasm',U/'weld_trials.scasm')
 for a in s[-1]['welds']:print(a['number'],a['status'],a.get('why','')[:120],flush=True)
