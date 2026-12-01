#!/usr/bin/env python3
"""Build the datskillmotion gallery (gallery/index.html) from the styles in the skill.
   python3 gallery/build_gallery.py
Each style card shows its poster and demo when they exist, otherwise its palette."""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, 'plugins', 'dats-motion', 'skills', 'dats-motion')
REL = '../plugins/dats-motion/skills/dats-motion/styles'

def md(s):
    out, inlist = [], False
    for line in s.splitlines():
        t = html.escape(line)
        t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
        t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
        if line.startswith('- '):
            if not inlist: out.append('<ul>'); inlist = True
            out.append(f'<li>{t[2:]}</li>'); continue
        if inlist: out.append('</ul>'); inlist = False
        if line.startswith('## '): out.append(f'<h3>{t[3:]}</h3>')
        elif line.startswith('# '): continue
        elif line.strip(): out.append(f'<p>{t}</p>')
    if inlist: out.append('</ul>')
    return '\n'.join(out)

cats, styles = {}, []
for slug in sorted(os.listdir(os.path.join(SK, 'styles'))):
    d = os.path.join(SK, 'styles', slug)
    if not os.path.isfile(os.path.join(d, 'style.json')): continue
    m = json.load(open(os.path.join(d, 'style.json')))
    # preview.mp4/.jpg = contoh gaya (cuplikan video acuan); demo.mp4/poster.jpg = demo dari kode
    pv, pj = os.path.join(d, 'preview.mp4'), os.path.join(d, 'preview.jpg')
    m['poster'] = f'{REL}/{slug}/preview.jpg' if os.path.exists(pj) else (f'{REL}/{slug}/poster.jpg' if os.path.exists(os.path.join(d, 'poster.jpg')) else '')
    m['video'] = f'{REL}/{slug}/preview.mp4' if os.path.exists(pv) else (f'{REL}/{slug}/demo.mp4' if os.path.exists(os.path.join(d, 'demo.mp4')) else '')
    m['demo'] = f'{REL}/{slug}/demo.mp4' if os.path.exists(os.path.join(d, 'demo.mp4')) else ''
    m['doc'] = md(open(os.path.join(d, 'STYLE.md')).read())
    styles.append(m); cats[m['cat']] = m['category']
order = ['type', 'collage', 'pop', 'history', 'product', 'screen', 'creator']
styles.sort(key=lambda m: (not m['video'], order.index(m['cat']), m['name_id']))
n_demo = sum(1 for m in styles if m['video'])

page = open(os.path.join(ROOT, 'gallery', 'template.html')).read()
page = page.replace('__DATA__', json.dumps(styles, ensure_ascii=False))
page = page.replace('__CATS__', json.dumps([[c, cats[c]] for c in order if c in cats], ensure_ascii=False))
page = page.replace('__N__', str(len(styles))).replace('__NDEMO__', str(n_demo))
open(os.path.join(ROOT, 'gallery', 'index.html'), 'w').write(page)
print(f'gallery: {len(styles)} styles, {n_demo} with demos')
