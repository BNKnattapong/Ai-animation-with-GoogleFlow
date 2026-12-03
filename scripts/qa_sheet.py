"""Contact sheets for checking clips: 4 frames per shot across the part the film uses
(start, 1/3, 2/3, end incl. the dissolve tail). Look for stray text, smoke, frames
appearing at the edges, and faces that must stay hidden.

usage: python3 scripts/qa_sheet.py film/shots.json OUT_DIR
"""
import io, json, os, subprocess, sys
from PIL import Image, ImageDraw
from common import load, path

cfg = load(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
shots = cfg['shots']; S = [s['start_frame'] for s in shots] + [cfg['end_frame']]
fps, tr = cfg['fps'], cfg.get('dissolve_frames', 8)
rows = []
for i, s in enumerate(shots):
    k = s['shot']; clip = path(cfg, cfg.get('clips_dir', 'clips'), f's{k:02d}.mp4')
    dur = (S[i + 1] - S[i] + tr) / fps * s.get('clip_speed', 1.0)
    row = Image.new('RGB', (40 + 144 * 4, 256), 'white'); ImageDraw.Draw(row).text((5, 5), f'{k:02d}', fill='black')
    for j, t in enumerate([0, dur / 3, dur * 2 / 3, dur]):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', clip, '-frames:v', '1', '-vf', 'scale=144:256',
                              '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        if raw: row.paste(Image.open(io.BytesIO(raw)).convert('RGB'), (40 + 144 * j, 0))
    rows.append(row)
for p in range(0, len(rows), 7):
    sheet = Image.new('RGB', (616, 256 * 7), 'white')
    for j, r in enumerate(rows[p:p + 7]): sheet.paste(r, (0, 256 * j))
    sheet.save(os.path.join(out, f'qa_{p // 7 + 1}.jpg'), quality=85)
print('wrote', out)
