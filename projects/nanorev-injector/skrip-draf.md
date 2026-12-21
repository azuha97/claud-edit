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

- **Hook 0–3 s:** pattern interrupt ("STOP!") + duit + visual kontras (jarum minyak jatuh ke E dan semburan injector kotor vs bersih).
- **Masalah dipadatkan** ke 3 simptom dalam satu babak dengan badge.
- **Produk keluar awal** (~saat 20) dengan bukti dari poster.
- **Cara guna 1 babak**, kemudian **harga + perbandingan kos overhaul + urgensi + beg kuning**.
- Potongan setiap 2–3 s, caption perkataan demi perkataan, zoom punch dan SFX pada setiap kata kunci, nada VO bersemangat.

## 3. Skrip draf

| # | Masa | VO | Tajuk di skrin | Visual |
|---|---|---|---|---|
| 1 | 0–3 s | STOP! Minyak RM300 sebulan pun tak cukup? | RM300 TAK CUKUP?! | Jarum minyak jatuh laju ke E, amaran merah berkelip |
| 2 | 3–6 s | Bukan harga minyak masalahnya… injector korang yang dah tersumbat! | INJECTOR TERSUMBAT! | Macro injector kotor: semburan menitis, tak sekata |
| 3 | 6–10 s | Pick up berat, enjin bergegar masa idle, minyak cepat kering! | 3 badge simptom | Kereta X-ray, enjin bergegar |
| 4 | 10–13 s | Dah servis, dah tukar plug, tapi tetap sama? | DAH SERVIS PUN SAMA? | Plug dan kunci di atas meja, X merah |
| 5 | 13–17 s | Puncanya kerak karbon yang melekat dalam injector dan kebuk pembakaran. | KERAK KARBON! | Karbon hitam melekat pada muncung injector |
| 6 | 17–21 s | Kalau dibiar, enjin makin lemah, sampai kena top overhaul. Ribu-ribu ringgit melayang! | TOP OVERHAUL = RIBUAN RINGGIT | Enjin dibuka di bengkel, angka RM naik |
| 7 | 21–25 s | Sebab tu, korang kena cuba NanoRev Nano Fuel Injector Treatment! | NANOREV | Reveal botol sebenar (dari gambar produk), kilat cahaya hijau |
| 8 | 25–31 s | Formulasi Jerman, tiga kali kuasa pembersih, dan terbukti bersihkan lebih sembilan puluh peratus karbon, berdasarkan ujian! | ✅ 3 bukti dari poster | Botol + checklist muncul satu-satu |
| 9 | 31–33 s | Selamat untuk enjin turbo dan GDI. | TURBO / GDI ✅ | Ikon perisai |
| 10 | 33–37 s | Semburan injector kembali halus, pembakaran padu, pick up ringan semula! | PICK UP RINGAN! | Macro injector bersih: kabus halus sekata, kereta memecut |
| 11 | 37–41 s | Cara guna senang je: tuang satu botol dalam tangki minyak, setiap lima ribu kilometer. Tak perlu buka satu skru pun! | TUANG 1 BOTOL / SETIAP 5,000 KM | Tuang botol ke muncung tangki |
| 12 | 41–45 s | Satu botol cuma [HARGA], jauh lebih murah dari bayar top overhaul! | [HARGA] vs RM1000+ | Kad harga (gaya E3) |
| 13 | 45–50 s | Stok cepat habis sebab ramai repeat order. Tekan beg kuning sekarang, sebelum kehabisan! | TEKAN BEG KUNING | Botol + beg kuning berdenyut |

## 4. Perkara yang perlu disahkan sebelum siap

- Harga dan promosi (contoh: 1 botol RM__, 2 botol RM__, harga asal dicoret).
- Cara guna ikut label: perlu minyak berapa dalam tangki? Setiap berapa km? (Reference kata petrol RM30–40 dan setiap 5,000 km.)
- "Ramai repeat order" mesti benar. Kalau tak pasti, tukar ke "Stok terhad".
- "Octane booster / naikkan RON" (dari reference) tidak ada pada poster, jadi tidak digunakan.
- Reference sebut "subsidi RM300": kuota subsidi BUDI95 dikira dalam liter, bukan ringgit, jadi skrip guna "minyak RM300 sebulan" (perbelanjaan).
