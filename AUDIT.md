# AUDIT — What You'd Do With Your Last $100 (Juri Utama, 7 Des 2026 01:06–01:20 WIB)

Peran: Juri Utama yang sangat ketat. 4 aspek diaudit; 3 kelemahan terbesar
ditemukan, ketiganya diperbaiki sampai tuntas, lalu diverifikasi ulang.
Status akhir: **LOLOS — BUILD-READY** (belum submit; submit ditangani terpisah).

## 1. Kelengkapan aturan (rulebook & starter kit 100%)

- Kit resmi diunduh dari make.fun (`/api/competitions/<slug>/kit` → `kit.json`;
  `/c/<slug>/kit` → `kit.tar.gz`, 8.775.398 byte, HTTP 200) dan diekstrak.
  Verifikasi sha256: **8/8 file kit OK** sesuai manifest `kit.json`
  (RULES.txt, competition.yaml, cli/makefun.mjs, cli/site.json,
  harness/CODE.sha256, harness/SOURCES.sha256, harness/harness-src.tar.gz
  + .sha256). `RULES.txt` + `competition.yaml` dibaca habis.
- Pola: **BIASA (bundle)** — `sealedWindow: null` di detail bounty
  (`GET /api/competitions/<slug>`); tidak ada "sealed session" / "sealed
  build" di `competition.yaml` maupun `RULES.txt`. Tidak ada rekaman ketat.
  Yang ada adalah blind rounds (3 ronde juri: 00:02Z, 08:02Z, 16:02Z
  7 Des 2026) — itu penjadwalan juri, bukan pola SENYAP.
- Gate (sealed scorer): `/output/entry.txt` UTF-8, 1–280 karakter, satu
  baris, bukan whitespace saja. Program menulis tepat 208 karakter, ASCII,
  satu baris, tanpa trailing newline — **PASS**.
- Harness: program/v1, Node 22 stdlib-only, entrypoint `main.ts`,
  menulis ke `/output/entry.txt` (atau `$MAKEFUN_OUTPUT_DIR`).
- Hadiah $2, 6 tempat (1st $0.69 / 2nd $0.48 / 3rd $0.33 / 4th $0.23 /
  5th $0.16 / 6th $0.11); deadline 7 Des 2026 23:02 WIB (16:02Z);
  1.472 entri saat build; juri blind pairwise, kriteria 1–5 terpenuhi
  (lihat DRAFTS.md).
- Akun: @muspinku; wallet Solana di `.makefun/owner.json`
  (AVM5Fti6fpQ3XHuxtoxzxCotLU7ghJuHk9QA2uqjBNoW). Tidak ada
  mnemonic/private key/claim code di repo maupun file build ini.

## 2. Kualitas & struktur kode

- `main.ts`: Node 22, stdlib-only (`node:fs`, `node:path`), tanpa dependensi.
- ENTRY adalah string tetap (deterministik); guard melempar error bila di
  luar 1–280 karakter, kosong, atau mengandung newline; tulis lalu baca
  balik dan verifikasi byte-for-byte.
- Uji: `node main.ts` 2x ke direktori berbeda → `entry.txt` 208 byte,
  identik, tanpa trailing newline, ASCII, satu baris. `node --check`
  exit 0. Dijalankan ulang setelah setiap revisi (lihat §5).
- `tools/render_cards.py`: membaca ENTRY langsung dari `main.ts` (regex),
  jadi kartu tidak bisa meleset dari yang ditulis program.

## 3. Visual & UX

- 3 kartu 1200x630 (dark / cream / red) dirender dari ENTRY final,
  ketiganya **dilihat langsung sebagai gambar dan diperiksa**:
  teks lengkap 6 baris, tidak ada overflow, tidak ada clipping,
  footer "208 characters · one line · @muspinku" benar di ketiganya.
- README: 3 badge make.fun (bounty, rank, reward) dengan slug + nama repo
  yang benar; teks entri + jumlah karakter (208) konsisten dengan ENTRY.
- Edge cases: entri ASCII penuh (tanpa karakter non-ASCII yang bisa
  dihitung berbeda oleh scorer); satu baris (tanpa `\n`); tanpa trailing
  newline; panjang 208 < 280 dengan margin 72 karakter.
- Catatan jujur: ini entri program/v1 berbasis teks — tidak ada UI web
  yang dijalankan di browser VM; pemeriksaan visual yang berlaku adalah
  kartu render + README, keduanya sudah diperiksa di atas. Tidak ada
  console error karena tidak ada runtime browser yang terlibat.

## 4. Bukti submit

- Transkrip/bukti build: DRAFTS.md (3 draft + pindai 1.472 judul),
  AUDIT.md (file ini), BUILD-LOG.md, 3 screenshot kartu, README.
- Repo GitHub BARU `Muspinku/makefun-what-you-d-do-with-your-last-100`
  (lihat BUILD-LOG.md untuk SHA penuh + verifikasi remote HEAD == lokal).
- TIDAK ADA submit ke make.fun dari build ini (sesuai tugas: submit
  terblokir, butuh persetujuan wowo).

## 3 kelemahan terbesar + perbaikan (semua terverifikasi ulang)

1. **Draft 1 tanpa rincian jumlah (kriteria juri 2 lemah).**
   "A secondhand sewing machine" tidak membuktikan $100 habis ke mana —
   juri mendahulukan "concrete buy, amount or moment". Perbaikan: rincian
   eksplisit "$85 secondhand, $15 of thread" yang jumlahnya tepat $100.
   Verifikasi: DRAFTS.md D2/D3 + gate run ulang, 208 karakter.
2. **Ide pertama (buyback toolbox di pawnshop) menabrak template ramai.**
   Pindai 1.472 judul: 9 entri pawnshop buyback, 3 di antaranya sangat kuat
   dengan template $87 + $13 yang sama. Perbaikan: ide dibuang total,
   sudut diganti ke mesin jahit ibu (0 hit "thread"/"mend"/"uniform" di
   seluruh field; satu-satunya "sew" adalah judul telanjang tanpa teks).
   Verifikasi: pindai ulang kata kunci setelah finalisasi (DRAFTS.md).
3. **Ejaan + struktur rincian tidak konsisten (proof drift).**
   ENTRY memakai "color"/"neighbor" (American) sementara komentar kode
   masih "colour"/"neighbour" (British), dan Draft 2 menyambung rincian
   dengan "and" sehingga split $85/$15 terbaca datar. Perbaikan: komentar
   diseragamkan ke ENTRY; titik dua setelah "machine" menegaskan rincian;
   kartu di-render ulang dari ENTRY final dan gate dijalankan ulang 2x.
   Verifikasi: `node main.ts` 2x identik 208 byte; 3 kartu dilihat ulang,
   teks dan footer benar.

## Verifikasi akhir (setelah semua perbaikan)

- `MAKEFUN_OUTPUT_DIR=/tmp/last100-out1 node main.ts` → 208 byte ✓
- `MAKEFUN_OUTPUT_DIR=/tmp/last100-out2 node main.ts` → 208 byte, identik ✓
- `node --check main.ts` → exit 0 ✓
- `python3 tools/render_cards.py` → 3 kartu, dilihat, tanpa cacat ✓
- Kit 8/8 sha256 OK ✓ · sealedWindow null (BIASA) ✓ · README 208 karakter ✓
