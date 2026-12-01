# Cutout Kotak Label · Label Box Cutout

**Kategori:** Pop & Grafis · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 3.6 potongan per 10 detik, ±2.8 detik per shot, panjang umum 49 detik

Foto cutout di atas latar warna datar (merah, biru, hijau, oranye). Label teks dalam kotak berwarna seperti stiker, kata tebal bertumpuk, objek 3D kecil.

## Palet
`#FFFFFF` `#D7261E` `#1E6FD9` `#1DB954`

## Huruf
Archivo Black, Inter (semua ada di folder `fonts/`).

## Adegan khas
- kotak label merah/hijau di atas foto
- latar datar warna penuh + objek tunggal
- kata tebal bertumpuk menutup objek
- foto top-down orang di meja
- tangan menutup tudung saji

## Gerak
Label slam masuk + overshoot, latar ganti warna per kalimat.

## Transisi
Color-cut di ketukan, slide label.

## Suara
Pop beat, SFX pop/klik.

## Cocok untuk
- marketing psikologi
- fakta brand
- listicle

## Hindari
- latar foto penuh terus-menerus

## Membangunnya dengan kit
`.label-box` dengan --bg berganti, latar warna datar per kalimat, `.cutout`, `slam`.

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
