"""Rename clips downloaded from Google Flow to sNN.mp4 by matching each clip's first
frame to the shot images (Flow names files after the prompt, not the shot number).

usage: python3 scripts/match_clips.py film/images DOWNLOADED_DIR film/clips
"""
import glob, io, os, shutil, subprocess, sys
import numpy as np
from PIL import Image

img_dir, src_dir, out_dir = sys.argv[1:4]
os.makedirs(out_dir, exist_ok=True)


def sig(im):
    return np.asarray(im.convert('RGB').resize((36, 64))).astype(float)


ref = {os.path.basename(p)[1:3]: sig(Image.open(p)) for p in sorted(glob.glob(os.path.join(img_dir, 's??.jpg')))}
seen = {}
for f in sorted(glob.glob(os.path.join(src_dir, '*.mp4'))):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'],
                         capture_output=True, check=True).stdout
    s = sig(Image.open(io.BytesIO(raw)))
    d = sorted((np.abs(s - r).mean(), k) for k, r in ref.items())
    (best, k), (second, k2) = d[0], d[1]
    flag = '  <-- check' if second - best < 5 else ''
    print(f'{os.path.basename(f)[:50]:50s} -> s{k}  diff {best:.1f} (next s{k2} {second:.1f}){flag}')
    seen.setdefault(k, []).append(f)
for k, fs in seen.items():
    if len(fs) > 1: print(f'WARNING s{k} matched {len(fs)} clips, using the first: {fs}')
    shutil.copy(fs[0], os.path.join(out_dir, f's{k}.mp4'))
print('missing:', sorted(set(ref) - set(seen)) or 'none')
