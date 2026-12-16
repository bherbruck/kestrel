"""Rebuild Kestrel website imagery from the film sources, away from the checked-in docs."""
from pathlib import Path
import shutil
import sys
import subprocess as sp
import os
import imageio_ffmpeg

tools = Path(__file__).resolve().parent
films = tools.parent
docs = films.parent / 'docs'
root = films / 'build/web'
movie = root / 'motor_film'
stage = root / 'render'
site = stage / 'site'
assets = site / 'assets'
blender = os.getenv('BLENDER', r'C:\Program Files\Blender Foundation\Blender 4.2\blender.exe')

def copy(p, q):
    q.parent.mkdir(exist_ok=True, parents=True)
    shutil.copyfile(p, q)

def run(*args):
    sp.run(args, cwd=stage, check=True, env={**os.environ, 'PYTHONUTF8': '1'})

def render(*args):
    run(blender, '-b', '-t', '8', '--python-exit-code', '1', '--python', *args)

shutil.copytree(films / 'src', movie, dirs_exist_ok=True)
for path in ['a_car.json', 'a_car_results.json', 'car.npz', 'sc_build/tubular/materials.json',
             'sc_build/tubular/stage_mesh.npz']:
    copy(films / 'assets' / path, movie / path)
for path in tools.glob('*.py'):
    copy(path, stage / path.name)
copy(tools / 'tail_brand.json', movie / 'tail_brand.json')
shutil.copytree(docs, site, dirs_exist_ok=True)
if '--cards-only' not in sys.argv:
    render('wide.py', '--', 'front', 'side', 'back')
    render('opening.py', '--')
    for file in ('front', 'side', 'back', 'front_portrait', 'side_portrait', 'back_portrait',
                 *[f'layer_{i}' for i in range(28)]):
        layer = file.startswith('layer_')
        run(imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-y', '-i', file+'.png',
            '-c:v', 'libwebp', '-quality', '92' if layer else '93',
            '-compression_level', '5' if layer else '6', assets / (file+'.webp'))
run(sys.executable, 'identity.py')
run(sys.executable, 'social.py')
print('Preview the site at', site / 'index.html')
