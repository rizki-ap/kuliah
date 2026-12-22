# Rencana Pembelajaran Semester (RPS): Desain SoC dan FPGA

Program Studi Sarjana Teknik Elektro, Fakultas Teknik Elektro, Telkom University

Draf 22 Desember 2026, disusun dari `kurikulum_fpga_soc_te.md`. Urutan bagian mengikuti template RPS Telkom agar mudah dipindahkan ke Excel.

# Bagian A. RPS

## A1. Identitas mata kuliah

| Unsur | Isi |
|---|---|
| Nama MK | Desain SoC dan FPGA |
| Kode MK | ABK4ZBB3 |
| Rumpun MK | Electronics and Electrical |
| Mitra pengembang RPS | ICDeC (Indonesia Chip Design Collaborative Center) |
| Bobot | 3 SKS (T = 3, P = 0) |
| Semester | Ganjil dan Genap |
| Direvisi | 22 Desember 2026 |
| Pengembang RPS | Rizki Ardianto Priramadhi, Novi Prihatiningrum, Diyah Widiyasari |
| Ketua Kelompok Keahlian | Ramdhan Nugraha |
| Ketua Program Studi | Husneni Mukhtar |
| Team teaching | Rizki Ardianto Priramadhi (RZD), Novi Prihatiningrum (NVP), Diyah Widiyasari (YAW), Ma'muri |
| Mata kuliah syarat | Teknik Digital; Algoritma dan Pemrograman; Mikrokomputer (kompetensi P1–P6 pada bagian A2) |

## A2. Kompetensi prasyarat

**Wajib dikuasai sebelum minggu 1**

| Kode | Mahasiswa sudah mampu… | Diperoleh dari | Dipakai pada |
|---|---|---|---|
| P1 | merancang rangkaian kombinasional dan sekuensial, termasuk FSM Moore dan Mealy (C3) | Teknik Digital | Minggu 1–2 |
| P2 | mengonversi bilangan biner dan heksadesimal serta menghitung dengan komplemen dua (C3) | Teknik Digital | Minggu 2–4 |
| P3 | membaca diagram waktu *flip-flop*, register, dan *counter* (C2) | Teknik Digital | Minggu 2 dan 5 |
| P4 | menulis program C dengan array, fungsi, dan *pointer* (C3) | Algoritma dan Pemrograman | Minggu 9–12 dan proyek |
| P5 | menjelaskan prosesor, memori, bus, *interrupt*, dan komunikasi serial, serta memprogram perangkat keras dalam C (C3) | Mikrokomputer | Minggu 9–12 dan proyek |
| P6 | mengalikan matriks dan vektor (C3) | Aljabar Linier | Proyek |

**Disarankan**

| Kode | Mahasiswa sudah mampu… | Diperoleh dari | Dipakai pada |
|---|---|---|---|
| R1 | mengalikan dua bilangan kompleks dalam bentuk a + jb (C3) | Variabel Kompleks | Minggu 2–12 |
| R2 | menulis skrip Python sederhana: array serta membaca dan menulis berkas (C3) | Sinyal dan Sistem Waktu Diskrit atau Kecerdasan Buatan | Minggu 3 dan proyek |
| R3 | menghitung keluaran jaringan saraf kecil secara manual (C3) | Kecerdasan Buatan | Proyek, kecuali topik *regional maxima/minima* |
| R4 | membaca dokumentasi teknis berbahasa Inggris | – | Seluruh minggu |

**Tidak disyaratkan, karena diajarkan di mata kuliah ini:** Verilog, *testbench*, perangkat lunak FPGA, *timing*, *fixed-point*, Nios V, bus Avalon-MM, dan Git.

**Tes awal.** Pada minggu 1 mahasiswa mengerjakan soal singkat untuk P1–P6. Tes ini tidak dinilai. Mahasiswa yang belum menguasai suatu kompetensi menerima materi penyegaran: P1–P3 diselesaikan sebelum minggu 3, P4–P6 sebelum minggu 9.

## A3. Deskripsi mata kuliah

