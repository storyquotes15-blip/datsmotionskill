#!/usr/bin/env python3
"""Synthesize a royalty-free, tense trailer backsound (drone, pad, pulsing bass, drums,
risers, booms, hits, whooshes) whose impacts land on your scene cuts.

  python3 music.py music.json out/music.wav [--warp warp.json]

music.json (all times in ANIMATION seconds; with --warp they are mapped to the
output timeline so booms stay on the cuts after the video is synced to a voiceover):
{
  "duration": 93.5,                 # length without --warp (with --warp: last output time of warp.json)
  "bpm": 120,
  "roots": [73.42, 58.27, 87.31, 65.41],          # bass root per 2 bars (Dm Bb F C)
  "chords": [[146.83,174.61,220.0],[116.54,146.83,174.61],[174.61,220.0,261.63],[130.81,164.81,196.0]],
  "drive": [[0,0],[5,0.85],[10.8,0.55],[36,0],[41.2,0.45],[80,1],[86.8,0]],   # pulse + hats level
  "kick":  [[0,0],[5,1],[10.8,0.6],[36,0],[41.3,0.35],[80,1],[86.8,0]],       # kick level (>0.85 = full beat + snare)
  "drone": [[0,0],[1.5,0.55],[36,0.9],[41,0.5],[80,0.9],[93.5,0]],
  "pad":   [[0,0.25],[36,0.5],[41,0.3],[80,0.6],[93.5,0]],
  "booms":  [5.0, 15.2, 31.0, 80.0],
  "final_boom": 86.8,
  "hits":   [36, 37, 38, 39, 40],
  "risers": [[5.0, 2.4], [15.2, 2.0], [80.0, 3.0]],   # [hit time, riser length]
  "whooshes": [10.8, 19.4, 24.2],
  "tick_until": 5.0,
  "fade_out": 2.3
}
"""
import json, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]
if '--warp' in sys.argv:
    W = json.load(open(sys.argv[sys.argv.index('--warp') + 1])); WA = [w[0] for w in W]; WO = [w[1] for w in W]
    M = lambda a: float(np.interp(a, WA, WO))
else:
    M = lambda a: float(a)
MP = lambda pts: [(M(x), y) for x, y in pts]

SR = 44100
# with --warp the music follows the OUTPUT timeline, so its length is the warp's last output time
DUR = float(W[-1][1]) if '--warp' in sys.argv else float(cfg['duration'])
N = int(DUR * SR)
rng = np.random.default_rng(7); L = np.zeros(N); R = np.zeros(N)
t = np.arange(N) / SR

