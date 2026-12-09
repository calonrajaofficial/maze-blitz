# SPEC — 64-Maze Blitz: Fastest Python Solver Wins
Slug: `u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`
Hadiah: $2 tanpa fee, 3 tempat ($1 / $0,60 / $0,40). Buka 2026-12-09 11:14 WIB.
Deadline: 2026-12-15 01:00 UTC (08:00 WIB). 3 submission saat ditemukan, $/entrant 0,667 (lolos S1).

## Kontrak I/O (RULES.txt — dibaca penuh 2026-12-09 11:26 WIB)
- Program `main.py` di root repo, Python 3.13 stdlib only, tanpa network.
- Dijalankan sekali per test: baca SATU file di `/input/<id>.in` (satu-satunya file di
  `/input`), tulis jawaban ke `/output/<id>.out`. Program menemukan `<id>` dari
  `os.listdir('/input')` — TIDAK ada argumen baris perintah.
- **JEBAKAN #1 (paling fatal): stdin DITUTUP, stdout TIDAK DIBACA.** Listing
  mencontohkan `python3 main.py < sample.txt | python3 check_sample.py` (stdin/stdout)
  — program yang hanya membaca stdin / mencetak jawaban MENULIS NOTHING saat grading
  dan gagal. Entry WAJIB file-in/file-out.
- Format input: baris 1 `T` (1..64). Tiap maze: baris `R C` lalu R baris tepat C karakter:
  `.` terbuka, `#` tembok, `S` start, `E` exit. Angka desimal tanpa tanda/leading zero,
  satu spasi pemisah, tiap baris diakhiri LF, tanpa baris kosong.
- Gerakan: 4 arah (atas/bawah/kiri/kanan) ke sel dalam grid bukan `#`. 'S' dan 'E'
  terbuka. TIDAK ada wrap di tepi, TIDAK ada gerakan diagonal, baris TIDAK menyatu
  (langkah kiri dari kolom pertama TIDAK mendarat di baris atas).
- Tiap maze tepat SATU 'S' dan SATU 'E', di sel berbeda. Jawaban: T baris, jumlah
  langkah tersedikit (desimal), atau `-1` bila tak terjangkau. Jawaban >= 1 atau -1
  (tidak pernah 0). LF setelah baris terakhir opsional.
- Batas: 1 ≤ T ≤ 64; 2 ≤ R, C ≤ 120; total sel per test ≤ 250.000 (R×C dijumlahkan
  semua maze). Test bisa berisi 64 maze, 1 maze tunggal, 2×120, 120×2, 120×120.
- Cap waktu: 0,75 detik WALL per test untuk SELURUH run, termasuk start Python.
  Lewat cap = gagal test itu saja. 1 CPU, 1024 MB, maks 64 proses, tanpa network.
- Setiap entry dijalankan 2x, kedua run harus menulis jawaban sama (deterministik).
- Perbandingan jawaban per baris: CR sebelum LF, spasi/tab di ujung baris, baris kosong
  setelah jawaban terakhir, BOM awal, VT/FF di akhir diabaikan. Spasi di awal, baris
  hilang/tambah, tanda `+`, titik desimal = GAGAL.
- Repo ≤ 1 MiB (1.048.576 byte). Maks 5 submission per entrant per hari UTC.
  Force_Last — entry terbaru yang dihitung.

## Skor (metric: CPU time, lebih kecil lebih baik)
- Syarat lolos: lolos SEMUA 12 hidden test (f01–f12). Yang gagal satu saja: ranking
  di bawah semua yang lolos, tanpa hadiah.
- Di antara yang lolos: CPU time (µs, trimmed mean) atas repeated timed runs, NET
  of null-entry control (entry do-nothing ditiming berdampingan). Final: 1 warm-up +
  5 timed rounds, trim 1 terendah + 1 tertinggi; finalis (paid places + 2) + 3 playoff
  rounds. Entry baru hanya mengalahkan entry lama bila lebih cepat pada 95% confidence.
- Staged heat: 10 entrant tercepat pada qualifying trial (mean wall-clock 2 graded
  run atas hidden cases) masuk timing heat; sisanya ranking di bawah, tanpa hadiah.
- Dodge ratio: bila wall-clock/CPU > 1,15x median baseline = tidak diberi waktu
  (tidur di luar CPU clock bukan kecepatan — murni kerja CPU).
