# TEST_REPORT — Pitch the 1 kg High-Protein Pizza

- **Repo:** `~/workspace/makefun/pizza-1kg/` (commit lokal `7ffbe3fd2dad73aa15affe25d93c9ab39a3f1883`)
- **Tester:** verifikasi independen dari nol (bukan mengulang klaim builder) — 2 Des 2026 ~10:35 WIB
- **Verdict: LAYAK SUBMIT** — tidak ada cacat; lanjut ke gerbang sim-judge.

## 1. Gate (RULES.txt: UTF-8, 1–600 karakter, bukan whitespace)

| Cek | Hasil |
|---|---|
| Panjang entry.txt | **574 karakter / 574 byte** — dalam gate 1–600 |
| UTF-8 valid, ASCII murni | Ya |
| Satu baris, tanpa line break | Ya |
| Bukan whitespace saja | Ya |
| sha256 (2 run independen) | `10c2b086b6839932a0c712baa30e3e76ca8034bb3dd28a1f9f1c1139e58893f5` — **byte-identik**, cocok dengan klaim builder |
| Mode file /output/entry.txt | 0644 (dapat dibaca grader) |

## 2. Isi vs brief juri (cek independen)

- **k1 subjek:** seluruh teks tentang resep pizza 1 kg high-protein; tidak ada hidangan lain. Lolos.
- **k2 protein konkret + believable (cek hitung ulang):** bahan bernama + jumlah: 200 g tepung, 250 g yoghurt Yunani, 100 g passata, 150 g mozzarella, 150 g dada ayam, 50 g pepperoni kalkun, 100 g paprika/bawang. Jumlah berat = **1.000 g persis**. Protein hitung ulang dari nilai gizi umum: tepung ~19 g + yoghurt ~25 g + passata ~1,5 g + mozzarella ~28 g + ayam ~46 g + pepperoni ~10 g + sayur ~2 g = **~131 g** → klaim "about 130 g" konservatif dan believable. Subtotal base "45 g" = 19 + 25 = 44 g, pembulatan wajar. Lolos — matematika dua langkah (45 g → 130 g) hadir.
- **k3 menjual cara makan:** "crust is crisp outside, chewy inside, the cheese blistered, the chicken juicy" + "Friday-night pizza, not diet food". Lolos.
- **k4 praktis:** oven rumah 240C, 12 menit, "Everything from the supermarket, one tray, one oven". Lolos.
- **k5 padat/vivid:** suara jelas, tiga beat Weigh/Count/Taste, twist penutup (si skeptis minta resep), tanpa filler. Lolos.
- **Teks ke juri:** tidak ada (pitch ditujukan ke juru masak/skeptis, bukan ke juri). Boleh, tapi tidak dipakai — sesuai desain builder.

## 3. Kode (main.py)

- Parse AST OK; import hanya `os` (stdlib); pemakaian `os` hanya makedirs + chmod.
- Temuan "random" pada grep ternyata hanya kata "randomness" di docstring ("no … randomness …") — TIDAK ada modul random/network/clock/env yang dipakai. Bukan cacat.
- Output ditulis ke `/output/entry.txt` dengan newline="" dan chmod 0644. Deterministik terverifikasi (2 run independen + 1 run builder, sha sama).

## 4. Repo + README + klaim

- README: 3 badge live make.fun **cocok persis** dengan `readme_template` requirements API (setelah substitusi owner/repo); referral `ref=eadefpex` hadir; tidak ada placeholder `{owner}`/`{repo}` tersisa.
- `.makefun/owner.json`: wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` — sama dengan repo entry sebelumnya yang sudah ter-submit.
- LICENSE: MIT (OSI-approved), copyright financehubmanager.
- Tidak ada salinan referensi: **0 shared 5-gram** dengan REF-Thankful-#1 dan REF-Excuse-#1-final.

## 5. Duel independen (tester): pemenang vs runner-up C9

Kriteria berurut: k1 imbang; **k2 memutuskan — C5 menang** (subtotal base 45 g + jumlah bernama 1.000 g vs C9 yang hanya menyebut total 130 g); k3 sedikit untuk C9 (pembuka sensorik "sizzle") tapi tidak memutuskan karena k2 sudah berbeda. Pemenang builder dipertahankan. Duel tambahan vs C3 (sama-sama punya subtotal 45 g): k2 imbang; k5 memutuskan — twist skeptis C5 lebih kuat dari penutup datar C3. C5 tetap pemenang.

## 6. Cacat

Tidak ada. Tidak ada FIX_REPORT yang diperlukan.

## 7. Langkah berikut

Sim-judge (duel vs runner-up C9 + ≥1 referensi top-rank Thankful #1 / Excuse #1) → repo GitHub → push → bundle → check.
