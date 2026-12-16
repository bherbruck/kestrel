terrain=obj('valley')
for ob in sc.objects:
 if ob.name=='winter' or ob.name.startswith('ridge'):ob.parent=terrain
def hills(dist,level,seed):
 gen=np.random.default_rng(seed)
 rows,cols=220,2350
 def field(grid):
  arr=gen.normal(0,1,(max(3,round(grid*.146)),grid))
  def lerp(arr,n):
   u=np.linspace(0,arr.shape[0]-1.000001,n)
   a=u.astype('i');w=(u-a)[:,None]
   return arr[a]*(1-w)+arr[a+1]*w
  return lerp(lerp(arr.T,cols).T,rows)
 rad=np.linspace(-.73,.73,cols)[None,:]
 dz=np.linspace(0,1,rows)[:,None]
 h=np.zeros((rows,cols))
 for i in range(10):
  h+=(.84-np.abs(field(round(22*1.91**i))))*.51**i
 offset=np.maximum(0,1-.89*np.exp(-((rad-.096)/.18)**2))
 h=np.maximum(.003,offset*(.078+.041*h+.025*np.cos(13*rad+seed)))*np.sin(dz*2.35+.05)**1.55*level
 y=np.broadcast_to(.85+.31*dz,h.shape)
 vertices=np.stack([(right[i]*rad+far[i])*y for i in (0,1)]+[h],2)*dist
 dx,dy=np.gradient(h)
 ill=np.maximum(0,-dy*1200+dx*130)
 crag=np.exp(-np.maximum(0,dy*1500))*.33+np.minimum(1,ill)*.74
 slope=.13+.87*crag
 fade=.11+.89*np.exp(-((rad-.125)/.225)**2)
 fog=np.exp(-h*50)*(.16+fade*.44)
 luminance=(.15+.32*fade)*slope**1.6+fog
 lum=luminance[:,:,None]*np.array([.36,.515,.71])*(.39 if level<.5 else 1.05)
 cdata=np.concatenate([lum,np.ones((*h.shape,1))],axis=2)
 t=np.arange(h.size).reshape(h.shape)[:-1,:-1].ravel()
 inds=np.stack([t,t+1,t+cols+1,t+cols],1)
 me=b.data.meshes.new('ridge')
 me.vertices.add(h.size);me.vertices.foreach_set('co',vertices.astype('f').ravel())
 me.loops.add(inds.size);me.loops.foreach_set('vertex_index',inds.astype('i').ravel())
 me.polygons.add(len(t));me.polygons.foreach_set('loop_start',np.arange(0,inds.size,4,dtype='i'))
 me.update()
 wood=obj('ridge',me);wood.parent=terrain
 col=me.color_attributes.new(name='Light',type='FLOAT_COLOR',domain='POINT')
 col.data.foreach_set('color',cdata.astype('f').ravel())
 me.materials.append(b.data.materials.get('winter'))
hills(183,.645,5)
hills(98,.37,81)
