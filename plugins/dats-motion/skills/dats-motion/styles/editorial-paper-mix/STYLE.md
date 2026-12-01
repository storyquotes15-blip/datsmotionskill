# Campuran Kertas Editorial · Editorial Paper Mix

**Kategori:** Kolase & Kertas · **Rasio default:** 9:16 (bisa 16:9) · **Ritme acuan:** 2.9 potongan per 10 detik, ±3.4 detik per shot, panjang umum 41 detik

Majalah bergerak: kertas dengan stabilo kuning, koran di atas kain berwarna, teka-teki silang, latar merah/krem dengan satu kata serif miring, bar caption kuning-oranye di bawah.

## Palet
`#F1ECE2` `#1B1B1B` `#C62828` `#FFD54F`

## Huruf
Crimson Text, Inter, Archivo Black (semua ada di folder `fonts/`).

## Adegan khas
- koran/artikel di atas kain merah dengan stethoscope/props
- stabilo menyorot kalimat
- satu kata serif italic di latar polos
- bar caption tebal di bawah
- foto top-down makro

## Gerak
Kertas meluncur & berputar sedikit, stabilo menggores kiri→kanan, zoom pelan.

## Transisi
Paper slide, cut ke latar polos.

## Suara
Lo-fi/editorial beat, SFX kertas.

## Cocok untuk
- investigasi bisnis
- kesehatan & sains
- cerita perusahaan

## Hindari
- UI digital dominan
- neon

## Membangunnya dengan kit
`.newspaper`, `.mark` + `highlight`, `.paper`, `.label-box` sebagai bar caption, latar kain merah/krem.

Mulai dari `kit/template-9x16.html`, lalu ganti isi, warna, dan durasi sesuai cerita pengguna. Gambar atau video milik pengguna masuk lewat `<img>` atau `img.clip` (lihat `TECHNIQUE.md`).