Mata kuliah ini membimbing mahasiswa merancang sebuah System on Chip (SoC) kecil di atas FPGA. Mahasiswa merancang akselerator perangkat keras dengan Verilog, membuktikan kebenarannya melalui verifikasi otomatis, menghubungkannya ke prosesor Nios V, lalu mengukur kinerjanya dibandingkan program C. Pembelajaran berpusat pada praktik: lima lab bertahap, lalu satu proyek tim. Minggu 1–7 membahas perancangan dengan FPGA, sedangkan minggu 9–16 membahas perancangan SoC. Mata kuliah ini menyiapkan mahasiswa untuk pekerjaan junior FPGA/SoC engineer, termasuk kemampuan menilai pilihan platform, IP, dan tool ketika akses teknologi dapat berubah.

## A4. Program Learning Outcomes (PLO)

| PLO | Rumusan |
|---|---|
| PLO-4 | Mampu merancang komponen, sistem dan/atau proses untuk memenuhi kebutuhan aplikasi di bidang Teknik Elektro dalam batasan-batasan tertentu dengan mempertimbangkan sumber daya nasional dan perspektif global. |
| PLO-5 | Memiliki kemampuan untuk melakukan eksperimen serta menganalisis dan menginterpretasikan data hasil eksperimen. |
| PLO-7 | Mampu menggunakan perangkat keras dan/atau perangkat lunak dengan menerapkan metode dan keterampilan keteknikelektroan secara tepat guna. |
| PLO-10 | Mampu bekerjasama dalam tim yang bersifat multidisiplin dan multikultural. |

## A5. Course Learning Outcomes (CLO)

| CLO | Rumusan | PLO |
|---|---|---|
| CLO-1 | Mampu merancang datapath dan pengendali dalam Verilog yang dapat disintesis dari sebuah spesifikasi, serta membandingkan alternatif arsitektur, platform, dan IP berdasarkan kinerja, sumber daya, lisensi, dan ketersediaan. [C5–C6] | PLO-4 |
| CLO-2 | Mampu memverifikasi rancangan dengan testbench Verilog yang memeriksa hasilnya sendiri, model acuan Python, dan rencana uji, serta menafsirkan data cakupan dan kegagalan. [C4–C5] | PLO-5 |
| CLO-3 | Mampu mengintegrasikan IP buatan sendiri ke SoC berbasis Nios V melalui bus standar, memenuhi batasan waktu (timing closure), dan membuktikan kinerjanya di papan FPGA. [C5, P3] | PLO-7 |
| CLO-4 | Mampu merencanakan dan menyelesaikan proyek SoC dalam tim dengan repositori yang dapat dijalankan ulang oleh pihak lain. [A3] | PLO-10 |

## A6. Penilaian (%)

| CLO | Aktivitas partisipatif:<br>Lab 1–5 dan memo pilihan teknologi | Kognitif:<br>UTS | Hasil proyek:<br>Proyek dan UAS | Total |
|---|---|---|---|---|
| CLO-1 | 10 | 10 | 5 | 25 |
| CLO-2 | 8 | 10 | 7 | 25 |
| CLO-3 | 7 | – | 23 | 30 |
| CLO-4 | – | – | 20 | 20 |
| **Total** | **25** | **20** | **55** | **100** |

## A7. Pustaka

**Utama**

1. P. P. Chu, FPGA Prototyping by Verilog Examples, Wiley, 2008.
2. Altera, Nios V Embedded Processor Design Handbook (edisi terbaru).

**Pendukung**

3. Altera, Nios V Processor Reference Manual (edisi terbaru).
4. D. A. Patterson dan J. L. Hennessy, Computer Organization and Design: RISC-V Edition, 2nd ed., Morgan Kaufmann, 2020.
5. S. Palnitkar, Verilog HDL: A Guide to Digital Design and Synthesis, 2nd ed., Prentice Hall, 2003.
6. Terasic, User Manual DE10-Standard, DE10-Nano, dan DE1-SoC; Tutorial SoC Nios V di DE10-Standard karya mahasiswa Teknik Elektro Tel-U (github.com/xagafax/Tutorial-SoC-Nios-V-DE10-Standard).

## A8. Media pembelajaran

- **Perangkat lunak:** Quartus Prime Lite 25.1 (Platform Designer), Questa FPGA Starter Edition, RiscFree IDE, Nios V Command Shell, Icarus Verilog atau Verilator, Python, Git
- **Perangkat keras:** 10 DE10-Standard dan 10 DE10-Nano (satu dari setiap jenis per tim), 2 DE1-SoC (cadangan dan demo), laptop/PC

