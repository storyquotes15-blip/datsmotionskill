/* dats-motion engine — every frame is a pure function of time.
   The renderer calls window.seek(t); nothing plays in real time.

   Page setup:
     <body data-w="1080" data-h="1920">            (9:16; use 1920x1080 for 16:9)
     <section class="scene" data-win="0 4.2" data-in="sceneIn 0 .5" data-out="sceneOut 3.8 .4">…</section>
   Element animations:  data-in="<keyframes> <start> <dur> [easing]"   data-out="<keyframes> <start> <dur>"
   Kinetic words:       <div class="kin" data-kin="<start> <step> <keyframes> <dur>">Words here</div>
   Variables:           data-vars="--dx:40px;--r:8deg"
   Clip players:        <img class="clip" data-c="name" data-s="2.0" [data-loop]>   (frames from extract_clips.py)
   Per-frame logic:     Film.on(t => { … })   runs every frame after animations are set
*/
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const W = +document.body.dataset.w || 1080, H = +document.body.dataset.h || 1920, FPS = 30;
  document.documentElement.style.setProperty('--W', W + 'px');
  document.documentElement.style.setProperty('--H', H + 'px');
  const META = window.CLIP_META || {};
  const hooks = [];
  const rand = i => { const x = Math.sin(i * 999.13 + 7.7) * 43758.5453; return x - Math.floor(x); };
  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const ease = { io: x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, o: x => 1 - Math.pow(1 - x, 3), i: x => x * x * x };

  // kinetic text → words
  $$('.kin').forEach((el, ei) => {
    const [s, p, kf, d] = el.dataset.kin.split(' '); const words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map((w, i) => `<span class="w" data-in="${kf || 'fadeUp'} ${(+s + i * +p).toFixed(3)} ${d || .5}" style="--dx:${((rand(ei * 31 + i) - .5) * 600) | 0}px;--dy:${((rand(ei * 17 + i + 4) - .5) * 400) | 0}px;--r:${((rand(ei * 7 + i + 2) - .5) * 40) | 0}deg">${w}${i < words.length - 1 ? ' ' : ''}</span>`).join('');
  });
  // typewriter
  $$('[data-type]').forEach(el => { el.dataset.full = el.textContent; el.textContent = ''; });
  $$('[data-vars]').forEach(el => el.dataset.vars.split(';').filter(Boolean).forEach(kv => { const [k, v] = kv.split(':'); el.style.setProperty(k.trim(), v.trim()); }));
  const EASE = 'cubic-bezier(.16,.84,.24,1)';
  $$('[data-in],[data-out]').forEach(el => {
    const L = [];
    if (el.dataset.in) { const [k, s, d, e] = el.dataset.in.split(' '); L.push(`${k} ${d}s ${e || EASE} ${s}s both`); }
    if (el.dataset.out) { const [k, s, d] = el.dataset.out.split(' '); L.push(`${k} ${d}s cubic-bezier(.5,0,.75,0) ${s}s forwards`); }
    el.style.animation = L.join(',');
  });
  const scenes = $$('.scene').map(el => { const [a, b] = el.dataset.win.split(' ').map(Number); return { el, a, b }; });
  scenes.forEach(s => s.el.style.zIndex = Math.round(s.a * 10));

  function frameSrc(c, i) { const n = META[c]; if (!n) return ''; i = Math.max(0, Math.min(n - 1, i)); return `clips/${c}/f_${String(i + 1).padStart(4, '0')}.jpg`; }
  function setSrc(img, src, P) { if (!src) { img.style.visibility = 'hidden'; return; } img.style.visibility = ''; if (img.getAttribute('src') !== src) { img.setAttribute('src', src); P.push(img.decode().catch(() => { })); } }

  window.Film = {
    W, H, FPS, $, $$, rand, clamp, ease, on: f => hooks.push(f),
    /* cursor path: keys [[t, x, y] | [t, '#sel', dx, dy]] */
    point(k) { if (typeof k[1] !== 'string') return [k[1], k[2]]; const r = $(k[1]).getBoundingClientRect(); return [r.left + r.width / 2 + (k[2] || 0), r.top + r.height / 2 + (k[3] || 0)]; },
    path(t, keys) { const K = keys.map(k => [k[0], ...this.point(k)]); if (t <= K[0][0]) return K[0].slice(1); for (let i = 1; i < K.length; i++) if (t <= K[i][0]) { const [t0, x0, y0] = K[i - 1], [t1, x1, y1] = K[i], u = ease.io((t - t0) / (t1 - t0)); return [x0 + (x1 - x0) * u, y0 + (y1 - y0) * u]; } return K[K.length - 1].slice(1); },
    /* blur-in for text that changes each frame */
    swap(el, local, dur = .3) { const u = clamp(local / dur); el.style.opacity = u; el.style.filter = `blur(${(1 - u) * 16}px)`; el.style.transform = `translateY(${(1 - ease.o(u)) * 24}px)`; },
    /* typewriter: reveal data-type text between t0 and t1 */
    type(el, t, t0, t1) { const f = el.dataset.full || ''; el.textContent = f.slice(0, Math.floor(clamp((t - t0) / (t1 - t0)) * f.length)); },
    /* count a number */
    count(el, t, t0, t1, to, fmt = v => Math.round(v)) { el.textContent = fmt(ease.io(clamp((t - t0) / (t1 - t0))) * to); },
    press(el, t, tc) { const u = clamp((t - tc) / .18); el.style.transform = `scale(${1 - Math.sin(u * Math.PI) * .08})`; },
    lerp: (a, b, u) => a + (b - a) * u, range: (t, a, b) => clamp((t - a) / (b - a)),
  };

  window.seek = function (t) {
    scenes.forEach(s => s.el.style.display = (t >= s.a && t < s.b) ? 'block' : 'none');
    document.getAnimations().forEach(a => { a.pause(); a.currentTime = Math.max(0, t) * 1000; });
    const P = [];
    $$('img.clip').forEach(img => {
      const sc = img.closest('.scene'); if (sc && sc.style.display === 'none') return;
      const c = img.dataset.c; if (!META[c]) { img.style.visibility = 'hidden'; return; }
      let i = Math.floor((t - +img.dataset.s) * FPS); if (img.dataset.loop !== undefined) { const n = META[c]; i = ((i % n) + n) % n; }
      setSrc(img, frameSrc(c, i), P);
    });
    hooks.forEach(f => f(t));
    return Promise.all(P);
  };
  window.ready = Promise.all([document.fonts.ready, ...$$('img').map(i => i.decode().catch(() => { }))]);
})();
