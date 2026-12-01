# Remix Berita Viral · Viral News Remix

**Kategori:** Kolase & Kertas · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 9.6 potongan per 10 detik, ±1.0 detik per shot, panjang umum 31 detik

Berita bisnis/teknologi dibuat cepat: potongan artikel glitch merah-sian, orang dipotong (cutout) di depan judul serif raksasa, grid gelap dengan ikon aplikasi melayang, objek surreal 3D, kertas krem dengan kalimat serif miring.

## Palet
`#0D0D0D` `#F3EEE4` `#E53935` `#22D3EE`

## Huruf
Gelasio, Inter, Anton (semua ada di folder `fonts/`).

## Adegan khas
- artikel berita glitch RGB
- cutout tokoh + angka/headline serif raksasa di belakang
- grid gelap dengan ikon melayang
- objek surreal (uang di awan)
- kertas krem + kalimat italic
- ponsel CTA di akhir

## Gerak
Cepat (6-10 potongan/10 detik), zoom punch-in, parallax cutout.

## Transisi
Glitch cut, whip, flash.

## Suara
Beat cepat, SFX ketik & notifikasi, voiceover energik.

## Cocok untuk
- berita AI/startup
- ringkasan tren
- reaksi pasar

## Hindari
- tempo lambat
- latar polos lama

## Membangunnya dengan kit
`glitch`, `.newspaper`, `.serif` raksasa di belakang `.cutout`, `.bg-dash-grid` + `.icon3d` melayang, `.phone` untuk CTA.

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