## A9. Ambang batas kelulusan

| Ambang | Nilai | Keterangan |
|---|---|---|
| Mahasiswa | 50% | Mahasiswa dinyatakan lulus apabila nilai capaiannya minimal 50 dari 100. |
| Mata kuliah | 80% | Mata kuliah ini dianggap berhasil apabila minimal 80% mahasiswa mencapai ambang batas kelulusan mahasiswa, yaitu 50%. |

## A10. Rencana mingguan

Beban setiap minggu, kecuali UTS: tatap muka (TM) 3×50 menit, belajar terstruktur (BT) 3×60 menit, belajar mandiri (BM) 3×60 menit. Seluruh tatap muka dilaksanakan luring. Kompetensi prasyarat P1–P6 (bagian A2) yang dipakai pada minggu itu dicantumkan di kolom Sub-CLO.

**Pembagian semester:** minggu 1–7 hanya membahas FPGA; UTS menguji materi FPGA; minggu 9–16 membahas SoC.

**Contoh lab minggu 2–12 adalah satu pengali kompleks**, (a + jb)(c + jd) = (ac − bd) + j(ad + bc), yang terus dikembangkan: dirancang, diuji, dipercepat, dijadikan IP, lalu dipanggil dari C.

**Sesi papan FPGA sebelum UTS:** pengenalan papan pada minggu 1, serta dua lab yang dinilai pada minggu 5 dan 7. Rancangan hanya boleh dijalankan di papan setelah lulus simulasi.

