# Kolase Kertas Nyata · Tactile Paper Collage

**Kategori:** Kolase & Kertas · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 4.5 potongan per 10 detik, ±2.2 detik per shot, panjang umum 26 detik

Explainer dari potongan kertas nyata: kata tercetak digunting, label kuning ditempel, gunung es dari kertas, papan kapur, tangan & kaset di meja kayu.

## Palet
`#2B2B2B` `#EDE6D6` `#F4D03F` `#2E8B7A`

## Huruf
Gelasio, Comic Relief, Inter (semua ada di folder `fonts/`).

## Adegan khas
- kata hasil guntingan di pola gelap
- label kuning 'sticky' menempel pada foto
- gunung es kertas + awan
- papan tulis kapur bertuliskan klaim
- tangan menunjuk/menyusun benda

## Gerak
Stop-motion terasa (12-15 fps untuk objek), bayangan nyata, sedikit goyang.

## Transisi
Kertas menutup layar, sobek, slide.

## Suara
Ukulele/indie ringan atau beat lo-fi, SFX kertas.

## Cocok untuk
- explainer startup
- edukasi
- produk fisik

## Hindari
- UI mulus 60fps
- glow neon

## Membangunnya dengan kit
`.paper` dengan rotasi acak, `.sticky`, `.tape`, potongan kata dalam `.label-box --bg:#fff`, gerak 12 fps (bulatkan t ke 1/12).

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
