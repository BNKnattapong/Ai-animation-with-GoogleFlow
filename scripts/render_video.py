"""Render frames from image-to-video clips instead of still images (Flow / Veo version).

usage: python3 scripts/render_video.py shots.json START_FRAME END_FRAME out.mp4

Each shot plays <clips_dir>/sNN.mp4 from its first frame at the film's fps, so the
clip's own camera move replaces the Ken Burns move. A shot with no clip falls back
to the still image with Ken Burns. Dissolves, label cards, subtitles and the end
title are the same as scripts/render.py. The clip's own audio is ignored: join the
chunks with scripts/finish.sh, which takes the narration + music of the reference cut.
"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image
from common import load, path, ease, trim_box, trim

cfg = load(sys.argv[1]); f0, f1, outp = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
W, H, FPS, TR = cfg['width'], cfg['height'], cfg['fps'], cfg.get('dissolve_frames', 8)
shots = cfg['shots']; N = len(shots)
S = [s['start_frame'] for s in shots]; END = cfg['end_frame']
CLIPS = path(cfg, cfg.get('clips_dir', 'clips'))
ov = path(cfg, cfg['overlays_dir'])
NO_SUBS = os.environ.get('NO_SUBS') == '1' or cfg.get('subtitles') is False   # NO_SUBS=1: no subtitle burn-in
SUB, CARD = {}, {}
for s in shots:
    k = s['shot']
    if not NO_SUBS and os.path.exists(os.path.join(ov, f'sub{k:02d}.png')): SUB[k] = Image.open(os.path.join(ov, f'sub{k:02d}.png'))
    if s.get('card'): CARD[k] = Image.open(os.path.join(ov, f'card{k:02d}.png'))
ET = cfg.get('end_title'); TITLE = Image.open(os.path.join(ov, 'title.png')) if ET else None


def rng(i): return S[i], (S[i + 1] if i + 1 < N else END)


def fade(img, a):
    arr = np.asarray(img).copy(); arr[..., 3] = (arr[..., 3].astype(float) * a).astype(np.uint8)
    return Image.fromarray(arr)


def clip_filter(clip, shot):
    """ffmpeg filter: crop any flat border (found on the clip's first frame), cover-fit, resample fps."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-frames:v', '1', '-f', 'image2pipe',
                          '-vcodec', 'png', '-'], capture_output=True, check=True).stdout
    from io import BytesIO
    im = Image.open(BytesIO(raw)).convert('RGB')
    box = trim_box(im, shot)
    l, t, r, b = box or (0, 0, *im.size)
    cw, ch = r - l, b - t
    sc = max(W / cw, H / ch)
    sw, sh = math.ceil(cw * sc / 2) * 2, math.ceil(ch * sc / 2) * 2
    sp = shot.get('clip_speed', 1.0)   # <1 plays slower and uses only the start of the clip
    return (f'setpts=PTS/{sp},crop={cw}:{ch}:{l}:{t},scale={sw}:{sh}:flags=lanczos,'
            f'crop={W}:{H}:{(sw - W) // 2}:{(sh - H) // 2},fps={FPS},format=rgb24')


class Clip:
    """Streams frames of one shot's clip; frame j is requested in increasing order."""
    def __init__(self, i):
        s = shots[i]; self.k = s['shot']
        f = os.path.join(CLIPS, f's{self.k:02d}.mp4')
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f, '-an', '-vf', clip_filter(f, s),
                                   '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
        self.j, self.last = -1, None

    def get(self, j):
        while self.j < j:
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) < W * H * 3: break          # clip shorter than the shot: hold last frame
            self.last = np.frombuffer(buf, np.uint8).reshape(H, W, 3); self.j += 1
        return self.last

    def close(self):
        self.p.kill()


class Still:
    """Ken Burns on the still image, for shots marked "clip": false or without a clip."""
    def __init__(self, i):
        s = shots[i]; self.s = s; a, b = rng(i); self.n = b - a
        self.im = trim(Image.open(path(cfg, cfg['images_dir'], f"s{s['shot']:02d}.jpg")).convert('RGB'), s)

    def get(self, j):
        e = ease(j / max(self.n - 1, 1))
        z0, z1, cx0, cx1, cy0, cy1 = self.s.get('move') or (1.00, 1.07, .50, .50, .50, .48)
        iw, ih = self.im.size
        kk = max(W / iw, H / ih) * (z0 + (z1 - z0) * e)
        cx, cy = (cx0 + (cx1 - cx0) * e) * iw, (cy0 + (cy1 - cy0) * e) * ih
        hw, hh = W / 2 / kk, H / 2 / kk
        cx = min(max(cx, hw), iw - hw); cy = min(max(cy, hh), ih - hh)
        inv = 1 / kk
        return np.asarray(self.im.transform((W, H), Image.AFFINE, (inv, 0, cx - W / 2 * inv, 0, inv, cy - H / 2 * inv),
                                            resample=Image.BICUBIC))

    def close(self): pass


OPEN = {}


def clip(i):
    if i not in OPEN:
        for o in [x for x in OPEN if x < i - 1]: OPEN.pop(o).close()
        s = shots[i]
        has = os.path.exists(os.path.join(CLIPS, f"s{s['shot']:02d}.mp4"))
        OPEN[i] = Clip(i) if has and s.get('clip', True) else Still(i)
    return OPEN[i]


def frame(i, f):
    s = shots[i]; k = s['shot']; a, b = rng(i)
    out = Image.fromarray(clip(i).get(f - a)).convert('RGBA')
    if k in CARD:
        p = ease((f - a - (3 if s['cut_in'] == 'cut' else 9)) / 12)
        if p > 0:
            c = fade(CARD[k], p)
            if p < 1: c = c.transform(c.size, Image.AFFINE, (1, 0, 0, 0, 1, int(14 * (1 - p))))
            out.alpha_composite(c)
    if ET and k == ET['shot']:
        p = ease((f - a - 10) / 20)
        if p > 0: out.alpha_composite(fade(TITLE, p))
    if k in SUB: out.alpha_composite(SUB[k])
    return np.asarray(out.convert('RGB')).astype(np.float32)


def shot_index(f):
    i = 0
    while i + 1 < N and f >= S[i + 1]: i += 1
    return i


enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                        '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                        '-pix_fmt', 'yuv420p', '-g', '60', outp], stdin=subprocess.PIPE)
# a chunk that starts inside a dissolve needs the previous clip positioned too
for f in range(f0, f1):
    i = shot_index(f); a, _ = rng(i)
    if i > 0 and shots[i]['cut_in'] == 'dissolve' and f < a + TR:
        w = ease((f - a + 1) / (TR + 1)); px = (1 - w) * frame(i - 1, f) + w * frame(i, f)
    else:
        px = frame(i, f)
    enc.stdin.write(np.clip(px, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
for c in OPEN.values(): c.close()
print('done', outp, f0, f1)