| Minggu | CLO | Sub-CLO dan prasyarat | Indikator | Asesmen | Materi | Metode | Bobot (%) |
|---|---|---|---|---|---|---|---|
| 1 | CLO-01 | [Sub-CLO 1-1] Mahasiswa mampu menjelaskan arsitektur FPGA serta menulis rangkaian kombinasional dalam Verilog.<br>**Prasyarat:** P1 | 1. Ketepatan menjelaskan bagian FPGA dan alur perancangannya.<br>2. Rangkaian kombinasional dapat disimulasikan dan dijalankan di papan. | Tes awal kompetensi prasyarat P1–P6 (tidak dinilai) | 1. Gambaran mata kuliah dan pekerjaan FPGA/SoC engineer<br>2. Arsitektur FPGA<br>3. Alur perancangan FPGA<br>4. Verilog kombinasional<br>5. Pembentukan tim dan pembagian papan | Ceramah interaktif dan praktik terbimbing: instalasi tool, **sesi papan FPGA:** LED di kedua papan tim (tidak dinilai) | – |
| 2 | CLO-01 | [Sub-CLO 1-2] Mahasiswa mampu merancang rangkaian sekuensial, FSM, dan datapath dalam Verilog.<br>**Prasyarat:** P1, P2, P3 | 1. Pengali kompleks sesuai spesifikasi dan dapat disintesis.<br>2. Rancangan lulus testbench yang disediakan dosen. | Lab 1: merancang pengali kompleks (3%)<br>[Level 2 – AI-Assisted Coding] | 1. Register dan counter<br>2. FSM Moore dan Mealy dalam Verilog<br>3. FSM dan datapath | Praktik terbimbing; testbench disediakan dosen | 3 |
| 3 | CLO-02 | [Sub-CLO 2-1, 2-2] Mahasiswa mampu membuat testbench Verilog yang menyatakan lulus atau gagal secara otomatis, melengkapi rencana uji, dan membandingkan hasil dengan model acuan Python.<br>**Prasyarat:** P2 | 1. Testbench memeriksa hasil tanpa melihat gelombang sinyal.<br>2. Semua kasus pada daftar cakupan fungsional teruji: kombinasi tanda, nol, serta nilai terbesar dan terkecil.<br>3. Semua bug yang ditanam ditemukan dan dijelaskan penyebabnya. | Lab 2: membuat testbench dan menemukan bug pada pengali kompleks (5%)<br>[Level 2 – AI-Assisted Coding] | 1. Struktur testbench Verilog<br>2. Testbench yang memeriksa hasilnya sendiri<br>3. Masukan dan pemeriksaan hasil dengan Python<br>4. Uji acak<br>5. Cakupan fungsional dengan templat rencana uji | Problem-Based Learning | 5 |
| 4 | CLO-01 | [Sub-CLO 1-3] Mahasiswa mampu membandingkan arsitektur serial dan paralel berdasarkan kecepatan, luas, dan ketelitian fixed-point.<br>**Prasyarat:** P2 | 1. Versi serial (satu pengali) dan paralel (empat pengali) berfungsi.<br>2. Perbandingan didukung data laporan sintesis. | Latihan: dua versi pengali kompleks (umpan balik, tidak dinilai) | 1. Bilangan fixed-point<br>2. Arsitektur serial dan paralel<br>3. Kecepatan dan luas | Ceramah interaktif dan studi kasus | – |
| 5 | CLO-01, CLO-03 | [Sub-CLO 3-1] Mahasiswa mampu menulis batasan clock, membaca laporan timing, dan memperbaiki pelanggaran.<br>**Prasyarat:** P3 | 1. Batasan clock benar.<br>2. Rancangan yang semula gagal menjadi bebas pelanggaran timing pada DE10-Nano.<br>3. Pengali kompleks lulus uji mandiri di papan pada frekuensi target. | Lab 3 (di papan FPGA): memperbaiki timing pengali kompleks dan menjalankannya pada frekuensi target (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Batasan clock<br>2. Setup dan hold<br>3. Pipelining<br>4. Membaca laporan timing<br>5. Uji mandiri di papan: data uji di memori dalam chip, hasil pada LED<br>6. Mengapa rancangan yang melanggar timing kadang tetap tampak berjalan | Problem-Based Learning; pembungkus uji mandiri disediakan dosen | 4 |
| 6 | CLO-01, CLO-02 | [Sub-CLO 1-4, 2-3] Mahasiswa mampu merancang aliran data dengan memori, FIFO, dan handshake ready/valid serta mengujinya melalui regresi. | 1. Pengali kompleks versi aliran data tidak kehilangan data.<br>2. Regresi lulus, termasuk saat FIFO penuh dan kosong. | Latihan: pengali kompleks versi aliran data (umpan balik, tidak dinilai) | 1. Memori dalam chip<br>2. FIFO<br>3. Aliran ready/valid<br>4. Satu pola aman lintas clock<br>5. Cakupan kode pada FIFO (demo singkat)<br>6. Perluasan ke multiply-accumulate (bekal proyek) | Ceramah interaktif dan praktik terbimbing | – |
| 7 | CLO-02, CLO-03 | [Sub-CLO 2-3] Mahasiswa mampu menjalankan regresi dengan satu perintah dan menelusuri kesalahan di papan. | 1. Regresi berjalan dengan satu perintah.<br>2. Kesalahan di papan ditemukan dengan Signal Tap. | Lab 4 (di papan FPGA): menemukan kesalahan dengan Signal Tap (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Regresi otomatis dan Git<br>2. Signal Tap | Praktik terbimbing | 4 |
| 8 | CLO-01, CLO-02 | **UTS** | – | Praktik melengkapi dan menguji modul Verilog; soal tertulis singkat (20%) [Level 1 – NO AI] | – | – | 20 |
| 9 | CLO-03, CLO-04 | [Sub-CLO 3-2, 4-1] Mahasiswa mampu menjelaskan arsitektur SoC serta membangun sistem Nios V dengan memori, peta alamat, dan JTAG UART; tim menetapkan topik proyek.<br>**Prasyarat:** P4, P5 | 1. Sistem berhasil dibangun di Platform Designer.<br>2. Program C mengirim teks dan mengendalikan LED. | Latihan: SoC pertama (umpan balik, tidak dinilai) | 1. Arsitektur SoC: prosesor, memori, bus, dan periferal<br>2. Nios V/m<br>3. RAM, peta alamat, dan JTAG UART<br>4. Alur program C<br>5. Pemilihan topik LSI Design Contest | Praktik terbimbing | – |
| 10 | CLO-01, CLO-03, CLO-04 | [Sub-CLO 3-3, 4-1] Mahasiswa mampu membungkus RTL menjadi IP dengan peta register dan antarmuka Avalon-MM, serta menyusun proposal proyek.<br>**Prasyarat:** P4, P5, P6 | 1. IP lulus uji bus.<br>2. Proposal memuat spesifikasi terukur, diagram blok, rencana uji, dan pembagian kerja. | Proyek tahap 1: proposal (5%)<br>[Level 2 – AI-Assisted Coding] | 1. Peta register<br>2. Antarmuka Avalon-MM<br>3. Uji bus<br>4. Perbandingan dengan AXI4-Lite | Project-Based Learning | 5 |
| 11 | CLO-03 | [Sub-CLO 3-4] Mahasiswa mampu menulis driver C untuk IP buatan sendiri.<br>**Prasyarat:** P4, P5 | 1. Pengali kompleks dapat dipanggil dari C.<br>2. Hasil sama dengan model acuan. | Lab 5: pengali kompleks dipanggil dari C pada Nios V (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Driver C<br>2. Polling dan interrupt | Praktik terbimbing | 4 |
| 12 | CLO-03 | [Sub-CLO 3-4] Mahasiswa mampu mengukur kinerja perangkat lunak dibandingkan perangkat keras.<br>**Prasyarat:** P4, P5 | 1. Siklus per operasi diukur dengan benar.<br>2. Batasan pengukuran dijelaskan, termasuk Nios V/m tanpa pengali perangkat keras. | Latihan: hasil ukur pengali kompleks (umpan balik, tidak dinilai) | 1. Menghitung siklus<br>2. Letak waktu terbuang<br>3. Batas memori dan percepatan<br>4. Konsep DMA | Studi kasus dan praktik | – |
| 13 | CLO-01, CLO-02 | [Sub-CLO 1-5, 2-3] Mahasiswa mampu mempertanggungjawabkan pilihan platform, prosesor, IP, dan tool; RTL proyek lulus regresi.<br>**Prasyarat:** P6 | 1. Memo membandingkan pilihan dengan data dan membahas risiko kehilangan pemasok.<br>2. Regresi proyek lulus. | Memo pilihan teknologi, individu (5%)<br>Proyek tahap 2: RTL lulus regresi (5%)<br>[Level 2 – AI-Assisted Coding] | 1. Set instruksi terbuka, inti tertutup: Nios V, inti RISC-V terbuka, dan Arm<br>2. Lisensi<br>3. Kontrol ekspor | Diskusi kasus dan Project-Based Learning | 10 |
| 14 | CLO-03 | [Sub-CLO 3-5] Mahasiswa mampu mengintegrasikan sistem lengkap tanpa pelanggaran timing.<br>**Prasyarat:** P4, P5, P6 | Nios V membaca hasil yang benar dari akselerator di papan. | Proyek tahap 3: integrasi (6%)<br>[Level 2 – AI-Assisted Coding] | 1. Integrasi sistem<br>2. Timing closure | Project-Based Learning (klinik proyek) | 6 |
| 15 | CLO-04 | [Sub-CLO 2-4, 4-2] Mahasiswa mampu memeriksa dan menjalankan ulang rancangan tim lain. | 1. Proyek tim lain dibangun ulang dari repositorinya.<br>2. Laporan tinjauan jelas dan dapat ditindaklanjuti. | Tukar repositori: laporan tinjauan (5%) | 1. Tinjauan kode<br>2. Repositori yang dapat dijalankan ulang | Peer review | 5 |
| 16 | CLO-01, CLO-02, CLO-03, CLO-04 | [Sub-CLO 3-5, 4-2] UAS: mahasiswa mampu mendemonstrasikan SoC tim dan mempertanggungjawabkan kontribusi pribadi. | 1. Rancangan berjalan di DE10-Standard dan DE10-Nano.<br>2. Setiap anggota dapat menjelaskan bagian mana pun dari kode timnya. | UAS: demo dan tanya jawab individu (15%) [Level 1 – NO AI]<br>Laporan akhir dan repositori (14%)<br>Kontribusi individu di Git (5%) | Demo dan laporan proyek | Presentasi, demo, dan tanya jawab individu | 34 |
|  |  |  |  |  |  | **Total** | **100** |

# Bagian B. Rencana tugas mahasiswa

## B1. Daftar tugas

| Tugas | Uraian dan bobot | Waktu | PLO | CLO |
|---|---|---|---|---|
| Lab 1 | Merancang pengali kompleks dalam Verilog dan mengujinya dengan testbench yang disediakan (3%) | 1 minggu (minggu 2) | 4 | 1 |
| Lab 2 | Membuat testbench Verilog dengan otomasi Python dan menemukan bug yang ditanam pada pengali kompleks (5%) | 1 minggu (minggu 3) | 5 | 2 |
| Lab 3 | Memperbaiki pengali kompleks yang gagal timing, lalu menjalankannya di papan pada frekuensi target (4%) | 1 minggu (minggu 5) | 4, 7 | 1, 3 |
| Lab 4 | Menemukan kesalahan di papan dengan Signal Tap (4%) | 1 minggu (minggu 7) | 5, 7 | 2, 3 |
| Lab 5 | Memanggil IP pengali kompleks dari program C pada Nios V (4%) | 1 minggu (minggu 11) | 7 | 3 |
| Memo pilihan teknologi (individu) | Memo satu halaman: pilihan platform, prosesor, IP, dan tool beserta risikonya (5%) | 1 minggu (minggu 13) | 4 | 1 |
| Proyek tahap 1 | Proposal, diagram blok, dan rencana uji (5%) | 2 minggu (minggu 9–10) | 4, 10 | 1, 4 |
| Proyek tahap 2 | RTL akselerator lulus regresi (5%) | 3 minggu (minggu 11–13) | 5 | 2 |
| Proyek tahap 3 | Akselerator terhubung ke Nios V dan memberi hasil benar di papan (6%) | 1 minggu (minggu 14) | 7 | 3 |
| Tukar repositori | Membangun ulang dan meninjau proyek tim lain (5%) | 1 minggu (minggu 15) | 10 | 4 |
| Laporan akhir dan repositori | Laporan, hasil ukur siklus dan sumber daya, laporan timing, serta repositori (14%) | 1 minggu (minggu 16) | 4, 5, 7, 10 | 1, 2, 3, 4 |
| Kontribusi individu | Riwayat kontribusi pribadi di Git (5%) | Minggu 10–16 | 10 | 4 |
| UAS | Demo langsung dan tanya jawab individu (15%) | 1 hari (minggu 16) | 7, 10 | 3, 4 |

## B2. Sub-CLO

| PLO | CLO | Sub-CLO: mahasiswa mampu… |
|---|---|---|
| PLO 4 | CLO 1 | 1-1 menjelaskan arsitektur FPGA serta menulis rangkaian kombinasional dalam Verilog<br>1-2 merancang FSM dan datapath dalam Verilog<br>1-3 membandingkan arsitektur serial dan paralel<br>1-4 merancang aliran data dengan memori, FIFO, dan handshake ready/valid<br>1-5 mempertanggungjawabkan pilihan platform, prosesor, IP, dan tool |
| PLO 5 | CLO 2 | 2-1 membuat testbench Verilog yang menyatakan lulus atau gagal secara otomatis<br>2-2 melengkapi rencana uji, mengukur cakupan fungsional, dan membandingkan hasil dengan model acuan Python<br>2-3 menjalankan regresi dengan satu perintah dan menelusuri kesalahan di papan<br>2-4 memeriksa dan menjalankan ulang rancangan tim lain |
| PLO 7 | CLO 3 | 3-1 menulis batasan clock, membaca laporan timing, dan memperbaiki pelanggaran<br>3-2 menjelaskan arsitektur SoC dan membangun sistem Nios V dengan memori, peta alamat, dan JTAG UART<br>3-3 membungkus RTL menjadi IP dengan peta register dan antarmuka Avalon-MM<br>3-4 menulis driver C dan mengukur kinerja<br>3-5 mengintegrasikan sistem lengkap tanpa pelanggaran timing |
| PLO 10 | CLO 4 | 4-1 menyusun proposal, pembagian kerja, dan jadwal proyek<br>4-2 bekerja dalam repositori bersama dan mempertanggungjawabkan kontribusi pribadi |

## B3. Deskripsi proyek

Setiap tim (3 orang) membuat satu akselerator dalam Verilog, menghubungkannya ke Nios V, dan membuktikan bahwa akselerator itu lebih cepat daripada program C untuk tugas yang sama. Tim memilih satu dari lima topik terakhir LSI Design Contest: Deep Q-Network (2022), Regional maxima/minima (2023), Autoencoder (2024), Variational Autoencoder (2025), atau Generative Adversarial Network (2026). Pelatihan model dilakukan dengan Python dan tidak dinilai; yang dinilai adalah perangkat keras inferensinya. Tim wajib melaporkan siklus per sampel dan batasan pengukuran. Standar minimum: rancangan berjalan di DE10-Standard dan DE10-Nano, regresi lulus dari salinan repositori yang bersih, tidak ada pelanggaran timing, dan setiap anggota dapat menjelaskan kode timnya.

| Topik | Tahun | Versi wajib | Versi lanjutan (opsional) |
|---|---|---|---|
| *Deep Q-Network* (DQN) | 2022 | Inferensi jaringan Q kecil untuk mencari jalan di labirin 5×5; perangkat keras memilih aksi dengan nilai terbesar | Labirin 10×10 |
| *Regional maxima/minima* | 2023 | Mencari maksimum lokal pada citra 6×6, dimulai dari jendela 3×3 | Citra lebih besar dengan aliran data |
| *Autoencoder* | 2024 | Kompresi dan rekonstruksi citra 3×3 | Citra lebih besar |
| *Variational Autoencoder* (VAE) | 2025 | Membedakan pola ○ dan × pada citra 3×3 | Citra lebih besar atau skala abu-abu |
| *Generative Adversarial Network* (GAN) | 2026 | Generator citra 3×3 | Generator dan diskriminator, atau citra lebih besar |

- Setiap topik diambil paling banyak dua tim. Dua tim dengan topik sama wajib memakai arsitektur yang berbeda.
- Pelatihan model dilakukan di komputer dengan Python dan tidak dinilai. Yang dinilai adalah perangkat keras inferensinya. Dosen menyediakan contoh model dan bobot.
- Versi wajib sudah cukup untuk nilai penuh pada kriteria fungsi. Versi lanjutan hanya diambil bila versi wajib sudah lulus regresi.
- Bobot, data uji, atau ukuran diganti setiap semester, karena contoh kode dan makalah kontes tersedia untuk umum. Sumber yang dipakai wajib dicantumkan.
- Data dan bobot harus muat di RAM dalam chip.
- Setiap tahun, topik kontes terbaru yang sudah selesai menggantikan topik tertua.

## B4. Bentuk dan format luaran

1. Lab 1–5: repositori Git berisi kode, testbench, dan catatan hasil singkat (README). Pemakaian AI dicatat.
2. Memo pilihan teknologi: satu halaman, format *.pdf (Memo-NIM-nama depan.pdf).
3. Proyek: repositori Git tim berisi RTL dan peta register, rencana uji, regresi satu perintah, driver C, laporan timing, dan hasil perbandingan; laporan akhir format *.pdf (Laporan-Proyek-Kelompok-n.pdf).
4. UAS: demo langsung di kedua papan, slide singkat (*.pptx), dan tanya jawab individu tanpa AI.

## B5. Rubrik lab, memo, dan UTS

| Komponen | Sangat kurang (30) | Kurang (40) | Cukup mampu (60) | Mampu (70) | Sangat mampu (80) |
|---|---|---|---|---|---|
| Lab 1–5 dan memo | Tidak dikumpulkan atau tidak berjalan | Sebagian berjalan; penjelasan tidak sesuai hasil | Fungsi utama berjalan; penjelasan cukup | Semua fungsi berjalan dan diuji otomatis; alasan jelas | Semua fungsi dan kasus batas teruji; alasan didukung data dan risikonya dibahas |
| UTS | Modul tidak dapat disimulasikan | Modul berjalan sebagian; tanpa pengujian yang berarti | Fungsi utama benar; testbench sederhana | Modul benar; testbench memeriksa hasil sendiri | Modul benar dan efisien; kasus batas teruji; kesalahan dijelaskan |

## B6. Rubrik proyek

| Komponen | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|
| Rancangan RTL (CLO-1) | Tidak dapat disintesis | Dapat disintesis tetapi tidak sesuai spesifikasi | Sesuai spesifikasi utama; alasan pilihan masih umum | Sesuai seluruh spesifikasi; dua alternatif dibandingkan | Sesuai seluruh spesifikasi; alternatif dibandingkan dengan data kinerja dan sumber daya |
| Rencana uji dan verifikasi (CLO-2) | Tidak ada pengujian | Hanya diperiksa dengan melihat gelombang sinyal | Uji otomatis berjalan untuk fungsi utama | Regresi satu perintah mencakup kasus batas | Kasus batas dan uji acak tercakup; model acuan dipakai; kegagalan dianalisis |
| Integrasi Nios V dan driver C (CLO-3) | IP tidak terhubung ke prosesor | IP terhubung tetapi hasil belum benar | Hasil benar untuk kasus dasar | Hasil benar untuk semua data uji; driver rapi | Hasil benar, driver mudah dipakai ulang, dan peta register terdokumentasi lengkap |
| Timing dan portabilitas (CLO-3) | Tidak ada batasan clock | Ada batasan clock, tetapi masih ada pelanggaran | Bebas pelanggaran di satu papan | Bebas pelanggaran dan berjalan di kedua papan | Berjalan di kedua papan hanya dengan mengganti berkas top-level dan pin; jalur kritis dijelaskan |
| Pengukuran kinerja (CLO-3) | Tidak ada pengukuran | Pengukuran tidak dapat diulang | Siklus perangkat lunak dan perangkat keras dibandingkan | Siklus per sampel dan sumber daya dilaporkan | Pengukuran dapat diulang; hambatan dan batasan perbandingan dijelaskan dengan jujur |
| Repositori dan laporan (CLO-1 s.d. CLO-4) | Repositori tidak lengkap | Tidak dapat dijalankan pihak lain | Dapat dijalankan dengan sedikit bantuan | Langsung berjalan dari salinan bersih | Langsung berjalan; laporan ringkas, lengkap, dan konsisten dengan data |
| Demo dan tanya jawab individu (CLO-3, CLO-4) | Demo gagal dan tidak dapat menjelaskan | Demo sebagian; hanya memahami bagian sendiri secara umum | Demo berjalan; memahami bagian sendiri | Demo lancar; memahami bagian sendiri dan antarmukanya | Demo lancar; dapat menjelaskan bagian mana pun dari rancangan tim |
| Kerja sama dan kontribusi (CLO-4) | Tidak ada kontribusi yang terlihat | Kontribusi kecil dan tidak teratur | Kontribusi terlihat; tugas selesai | Kontribusi teratur; ikut meninjau kode rekan | Kontribusi teratur dan bermakna; membantu tim lain melalui tinjauan yang berguna |

# Bagian C. Rubrik penilaian per CLO

| CLO | Sangat kurang | Kurang | Cukup | Baik | Sangat baik |
|---|---|---|---|---|---|
| CLO-1 | Rancangan tidak dapat disintesis atau tidak sesuai spesifikasi. | Rancangan dapat disintesis, tetapi hanya memenuhi sebagian spesifikasi. | Rancangan memenuhi spesifikasi utama; alasan pilihan masih umum. | Rancangan memenuhi seluruh spesifikasi; alternatif dibandingkan dengan jelas. | Rancangan memenuhi seluruh spesifikasi; beberapa alternatif dibandingkan dengan data, dan risiko pilihan dijelaskan. |
| CLO-2 | Tidak ada pengujian yang berarti. | Hasil hanya diperiksa dengan melihat gelombang sinyal. | Uji otomatis berjalan dan mencakup fungsi utama. | Rencana uji mencakup kasus batas; regresi berjalan dengan satu perintah. | Rencana uji lengkap; kasus batas dan uji acak tercakup; kegagalan dianalisis sampai penyebabnya. |
| CLO-3 | IP belum dapat diakses prosesor. | IP dapat diakses, tetapi hasil belum benar atau timing dilanggar. | Sistem berjalan di papan tanpa pelanggaran timing. | Sistem berjalan di kedua papan; kinerja diukur dengan benar. | Sistem mudah dipindahkan antarpapan; kinerja diukur dengan benar; hambatan dan batasannya dijelaskan. |
| CLO-4 | Repositori tidak dapat dijalankan pihak lain; kontribusi tidak terlihat. | Repositori tidak lengkap; pembagian kerja tidak jelas. | Repositori dapat dijalankan dengan sedikit bantuan; kontribusi terlihat. | Repositori langsung berjalan; kontribusi teratur dan jelas. | Repositori langsung berjalan; semua anggota menguasai seluruh rancangan; tinjauan untuk tim lain berguna. |
