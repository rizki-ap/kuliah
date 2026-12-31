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
| P1 | merancang rangkaian kombinasional dan sekuensial, termasuk FSM Moore dan Mealy (C3) | Teknik Digital | Minggu 2, 3, dan 5 |
| P2 | mengonversi bilangan biner dan heksadesimal serta menghitung dengan komplemen dua (C3) | Teknik Digital | Minggu 2, 4, dan 5 |
| P3 | membaca diagram waktu *flip-flop*, register, dan *counter* (C2) | Teknik Digital | Minggu 3 dan 6 |
| P4 | menulis program C dengan array, fungsi, dan *pointer* (C3) | Algoritma dan Pemrograman | Minggu 9–12 dan proyek |
| P5 | menjelaskan prosesor, memori, bus, *interrupt*, dan komunikasi serial, serta memprogram perangkat keras dalam C (C3) | Mikrokomputer | Minggu 9–12 dan proyek |
| P6 | mengalikan matriks dan vektor (C3) | Aljabar Linier | Proyek |

**Disarankan**

| Kode | Mahasiswa sudah mampu… | Diperoleh dari | Dipakai pada |
|---|---|---|---|
| R1 | mengalikan dua bilangan kompleks dalam bentuk a + jb (C3) | Variabel Kompleks | Minggu 2–12 |
| R2 | menulis skrip Python sederhana: array serta membaca dan menulis berkas (C3) | Sinyal dan Sistem Waktu Diskrit atau Kecerdasan Buatan | Minggu 4 dan proyek |
| R3 | menghitung keluaran jaringan saraf kecil secara manual (C3) | Kecerdasan Buatan | Proyek, kecuali topik *regional maxima/minima* |
| R4 | membaca dokumentasi teknis berbahasa Inggris | – | Seluruh minggu |

**Tidak disyaratkan, karena diajarkan di mata kuliah ini:** Verilog, *testbench*, perangkat lunak FPGA, *timing*, *fixed-point*, Nios V, bus Avalon-MM, dan Git.

**Tes awal.** Pada minggu 1 mahasiswa mengerjakan soal singkat untuk P1–P6. Tes ini tidak dinilai. Mahasiswa yang belum menguasai suatu kompetensi menerima materi penyegaran: P1–P3 diselesaikan sebelum minggu 3, P4–P6 sebelum minggu 9.

## A3. Deskripsi mata kuliah

Mata kuliah ini membimbing mahasiswa merancang sebuah System on Chip (SoC) kecil di atas FPGA. Mahasiswa merancang akselerator perangkat keras dengan Verilog, membuktikan kebenarannya melalui verifikasi otomatis, menghubungkannya ke prosesor Nios V, lalu mengukur kinerjanya dibandingkan program C. Pembelajaran berpusat pada praktik: lima lab bertahap, lalu satu proyek tim. Minggu 1 adalah pengantar, minggu 2–7 membahas perancangan dengan FPGA, sedangkan minggu 9–16 membahas perancangan SoC. Mata kuliah ini menyiapkan mahasiswa untuk pekerjaan junior FPGA/SoC engineer, termasuk kemampuan menilai pilihan platform, IP, dan tool ketika akses teknologi dapat berubah.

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

| CLO | Aktivitas partisipatif:<br>Lab 1–5 | Kognitif:<br>UTS | Hasil proyek:<br>Proyek dan UAS | Total |
|---|---|---|---|---|
| CLO-1 | 5 | 10 | 10 | 25 |
| CLO-2 | 8 | 10 | 7 | 25 |
| CLO-3 | 7 | – | 23 | 30 |
| CLO-4 | – | – | 20 | 20 |
| **Total** | **20** | **20** | **60** | **100** |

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

Beban setiap minggu, kecuali UTS: tatap muka (TM) 3×50 menit, belajar terstruktur (BT) 3×60 menit, belajar mandiri (BM) 3×60 menit. Seluruh tatap muka dilaksanakan luring. Kompetensi prasyarat P1–P6 (bagian A2) yang dipakai pada minggu itu dicantumkan di kolom kedua. Angka dalam kurung di kolom Minggu adalah bobot penilaian.

