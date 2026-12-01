# Kinetik Grunge Musik · Grunge Kinetic MV

**Kategori:** Tipografi & Minimal · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 21.3 potongan per 10 detik, ±0.5 detik per shot, panjang umum 17 detik

Video musik/lirik super cepat (15-25 potongan per 10 detik). Hitam-putih kontras, stensil, halftone, cipratan tinta, merah darah sebagai aksen.

## Palet
`#000000` `#FFFFFF` `#D7141A` `#F5C400`

## Huruf
Anton, Archivo Black (semua ada di folder `fonts/`).

## Adegan khas
- huruf pecah tersebar lalu menyatu
- kata memutar mengikuti lingkaran
- siluet manusia hitam di atas kertas
- kepala tertutup kotak/coretan
- layar TV bertumpuk menampilkan kata

## Gerak
Setiap ketukan = layar baru; skala melompat, rotasi 90°, strobe hitam-putih.

## Transisi
Cut per beat, invert flash, film burn.

## Suara
Hip-hop/rap/rock beat keras, tanpa voiceover (lirik jadi teks).

## Cocok untuk
- lirik video
- teaser rilis lagu
- promo event

## Hindari
- tempo lambat
- teks panjang

## Membangunnya dengan kit
`.cond`/`.stencil`, `.halftone`, `.grain`, `slam`/`shake`, satu scene per ketukan (0.3-0.6 dtk).

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
