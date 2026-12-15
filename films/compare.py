"""Compare a freshly rendered edit with its release master using FFmpeg."""
from build import ROOT, OUTPUT, MASTERS
import imageio_ffmpeg
import subprocess
import sys
import re

def ff(*args):
    return subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-hide_banner', '-nostats',
                           '-xerror', *args], check=True, capture_output=True, text=True,
                          encoding='utf8', errors='replace')

def audio(path):
    return ff('-i', path, '-map', '0:a', '-c', 'copy', '-f', 'hash', '-hash', 'sha256', '-').stdout

def check(name, count):
    test = OUTPUT / name
    ref = ROOT / 'masters' / test.name
    stats = ff('-i', test, '-i', ref, '-lavfi', '[0:v][1:v]ssim', '-an',
               '-progress', 'pipe:1', '-f', 'null', '-')
    if f'frame={count}' not in stats.stdout.splitlines():
        raise ValueError(f'Frame count mismatch for {name}')
    score = float(re.findall(r'All:([\d.]+)', stats.stderr)[-1])
    same = audio(ref) == audio(test)
    print(test.name, 'SSIM', score, 'identical encoded audio', same, flush=True)
    if score < .97 or not same:
        raise ValueError('Inspect the renders and check versions of FFmpeg and Python dependencies.')

if __name__ == '__main__':
    for key in sys.argv[1:] or MASTERS:
        for name, count in MASTERS[key]:
            check(name, count)
