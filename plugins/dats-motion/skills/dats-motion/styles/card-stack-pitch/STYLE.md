# Kartu Bertumpuk · Card Stack Pitch

**Kategori:** Produk & SaaS · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 1.8 potongan per 10 detik, ±5.7 detik per shot, panjang umum 30 detik

Satu kartu putih vertikal di tengah latar teal gelap, waveform audio di samping, kartu berganti isi (objek, kalimat) seperti slide.

## Palet
`#03191C` `#0E3B40` `#FFFFFF` `#63F2FF`

## Huruf
Inter Display, Gelasio (semua ada di folder `fonts/`).

## Adegan khas
- kartu putih di tengah
- waveform di kiri
- judul neon di atas
- isi kartu berganti

## Gerak
Kartu flip/ganti dengan tilt 3D, waveform hidup.

## Transisi
Card flip.

## Suara
Voiceover dominan, ambient.

## Cocok untuk
- pitch singkat
- copywriting brand

## Membangunnya dengan kit
kartu putih tengah + `flip`, waveform dari div berdenyut (sin(t)).

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
