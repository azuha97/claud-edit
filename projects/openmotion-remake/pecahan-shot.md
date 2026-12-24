# Pecahan shot: video rujukan powerbank Handin

Sumber: 33.9 s, 576×1024 (9:16), 30 fps. 18 shot, purata 1.9 s setiap shot. Audio sekitar -16 LUFS.
VO disusun daripada kapsyen yang tertera dalam video (sampel 6 fps), jadi perkataan yang sangat pendek mungkin tertinggal. Masa potongan ialah anggaran daripada pengesanan perubahan babak.

| # | Masa (s) | Fungsi | VO | Visual | Motion graphic |
|---|---|---|---|---|---|
| 1 | 0.0–2.4 | Hook | Bukan 5,000, bukan 10,000 | Tangan pegang produk dalam kereta | Dial mAh berpusing, nombor dipotong garis merah |
| 2 | 2.4–3.8 | Hook: jawapan | Tapi 20,000 mAh | Jari tunjuk produk atas konsol | Tolok separuh bulat menyala oren, "20,000 mAh" |
| 3 | 3.8–6.1 | Manfaat | Tapi boleh charge phone korang 3-4 kali | Produk dan telefon dalam tangan | Ikon kilat terisi, latar titik dan jalur oren |
| 4 | 6.1–7.5 | Emosi | Baru puas hati bawa | Produk di tapak tangan | Tiada |
| 5 | 7.5–8.6 | Masalah | Yang mana bosan | Produk atas dashboard, jalan di luar | Tiada |
| 6 | 8.6–10.8 | Masalah | Yang bawa powerbank kecil, bawa cepat habis kan | Produk depan stereng | Bingkai fokus "Saiz kecil", kad "Battery percentage" menurun |
| 7 | 10.8–13.3 | Reveal | Haa, powerbank ni, powerbank 20,000 mAh tau | Produk dan telefon di konsol, jari tunjuk | Tolok bulat dan kilat, kiraan ke 20,000 mAh |
| 8 | 13.3–15.7 | Bukti | And lagi best, and dia support fast charging tau | Produk atas konsol, bertukar x-ray | Kad "PD Fast Charging Chip", meter 35 watt |
| 9 | 15.7–18.3 | Bukti | Charging boleh charge penuh phone korang dalam sejam je | Telefon dicas atas kusyen | Kad 21% → 76%, "60 Minutes Full Charge" |
| 10 | 18.3–19.3 | Hilang ragu | (Sejam) and korang jangan risau | Produk diputar dalam tangan | Tiada |
| 11 | 19.3–21.3 | Ciri | Powerbank ni, powerbank bagi cable sekali | Kabel dekat kamera | Label "Lightning Cable" dan "Type-C" |
| 12 | 21.3–22.6 | Kegunaan | So lepas habis guna | Produk depan cermin sisi | Tiada |
| 13 | 22.6–24.7 | Kegunaan | Guna, jadikan tali gantung dekat beg | Produk masuk pouch | Tanda semak hijau, "SENANG BAWA" |
| 14 | 24.7–26.9 | Harga | Gantung. Harga asal mahal tau, tau RM200 | Produk atas kusyen | "HARGA ASAL", pil "RM 200", bulatan putus-putus |
| 15 | 26.9–28.9 | Tawaran | Tapi untuk hari ni je, ni bawah RM100 | Produk atas dashboard | Kad produk dan jenama, "64% OFF" |
| 16 | 28.9–30.3 | Urgensi | Untuk hari ni je tau, je | Belakang produk (cincin magnet) | "PROMO TERHAD", kiraan detik dari 02:00:00 |
| 17 | 30.3–31.7 | Urgensi | Esok lusa, esok harga naik balik | Produk depan stereng | Kiraan detik bersambung |
| 18 | 31.7–33.9 | CTA | So korang berminat, tekan beg kuning bawah ni | Tangan letak produk atas konsol | Tiada |

## Gaya

- **Kapsyen:** satu perkataan setiap kali, huruf besar, sans extra-bold lebar, putih, sekitar 69% dari atas.
- **Warna:** rakaman gelap hitam/kelabu, aksen oren, putih; merah untuk "salah", hijau untuk "betul".
- **Peralihan:** kilat oren, merah atau putih selama beberapa frame antara shot utama.
- **Lapisan:** grafik duduk di belakang produk, jadi produk perlu di-cutout.

## Kitar semula struktur

Hook nombor (0–4 s) → manfaat dan masalah (4–11 s) → reveal dan bukti (11–18 s) → ciri (18–25 s) → harga asal lawan promo (25–29 s) → urgensi (29–32 s) → beg kuning (32–34 s).

Tuntutan 35 W, cas penuh sejam, 3-4 kali cas, RM200 dan 64% adalah milik produk rujukan. Ganti dengan angka sebenar produk sendiri.

## Remake NanoRev

`output/nanorev-remake-v2.mp4`: 1080×1920, 30 fps, 18 shot. **Guna v2.** Tuntutan "3X kuasa pembersih" dan ">90% karbon" dibuang daripada suara dan grafik kerana tiada bukti ujian; v1 masih mengandunginya, jangan post.

- Bina semula: `python3 build.py && node render.cjs && python3 build.py mux`
- Suara: VO Daud M sedia ada (`../nanorev-injector/assets/vo/vo.mp3`), dipotong semula dan dilajukan 1.1x.
- Visual: `assets/konsol.jpg` dijana OpenMotion; klip Google Flow dan botol dari `../nanorev-injector`. Tiada rakaman Handin digunakan.
- Font: League Spartan. Logo dan warna diambil dari poster produk.
- Harga (RM40, RM12.26, -69%) ada dalam `shots.js`; tukar di situ jika promo berubah.
