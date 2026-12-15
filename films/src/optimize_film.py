from overdrive_edit import *
import re,json
ffm=ff.get_ffmpeg_exe()
src=O/'kestrel_black_choir_overdrive.mp4'
dest=O/'kestrel_overdrive_optimized.mp4'
mini=O/'kestrel_overdrive_compact.mp4'
source=['-f','rawvideo','-pix_fmt','bgr24','-s','1920x816','-r','24','-i','-']
grade=['-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p']
codec=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','slow','-profile:v','high','-level:v','4.1','-threads','11','-g','48','-keyint_min','6','-pix_fmt','yuv420p']
def quality(q):
 return ['-crf',str(q),'-maxrate','16M','-bufsize','24M']
def stream(ids,cmd):
 p=sp.Popen([ffm,'-v','error','-y',*source,*cmd],stdin=sp.PIPE)
 with ThreadPoolExecutor(4) as pool:
  for idx in range(0,len(ids),24):
   for im in pool.map(scene,ids[idx:idx+24]):p.stdin.write(memoryview(im))
 p.stdin.close();assert p.wait()==0
def vmaf(a,b):
 p=sp.run([ffm,'-hide_banner','-i',str(a),'-i',str(b),'-lavfi','[0:v]setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]libvmaf=n_threads=10:log_fmt=json:log_path=opt_stats.json','-an','-f','null','-'],capture_output=True,encoding='utf8',errors='replace')
 if p.returncode:raise RuntimeError(p.stderr[-900:])
 return np.array([r['metrics']['vmaf'] for r in json.load(open('opt_stats.json'))['frames']])
def test():
 ids=[*range(84,108),*range(155,168),*range(396,418),*range(434,449),*range(754,778)]
 stream(ids,[*grade,'-c:v','rawvideo','-threads','2','opt_ref.nut'])
 for q in [19,21,23]:
  path=Path(f'opt_{q}.mp4')
  sp.run([ffm,'-v','error','-y','-i','opt_ref.nut',*codec,*quality(q),str(path)],check=True)
  v=vmaf(path,'opt_ref.nut')
  print(q,round(path.stat().st_size*828/len(ids)/1e6,2),np.round([v.mean(),np.percentile(v,5),v.min(),v[37:74].mean()],2),flush=True)
def production(q):
 stream(list(range(828)),['-i',str(src),'-map','0:v:0','-map','1:a:0',*grade,*codec,*quality(q),'-c:a','copy','-movflags','+faststart','-metadata','title=Tangency Motors / Kestrel / Black Choir',str(dest)])
 print(dest.stat().st_size)
if __name__=='__main__':
 if 'test' in sys.argv:test()
 else:production(float(sys.argv[1]))
