import optimize_film as opt,overdrive_edit as edit
from neon_open import cover
from optimize_film import *
from neon_open import run
lab=Path('long_impacts')
old=edit.take
def newtake(i):
 new=Path('tail_composite')/f'{i}.png'
 return str(new) if new.exists() else old(i)
edit.take=newtake
def newscene(i):
 return cv.imread(str(cover)) if i==0 else edit.scene(i)
opt.scene=newscene
def encode_new(fresh=False):
 assert len(list(Path('tail_composite').glob('*.png')))==284
 cmd=[]
 for label,width,height in [('optimized',1920,816),('compact',1280,544)]:
  settings=codec.copy()
  if width==1280: settings[settings.index('4.1')]='3.1'
  settings[settings.index('11')]='9' if width==1920 else '6'
  transform=['-vf',f'scale={width}:{height}:flags=lanczos:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p']
  cmd.extend(['-map','0:v',*transform,*settings,'-crf','20' if width==1920 else '22','-force_key_frames','expr:eq(n,1)','-maxrate','16M' if width==1920 else '8M','-bufsize','24M' if width==1920 else '11M',str(lab/(label+('.mp4' if fresh else '_new.mp4')))])
 print('starting encode',flush=True)
 opt.stream(range(828 if fresh else 720),cmd)


def join(label):
    # Keep the handoff at frame 720 on the original keyframe.
    lst = lab / f'{label}.ffconcat'
    lst.write_text(f'ffconcat version 1.0\nfile {label}_new.mp4\nduration 30.0\nfile {label}_ending.mp4\n')
    run('-f', 'concat', '-safe', '0', '-i', lst, '-map', '0:v', '-c', 'copy', lab / (label + '.mp4'))


if __name__ == '__main__':
    fresh = '--fresh-end' in sys.argv
    encode_new(fresh)
    if not fresh:
        for label in ('optimized', 'compact'):
            join(label)
