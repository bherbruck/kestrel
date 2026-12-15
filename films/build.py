"""Rebuild the Kestrel edits in an isolated directory, leaving the masters untouched."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / 'build'
WORK = BUILD / 'work' / 'motor_film'
OUTPUT = BUILD / 'outputs' / 'tangency_motors'
MASTERS = {
    'neon': [
        ('neon_run_impacts/kestrel_neon_run_dead_signal.mp4', 828),
        ('neon_run_impacts/kestrel_neon_run_dead_signal_compact.mp4', 828),
    ],
    'native': [('assembly/loop_build/solidcraft_loop_remix.mp4', 1920)],
    'blender': [('assembly/solidcraft_finish/solidcraft_assembly_blender.mp4', 1860)],
}


def verify():
    inventory = json.loads((ROOT / 'checksums.json').read_text())
    for name, sha in inventory.items():
        with (ROOT / name).open('rb') as file:
            if hashlib.file_digest(file, 'sha256').hexdigest() != sha:
                raise SystemExit(f'Incorrect bytes for {name}. Check git lfs pull.')
    print(f'Checked {len(inventory)} source and master files.', flush=True)


def unpack(selected):
    import cv2
    import imageio_ffmpeg
    import numpy as np

    cv2.setNumThreads(1)
    takes = ROOT / 'takes'
    wanted = set()
    for key in selected:
        if key != 'neon':
            wanted.update(json.loads((takes / f'edit_{key}.json').read_text()))
    total = 0

    def save(args):
        path, pic, digest = args
        if hashlib.sha256(pic).hexdigest() != digest:
            raise ValueError(f'Pixel mismatch in {path}')
        relative = Path(path)
        if relative.anchor or '..' in relative.parts:
            raise ValueError(path)
        path = WORK / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.parent.resolve(strict=True).is_relative_to(WORK.resolve(strict=True)) or path.is_symlink():
            raise ValueError(path)
        if not cv2.imwrite(str(path), pic, [cv2.IMWRITE_PNG_COMPRESSION, 1]):
            raise OSError(path)

    with ThreadPoolExecutor(6) as pool:
        for name in ('neon', 'native', 'blender'):
            if name == 'neon' and name not in selected:
                continue
            source = takes / name
            for block in json.loads((source / 'index.json').read_text()):
                if name != 'neon' and wanted.isdisjoint(block['files']):
                    continue
                n = block['h'] * block['w'] * 3
                video = source / block['path']
                cmd = [imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-xerror',
                       '-i', str(video), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
                with subprocess.Popen(cmd, stdout=subprocess.PIPE) as decoder:
                    def frames():
                        for path, sha in zip(block['files'], block['sha256'], strict=True):
                            data = decoder.stdout.read(n)
                            if len(data) != n:
                                raise OSError(f'Short read in {video}')
                            if name == 'neon' or path in wanted:
                                wanted.discard(path)
                                yield path, np.frombuffer(data, np.uint8).reshape(block['h'], block['w'], 3), sha

                    for _ in pool.map(save, frames(), buffersize=9):
                        total += 1
                    if decoder.stdout.read(1) or decoder.wait():
                        raise OSError(video)
                print(name, block['path'], total, flush=True)
    if wanted:
        raise FileNotFoundError(sorted(wanted)[:3])


def prepare(selected):
    for src, dest in [('inputs', WORK.parent), ('assets', WORK), ('src', WORK), ('media', OUTPUT)]:
        shutil.copytree(ROOT / src, dest, dirs_exist_ok=True)
    # Older capture helpers use this path. Give them a private snapshot.
    cad = WORK.parent / 'car' / 'gt_motors'
    shutil.copytree(WORK / 'sc_build/tubular/components', cad / 'components', dirs_exist_ok=True)
    shutil.copyfile(WORK / 'sc_build/tubular/kestrel_tubular.scasm', cad / 'kestrel_gt_motors.scasm')
    unpack(selected)


def run(folder, *args):
    subprocess.run([sys.executable, '-u', *args], cwd=folder, check=True,
                   env={**os.environ, 'PYTHONUTF8': '1'})


def render(selected):
    import imageio_ffmpeg
    for key in selected:
        if key == 'neon':
            run(WORK, 'fracture.py')
            run(WORK, 'tail_encode.py')
            run(WORK, 'tail_master.py', '01')
        elif key == 'native':
            run(WORK / 'sc_build', 'final_loop.py')
            run(WORK / 'sc_build', 'smooth_music.py')
        else:
            run(WORK / 'sc_build', 'clean_end.py', 'blender')
        for path, count in MASTERS[key]:
            cmd = [imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-xerror', '-i',
                   str(OUTPUT / path), '-map', '0:v', '-map', '0:a',
                   '-progress', 'pipe:1', '-f', 'null', '-']
            report = subprocess.check_output(cmd, text=True)
            if f'frame={count}' not in report.splitlines():
                raise RuntimeError(f'Unexpected frame count for {path}')
            print('Decoded', count, 'frames with sound:', OUTPUT / path, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['verify', 'prepare', 'render', 'rebuild'])
    parser.add_argument('film', choices=[*MASTERS, 'all'], nargs='?', default='all')
    args = parser.parse_args()
    selected = list(MASTERS) if args.film == 'all' else [args.film]
    if args.action != 'render':
        verify()
    if args.action in ('prepare', 'rebuild'):
        prepare(selected)
    if args.action in ('render', 'rebuild'):
        render(selected)
