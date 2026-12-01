#!/usr/bin/env python3
"""List the spoken phrases in a voiceover: start, end, the pause before it and a rough
syllable count. Use it to match phrases to the script when no speech-to-text is
available, then pick sync anchors (see references/sync_voiceover.md).

  python3 vo_segments.py voice.wav            # table
  python3 vo_segments.py voice.wav --json     # machine readable
Options: --gap 0.16 (min pause that splits phrases), --floor 38 (dB below peak = silence)
"""
import argparse, json, subprocess
import numpy as np
from scipy.signal import find_peaks
from scipy.ndimage import uniform_filter1d

ap = argparse.ArgumentParser(); ap.add_argument('wav'); ap.add_argument('--json', action='store_true')
ap.add_argument('--gap', type=float, default=0.16); ap.add_argument('--floor', type=float, default=38)
a = ap.parse_args()
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.wav, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32); hop = 160
e = np.array([np.sqrt(np.mean(x[i:i+400]**2)) for i in range(0, len(x)-400, hop)])
db = 20*np.log10(e+1e-6); speech = db > db.max() - a.floor
segs = []; inseg = False; sil = 0
for i, v in enumerate(speech):
    t = i*hop/16000
    if v:
        if not inseg: st = t; inseg = True
        last = t; sil = 0
    elif inseg:
        sil += hop/16000
        if sil > a.gap: segs.append((st, last)); inseg = False
if inseg: segs.append((st, last))
env = uniform_filter1d(e, 7); rows = []; prev = 0
for st, en in segs:
    s = env[int(st*100):int(en*100)+1]
    pk, _ = find_peaks(s, distance=9, prominence=s.max()*0.12) if len(s) > 3 else ([], None)
    rows.append(dict(start=round(st, 2), end=round(en, 2), pause_before=round(st-prev, 2), syllables=len(pk))); prev = en
if a.json: print(json.dumps(rows, indent=1))
else:
    print(f'duration {len(x)/16000:.2f}s, {len(rows)} phrases')
    for r in rows:
        mark = '  <- paragraph break?' if r['pause_before'] > 0.9 else ''
        print(f"{r['start']:7.2f}-{r['end']:7.2f}  pause {r['pause_before']:4.2f}  syl~{r['syllables']}{mark}")
