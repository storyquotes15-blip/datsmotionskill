# Misteri Bertekstur · Gritty Mystery

**Kategori:** Sejarah & Dokumenter · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 2.3 potongan per 10 detik, ±4.3 detik per shot, panjang umum 38 detik

Tekstur batu/beton/kayu gelap, gunung berkabut, stensil putih atau kuning, kartu x-ray, bingkai foto berputar. Sangat lambat dan berat.

## Palet
`#1E2326` `#5E6B70` `#D6D2C4` `#E8C547`

## Huruf
Anton, Archivo Black (semua ada di folder `fonts/`).

## Adegan khas
- tekstur gelap full-screen
- stensil teks timbul di tekstur
- kartu x-ray/foto bersudut
- figur realistis di gerbang
- ruang gelap dengan teks kuning

## Gerak
Zoom sangat pelan, debu, cahaya menyapu tekstur.

## Transisi
Fade hitam panjang.

## Suara
Ambient gelap, rumble.

## Cocok untuk
- misteri
- cerita investigasi lambat

## Hindari
- tempo cepat
- warna cerah

## Membangunnya dengan kit
`.bg-concrete` + `.grain`, `.stencil`, `zoomSlow` sangat pelan, `.vignette`.

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
