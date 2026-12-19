# REVIEW — E3 Gearbox Treatment, draf v1

**Fail:** `output/e3-gearbox-draf-v1.mp4` · 1080×1920 · 30 fps · 53.5 s · H.264 + AAC

## Keputusan kreatif
- Ikut skrip & 12 babak yang diluluskan (`skrip-draf.md`); tiada storyline alternatif dibina kerana skrip sudah dipersetujui.
- Tema: neon ungu/biru (babak 1–5, masalah) → hitam-emas (6–12, produk).
- Sari kata atas perkataan demi perkataan (Whisper `small`, bahasa `ms`), ejaan dibetulkan ikut skrip (cth. "I3"→"E3", "depth stick"→"dipstick", "bag"→"beg"). Tiada sari kata di babak 12 kerana kad harga memaparkan perkataan yang sama.
- Botol produk dipotong dari gambar promo anda (`assets/produk-promo.jpg`), bukan dijana AI.
- Teks & harga dalam zon selamat TikTok/Reels/Shorts (x 120–780 di bawah y 840).

## Apa yang diukur vs dilihat
- `hyperframes check`: lulus, 0 ralat.
- Snapshot setiap babak + kad harga, dan frame dari MP4 sebenar: dilihat.
- Audio **diukur, tidak didengar**: −17.1 LUFS, true peak −1.0 dBTP, tiada clipping. Kesan bunyi: whoosh/glitch pada setiap potongan, riser → impact pada pendedahan produk (22.0 s), pop pada tanda ✅ dan harga, impact pada RM110.
- Tiada muzik latar (tiada sumber muzik dalam environment ini).

## Babak paling lemah & penambahbaikan
- Babak 9: botol dalam imej AI tiada label E3 (sengaja) — lebih baik guna rakaman sebenar tangan menuang produk.
- Babak 11: botol agak kecil di dalam perisai.
- Tanpa muzik, jeda antara ayat terasa sunyi; muzik latar ~0.14 volume akan memperbaikinya.
- Kenyaringan −17.1 LUFS sedikit di bawah sasaran sosial (−16 hingga −14); boleh dinaikkan ~2 dB.

## Amaran yang dikekalkan
- `composition_file_too_large` / `timeline_track_too_dense` pada `captions.html`: semua 45 kumpulan sari kata mesti dalam satu host sari kata (peraturan HyperFrames), jadi fail ini memang besar.

## Bina semula
`python3 build_video.py` (selepas tukar VO atau teks), kemudian `npx hyperframes check` dan `npx hyperframes render` dalam `video/`.
