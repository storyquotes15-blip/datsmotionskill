# Tutorial Editor Gelap · Dark Editor Tutorial

**Kategori:** Layar & Tutorial · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 0.9 potongan per 10 detik, ±11.1 detik per shot, panjang umum 39 detik

Rekaman antarmuka editor gelap yang di-zoom bagian penting, panel efek, timeline kuning, CTA merah tebal di akhir.

## Palet
`#0E0E10` `#2A2A2E` `#FFB800` `#E02020`

## Huruf
Inter, Archivo Black (semua ada di folder `fonts/`).

## Adegan khas
- zoom ke panel efek
- timeline dengan keyframe
- hasil akhir diputar
- CTA merah tebal

## Gerak
Zoom/pan presisi ke UI, kursor & klik.

## Transisi
Cut ke hasil.

## Suara
Beat lo-fi, voiceover tutorial.

## Cocok untuk
- tutorial software
- tips editing

## Membangunnya dengan kit
rekaman layar pengguna (`img.clip`) di-zoom dengan transform, kursor Film.path, CTA `.label-box`.

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
