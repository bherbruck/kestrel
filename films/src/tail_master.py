from fracture import names,lab,out,wavfile,sr,O
from neon_open import run,ffm,sp,np,cv
import sys
def mux(label,name):
 video=lab/(label+'.mp4')
 path=out/('kestrel_neon_run_'+name[3:]+('_compact' if label=='compact' else '')+'.mp4')
 mix=lab/(name+'.wav')
 run('-i',video,'-i',mix,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart','-metadata','title=Tangency Motors / Kestrel / Neon Run / '+name[3:].replace('_',' ').title(),path)
 p=sp.run([ffm,'-hide_banner','-xerror','-i',str(path),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,encoding='utf8',errors='replace',check=True)
 assert 'frame=  828' in p.stderr and 'Duration: 00:00:34.50' in p.stderr
 audio=np.frombuffer(run('-i',path,'-map','0:a','-f','f32le','-'),np.float32).reshape(-1,2)
 expected=wavfile.read(mix)[1]
 offset=32*sr
 assert len(audio)>=len(expected)
 corr=np.corrcoef(audio[offset:len(expected),0],expected[offset:,0])[0,1]
 assert corr>.985
 print(path.name,round(path.stat().st_size/1e6,2),round(corr,5),p.stderr.split('Peak:')[-1].strip()[-16:],flush=True)
if __name__=='__main__':
 for name in names:
  if len(sys.argv)>1 and name[:2] not in sys.argv[1:]:continue
  mux('optimized',name)
  mux('compact',name)
