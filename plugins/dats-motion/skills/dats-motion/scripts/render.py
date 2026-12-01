#!/usr/bin/env python3
"""Render a dats-motion page (window.seek(t))  to MP4 (or stills) with headless Chrome.

The page must define `window.seek(t)` (may return a Promise) and may define
`window.ready` (a Promise resolved when fonts/images are loaded).

Examples
  # stills at animation times (for checking frames before a full render)
  python3 render.py --html anim/index.html --stills 2 8.5 31 --outdir frames/

  # full render, 4 parallel workers, 30 fps
  python3 render.py --html anim/index.html --start 0 --end 93.5 --out out/video.mp4 --jobs 4

  # render on an OUTPUT timeline warped to a voiceover (see sync_voiceover.md)
  python3 render.py --html anim/index.html --warp warp.json --start 0 --end 99.8 --out out/video.mp4 --jobs 4
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

def find_chrome(explicit=None):
    if explicit: return explicit
    for c in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        p = shutil.which(c)
        if p: return p
    return None  # let Playwright use its bundled Chromium

def make_warp(path):
    if not path: return lambda o: o
    W = json.load(open(path))            # [[anim_time, output_time], ...] sorted
    A = [w[0] for w in W]; O = [w[1] for w in W]
    def warp(o):
        if o <= O[0]: return A[0] + (o - O[0])
        for i in range(1, len(O)):
            if o <= O[i]:
                u = (o - O[i-1]) / (O[i] - O[i-1])
                return A[i-1] + u * (A[i] - A[i-1])
        return A[-1] + (o - O[-1])
    return warp

def open_page(p, args):
    exe = find_chrome(args.chrome)
    kw = dict(args=['--no-sandbox', '--force-color-profile=srgb'])
    if exe: kw['executable_path'] = exe
    b = p.chromium.launch(**kw)
    pg = b.new_page(viewport={'width': args.width, 'height': args.height})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + os.path.abspath(args.html))
    pg.evaluate('window.ready || null')
    # the page declares its own size: <body data-w="1080" data-h="1920">
    dw, dh = pg.evaluate('[+(document.body.dataset.w||0), +(document.body.dataset.h||0)]')
    if dw and dh and not args.size_forced:
        pg.set_viewport_size({'width': dw, 'height': dh})
    return b, pg, errs

def render_range(args, start, end, out):
    from playwright.sync_api import sync_playwright
    warp = make_warp(args.warp)
    n = round((end - start) * args.fps)
    tmp = out + '.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(args.fps),
                           '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', str(args.crf),
                           '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(args.fps), tmp],
                          stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b, pg, errs = open_page(p, args)
        for i in range(n):
            pg.evaluate(f'seek({warp(start + i / args.fps):.5f})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        b.close()
    ff.stdin.close()
    if ff.wait() == 0:
        os.replace(tmp, out)   # only a finished render gets the real name
    else:
        sys.exit(f'ffmpeg failed for {out}')
    if errs: print('PAGE ERRORS:', errs[:5], file=sys.stderr)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--html', required=True)
    ap.add_argument('--out'); ap.add_argument('--start', type=float, default=0); ap.add_argument('--end', type=float)
    ap.add_argument('--stills', nargs='*', type=float); ap.add_argument('--outdir', default='frames')
    ap.add_argument('--warp', help='JSON [[anim_t, out_t], ...]; --start/--end/--stills are OUTPUT times')
    ap.add_argument('--fps', type=int, default=30); ap.add_argument('--crf', type=int, default=18)
    ap.add_argument('--width', type=int, default=1080); ap.add_argument('--height', type=int, default=1920)
    ap.add_argument('--jobs', type=int, default=1); ap.add_argument('--chrome')
    args = ap.parse_args()
    args.size_forced = any(a in sys.argv for a in ('--width', '--height'))

    if args.stills:
        from playwright.sync_api import sync_playwright
        os.makedirs(args.outdir, exist_ok=True); warp = make_warp(args.warp)
        with sync_playwright() as p:
            b, pg, errs = open_page(p, args)
            for t in args.stills:
                pg.evaluate(f'seek({warp(t):.5f})')
                pg.screenshot(path=os.path.join(args.outdir, f't{t:07.2f}.jpg'), type='jpeg', quality=85)
            b.close()
        if errs: print('PAGE ERRORS:', errs[:5], file=sys.stderr)
        return

    assert args.out and args.end, '--out and --end are required for a video render'
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    if args.jobs <= 1:
        render_range(args, args.start, args.end, args.out); return
    # split on whole frames, render chunks in parallel, join without re-encoding
    total = round((args.end - args.start) * args.fps); per = -(-total // args.jobs)
    tmpd = tempfile.mkdtemp(prefix='render_'); procs = []; parts = []
    for j in range(args.jobs):
        f0, f1 = j * per, min(total, (j + 1) * per)
        if f0 >= f1: break
        part = os.path.join(tmpd, f'part{j}.mp4'); parts.append(part)
        cmd = [sys.executable, __file__, '--html', args.html, '--out', part,
               '--start', str(args.start + f0 / args.fps), '--end', str(args.start + f1 / args.fps),
               '--fps', str(args.fps), '--crf', str(args.crf)]
        if args.size_forced: cmd += ['--width', str(args.width), '--height', str(args.height)]
        if args.warp: cmd += ['--warp', args.warp]
        if args.chrome: cmd += ['--chrome', args.chrome]
        procs.append(subprocess.Popen(cmd))
    if any(p.wait() for p in procs): sys.exit('a render worker failed')
    lst = os.path.join(tmpd, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    tmp = args.out + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, args.out); shutil.rmtree(tmpd)
    print('done', args.out)

if __name__ == '__main__':
    main()
