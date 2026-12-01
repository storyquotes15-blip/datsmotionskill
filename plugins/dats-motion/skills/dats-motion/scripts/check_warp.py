#!/usr/bin/env python3
"""Print every segment of a warp file with its speed factor and flag extremes.
x1.0 = normal speed, x2.0 = animation plays twice as slow, x0.5 = twice as fast.
  python3 check_warp.py warp.json
"""
import json, sys
W = sorted(json.load(open(sys.argv[1])))
bad = 0
for (a0, o0), (a1, o1) in zip(W, W[1:]):
    if a1 <= a0 or o1 <= o0:
        print(f'NOT MONOTONIC at anim {a0}->{a1}, out {o0}->{o1}'); bad += 1; continue
    r = (o1 - o0) / (a1 - a0); flag = '  <-- extreme' if r < .5 or r > 3.5 else ''
    print(f'anim {a0:6.2f}->{a1:6.2f}   out {o0:6.2f}->{o1:6.2f}   x{r:4.2f}{flag}')
print(f'output length {W[-1][1]:.2f}s', '(errors!)' if bad else '')
