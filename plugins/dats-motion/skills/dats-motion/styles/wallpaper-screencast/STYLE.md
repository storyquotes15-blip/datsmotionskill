# Rekam Layar Wallpaper · Wallpaper Screencast

**Kategori:** Layar & Tutorial · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 2.0 potongan per 10 detik, ±5.0 detik per shot, panjang umum 32 detik

Jendela aplikasi di atas wallpaper pemandangan (gunung, padang bunga, awan) seperti desktop macOS; chat AI → timeline editor; kata putih minimal di antara.

## Palet
`#1A1A1A` `#F5F5F7` `#FF7A00` `#8B5CF6`

## Huruf
Inter Display, Inter (semua ada di folder `fonts/`).

## Adegan khas
- jendela app di wallpaper alam
- chat input mengetik
- timeline editor terisi
- sebelum/sesudah
- logo + CTA

## Gerak
Zoom ke area UI, kursor bergerak, jendela scale-in.

## Transisi
Zoom out ke desktop, slide.

## Suara
Lo-fi upbeat, klik UI.

## Cocok untuk
- AI tools
- tutorial produk
- SaaS demo

## Membangunnya dengan kit
wallpaper gradien alam, `.window` + `.prompt.dark`, timeline dari div `wipeR`, playhead.

Mulai dari `demo/index.html` gaya ini, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
