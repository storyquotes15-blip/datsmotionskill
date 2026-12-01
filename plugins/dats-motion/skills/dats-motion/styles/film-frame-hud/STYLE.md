# Bingkai Film HUD · Film Frame HUD

**Kategori:** Tipografi & Minimal · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 4.4 potongan per 10 detik, ±2.3 detik per shot, panjang umum 35 detik

Poster bergerak dengan tanda tepi film negatif (kode frame, angka, panah), crosshair HUD, garis ukur. Tipografi condensed tebal + coretan spidol merah.

## Palet
`#0E0E0E` `#F1EEE8` `#E3262E` `#39FF88`

## Huruf
Anton, Inter, Anonymous Pro (semua ada di folder `fonts/`).

## Adegan khas
- bingkai film dengan teks kecil vertikal di tepi
- crosshair & sudut bracket mengunci objek
- kata raksasa outline terpotong
- coretan/lingkaran spidol merah
- kertas grid dengan foto polaroid & selotip

## Gerak
Snap cepat (scale 1.15→1) dengan sedikit overshoot; jitter halus 1px; glitch RGB singkat.

## Transisi
Hard cut, glitch slice 3 frame, whip pan.

## Suara
Beat trap/phonk, riser pendek, SFX shutter kamera.

## Cocok untuk
- iklan kreator
- manifesto brand
- motivasi bisnis

## Hindari
- latar polos tanpa elemen HUD
- font serif klasik

## Membangunnya dengan kit
`.film-frame` (data-a/data-b), `.hud`, `.crosshair`, `.polaroid` + `.tape`, `.outline.cond`, `glitch`, SVG `draw` untuk coretan merah.

Mulai dari `demo/index.html` gaya ini, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
