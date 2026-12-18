---
name: codex-imagegen
description: Jana atau edit gambar (raster/foto/ilustrasi) guna Codex CLI (`codex exec`) dengan tool image_gen terbina dalam Codex melalui login ChatGPT — tak perlu OpenAI API key. Guna skill ini SETIAP KALI user minta "generate gambar", "jana gambar", "buat gambar", "edit gambar", "tukar gambar jadi full body", "tukar background", "buat poster/hero image/thumbnail guna Codex", atau lampirkan gambar dan minta diubah — walaupun mereka tak sebut "Codex" atau "skill". Jangan guna untuk ikon/logo/diagram yang lebih sesuai dibuat dalam SVG/HTML.
---

# Codex Image Gen

Jana gambar baru atau edit gambar sedia ada dengan memanggil Codex CLI. Codex guna tool `image_gen` terbina dalamnya (login ChatGPT), simpan hasil di `~/.codex/generated_images/...`, kemudian salin ke folder kerja.

## 1. Semak prasyarat (sekali sahaja setiap sesi)

```powershell
codex --version
codex login status
```

- Kalau `codex` tiada: `npm install -g @openai/codex`
- Kalau belum log masuk: minta user run `codex login` sendiri (browser) atau `codex login --device-auth`. Jangan masukkan kredensial untuk user.

## 2. Jana gambar baru

```powershell
codex exec --skip-git-repo-check -s workspace-write "<prompt>. Simpan hasil akhir sebagai <nama>.png dalam folder ini."
```

## 3. Edit gambar sedia ada

Salin dulu gambar yang user lampirkan ke folder kerja (cth. `gambar-asal.webp`), kemudian:

```powershell
codex exec --skip-git-repo-check -s workspace-write "Edit gambar yang dilampirkan guna built-in image_gen: <arahan>. Kekalkan <apa yang mesti kekal>. Simpan hasil akhir sebagai <nama>.png dalam folder ini." -i .\gambar-asal.webp
```

## Peraturan penting (dari pengalaman)

- **`--skip-git-repo-check`** wajib kalau folder bukan Git repo, jika tidak `codex exec` berhenti.
- **`-s workspace-write`** wajib — sandbox default `codex exec` adalah read-only, jadi fail tak boleh disimpan.
- **Letak `-i <fail>` SELEPAS prompt.** `-i` boleh terima banyak fail; kalau diletak sebelum prompt, prompt mungkin dianggap sebagai fail imej.
- **Jangan guna `< $null`** dalam PowerShell (operator `<` tak disokong). Mesej "Reading additional input from stdin..." boleh diabaikan.
- Run dengan timeout panjang (sehingga 10 minit); penjanaan biasanya ambil 1–3 minit.
- Jangan tulis ganti fail sedia ada kecuali user minta — guna nama baru seperti `hero-v2.png`.
- Warning `unrecognized configuration setting` atau ralat MCP lain (cth. Facebook Ads AuthRequired) dalam output tak menjejaskan penjanaan gambar.

## Menulis prompt yang baik

Susun: latar → subjek → gaya → komposisi → pencahayaan → kekangan. Untuk edit, nyatakan jelas apa yang **berubah** dan apa yang **kekal** (wajah, pakaian, latar, pencahayaan). Sentiasa tambah "fotorealistik" (jika foto), "tiada teks, tiada watermark", dan orientasi (portrait/landscape) bila relevan. Kalau arahan user samar (cth. "bagi full"), pilih tafsiran paling munasabah (cth. full body) dan nyatakan andaian itu kepada user.

## 4. Selepas siap

1. Baca fail hasil dengan tool Read untuk sahkan gambar betul (subjek, gaya, tiada kecacatan jelas).
2. Kalau tak memuaskan, run semula dengan SATU perubahan sasaran pada prompt.
3. Hantar fail kepada user (SendUserFile, `display: render`) dan beritahu nama fail, apa yang dikekalkan/ditambah, serta perintah yang digunakan supaya user boleh run sendiri.
4. Untuk gambar orang sebenar: ingatkan bahawa wajah dijana semula oleh AI dan mungkin sedikit berbeza daripada asal.
