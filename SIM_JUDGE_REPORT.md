# SIM_JUDGE_REPORT — Pitch the 1 kg High-Protein Pizza

- **Bounty:** `u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0` ($2, winner-take-all #1)
- **Entry yang dinilai:** v2 (575 karakter, sha256 `c0bbfc71b333d8394bd42442837b25ee02459063ae1eefe5db9e8833727dba88`), commit lokal `4bd8b3b`
- **Model proxy:** DeepSeek deepseek-v4.1-flash:free via Sandbase (BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank). **Gemini gemini-3.5-flash 429 empat kali** (10:40, 10:44, 10:51, 11:03 WIB) sehingga panel memakai DeepSeek sesuai fallback tugas; DeepSeek sempat timeout 3× (timeout 120 dtk) sebelum panel v2 diselesaikan dengan timeout 300 dtk.
- **Referensi TOP RANK (aturan 2 Des 07:22 WIB):** REF-Thankful-#1 (final #1, skor ~873.341) + REF-Excuse-#1-final (final #1, 796.665) — board bounty ini blind, jadi referensi = top-10 terpublikasi bounty teks tertutup terdekat. TIDAK ADA referensi resep pizza terpublikasi; duel vs referensi lintas-bounty mengukur spesifisitas/struktur teks, bukan rasa.

## Panel penentu (v2, DeepSeek, timeout 300 dtk, 6 panggilan)

| Duel | Hasil | Margin rata-rata |
|---|---|---|
| v2 vs runner-up C9 | **split** | +0,0 (call1 v2 +2 k2; call2 C9 +2 k3) |
| v2 vs REF-Thankful-#1 | **v2 menang** | +5,0 (k1 dua arah) |
| v2 vs REF-Excuse-#1-final | **v2 menang** | +5,0 (k1 dua arah) |

**Panel win rate: 0,83 (2,5/3) → WORTH SUBMIT.**

## Duel vs top rank (wajib)

- **vs REF-Thankful-#1 — MENANG +5,0 (k1):** "Criterion 1 is decisive: A is a pitch for the required 1 kg high-protein pizza recipe, while B is an unrelated bakery story." Dua arah sama.
- **vs REF-Excuse-#1-final — MENANG +5,0 (k1):** "Criterion 1 decides overwhelmingly: Entry A is a concrete, appetizing, practical pitch for the required 1 kg high-protein pizza, while Entry B is not about the pizza recipe at all." Dua arah sama.
- **Catatan jujur (gap skor):** margin +5 vs kedua referensi **bukan** bukti keunggulan mutlak — referensi lintas-bounty itu bukan pitch pizza, jadi k1 memutuskan secara trivial (mereka gagal k1 karena memang bukan resep pizza). Duel yang bermakna adalah vs runner-up C9: **split +0,0** — v2 menang k2 (protein lebih konkret: subtotal base 45 g), C9 menang k3 (cara makan lebih vivid: "sizzle", "blistered and browning"). Tidak ada gap skor yang bisa diukur terhadap top rank resep pizza karena referensi semacam itu belum terpublikasi.

## Duel vs runner-up C9 (split +0,0)

- call1 (v2 dulu): v2 +2 (k2) — "A wins the first differing criterion by making the protein count more concrete with the base's 45 g before toppings, and its pitch is slightly more appetizing and memorable."
- call2 (C9 dulu): C9 +2 (k3) — "A wins on the first differing criterion by selling the eating more vividly, and it also gives clearer practical no-knead/rest guidance."
- Pembacaan: v2 unggul di k2 (kriteria #2, lebih penting dari k3), C9 unggul di k3. Imbang bersih; tidak ada alasan sim untuk menahan submit. Satu-satunya kelemahan terukur v2: k3 bisa lebih vivid (C9 menyebut "sizzle"/"no-knead" lebih eksplisit) — tapi satu putaran fixer sudah dipakai (aturan: max 1), dan perbaikan k3 akan mengorbankan karakter dari k2/k4.

## Panel v1 (untuk catatan — DeepSeek, 6 panggilan, 13.054 token)

Verdict ITERASI LAGI (win rate 0,50): kalah vs C9 −5,0 (k1), menang vs Thankful +0,5, split vs Excuse 0,0. Duel vs C9 **cacat**: model dua arah mengklaim teks v1 "a workplace joke with no pizza recipe" / "an unrelated joke about code review" — salah secara faktual (teks v1 adalah pitch resep pizza; tidak ada kata kantor/code review). Sinyal nyata di balik halusinasi: pembuka debat "Prove it. Fine:" membuat model salah mengklasifikasi jenis teks di k1. Fixer: pembuka diganti "Here is the recipe." (v2) — dan pada panel v2 halusinasi k1 itu HILANG (model kini mengenali entry sebagai pitch resep di semua duel, termasuk menang +5 k1 vs referensi). Detail lengkap di FIX_REPORT.md.

## Verdict akhir: WORTH SUBMIT

- Panel v2 win rate 0,83; kalah jauh dari top rank TIDAK terjadi (menang +5 vs kedua referensi top-rank; split vs runner-up).
- Batasan jujur: sim adalah proxy (DeepSeek, bukan GLM-5.3-flash); kalibrasi tidak mentransfer antar provider; sampel kecil (1 duel per pasangan); margin +5 vs referensi lintas-bounty terinflasi k1 (bukan prediksi rank). Skor mock judge vs top rank ditulis apa adanya di atas.
