# Hitam-Putih Satu Warna · Mono Color Pop

**Kategori:** Tipografi & Minimal · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 1.8 potongan per 10 detik, ±5.6 detik per shot, panjang umum 42 detik

Semua adegan hitam-putih kecuali SATU objek berwarna (produk, gedung, logo). Teks kecil huruf kecil di tengah bawah.

## Palet
`#1A1A1A` `#E6E6E6` `#E02424` `#1E7BFF`

## Huruf
Inter, Inter Display (semua ada di folder `fonts/`).

## Adegan khas
- produk berwarna di dunia abu-abu
- gedung/objek merah di foto B&W
- bubble ucapan putih kecil
- teks kecil lowercase di tengah

## Gerak
Kamera dolly pelan, objek warna sedikit lebih tajam & bergerak.

## Transisi
Match cut antarobjek, fade abu.

## Suara
Ambient + detak jam, voiceover tenang.

## Cocok untuk
- psikologi produk
- sejarah brand
- perbandingan

## Hindari
- banyak warna
- teks besar

## Membangunnya dengan kit
`filter:grayscale(1)` pada semua lapisan kecuali objek utama, `.bubble`, caption kecil lowercase.

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
