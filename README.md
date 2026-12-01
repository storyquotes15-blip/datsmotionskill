<div align="center">

# datskillmotion

**48 gaya video motion graphic untuk Claude. Pilih gaya, ceritakan idemu, Claude membuat videonya sepenuhnya dengan kode.**

[▶ Buka galeri gaya](https://storyquotes15-blip.github.io/datsmotionskill/gallery/)

</div>

## Cara kerja

1. **Pilih gaya** di galeri: putar contohnya, baca panduannya.
2. **Minta dalam satu kalimat:**
   > Buatkan video 30 detik gaya **Pop Sinar Matahari** tentang toko kopi saya. Voiceover saya rekam sendiri.
3. **Claude menggarap semuanya:** naskah dan voiceover script, adegan demi adegan, render MP4,
   backsound bebas royalti, lalu menyinkronkan gambar dengan suara Anda kata demi kata.

Setiap video dibuat dari kode: halaman HTML yang menggambar setiap frame, dirender Chrome headless
dan ffmpeg. Tanpa kredit AI video, tanpa stok footage.

## Pasang

**Claude Code (disarankan)**
```sh
claude plugin marketplace add storyquotes15-blip/datsmotionskill
claude plugin install dats-motion@datskillmotion
```
Lalu minta seperti biasa, atau ketik `/dats-motion:dats-motion` untuk dipandu dari awal.

**Agen lain / tanpa marketplace:** salin `plugins/dats-motion/skills/dats-motion/` ke folder skills agen Anda.

**Aplikasi Claude:** zip folder `plugins/dats-motion/skills/dats-motion/`, lalu unggah sebagai skill.

**Kebutuhan:** Python 3 (numpy, scipy, playwright), ffmpeg, Google Chrome/Chromium.

## Gaya

48 gaya dalam 7 kategori: Tipografi & Minimal, Kolase & Kertas, Pop & Grafis, Sejarah & Dokumenter,
Produk & SaaS, Layar & Tutorial, Kreator & Sosial. Daftar lengkap: [`styles/README.md`](plugins/dats-motion/skills/dats-motion/styles/README.md).
Contoh 8 detik tersedia untuk sebagian gaya; sisanya menyusul bertahap.

## Isi skill

| File | Isi |
|---|---|
| `SKILL.md` | Alur kerja Claude: apa yang ditanyakan, urutan membuat film |
| `DIRECTOR.md` | Struktur cerita, hook, ritme, teks di layar, naskah voiceover, cek akhir |
| `TECHNIQUE.md` | Engine animasi, kit CSS, render, klip, sinkron suara, musik, mixing |
| `styles/<gaya>/STYLE.md` | Tampilan, palet, huruf, adegan khas, gerak, transisi, suara tiap gaya |
| `kit/` | `engine.js`, `base.css` (komponen yang digambar CSS), template 9:16 dan 16:9 |
| `scripts/` | `new_film.py`, `render.py`, `music.py`, `mix.py`, `vo_segments.py`, `check_warp.py`, `extract_clips.py`, `contact_sheet.sh` |
| `fonts/` | Font OFL yang dipakai gaya-gaya ini |

## Galeri

`gallery/index.html` dibangun dari folder gaya dengan `python3 gallery/build_gallery.py`.
Untuk GitHub Pages, aktifkan Pages dari branch `main` (root), lalu buka `/gallery/`.

## Lisensi

Kode dan panduan: MIT. Font: SIL Open Font License 1.1.
Semua gaya ditulis ulang dari pengamatan teknik visual; repo ini tidak memuat footage, logo, atau karakter milik kreator lain.

---

*English:* datskillmotion is a Claude skill with 48 motion-graphic video styles built entirely in code
(HTML frames → headless Chrome → ffmpeg), with a synthesized royalty-free backsound and voiceover sync.
Install with `claude plugin marketplace add storyquotes15-blip/datsmotionskill` and `claude plugin install dats-motion@datskillmotion`.