**Pembagian semester:** minggu 1 adalah pengantar tanpa Verilog; minggu 2–7 hanya membahas FPGA; UTS menguji materi FPGA; minggu 9–16 membahas SoC.

**Contoh lab minggu 2–12 adalah satu pengali kompleks**, (a + jb)(c + jd) = (ac − bd) + j(ad + bc), yang terus dikembangkan: dirancang, diuji, dipercepat, dijadikan IP, lalu dipanggil dari C.

**Integrasi dimulai lebih awal:** pada minggu 12 Nios V sudah terhubung ke peta register proyek dengan akselerator sementara, sehingga minggu 14 tinggal mengganti isinya.

**Sesi papan FPGA sebelum UTS:** pengenalan papan pada minggu 1, serta dua lab yang dinilai pada minggu 6 dan 7. Rancangan hanya boleh dijalankan di papan setelah lulus simulasi.

| Minggu (bobot) | CLO, Sub-CLO, dan prasyarat | Indikator | Asesmen | Materi | Metode |
| --- | --- | --- | --- | --- | --- |
| **1**<br>(–) | **CLO-01**<br>[Sub-CLO 1-1] Mahasiswa mampu menjelaskan FPGA, SoC, alur perancangan, dan perangkat yang dipakai, serta menyiapkan lingkungan kerjanya. | 1. Ketepatan menjelaskan perbedaan mikrokontroler, FPGA, ASIC, dan SoC.<br>2. Ketepatan mengurutkan alur perancangan FPGA.<br>3. Semua perangkat lunak terpasang dan proyek contoh berjalan di papan. | Tes awal kompetensi prasyarat P1–P6 (tidak dinilai)<br>Daftar periksa instalasi (tidak dinilai) | 1. Gambaran, aturan, dan penilaian mata kuliah<br>2. Pekerjaan FPGA engineer dan peluangnya di Indonesia dan kawasan<br>3. Apa itu FPGA dan apa itu SoC<br>4. Alur perancangan: spesifikasi, rancangan, simulasi, sintesis, timing, papan<br>5. Perangkat: Quartus, Questa, RiscFree, Python, Git<br>6. Target: proyek akhir dan LSI Design Contest<br>7. Instalasi dan lisensi<br>8. Pembentukan tim dan pembagian papan | Ceramah interaktif, demo proyek mahasiswa, dan klinik instalasi; **sesi papan FPGA:** menjalankan proyek contoh yang sudah jadi di kedua papan, tanpa membahas Verilog |
| **2**<br>(–) | **CLO-01**<br>[Sub-CLO 1-2] Mahasiswa mampu merancang rangkaian kombinasional secara struktural dan berhierarki dalam Verilog.<br>**Prasyarat:** P1, P2 | 1. Pengali kompleks tersusun dari submodul pengali, penjumlah, dan pengurang di bawah satu top module.<br>2. Rancangan lulus simulasi dengan testbench yang disediakan. | Awal Lab 1: pengali kompleks kombinasional (dinilai pada minggu 3) | 1. Modul, port, dan bilangan bertanda<br>2. Rangkaian kombinasional<br>3. Konkurensi: semua assign bekerja bersamaan<br>4. Rancangan struktural, instansiasi, dan hierarki<br>5. Konsep top module<br>6. Menjalankan simulasi | Praktik terbimbing; testbench disediakan dosen |
| **3**<br>(3%) | **CLO-01**<br>[Sub-CLO 1-3] Mahasiswa mampu merancang rangkaian sekuensial dan FSM sederhana dalam Verilog serta membaca hasil simulasinya.<br>**Prasyarat:** P1, P3 | 1. Pengali kompleks dengan register masukan dan keluaran sesuai spesifikasi dan dapat disintesis.<br>2. Latensi pada gelombang sinyal dijelaskan dengan benar. | Lab 1: pengali kompleks paralel dengan register (3%)<br>[Level 2 – AI-Assisted Coding] | 1. Register dan counter<br>2. Blocking dan non-blocking<br>3. FSM sederhana<br>4. Perilaku clock: tepi clock, latensi, gagasan setup dan hold<br>5. Membaca gelombang simulasi<br>6. Kesalahan umum: latch dan lebar bit | Praktik terbimbing; testbench disediakan dosen |
| **4**<br>(5%) | **CLO-02**<br>[Sub-CLO 2-1, 2-2, 2-3] Mahasiswa mampu membuat testbench Verilog yang menyatakan lulus atau gagal secara otomatis, melengkapi rencana uji, dan menjalankan regresi dengan model acuan Python.<br>**Prasyarat:** P2 | 1. Testbench memeriksa hasil tanpa melihat gelombang sinyal.<br>2. Regresi berjalan dengan satu perintah.<br>3. Semua kasus pada daftar cakupan fungsional teruji: kombinasi tanda, nol, serta nilai terbesar dan terkecil.<br>4. Semua bug yang ditanam ditemukan dan dijelaskan penyebabnya. | Lab 2: membuat testbench dan menemukan bug pada pengali kompleks (5%)<br>[Level 2 – AI-Assisted Coding] | 1. Testbench yang memeriksa hasilnya sendiri<br>2. Masukan dan pemeriksaan hasil dengan Python<br>3. Uji acak<br>4. Regresi satu perintah dan Git<br>5. Cakupan fungsional dengan templat rencana uji | Problem-Based Learning |
| **5**<br>(–) | **CLO-01**<br>[Sub-CLO 1-4] Mahasiswa mampu merancang FSM dengan datapath serta membandingkan arsitektur serial dan paralel berdasarkan kecepatan, luas, dan ketelitian fixed-point.<br>**Prasyarat:** P1, P2 | 1. Pengali kompleks serial (satu pengali, dikendalikan FSM) lulus testbench minggu 4.<br>2. Perbandingan dengan versi paralel (empat pengali) didukung data laporan sintesis. | Latihan: pengali kompleks serial (umpan balik, tidak dinilai) | 1. FSM dan datapath<br>2. Arsitektur serial dan paralel: kecepatan dan luas<br>3. Akumulator (bekal proyek)<br>4. Bilangan fixed-point secara singkat | Ceramah interaktif dan praktik terbimbing |
| **6**<br>(4%) | **CLO-01, CLO-03**<br>[Sub-CLO 3-1] Mahasiswa mampu menulis batasan clock, membaca laporan timing, dan memperbaiki pelanggaran.<br>**Prasyarat:** P3 | 1. Batasan clock benar dan jalur paling lambat ditemukan.<br>2. Fmax awal, setelah pengaturan Quartus, dan setelah pipelining dibandingkan.<br>3. Rancangan akhir bebas pelanggaran timing pada DE10-Nano dan tetap lulus testbench.<br>4. Uji mandiri di papan lulus pada frekuensi target. | Lab 3 (Quartus, lalu papan FPGA): memperbaiki timing pengali kompleks (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Batasan clock<br>2. Setup dan hold<br>3. Membaca laporan timing<br>4. Pengaturan Quartus dan batas kemampuannya<br>5. Pipelining dan perubahan latensi<br>6. Mengapa rancangan yang melanggar timing kadang tetap tampak berjalan | Problem-Based Learning: perbaikan timing di Quartus sebagai tugas terstruktur, uji papan di kelas; pembungkus uji mandiri disediakan dosen |
| **7**<br>(4%) | **CLO-01, CLO-02, CLO-03**<br>[Sub-CLO 1-5, 2-3] Mahasiswa mampu memakai memori, FIFO, dan handshake ready/valid serta menelusuri kesalahan di papan. | 1. Perilaku ready/valid pada hasil Signal Tap dijelaskan dengan benar.<br>2. Sinyal dan trigger yang dipilih berhasil menangkap kesalahan.<br>3. Kasus uji yang hilang ditambahkan; rancangan yang diperbaiki lulus simulasi dan papan. | Lab 4 (di papan FPGA): menemukan kesalahan dengan Signal Tap (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Memori dalam chip dan FIFO<br>2. Aliran ready/valid<br>3. Signal Tap: memilih sinyal dan trigger<br>4. Lulus simulasi tetapi gagal di papan: kasus uji yang terlewat | Problem-Based Learning. Bagian A: rancangan dan Signal Tap siap pakai dari dosen. Bagian B: rancangan kedua dengan satu bug, tanpa trigger |
| **8**<br>(20%) | **CLO-01, CLO-02**<br>**UTS** | – | Praktik melengkapi dan menguji modul Verilog; soal tertulis singkat (20%) [Level 1 – NO AI] | – | – |
| **9**<br>(–) | **CLO-03, CLO-04**<br>[Sub-CLO 3-2, 4-1] Mahasiswa mampu menjelaskan arsitektur SoC serta membangun sistem Nios V dengan memori, peta alamat, dan JTAG UART; tim menetapkan topik proyek.<br>**Prasyarat:** P4, P5 | 1. Sistem berhasil dibangun di Platform Designer.<br>2. Program C mengirim teks dan mengendalikan LED. | Latihan: SoC pertama (umpan balik, tidak dinilai) | 1. Arsitektur SoC: prosesor, memori, bus, dan periferal<br>2. Nios V/m<br>3. RAM, peta alamat, dan JTAG UART<br>4. Alur program C<br>5. Pemilihan topik LSI Design Contest | Praktik terbimbing |
| **10**<br>(5%) | **CLO-01, CLO-03, CLO-04**<br>[Sub-CLO 3-3, 4-1] Mahasiswa mampu membungkus RTL menjadi IP dengan peta register dan antarmuka Avalon-MM, serta menyusun proposal proyek.<br>**Prasyarat:** P4, P5, P6 | 1. IP pengali kompleks lulus uji bus.<br>2. Proposal memuat spesifikasi terukur, diagram blok, peta register, rencana uji, dan pembagian kerja. | Proyek tahap 1: proposal (5%)<br>[Level 2 – AI-Assisted Coding] | 1. Peta register<br>2. Antarmuka Avalon-MM<br>3. Uji bus<br>4. Perbandingan dengan AXI4-Lite<br>5. Awal Lab 5: IP pengali kompleks | Praktik terbimbing dan Project-Based Learning; templat proposal disediakan dosen |
| **11**<br>(4%) | **CLO-03**<br>[Sub-CLO 3-3, 3-4] Mahasiswa mampu menulis driver C untuk IP buatan sendiri.<br>**Prasyarat:** P4, P5 | 1. Pengali kompleks dapat dipanggil dari C.<br>2. Hasil sama dengan model acuan. | Lab 5 (di papan FPGA): IP pengali kompleks dipanggil dari C pada Nios V (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Driver C dengan polling<br>2. Interrupt (demo) | Praktik terbimbing |
| **12**<br>(2%) | **CLO-01, CLO-03**<br>[Sub-CLO 1-6, 3-4, 3-5] Mahasiswa mampu mengukur kinerja perangkat lunak dibandingkan perangkat keras, membandingkan pilihan prosesor, dan membuktikan sambungan Nios V ke peta register proyek.<br>**Prasyarat:** P4, P5 | 1. Siklus per operasi dan biaya bus diukur dengan benar.<br>2. Batasan pengukuran dijelaskan, termasuk Nios V/m tanpa pengali perangkat keras.<br>3. Nios V menulis dan membaca register proyek; akselerator sementara memberi jawaban tetap. | Proyek tahap 2 (di papan FPGA): kerangka SoC (2%)<br>[Level 2 – AI-Assisted Coding] | 1. Menghitung siklus dan biaya bus<br>2. Set instruksi terbuka, inti tertutup: Nios V, inti RISC-V terbuka, dan Arm<br>3. Lisensi dan kontrol ekspor<br>4. Kerangka SoC proyek | Studi kasus dan Project-Based Learning |
| **13**<br>(5%) | **CLO-02**<br>[Sub-CLO 2-3] Mahasiswa mampu membuktikan RTL akselerator proyek melalui regresi satu perintah.<br>**Prasyarat:** P6 | 1. Regresi proyek lulus.<br>2. Semua kasus pada daftar cakupan fungsional proyek teruji. | Proyek tahap 3: RTL lulus regresi (5%)<br>[Level 2 – AI-Assisted Coding] | Klinik proyek: RTL dan verifikasi akselerator (tanpa materi baru) | Project-Based Learning (klinik proyek) |
| **14**<br>(4%) | **CLO-03**<br>[Sub-CLO 3-5] Mahasiswa mampu mengintegrasikan sistem lengkap tanpa pelanggaran timing.<br>**Prasyarat:** P4, P5, P6 | 1. Akselerator asli menggantikan akselerator sementara.<br>2. Nios V membaca hasil yang benar di papan.<br>3. Tidak ada pelanggaran timing pada kedua papan. | Proyek tahap 4 (di papan FPGA): integrasi (4%)<br>[Level 2 – AI-Assisted Coding] | 1. Integrasi sistem<br>2. Timing closure pada DE10-Standard dan DE10-Nano | Project-Based Learning (klinik proyek) |
| **15**<br>(5%) | **CLO-04**<br>[Sub-CLO 2-4, 4-2] Mahasiswa mampu memeriksa dan menjalankan ulang rancangan SoC tim lain. | 1. Versi beku SoC tim lain dibangun ulang dari repositorinya dan dijalankan pada satu papan; bila gagal, titik gagalnya dijelaskan.<br>2. Timing, sumber daya, peta register, dan kinerja diperiksa dengan angka.<br>3. Laporan memuat minimal dua temuan RTL atau antarmuka dengan lokasi, bukti, dan usulan perbaikan. | Tukar repositori (di papan FPGA): laporan tinjauan SoC berisi slack, sumber daya, siklus terukur, dan temuan (5%) | 1. Tinjauan RTL: latch, lebar bit, signed, reset, dan FSM<br>2. Sign-off timing: batasan clock, slack setup dan hold, jalur kritis<br>3. Sumber daya: ALM, DSP, dan M10K terhadap arsitektur<br>4. Kesesuaian peta register: Verilog, dokumen, dan driver C<br>5. Pengukuran ulang kinerja, termasuk biaya bus<br>6. Bangun ulang SoC dari tag Git sampai papan | Peer review: materi 40 menit, praktik bangun ulang 70 menit, laporan dan pembahasan 40 menit |
| **16**<br>(39%) | **CLO-01, CLO-02, CLO-03, CLO-04**<br>[Sub-CLO 1-6, 3-5, 4-2] UAS: mahasiswa mampu mendemonstrasikan SoC tim serta mempertanggungjawabkan rancangan, pilihan teknologi, dan kontribusi pribadi secara lisan. | 1. Rancangan berjalan di DE10-Standard dan DE10-Nano.<br>2. Setiap anggota dapat menjelaskan bagian mana pun dari kode timnya.<br>3. Setiap anggota dapat menjawab perubahan skenario dengan data timnya. | UAS uji lisan individu (15%) [Level 1 – NO AI]<br>UAS demo tim (5%)<br>Laporan akhir dan repositori (14%)<br>Kontribusi individu di Git (5%) | Demo dan laporan proyek | Demo tim 5 menit dan uji lisan 7 menit per mahasiswa; dua sesi, sekitar 26 menit per tim (bila hanya satu sesi: uji lisan 3 menit per mahasiswa) |
| **Total<br>100%** |  |  |  |  |  |

# Bagian B. Rencana tugas mahasiswa

## B1. Daftar tugas

| Tugas | Uraian dan bobot | Waktu | PLO | CLO |
|---|---|---|---|---|
| Lab 1 | Merancang pengali kompleks paralel secara berhierarki, menambahkan register, dan mengujinya dengan testbench yang disediakan (3%) | 2 minggu (minggu 2–3) | 4 | 1 |
| Lab 2 | Membuat testbench Verilog dengan otomasi Python dan menemukan bug yang ditanam pada pengali kompleks (5%) | 1 minggu (minggu 4) | 5 | 2 |
| Lab 3 | Memperbaiki timing pengali kompleks di Quartus (pengaturan, lalu pipelining), membandingkan Fmax, menguji ulang dengan testbench, dan menjalankan versi akhir di papan (4%) | 1 minggu (minggu 6) | 4, 7 | 1, 3 |
| Lab 4 | Menelusuri rancangan FIFO di papan dengan Signal Tap: mengamati rancangan siap pakai, lalu menemukan bug, menambah kasus uji, dan memperbaikinya (4%) | 1 minggu (minggu 7) | 5, 7 | 2, 3 |
| Lab 5 | Membungkus pengali kompleks menjadi IP dan memanggilnya dari program C pada Nios V (4%) | 2 minggu (minggu 10–11) | 7 | 3 |
| Proyek tahap 1 | Proposal, diagram blok, dan rencana uji (5%) | 2 minggu (minggu 9–10) | 4, 10 | 1, 4 |
| Proyek tahap 2 | Kerangka SoC: Nios V menulis dan membaca register proyek; akselerator sementara memberi jawaban tetap (2%) | 2 minggu (minggu 11–12) | 7 | 3 |
| Proyek tahap 3 | RTL akselerator lulus regresi (5%) | 3 minggu (minggu 11–13) | 5 | 2 |
| Proyek tahap 4 | Akselerator asli terhubung ke Nios V, memberi hasil benar, dan memenuhi timing di kedua papan (4%) | 1 minggu (minggu 14) | 7 | 3 |
| Tukar repositori | Membangun ulang versi beku SoC tim lain, menjalankannya pada satu papan, dan meninjau RTL, timing, sumber daya, peta register, serta kinerjanya (5%) | 1 minggu (minggu 15) | 10 | 4 |
| Laporan akhir dan repositori | Laporan, hasil ukur siklus dan sumber daya, laporan timing, serta repositori (14%) | 1 minggu (minggu 16) | 4, 5, 7, 10 | 1, 2, 3, 4 |
| Kontribusi individu | Riwayat kontribusi pribadi di Git (5%) | Minggu 10–16 | 10 | 4 |
| UAS: demo tim | Demo langsung SoC di kedua papan (5%) | Minggu 16 | 7 | 3 |
| UAS: uji lisan individu | Tiga pertanyaan tentang kode, bagian rekan, dan perubahan skenario (15%) | Minggu 16 | 4, 7, 10 | 1, 3, 4 |

## B2. Sub-CLO

| PLO | CLO | Sub-CLO: mahasiswa mampu… |
|---|---|---|
| PLO 4 | CLO 1 | 1-1 menjelaskan FPGA, SoC, alur perancangan, dan perangkat yang dipakai<br>1-2 merancang rangkaian kombinasional secara struktural dan berhierarki dalam Verilog<br>1-3 merancang rangkaian sekuensial dan FSM sederhana dalam Verilog<br>1-4 merancang FSM dengan datapath serta membandingkan arsitektur serial dan paralel<br>1-5 memakai memori, FIFO, dan handshake ready/valid<br>1-6 mempertanggungjawabkan pilihan platform, prosesor, IP, dan tool |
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
2. Proyek: repositori Git tim berisi RTL dan peta register, rencana uji, regresi satu perintah, driver C, laporan timing, dan hasil perbandingan; laporan akhir format *.pdf (Laporan-Proyek-Kelompok-n.pdf).
3. UAS demo tim: demo langsung di kedua papan, 5 menit.
4. UAS uji lisan individu: tanpa AI, tanpa catatan, dengan repositori tim ditampilkan di layar. Setiap mahasiswa menjawab tiga pertanyaan:
   - menjelaskan bagian kode yang ia tulis;
   - menjelaskan bagian yang ditulis rekannya;
   - menjawab perubahan skenario, misalnya lisensi Nios V tidak lagi tersedia, jumlah pengali berkurang setengah, atau bus lebih lambat daripada perhitungan.

## B5. Rubrik lab dan UTS

| Komponen | Sangat kurang (30) | Kurang (40) | Cukup mampu (60) | Mampu (70) | Sangat mampu (80) |
|---|---|---|---|---|---|
| Lab 1–5 | Tidak dikumpulkan atau tidak berjalan | Sebagian berjalan; penjelasan tidak sesuai hasil | Fungsi utama berjalan; penjelasan cukup | Semua fungsi berjalan dan diuji otomatis; alasan jelas | Semua fungsi dan kasus batas teruji; alasan didukung data dan risikonya dibahas |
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
| Demo tim (CLO-3) | Demo gagal | Demo berjalan sebagian | Demo berjalan di satu papan | Demo berjalan di kedua papan | Demo berjalan lancar di kedua papan dengan data uji baru dari dosen |
| Uji lisan: rancangan dan pilihan teknologi (CLO-1) | Tidak dapat menjawab | Jawaban umum, tidak terkait proyek | Dampak perubahan disebutkan, tanpa data | Dampak dan solusi dijelaskan dengan data tim | Beberapa solusi dibandingkan dengan data; risiko pemasok atau lisensi dibahas |
| Uji lisan: sistem dan kontribusi (CLO-3, CLO-4) | Tidak dapat menjelaskan kode sendiri | Memahami bagian sendiri secara umum | Memahami bagian sendiri | Memahami bagian sendiri dan antarmukanya | Dapat menjelaskan bagian mana pun dari rancangan tim |
| Kerja sama dan kontribusi (CLO-4) | Tidak ada kontribusi yang terlihat | Kontribusi kecil dan tidak teratur | Kontribusi terlihat; tugas selesai | Kontribusi teratur; ikut meninjau kode rekan | Kontribusi teratur dan bermakna; membantu tim lain melalui tinjauan yang berguna |

# Bagian C. Rubrik penilaian per CLO

| CLO | Sangat kurang | Kurang | Cukup | Baik | Sangat baik |
|---|---|---|---|---|---|
| CLO-1 | Rancangan tidak dapat disintesis atau tidak sesuai spesifikasi. | Rancangan dapat disintesis, tetapi hanya memenuhi sebagian spesifikasi. | Rancangan memenuhi spesifikasi utama; alasan pilihan masih umum. | Rancangan memenuhi seluruh spesifikasi; alternatif dibandingkan dengan jelas. | Rancangan memenuhi seluruh spesifikasi; beberapa alternatif dibandingkan dengan data, dan risiko pilihan dijelaskan. |
| CLO-2 | Tidak ada pengujian yang berarti. | Hasil hanya diperiksa dengan melihat gelombang sinyal. | Uji otomatis berjalan dan mencakup fungsi utama. | Rencana uji mencakup kasus batas; regresi berjalan dengan satu perintah. | Rencana uji lengkap; kasus batas dan uji acak tercakup; kegagalan dianalisis sampai penyebabnya. |
| CLO-3 | IP belum dapat diakses prosesor. | IP dapat diakses, tetapi hasil belum benar atau timing dilanggar. | Sistem berjalan di papan tanpa pelanggaran timing. | Sistem berjalan di kedua papan; kinerja diukur dengan benar. | Sistem mudah dipindahkan antarpapan; kinerja diukur dengan benar; hambatan dan batasannya dijelaskan. |
| CLO-4 | Repositori tidak dapat dijalankan pihak lain; kontribusi tidak terlihat. | Repositori tidak lengkap; pembagian kerja tidak jelas. | Repositori dapat dijalankan dengan sedikit bantuan; kontribusi terlihat. | Repositori langsung berjalan; kontribusi teratur dan jelas. | Repositori langsung berjalan; semua anggota menguasai seluruh rancangan; tinjauan untuk tim lain berguna. |