def lp(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc): return sosfilt(butter(2, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def saw(f, n, ph=0.0): return 2 * ((f * np.arange(n) / SR + ph) % 1.0) - 1
def seg(tt, pts):
    xs, ys = zip(*MP(pts)); return np.interp(tt, xs, ys)
def add(buf, x, t0, g=1.0):
    i = int(t0 * SR)
    if i >= N: return
    if i < 0: x = x[-i:]; i = 0
    m = min(len(x), N - i); buf[i:i+m] += x[:m] * g
def addst(x, t0, g=1.0, pan=0.0):
    add(L, x, t0, g * (1 - max(0, pan))); add(R, x, t0, g * (1 + min(0, pan)))

beat = 60 / cfg.get('bpm', 120); s16 = beat / 4
ROOTS = cfg.get('roots', [73.42, 58.27, 87.31, 65.41]); CH = cfg.get('chords')
bar2 = beat * 8
root_at = lambda tt: ROOTS[int(tt // bar2) % len(ROOTS)]
chord_at = lambda tt: CH[int(tt // bar2) % len(CH)]

# drone
dr = 0.5*np.sin(2*np.pi*ROOTS[0]/2*t) + 0.25*lp(saw(ROOTS[0], N), 220)
dr *= seg(t, cfg['drone']) * (1 + .15*np.sin(2*np.pi*.11*t)); L += dr*.55; R += dr*.55
# pad
pad = np.zeros(N); padR = np.zeros(N); n = int((bar2 + .4) * SR)
for b in range(int(DUR // bar2) + 1):
    t0 = b * bar2
    for f in chord_at(t0):
        v = sum(saw(f*d, n, rng.random()) for d in (0.995, 1.0, 1.006))
        e = np.minimum(1, np.arange(n)/SR/1.2) * np.minimum(1, (bar2 + .4 - np.arange(n)/SR)/0.6)
        x = lp(v*e, 900)/3; add(pad, x, t0); add(padR, np.roll(x, 300), t0)
pg = seg(t, cfg['pad']); L += pad*pg*.22; R += padR*pg*.22
# pulse ostinato
PAT = [0,0,12,0, 0,0,12,0, 0,12,0,0, 7,0,12,0]; cache = {}
def note(f):
    if f not in cache:
        k = int(.16*SR); tt = np.arange(k)/SR
        cache[f] = lp((saw(f, k) + .5*saw(f*1.005, k)) * np.exp(-tt/.055), 1100)
    return cache[f]
dv = lambda tt: float(seg(tt, cfg['drive'])); kg = lambda tt: float(seg(tt, cfg['kick']))
step = 0
while step * s16 < DUR:
    tt = step * s16; g = dv(tt)
    if g > .01:
        addst(note(round(root_at(tt) * 2 ** (PAT[step % 16] / 12), 2)), tt, .32*g*(1 if step % 4 == 0 else .75),
              pan=.25 if step % 2 else -.25)
    step += 1
# drums
def kick():
    k = int(.45*SR); tt = np.arange(k)/SR; ph = 2*np.pi*np.cumsum(45 + 95*np.exp(-tt/.03))/SR
    return np.tanh(2.2*np.sin(ph)*np.exp(-tt/.16))
def hat(o=False):
    k = int((.18 if o else .05)*SR); tt = np.arange(k)/SR
    return hp(rng.standard_normal(k), 7000) * np.exp(-tt/(.06 if o else .012))
def snare():
    k = int(.35*SR); tt = np.arange(k)/SR
    return bp(rng.standard_normal(k), 900, 6000)*np.exp(-tt/.09)*.8 + np.sin(2*np.pi*190*tt)*np.exp(-tt/.05)*.6
K, H, HO, S = kick(), hat(), hat(True), snare(); b = 0
while b * beat < DUR:
    tt = b * beat; g = kg(tt); d = dv(tt)
    if g > .01:
        full = g > .85
        if full or b % 2 == 0: addst(K, tt, .9*g)
        if full and b % 2 == 1: addst(S, tt, .45*g, pan=.05)
    if d > .01:
        addst(H, tt + beat/2, .10*d, pan=.35); addst(H, tt, .06*d, pan=-.35)
        if b % 4 == 3: addst(HO, tt + beat/2, .07*d, pan=.3)
    b += 1
for i in range(int(M(cfg.get('tick_until', 0)) / .25)):
    addst(hat(), i*.25, .10 if i % 2 == 0 else .06, pan=.4 if i % 2 else -.4)
# fx
def riser(ln):
    k = int(ln*SR); tt = np.arange(k)/SR; u = tt/ln
    return hp(rng.standard_normal(k), 1500)*u**3*.6 + np.sin(2*np.pi*np.cumsum(180 + 1400*u**2)/SR)*u**2*.35
def whoosh(ln=.55):
    k = int(ln*SR); u = np.arange(k)/SR/ln
    return bp(rng.standard_normal(k), 400, 5000) * np.sin(np.pi*u)**2
def boom(big=1.0):
    k = int(4*SR); tt = np.arange(k)/SR
    sub = np.sin(2*np.pi*np.cumsum(30 + 70*np.exp(-tt/.25))/SR) * np.exp(-tt/1.4)
    nz = lp(rng.standard_normal(k), 500) * np.exp(-tt/.25)
    br = lp(sum(saw(f, k) for f in (36.71, 73.42, 110.0, 146.83*1.003)), 600) * np.minimum(1, tt/.04) * np.exp(-tt/1.6) * .35
    return np.tanh(1.6*(sub + nz*.5 + br*big))
def hit():
    k = int(1.4*SR); tt = np.arange(k)/SR
    return np.tanh(2*(np.sin(2*np.pi*np.cumsum(40 + 90*np.exp(-tt/.08))/SR)*np.exp(-tt/.35)
                      + bp(rng.standard_normal(k), 200, 3000)*np.exp(-tt/.06)*.5))
FX = np.zeros(N)
for t0, ln in cfg.get('risers', []): add(FX, riser(ln), M(t0) - ln, .5)
for t0 in cfg.get('booms', []): addst(boom(), M(t0), .9); add(FX, boom(), M(t0), .5)
if cfg.get('final_boom') is not None:
    fb = M(cfg['final_boom']); addst(boom(1.4), fb, 1.0); add(FX, boom(1.4), fb, .7)
for t0 in cfg.get('hits', []): addst(hit(), M(t0), .8); add(FX, hit(), M(t0), .35)
for t0 in cfg.get('whooshes', []):
    w = whoosh(); add(FX, w, M(t0) - .3, .35); addst(w, M(t0) - .3, .25, pan=.2)
k = int(2.8*SR); tt = np.arange(k)/SR
ir = lp(rng.standard_normal(k) * np.exp(-tt/.7), 5000); ir /= np.sqrt(np.sum(ir**2))
L += FX*.35 + fftconvolve(FX + pad*pg*.05, ir)[:N]*.35
R += FX*.35 + fftconvolve(FX + padR*pg*.05, np.roll(ir, 500))[:N]*.35
fade = np.interp(t, [0, DUR - cfg.get('fade_out', 2.3), DUR], [1, 1, 0]); L *= fade; R *= fade
mx = max(np.abs(L).max(), np.abs(R).max())
L = np.tanh(1.2*L/mx)/np.tanh(1.2); R = np.tanh(1.2*R/mx)/np.tanh(1.2)
pcm = (np.stack([L, R], 1) * .89 * 32767).astype(np.int16)
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('wrote', OUT, f'{DUR:.1f}s')
