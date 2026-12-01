# Kinetik Chat Minimal · Minimal Chat Kinetic

**Kategori:** Tipografi & Minimal · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 3.0 potongan per 10 detik, ±3.4 detik per shot, panjang umum 31 detik

Latar putih pucat atau hitam pekat bergantian. Satu kalimat pendek per layar, ukuran sedang, banyak ruang kosong. Sesekali bubble chat, kolom pencarian, atau pil sorotan hijau.

## Palet
`#F4F4F2` `#0B0B0B` `#2F7BFF` `#3BE36B`

## Huruf
Inter Display, Inter (semua ada di folder `fonts/`).

## Adegan khas
- kalimat diketik huruf demi huruf di tengah layar
- bubble chat biru/abu muncul bergantian
- kata kunci disorot pil hijau/neon
- tanda bingkai film (angka frame, crosshair) di tepi
- pola kata berulang yang memudar (everyone everyone…)

## Gerak
Kata masuk dengan blur+naik 20-40px; kamera nyaris diam; zoom pelan 1.00→1.04 per adegan.

## Transisi
Potong keras di ketukan, flash putih 2 frame, masking geser untuk ganti warna latar.

## Suara
Beat minimal (klik, sub-bass), whoosh tipis tiap kalimat, voiceover santai.

## Cocok untuk
- iklan aplikasi
- konten motivasi/marketing
- penjelasan cepat 20-40 detik

## Hindari
- lebih dari 8 kata per layar
- efek 3D berlebihan
- warna lebih dari 2 aksen

## Membangunnya dengan kit
`.bubble`/`.bubble.me`, `[data-type]` + `.caret`, `.film-frame`, `.pill` hijau untuk sorotan, `.kin` dengan `fadeUp`.

Mulai dari `demo/index.html` gaya ini, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
