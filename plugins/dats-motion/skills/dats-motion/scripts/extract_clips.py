#!/usr/bin/env python3
"""Cut short segments of source videos into JPEG frame folders the HTML clip player reads.

Config (JSON):
{
  "fps": 30,
  "sources": {"maya": "/path/RITUAL MAYA.mp4", "cat": "/path/cat.mp4"},
  "clips": [
    {"name": "t_maya", "src": "maya", "start": 63,  "dur": 5.3, "w": 360,  "h": 408},
    {"name": "m1_0",   "src": "cat",  "start": 8.0, "dur": 0.9, "w": 1920, "h": 1080},
    {"name": "m2h_0",  "src": "maya", "start": 72,  "dur": 1.1, "w": 1920, "h": 1080, "mode": "blur"}
  ]
}
mode "crop" (default) fills the box and crops the overflow; "blur" fits a vertical
video inside a blurred copy of itself (for 9:16 sources in a 16:9 frame).

Writes <outdir>/<name>/f_0001.jpg..., <outdir>/meta.json and <outdir>/meta.js
(window.CLIP_META = {name: frameCount}). Usage:
  python3 extract_clips.py clips.json anim/clips
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; fps = cfg.get('fps', 30)
os.makedirs(out, exist_ok=True)

def run(c):
    d = os.path.join(out, c['name']); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d): os.remove(os.path.join(d, f))
    w, h = c['w'], c['h']
    if c.get('mode', 'crop') == 'blur':
        flt = ['-filter_complex', f'fps={fps},split[a][b];[a]scale={w}:{h}:force_original_aspect_ratio=increase,'
               f'crop={w}:{h},boxblur=30:3,eq=brightness=-0.15[bg];[b]scale=-2:{h}[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1']
    else:
        flt = ['-vf', f'fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1']
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(c['start']), '-t', str(c['dur']),
                        '-i', cfg['sources'][c['src']], *flt, '-q:v', '5', os.path.join(d, 'f_%04d.jpg')],
                       capture_output=True, text=True)
    return c['name'], len(os.listdir(d)), r.stderr.strip()[-300:]

with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(run, cfg['clips']))
meta = {n: k for n, k, _ in res if k}
json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'))
open(os.path.join(out, 'meta.js'), 'w').write('window.CLIP_META=' + json.dumps(meta) + ';\n')
for n, k, err in res:
    if err or k < 2: print('WARN', n, k, err)
print(f'{len(meta)} clips, {sum(meta.values())} frames -> {out}')