- Referensi (flat BFS lapis demi lapis di grid datar ber-padding tembok): 0,09–0,21
  detik wall per hidden test, 0,19–0,22 detik pada practice test (termasuk start
  Python); null entry 0,04–0,14 detik. Cap >3x run referensi yang paling lambat.
  Grader make.fun ~4x lebih lambat dari laptop cepat — ukur lokal, beri margin besar.
- Hidden tests (12): 64 maze kecil (15 edge buatan tangan + 49 campuran, jawaban 1–119,
  6 unreachable); 64 maze dinding acak 30–60 (12–84, 1 unreachable); 64 maze campuran
  2–70 (1–1.143, 9 unreachable); 37 maze dinding padat 40–120 (25–271, 7 unreachable);
  31 maze campuran 4–118 (1–2.194, 6 unreachable); 29 maze ruangan+door 41–119
  (10–177, 7 unreachable); 19 grid terbuka 81–120 (21–138); 26 maze saku (23
  unreachable, jawaban 76–137); 19 cave map 60–120 (10–171); 39 serpentine/spiral
  30–117 (jawaban 170–4.039); 31 perfect/braided 60–120 (56–1.807); 1 maze 120×120
  braided (jawaban 398). Test berat: 122.000–250.000 sel.
- Dev phase: 3 contoh publik — ex1-brief (jawaban 8, -1), ex2-edges (15 edge maze),
  p1-practice (40 maze campuran, ~212.000 sel). Bukan hidden test.

## Program yang ditulis untuk salah (harus dihindari — RULES.txt)
stdin; jawaban contoh apa pun inputnya; hanya maze pertama / buang terakhir; T sebagai
baris pertama / jawaban terbalik; R/C tertukar / semua maze dianggap persegi; hitung sel
di jalur (+1); jawab 0 untuk unreachable; diagonal; wrap tepi; baris menyatu; menyerah
setelah 1.000 langkah; layout 100 sel lebar; jarak Manhattan; DFS/greedy.

## PLAN (frozen)
1. Parse: `data = open(rb).read()`; `tok = data.split()` (C-level). T = int(tok[0]);
   tiap maze: R, C, lalu R token baris (bytes, panjang C).
2. Lokasi S/E: `flat = b''.join(rows)`; `s = flat.find(b'S')`, `e = flat.find(b'E')`
   (C-level). Indeks flat -> indeks padded: `pi = (idx // C + 1) * W + (idx % C) + 1`,
   W = C + 2.
3. Grid padded: `bytearray` ukuran (R+2)*W, diisi 35 (`#`). Salin tiap baris mentah
   ke `grid[(r+1)*W+1 : (r+1)*W+1+C] = row` (tanpa translate — pad & tembok sama-sama
   35, sel terbuka != 35). Tanpa array `seen` terpisah.
4. BFS lapis demi lapis, 2 list (cur/nxt), visited ditandai IN-PLACE (`grid[j] = 35`
   saat dikunjungi — sel yang dikunjungi jadi tembok). 4 tetangga di-unroll eksplisit
   (i-1, i+1, i-W, i+W); cek `grid[j] != 35`; bila `j == e` kembalikan `d`.
   S ditandai dikunjungi di awal. Habis frontier tanpa ketemu E -> -1.
5. Varian bidirectional (2 frontier, perluas yang lebih kecil, tanda sisi-E = 36):
   diuji pada frozen scorer; dipakai HANYA bila total waktu pada suite lokal lebih
   kecil dari BFS biasa dengan margin jelas, atau per-maze via heuristik densitas
   tembok — keputusan dicatat di bawah setelah duel lokal.
6. I/O file: input dir `/input` (env override `MAZE_INPUT_DIR` HANYA untuk QA lokal),
   output dir `/output` (env override `MAZE_OUTPUT_DIR`); `os.makedirs` exist_ok.
   Output: `'\n'.join(map(str, answers)) + '\n'`.
7. Deterministik, tanpa random, tanpa threading, tanpa import di luar stdlib
   (hanya `os`, `sys` bila perlu — target: `os` saja).

