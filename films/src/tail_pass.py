import sys,json
from pathlib import Path
basefile=sys.argv.pop(sys.argv.index('--')+1)
exec(Path(basefile+'.py').read_text(encoding='utf8'))
import bpy_extras.object_utils as proj
def attach_tail():
 fac=math.hypot(319,9);h=715.75
 x=2567.985691419063+(h-512.0007868325824)*9/319+.09*fac/319
 origin=Vector((x,0,h));u=Vector((0,1,0));v=Vector((9/fac,0,319/fac));n=u.cross(v)
 for loop in json.loads(Path('tail_brand.json').read_text()):
  pts=[origin+((a-512)*u+(505.58-c)*v)*(.122*.69) for a,c in loop]
  if sum((pts[k-1]-origin).cross(p-origin).dot(n) for k,p in enumerate(pts))<0:pts.reverse()
  count=len(pts)
  vs=[tuple((p+n*z)*.001) for z in [0,1.65] for p in pts]
  faces=[list(reversed(range(count))),list(range(count,2*count))]+[[(k-1)%count,k,k+count,(k-1)%count+count] for k in range(count)]
  ob=mesh('SolidCraft rear',vs,faces,mats['badge']);ob.parent=car
  mod=ob.modifiers.new('satin edge','BEVEL');mod.width=.00022;mod.segments=3;mod.limit_method='ANGLE'
 return origin*.001,n
center_tail,norm_tail=attach_tail()
def badge_pass():
 rr.use_border=True;rr.use_crop_to_border=True
 cc.samples=24 if basefile=='district' else 14
 for idx,shotno,num in json.loads(Path('tail_orders.json').read_text())[basefile+''.join(A)]:
  setup(shotno,num)
  b.context.view_layer.update()
  rel=car.matrix_world.inverted()@cam.matrix_world.translation-center_tail
  if rel.dot(norm_tail)<0:continue
  def pt(v):
   view=proj.world_to_camera_view(sc,cam,car.matrix_world@v)
   return [1920*view.x,816*(1.-view.y)]
  x,y=pt(center_tail)
  if x< -100 or x>2020 or y< -100 or y>916:continue
  radius=math.dist([x,y],pt(center_tail+Vector((0,0,.042))))
  if radius<.8:continue
  side=int(radius*1.55)+34
  x0=max(0,int(x)-side);y0=max(0,int(y)-side)
  x1=min(1920,int(x)+side);y1=min(816,int(y)+side)
  if min(x1-x0,y1-y0)<12:continue
  rr.border_min_x=(x0+.125)/1920;rr.border_max_x=min(1,(x1+.125)/1920)
  rr.border_min_y=(816-y1+.125)/816;rr.border_max_y=min(1,(816-y0+.125)/816)
  tgt=Path('tail_renders')/str(idx)
  tgt.with_suffix('.json').write_text(json.dumps([x,y,radius,x0,y0,x1,y1,pt(Vector((2.587,0,.593)))]))
  if tgt.with_suffix('.png').exists():continue
  rr.filepath=str(tgt.with_suffix('.png').resolve())
  st=time.time();b.ops.render.render(write_still=True);print('BADGE',idx,round(time.time()-st,3),flush=True)
badge_pass()
