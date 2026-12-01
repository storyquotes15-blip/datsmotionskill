# Building and rendering

## The page

One self-contained `index.html` per film: `<body data-w="1080" data-h="1920">` (9:16) or
`data-w="1920" data-h="1080"` (16:9), `kit/base.css`, `kit/engine.js`. One `<section class="scene">` per shot.

```html
<section class="scene" data-win="2.8 5.6" data-in="sceneIn 2.8 .5" data-out="sceneOut 5.2 .4"> … </section>
<div class="cond" data-in="slam 3.0 .45">1 MILIAR</div>
<div class="kin" data-kin="3.2 .1 scatter .6">Kata demi kata masuk</div>
<span data-type id="t">Teks diketik</span>  <!-- then Film.on(t => Film.type($('#t'), t, 1, 2.5)) -->
```

- `data-win="a b"`: the scene is visible from a to b seconds. Overlap scenes 0.1-0.3 s for crossfades.
- `data-in` / `data-out`: `<keyframes> <start> <dur> [easing]`. Times are absolute seconds.
- `.kin`: splits into words; word i starts at `start + i*step`.
- `Film.on(t => …)`: per-frame logic (typing, counters, cursor, playheads). Guard it with the scene's time window.
- `Film.path(t, keys)` moves a cursor: keys `[t, x, y]` or `[t, '#selector', dx, dy]` (aims at the live element).
- `Film.count(el, t, t0, t1, to)`, `Film.type(el, t, t0, t1)`, `Film.press(el, t, tclick)`, `Film.swap(el, localT)`.

Keyframes in `kit/base.css`: sceneIn sceneOut cutIn fadeIn fadeOut fadeUp fadeDown popIn slam bounceIn outUp slideL slideR
slideUp dropIn scatter cardUp flip wipeR wipeUp irisIn flash zoomSlow zoomOut driftX drift spin spinC float draw highlight shake glitch blink.

## The CSS kit (all drawn, no images needed)

| Need | Class |
|---|---|
| Backgrounds | `.bg-grid-paper` `.bg-cutting-mat` `.bg-blueprint` `.bg-dash-grid` `.bg-parchment` `.bg-wood` `.bg-felt` `.bg-cream` `.bg-concrete` `.bg-sky` |
| Atmosphere | `.grain` `.vignette` `.spotlight` `.sunburst` (+`spinC`) `.halftone` |
| Paper & props | `.paper` `.newspaper` (.mast .hd .cols) `.mark` (+`highlight`) `.sticky` `.label-box` `.tape` `.polaroid` `.frame-gold` `.tarot` |
| Retro objects | `.tv` (.screen) `.gameboy` (.screen) `.xp` (.tb .bd) |
| UI | `.window` (.tb with 3 `<i>`) `.window.light` `.phone` (.screen) `.bubble` `.bubble.me` `.prompt` `.prompt.dark` `.caret` `.pill` `.glass` `.icon3d` |
| Film & HUD | `.film-frame` (data-a / data-b labels) `.hud` (--s) `.crosshair` |
| Type | `.cond` (Anton) `.heavy` (Archivo Black) `.serif` `.ital` `.mono` `.outline` `.chrome` `.gradient-text` `.stencil` `.glow` |
| People placeholder | `.silhouette`, `.cutout` (white sticker edge for the user's cut-out photos) |

Fonts are bundled in `fonts/` (OFL). `new_film.py` copies them next to the film.

## User media

- Photos/logos: `<img src="media/logo.png">`.
- Video clips: cut them into frame folders, then play them frame-accurately:
  `python3 scripts/extract_clips.py clips.json films/<name>/clips` and `<img class="clip" data-c="name" data-s="4.0">`.
  Add `<script src="clips/meta.js"></script>` before `kit/engine.js`.
- Only the user's own material. Never draw third-party logos or characters.

## Render

```
python3 scripts/render.py --html films/x/index.html --stills 1 4 9 --outdir films/x/frames   # look first
python3 scripts/render.py --html films/x/index.html --start 0 --end 32 --out films/x/out/video.mp4 --jobs 4
bash scripts/contact_sheet.sh films/x/out/video.mp4 films/x/sheet.jpg 2 6
```
The renderer reads the page size from `data-w/data-h`, seeks every frame deterministically,
pipes JPEG frames to ffmpeg, splits long renders into parallel chunks and joins them without re-encoding.

## Backsound

`python3 scripts/music.py music.json out/music.wav [--warp warp.json]` synthesizes a royalty-free
trailer bed (drone, pad, pulsing bass, drums, risers, booms, hits, whooshes). Put the film's cut and
impact times into `music.json` (see the docstring); booms land on the cuts.

## Voice sync (video follows the voice)

1. `python3 scripts/vo_segments.py voice.wav` → phrases with start/end, pauses and syllable counts.
   Match them to the script by order and syllables (no speech-to-text needed).
2. Write `warp.json`: `[[animation_time, output_time], …]` — for each cue, animation time = when the
   page shows the thing; output time = when the word is spoken + the voice offset − 0.1 s.
3. `python3 scripts/check_warp.py warp.json` — keep speed factors between ~0.5 and ~3.5.
4. Render with `--warp warp.json` (start/end are output times), music with `--warp warp.json`.
5. `python3 scripts/mix.py --vo voice.wav --vo-offset 0.9 --music out/music.wav --duration <len> --video out/video.mp4 --out out/final.mp4`
   (voice cleanup, ducking, -14 LUFS, limiter).
6. Verify: grab frames at the times key words are spoken and look.

## Pitfalls

- Elements in a hidden scene have no running animations; the engine toggles visibility before seeking.
- An out-animation uses `fill: forwards` only, so it never overrides the in-animation before it starts.
- A rotating `.sunburst` must use `spinC` (keeps it centred).
- Cursor targets come from the live element (`'#selector'`), never hand-typed pixels.
- Temporary outputs end in `.mp4` and are renamed only after ffmpeg succeeds.
