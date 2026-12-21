# NanoRev Nano Fuel Injector: analisis reference dan skrip draf

## 1. Apa yang reference buat (otomotifcareness, 77 s)

| Bahagian | Masa | Isi |
|---|---|---|
| Hook | 0–5 s | "Kereta korang makin kuat makan minyak… subsidi RM300 tak cukup" |
| Masalah | 5–29 s | pedal berat, enjin bergegar idle, dah servis/tukar plug tak settle, kerak karbon sumbat injector, jam/mileage tinggi/e-hailing, semput/tersadai |
| Penyelesaian | 29–45 s | rawatan dari dalam, cecair formula khas, tanggal karbon, octane booster, pick up ringan, tanpa buka skru |
| Cara guna | 45–59 s | petrol RM30–40 dalam tangki, tuang 1 botol, setiap 5,000 km |
| Risiko + CTA | 59–77 s | jangan tuang aditif sembarangan, top overhaul RM1000, stok licin, beg kuning |

Gaya visual: HUD hologram teal gelap, kereta X-ray, potongan setiap ~2.5 s, kata kunci kecil di atas dan tajuk besar di bawah.

**Kelemahan yang boleh diperbaiki:**
1. **Hook lambat dan lembut.** Ayat pertama cuma kenyataan; tiada kejutan visual dalam 1 saat pertama.
2. **Terlalu panjang (77 s).** Babak masalah berulang (pedal berat, bergegar, servis, jam, mileage, semput) sampai 24 saat.
3. **Tiada bukti.** Poster ada "3X kuasa pembersih", ">90% karbon", "formulasi Jerman", "selamat turbo/GDI", tapi video tak guna.
4. **Tiada harga atau tawaran.** CTA hanya "stok licin", tiada sebab untuk beli sekarang.
5. **Nada datar.** Bacaan rata, kurang naik turun.
6. **Visual produk lewat.** Produk hanya keluar di saat 64+.

## 2. Strategi versi kita (≈50 s)

- **Hook 0–3 s:** pattern interrupt ("STOP!") + subsidi tak cukup + visual kontras (jarum minyak jatuh ke E dan semburan injector kotor vs bersih).
- **Masalah dipadatkan** ke 3 simptom dalam satu babak dengan badge.
- **Produk keluar awal** (~saat 20) dengan bukti dari poster.
- **Cara guna 1 babak**, kemudian **harga + perbandingan kos overhaul + urgensi + beg kuning**.
- Potongan setiap 2–3 s, caption perkataan demi perkataan, zoom punch dan SFX pada setiap kata kunci, nada VO bersemangat.

## 3. Skrip draf

| # | Masa | VO | Tajuk di skrin | Visual |
|---|---|---|---|---|
| 1 | 0–3 s | STOP! Minyak subsidi pun tak cukup sebulan? | SUBSIDI TAK CUKUP?! | Jarum minyak jatuh laju ke E, amaran merah berkelip |
| 2 | 3–6 s | Bukan harga minyak masalahnya… injector korang yang dah tersumbat! | INJECTOR TERSUMBAT! | Macro injector kotor: semburan menitis, tak sekata |
| 3 | 6–10 s | Pick up berat, enjin bergegar masa idle, minyak cepat kering! | 3 badge simptom | Kereta X-ray, enjin bergegar |
| 4 | 10–13 s | Dah servis, dah tukar plug, tapi tetap sama? | DAH SERVIS PUN SAMA? | Plug dan kunci di atas meja, X merah |
| 5 | 13–17 s | Puncanya kerak karbon yang melekat dalam injector dan kebuk pembakaran. | KERAK KARBON! | Karbon hitam melekat pada muncung injector |
| 6 | 17–21 s | Kalau dibiar, enjin makin lemah, sampai kena top overhaul. Ribu-ribu ringgit melayang! | TOP OVERHAUL = RIBUAN RINGGIT | Enjin dibuka di bengkel, angka RM naik |
| 7 | 21–25 s | Sebab tu, korang kena cuba NanoRev Nano Fuel Injector Treatment! | NANOREV | Reveal botol sebenar (dari gambar produk), kilat cahaya hijau |
| 8 | 25–31 s | Formulasi Jerman, tiga kali kuasa pembersih, dan terbukti bersihkan lebih sembilan puluh peratus karbon, berdasarkan ujian! | ✅ 3 bukti dari poster | Botol + checklist muncul satu-satu |
| 9 | 31–33 s | Selamat untuk enjin turbo dan GDI. | TURBO / GDI ✅ | Ikon perisai |
| 10 | 33–37 s | Semburan injector kembali halus, pembakaran padu, pick up ringan semula! | PICK UP RINGAN! | Macro injector bersih: kabus halus sekata, kereta memecut |
| 11 | 37–41 s | Cara guna senang je. Tuang satu botol terus dalam tangki minyak. Tak perlu buka satu skru pun! | TUANG 1 BOTOL KE TANGKI | Tuang botol ke muncung tangki |
| 12 | 41–45 s | Dah lebih seribu repeat order! Harga promo pun gila-gila, jauh lebih murah dari top overhaul. | 1K+ REPEAT ORDER · ~~RM40~~ RM12.26 (-69%) · FREE SHIPPING | Kad harga (gaya E3) |
| 13 | 45–50 s | Beli tiga, percuma satu! Tekan beg kuning sekarang, sebelum promo habis! | BELI 3 PERCUMA 1 · BELI 6 PERCUMA 2 · TEKAN BEG KUNING | 3+1 botol + beg kuning berdenyut |

## 4. Keputusan

- Harga (tangkapan skrin TikTok Shop): 1 botol RM12.26, asal RM40 (-69%), free shipping; bundle beli 3 percuma 1, beli 6 percuma 2; "1K+ repurchases".
- Harga tepat hanya di skrin, tidak disebut dalam VO, supaya mudah ditukar dan dirender semula jika harga berubah.
- "Setiap 5,000 km" dan "petrol RM30–40 dalam tangki" tidak digunakan kerana belum disahkan dengan label.
- "Octane booster / naikkan RON" tidak digunakan kerana tiada pada poster.
- Hook sebut "subsidi tak cukup" sahaja, tanpa angka liter atau ringgit.
