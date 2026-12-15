from tubular import *
F=U/'structure';F.mkdir(exist_ok=True)
def topo(ns):
 q=SC('seam_map',U/'for_commit.scasm')
 for n in ns:
  b=json.loads(q.tool('body_topology',body=n)[0]['text'])
  (F/(n.lower().replace(' ','_')+'.json')).write_text(json.dumps(b))
  print(n,[(t['index'],[round(v,2) for v in t['point']],[round(v,2) for v in t['plane_normal']]) for t in b['faces'] if t.get('plane_normal')][:17])
 q.close()
if __name__=='__main__':topo(['LH pack rail trough','Fore bulkhead beam','LH Front seat fin 1532','LH Front drive seat','LH Front carrier','LH A upper','LH roof corner','LH B pillar seam'])
