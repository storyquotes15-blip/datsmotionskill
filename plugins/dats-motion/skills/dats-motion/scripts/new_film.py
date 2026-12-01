#!/usr/bin/env python3
"""Start a film in a style: copies the style's demo page (or the blank template), the kit and
the fonts into a self-contained folder you can render and edit.

  python3 new_film.py sunburst-pop films/promo-kopi            # 9:16
  python3 new_film.py light-prompt-saas films/launch --ratio 16:9
"""
import argparse, os, shutil, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # skill folder
ap = argparse.ArgumentParser(); ap.add_argument('style'); ap.add_argument('dest')
ap.add_argument('--ratio', default='9:16', choices=['9:16', '16:9']); ap.add_argument('--blank', action='store_true')
a = ap.parse_args()
sdir = os.path.join(HERE, 'styles', a.style)
if not os.path.isdir(sdir):
    sys.exit(f'unknown style "{a.style}" — see {os.path.join(HERE, "styles", "README.md")}')
os.makedirs(a.dest, exist_ok=True)
demo = os.path.join(sdir, 'demo', 'index.html')
if os.path.exists(demo) and not a.blank:
    html = open(demo).read().replace('../../../kit/', 'kit/')
    if a.ratio == '16:9':
        html = html.replace('data-w="1080" data-h="1920"', 'data-w="1920" data-h="1080"')
        print('note: the demo was laid out for 9:16 — re-position elements for 16:9')
else:
    html = open(os.path.join(HERE, 'kit', 'template-9x16.html' if a.ratio == '9:16' else 'template-16x9.html')).read()
open(os.path.join(a.dest, 'index.html'), 'w').write(html)
for sub in ('kit', 'fonts'):
    shutil.copytree(os.path.join(HERE, sub), os.path.join(a.dest, sub), dirs_exist_ok=True)
shutil.copy(os.path.join(sdir, 'STYLE.md'), os.path.join(a.dest, 'STYLE.md'))
for d in ('media', 'clips', 'out', 'frames'): os.makedirs(os.path.join(a.dest, d), exist_ok=True)
print(f'film ready: {a.dest}/index.html  (style: {a.style}, {a.ratio})')
