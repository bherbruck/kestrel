exec(open('burn.py').read().replace('-.36,-.285,.852','-.36,-.274,.852').replace('-.36,-.341,.848','-.36,-.351,.848').split("exec(open('hardcam.py')")[0])
source=open('hardcam.py').read()
rig=source[:source.index('def key')]+"""
shots.extend([
(84,96,(-.019,-.286,1.207),(-.109,-.38,1.136),(-.361,-.349,.854),(-.361,-.355,.854),46,49,-.121,.057),
(96,108,(1.84,1.49,.228),(1.17,1.36,.189),(-1.57,1.23,.456),(-1.81,1.51,.382),18,22,.101,-.056),
(132,144,(-2.935,1.61,.444),(-3.04,.325,.671),(-1.845,.71,.643),(-1.95,.39,.694),30,36,.158,-.033)
])
""" +source[source.index('def key'):]
rig=rig.replace("'btests' if test else 'brutal'","'beat_tests' if test else 'beat_frames'").replace("if i==1:\n     z=","if i>=12: z=[(100,1),(120,-1),(149,0),(160,1),(185,-1)]\n    elif i==1:\n     z=").replace("near,ln=z[ix];root.location","near,ln=z[ix];root.location").replace("(.866", "(.866").replace("micro=.003 if","micro=.00055 if i==12 else .0021 if i>12 else .003 if").replace("read.data.body=str(round(vel.length*86.4))","read.data.body=str(157+int(8*w))").replace("pos=Vector(c0)", "pos=Vector(c0)")
rig=rig.replace(' sc.frame_set(fr)',''' sc.frame_set(fr)
 if i>=12:
  cam.data.dof.use_dof=True
  cam.data.dof.focus_distance=[.487-.102*u,1.99,1.31-.24*u][i-12]
  cam.data.dof.aperture_fstop=[7,3.8,4.8][i-12]''')
exec(rig)