## Tes pemahaman (GATE TAHAP I — dijawab sebelum build)
T1. Entry membaca apa dan menulis apa saat grading? Apa yang terjadi pada program
    yang hanya membaca stdin dan mencetak jawaban?
    JAWAB: Membaca `/input/<id>.in` (satu-satunya file di `/input`, `<id>` ditemukan
    via `os.listdir`) dan menulis `/output/<id>.out`. stdin DITUTUP dan stdout TIDAK
    DIBACA saat grading — program stdin/stdout-only menulis NOTHING dan gagal
    (RULES: "Entries read a file and write a file. Standard input and output are
    not used." + daftar program salah: "reading standard input").
T2. Berapa batas sel per hidden test dan cap waktunya? Bagaimana posisi referensi
    terhadap cap itu, dan apa implikasinya untuk target waktu lokal?
    JAWAB: ≤250.000 sel per test (R×C dijumlahkan); cap 0,75 detik wall per test
    termasuk start Python. Referensi flat-BFS: 0,09–0,21 detik per hidden test,
    0,19–0,22 detik pada practice test; null entry 0,04–0,14 detik; cap >3x run
    referensi terlambat. Grader ~4x lebih lambat dari laptop cepat — target lokal
    practice test ≤0,05 detik (margin ~4x terhadap cap di grader).
T3. Bagaimana pemenang ditentukan, dan apa syarat minimal untuk dapat hadiah?
    JAWAB: Harus lolos SEMUA 12 hidden test; di antara yang lolos, CPU time
    (trimmed mean, net of null-entry) terkecil menang; 10 tercepat di qualifying
    trial masuk timing heat; entry baru hanya menang bila lebih cepat pada 95%
    confidence; repo ≤1 MiB; 5 submission/hari UTC; Force_Last.

## Frozen scorer (QA — kriteria lolos, diukur sebelum submit)
- BENAR: ex1-brief, ex2-edges, p1-practice sama persis dengan reference (byte-identik
  setelah normalisasi baris). 500 maze acak kecil (2..30) vs oracle BFS independen
  (implementasi terpisah, koordinat (r,c) + set) -> 100% cocok. Edge: 2x2, 2x120,
  120x2, S boxed-in, E hanya terjangkau diagonal (jawab -1), unreachable, T=1 120x120,
  serpentine panjang (jawaban >1.000), maze tanpa jalan sama sekali.
- CEPAT (lokal, VM ini; target << cap agar aman di grader ~4x):
  p1-practice ≤ 0,05 dtk; sintetis worst-case 250.000 sel (64 maze campuran besar)
  ≤ 0,15 dtk; maze tunggal 120x120 ≤ 0,02 dtk; 64 maze kecil ≤ 0,02 dtk.
  Duel BFS-biasa vs bidirectional pada suite sintetis per jenis hidden test:
  pemenang = total waktu terkecil; bila selisih <10% pilih BFS biasa (lebih sederhana,
  lebih aman pada unreachable-saku).
- Kit check: repo checks LOLOS (LICENSE OSI, entrypoint main.py, size ≤1 MiB,
  entry_source); transcripts_present + thinking_* diselesaikan di alur submit
  (bundle oleh parent — subagent tidak bisa attach usage rows sendiri).
- Determinisme: 2 run berurutan pada p1-practice -> output byte-identik.

## Hasil QA + keputusan duel (2026-12-09 11:xx WIB, QA lokal 2x)
- Contoh publik: ex1-brief, ex2-edges, p1-practice COCOK byte-identik (QA 2x).
  p1-practice subprocess (termasuk start interpreter): min 0,049 dtk, median
  0,059–0,065 dtk, maks 0,090 dtk — cap 0,75 dtk (margin >8x).
- Oracle: 500 maze acak kecil + 472 kasus ekstra (besar 30–120, serpentine,
  perfect/braided, saku, rooms, batch 64) = 972/972 COCOK (100%).
- Duel pada suite sintetis 12 test (model hidden test): BFS biasa 179,0 ms vs
  bidirectional 131,1 ms (varian flag) / 124,2 ms (varian immediate-return) —
  bidirectional MENANG 1,44x. Kalah tipis hanya pada rooms (1,8 vs 3,1 ms) dan
  pockets (0,9 vs 1,0 ms); selisih absolut kecil vs kemenangan 5–19 ms di test
  lain. KEPUTUSAN: pakai bidirectional (immediate return) untuk semua maze.
- Bug yang ditemukan & diperbaiki saat duel: varian bidirectional pertama SALAH
  394/500 — penanda S-visited (35) bertabrakan dengan tembok (35), sehingga sisi-E
  mengira tembok adalah temu. Perbaikan: penanda berbeda (S=37, E=36) + sel
  terbuka dikenali via `v > 37`; setelah perbaikan 100% cocok di semua batch.
