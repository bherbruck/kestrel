import bpy as b,numpy as np,sys,os,time,math
from mathutils import Vector,Matrix
sys.path.insert(0,os.getcwd())
from sequence import *
import bpy as b
a=sys.argv[sys.argv.index('--')+1:]
test='test' in a
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene;rr=sc.render;rr.engine='CYCLES'
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.get_devices()
for dev in prefs.devices:dev.use=dev.type=='OPTIX'
cc=sc.cycles;cc.device='GPU';cc.samples=4 if test else 8
cc.use_denoising=True;cc.denoiser='OPENIMAGEDENOISE';cc.denoising_use_gpu=True;cc.denoising_input_passes='RGB_ALBEDO_NORMAL'
cc.use_adaptive_sampling=False;cc.max_bounces=3;cc.glossy_bounces=2;cc.diffuse_bounces=1;cc.transmission_bounces=1;cc.transparent_max_bounces=4;cc.sample_clamp_indirect=4
rr.use_persistent_data=True;rr.resolution_x=1920;rr.resolution_y=1080;rr.resolution_percentage=50 if test else 100
rr.fps=24;rr.image_settings.file_format='PNG';rr.image_settings.color_mode='RGB';rr.image_settings.compression=5
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.world=b.data.worlds.new('atelier');sc.world.use_nodes=True
bg=sc.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.19,.235,.35,1);bg.inputs[1].default_value=.16;sc.view_settings.exposure=-.46
def obj(n,data=None):
 o=b.data.objects.new(n,data);sc.collection.objects.link(o);return o
def mat(n,c,m=.1,r=.34,emit=0):
 u=b.data.materials.new(n);u.use_nodes=True
 s=u.node_tree.nodes.get('Principled BSDF').inputs
 s['Base Color'].default_value=(*c,1);s['Metallic'].default_value=m;s['Roughness'].default_value=r
 s['Emission Strength'].default_value=emit;s['Emission Color'].default_value=(*c,1)
 if n=='skin':s['Coat Weight'].default_value=.42;s['Coat Roughness'].default_value=.2
 return u
settings=dict(glass=((.006,.017,.026),.63,.095),skin=((.245,.32,.428),.79,.247),black=((.003,.004,.006),.23,.34),rim=((.038,.041,.052),.74,.21),rubber=((.012,.014,.018),.0,.51),led=((.63,.9,1),.27,.18,3.4),red=((1,.016,.004),.17,.21,2),amber=((.89,.29,.018),.45,.27),spring=((.022,.32,.73),.46,.22),cabin=((.085,.116,.148),.0,.49),drive=((.16,.22,.29),.65,.26),trim=((.021,.027,.038),.42,.32),alloy=((.37,.46,.57),.86,.24))
mats=[]
for k in json.load(open('tubular/materials.json')):
 if isinstance(k,list):mats.append(mat('steel',[q**2.2 for q in k[1]],.54,.304))
 else:mats.append(mat(k,*settings[k]))
model=np.load('tubular/stage_mesh.npz')
obs={}
for key in names:
 me=b.data.meshes.new(key);vs,fs,mi=[model[key+x] for x in 'vfm']
 me.vertices.add(len(vs));me.vertices.foreach_set('co',vs.ravel())
 me.loops.add(len(fs)*3);me.loops.foreach_set('vertex_index',fs.ravel())
 me.polygons.add(len(fs));me.polygons.foreach_set('loop_start',np.arange(0,3*len(fs),3,dtype='i4'))
 for m in mats:me.materials.append(m)
 me.polygons.foreach_set('material_index',mi)
 me.update();obs[key]=obj(key,me)
b.ops.mesh.primitive_plane_add(size=500,location=(0,0,-.009));ground=b.context.object
ground.data.materials.append(mat('graphite',(.014,.019,.033),.14,.446,.12))
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(x,y,z,w,h,color,power,target=(0,0,.58)):
 lamp=b.data.lights.new('softbox','AREA');lamp.shape='RECTANGLE';lamp.energy=power;lamp.size=w;lamp.size_y=h;lamp.color=color
 o=obj('softbox',lamp);o.location=(x,y,z);aim(o,target)
light(-1,0,6.6,6.4,2.2,(.81,.88,1),780)
light(-4.9,-3.7,2.8,4.4,3,(.92,.94,1),530)
light(2.4,3.7,3.4,5.1,.52,(.135,.46,1),840)
light(-2,3.7,1.7,3.9,.42,(.59,.83,1),460)
light(4.3,-2.4,2.9,3.4,.81,(1,.75,.53),490)
light(.3,-5.8,1.73,5,.26,(.54,.75,1),260)
cam=obj('Camera',b.data.cameras.new('Lens'));sc.camera=cam;cam.data.lens=43.6
hinges={q['params']['b']['occurrence']:q['params']['a'] for q in cs if q['command']=='joint.create' and q['params']['name'] in ['FL door hinge','FR door hinge','RL door hinge','RR door hinge','Frunk hinge','Liftgate']}
stud=next(q['params']['keys'] for q in cs if q['command']=='motion.study' and q['params']['name']=='All open')
def setup(f):
 poses=state(f)
 for k,o in obs.items():
  xyz=Vector(poses.get(k,[0,0,0]))*.001
  hide=xyz.length>15.95
  if o.hide_render!=hide:o.hide_render=hide
  if hide:continue
  if o.location!=xyz:o.location=xyz
  if k in hinges and f>=540:
   joint=hinges[k]
   pts=next(v['points'] for v in stud if v['joint']==({'Bonnet':'Frunk hinge','Liftback':'Liftgate'}.get(k,k+' hinge')))
   ang=math.radians(float(np.interp(f-540,*zip(*pts))))
   r=Matrix.Rotation(ang,4,Vector(joint['z']));p=Vector(joint['point'])*.001
   o.matrix_world=Matrix.Translation(p)@r@Matrix.Translation(-p)
 blend=max(0,min(1,(f-511)/58,(636-f)/45));blend=blend*blend*(3-2*blend)
 pitch=.214+.012*math.cos(f*.009)
 yaw=math.pi/4+.026*math.sin(f*.012)
 focal=Vector((.12,0,.698+.35*blend));cam.location=focal+Vector((-math.sin(yaw)*math.cos(pitch),-math.cos(yaw)*math.cos(pitch),math.sin(pitch)))*(7.62+blend*1.05)
 aim(cam,focal)
folder=Path('bl_test' if test else 'tubular/bl_frames');folder.mkdir(exist_ok=True)
for f in ([30,121,214,250,321,370,447,535,585] if test else [*range(150,371)]):
 path=folder/f'f_{f:04d}.png'
 if not test and path.is_file():continue
 now=time.time();setup(f);rr.filepath=str(path.resolve());b.ops.render.render(write_still=True)
 print('OUTPUT',f,time.time()-now,flush=True)
