# Rencana Kurikulum: Desain SoC dan FPGA

Program Studi S1 Teknik Elektro, Fakultas Teknik Elektro, Telkom University
Versi 1, 22 Desember 2026. Draf untuk ditinjau tim pengajar.

Bahan diskusi, sumber data, dan hal yang belum diputuskan ada di `revising_fpga_soc_telu.md`.

## 1. Identitas mata kuliah

| Unsur | Isi |
|---|---|
| Nama | Desain SoC dan FPGA (*SoC and FPGA Design*) |
| Kode | ABK4ZBB3 |
| Bobot | 3 SKS (teori, tanpa SKS praktikum) |
| Jenis | Mata kuliah pilihan, Electronics & IC Design Block |
| Penawaran | Semester ganjil dan genap |
| Mitra | ICDeC |
| Tim pengajar | Rizki Ardianto Priramadhi, Novi Prihatiningrum, Diyah Widiyasari, Ma'muri |
| Ambang kelulusan | Mahasiswa 50%; mata kuliah 80% |
| Kapasitas | 30 mahasiswa: 10 tim beranggota 3 orang |
| Prasyarat | Teknik Digital; Algoritma dan Pemrograman; Mikrokomputer (rincian kompetensi pada bagian 4.3) |
| Disarankan | Praktikum Teknik Digital & Mikrokomputer; Aljabar Linier; Sinyal dan Sistem Waktu Diskrit; Kecerdasan Buatan (empat dari lima topik proyek memakai jaringan saraf) |
| Bahasa HDL | Verilog |
| Prosesor | Nios V/m (RISC-V) |

## 2. Deskripsi

Mata kuliah ini membimbing mahasiswa merancang sebuah *System on Chip* (SoC) kecil di atas FPGA. Mahasiswa merancang akselerator perangkat keras dengan Verilog, membuktikan kebenarannya melalui verifikasi otomatis, menghubungkannya ke prosesor Nios V, lalu mengukur kinerjanya dibandingkan program C. Pembelajaran berpusat pada praktik: lima lab bertahap, lalu satu proyek tim. Minggu 1 adalah pengantar, minggu 2–7 membahas perancangan dengan FPGA, sedangkan minggu 9–16 membahas perancangan SoC.

## 3. Arah kompetensi

**Target pekerjaan lulusan: *junior FPGA/SoC engineer*.**

> Lulusan mampu merancang, memverifikasi, dan mengintegrasikan akselerator perangkat keras ke dalam SoC berbasis FPGA hingga memenuhi target kinerja terukur, serta mempertanggungjawabkan pilihan platform, IP, dan *tool*-nya.

Tiga alasan di balik arah ini:

1. **Verifikasi adalah kebutuhan industri.** Dalam survei Wilson/Siemens 2024, 87% proyek FPGA masih meloloskan *bug* penting ke produksi.
2. **Pasar kerja terdekat ada di kawasan ini.** Malaysia menargetkan 60.000 insinyur semikonduktor terampil pada 2030. Di Indonesia, peluang FPGA diperkirakan terutama ada di pertahanan, telekomunikasi, dan IoT.
3. **Persaingan teknologi ("perang chip") membuat akses ke *tool* dan IP tidak selalu terjamin.** Karena itu mahasiswa belajar menulis RTL yang mudah dipindahkan dan menilai risiko ketergantungan pada satu vendor. Ini sejalan dengan PLO-4: merancang "dengan mempertimbangkan sumber daya nasional dan perspektif global".

## 4. Capaian pembelajaran

### 4.1 CLO dan PLO

| CLO | Rumusan | PLO | Ranah | Bobot |
|---|---|---|---|---|
| **CLO-1 Merancang** | Mampu merancang *datapath* dan pengendali dalam Verilog yang dapat disintesis dari sebuah spesifikasi, serta membandingkan alternatif arsitektur, platform, dan IP berdasarkan kinerja, sumber daya, lisensi, dan ketersediaan | PLO-4 | C5–C6 | 25% |
| **CLO-2 Memverifikasi** | Mampu memverifikasi rancangan dengan *testbench* Verilog yang memeriksa hasilnya sendiri, model acuan Python, dan rencana uji, serta menafsirkan data cakupan dan kegagalan | PLO-5 | C4–C5 | 25% |
| **CLO-3 Mengintegrasikan** | Mampu mengintegrasikan IP buatan sendiri ke SoC berbasis Nios V melalui bus standar, memenuhi batasan waktu (*timing closure*), dan membuktikan kinerjanya di papan FPGA | PLO-7 | C5, P3 | 30% |
| **CLO-4 Menuntaskan proyek** | Mampu merencanakan dan menyelesaikan proyek SoC dalam tim dengan repositori yang dapat dijalankan ulang oleh pihak lain | PLO-10 | A3 | 20% |

### 4.2 Sub-CLO

| Kode | Mahasiswa mampu… | Minggu |
|---|---|---|
| 1-1 | menjelaskan FPGA, SoC, alur perancangan, dan perangkat yang dipakai | 1 |
| 1-2 | merancang rangkaian kombinasional secara struktural dan berhierarki dalam Verilog | 2 |
| 1-3 | merancang rangkaian sekuensial dan FSM sederhana dalam Verilog | 3 |
| 1-4 | merancang FSM dengan *datapath* serta membandingkan arsitektur serial dan paralel berdasarkan kecepatan, luas, dan ketelitian *fixed-point* | 5 |
| 1-5 | memakai memori, FIFO, dan *handshake ready/valid* | 7 |
| 1-6 | mempertanggungjawabkan pilihan platform, prosesor, IP, dan *tool* | 12, 16 |
| 2-1 | membuat *testbench* Verilog yang menyatakan lulus atau gagal secara otomatis | 4 |
| 2-2 | melengkapi rencana uji, mengukur cakupan fungsional, dan membandingkan hasil dengan model acuan Python | 4 |
| 2-3 | menjalankan regresi dengan satu perintah dan menelusuri kesalahan di papan | 4, 7, 13 |
| 2-4 | memeriksa dan menjalankan ulang rancangan tim lain | 15 |
| 3-1 | menulis batasan *clock*, membaca laporan *timing*, dan memperbaiki pelanggaran | 6 |
| 3-2 | menjelaskan arsitektur SoC dan membangun sistem Nios V dengan memori, peta alamat, dan JTAG UART | 9 |
| 3-3 | membungkus RTL menjadi IP dengan peta register dan antarmuka Avalon-MM | 10–11 |
| 3-4 | menulis *driver* C dan mengukur kinerja perangkat lunak dibandingkan perangkat keras | 11–12 |
| 3-5 | mengintegrasikan sistem lengkap tanpa pelanggaran *timing* | 12, 14, 16 |
| 4-1 | menyusun proposal, pembagian kerja, dan jadwal proyek | 9, 10 |
| 4-2 | bekerja dalam repositori bersama dan mempertanggungjawabkan kontribusi pribadi | 10–16 |

### 4.3 Kompetensi prasyarat

Mahasiswa umumnya baru mengenal HDL dan FPGA dalam satu sesi praktikum. Karena itu Verilog diajarkan dari awal mulai minggu 2, dan prasyarat di bawah ini tidak memuat HDL.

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

## 5. Perangkat

### 5.1 Papan FPGA

| Papan | Jumlah | Peran |
|---|---|---|
| DE10-Standard | 10 (5 Lab Ideas P312, 5 pinjaman Lab MCL FIT) | Satu untuk setiap tim |
| DE10-Nano | 10 (5 Lab Ideas P312, 5 pinjaman Lab MCL FIT) | Satu untuk setiap tim |
| DE1-SoC | 2 | Satu cadangan bila papan tim rusak, satu papan demo dosen |

Dengan dua papan per tim, anggota dapat bekerja paralel, dan tim tetap berjalan bila satu papan rusak. Bila papan pinjaman tidak tersedia pada suatu semester, setiap tim memakai satu papan dan rencana ini tetap berlaku.

Aturan rancangan agar mudah dipindahkan antarpapan:

- Inti rancangan sama untuk semua papan; hanya berkas *top-level* dan pin yang berbeda.
- Program dan data berjalan dari RAM di dalam FPGA.
- Hasil ditampilkan melalui JTAG UART, bukan layar atau 7-segmen.
- Target *timing* diuji pada DE10-Nano.
- Ukuran rancangan harus tetap muat di DE1-SoC, yang FPGA-nya lebih kecil.

### 5.2 Perangkat lunak

| Kebutuhan | Perangkat lunak | Catatan |
|---|---|---|
| Sintesis dan integrasi | Quartus Prime Lite 25.1, Platform Designer | Gratis. Versi 18.1 tidak mendukung Nios V |
| Prosesor | Nios V/m | Gratis, perlu berkas lisensi |
| Simulasi | Questa FPGA Starter Edition | Gratis, perlu berkas lisensi |
| Alternatif terbuka | Icarus Verilog atau Verilator | Agar tidak bergantung pada satu vendor |
| Program C | RiscFree IDE dan Nios V Command Shell | |
| Otomasi dan kolaborasi | Python, Git | |

Panduan instalasi dan pengurusan lisensi dibagikan dua minggu sebelum kuliah dimulai.

## 6. Rencana 16 minggu

Beban per minggu: tatap muka 3×50 menit, tugas terstruktur 3×60 menit, belajar mandiri 3×60 menit.
Tanda ● berarti papan FPGA diperlukan.

**Pembagian semester:** minggu 1 adalah pengantar tanpa Verilog; minggu 2–7 hanya membahas FPGA; UTS menguji materi FPGA; minggu 9–16 membahas SoC.

**Benang merah minggu 2–12 adalah satu pengali kompleks**, (a + jb)(c + jd) = (ac − bd) + j(ad + bc), yang terus dikembangkan: dirancang, diuji, dipercepat, dijadikan IP, lalu dipanggil dari C. Mahasiswa mengulang jalur yang sama pada proyeknya.

**Sesi papan sebelum UTS:** pengenalan papan pada minggu 1, serta dua lab yang dinilai pada minggu 6 dan 7. Rancangan hanya boleh dijalankan di papan setelah lulus simulasi.

| Minggu | Sub-CLO | Materi | Kegiatan dan luaran | Papan | Bobot |
|---|---|---|---|---|---|
| 1 | 1-1 | Pengantar tanpa Verilog: gambaran mata kuliah; pekerjaan dan peluang *FPGA engineer*; apa itu FPGA dan SoC; alur perancangan; perangkat yang dipakai; target proyek dan LSI Design Contest | Tim dibentuk; tes awal (tidak dinilai); Quartus, Questa, RiscFree, Python, dan Git terpasang; proyek contoh berjalan di kedua papan tim | ● | – |
| 2 | 1-2 | Verilog kombinasional dan bilangan bertanda; konkurensi; rancangan struktural, hierarki, dan *top module*; menjalankan simulasi | Awal Lab 1: pengali kompleks dari submodul; *testbench* disediakan dosen | | – |
| 3 | 1-3 | Register dan *counter*; *blocking* dan *non-blocking*; FSM sederhana; perilaku *clock* dan latensi; membaca gelombang simulasi | **Lab 1:** pengali kompleks paralel dengan register | | 3 |
| 4 | 2-1, 2-2, 2-3 | *Testbench* yang memeriksa hasilnya sendiri; otomasi dengan Python; uji acak; regresi satu perintah di Git; cakupan fungsional dengan templat rencana uji | **Lab 2:** membuat *testbench* dan menemukan *bug* yang ditanam pada pengali kompleks | | 5 |
| 5 | 1-4 | FSM dan *datapath*; arsitektur serial dan paralel; akumulator sebagai bekal proyek; *fixed-point* secara singkat | Pengali kompleks serial (satu pengali) dibuat dan dibandingkan dengan versi paralel (empat pengali) | | – |
| 6 | 3-1 | Batasan *clock*; *setup* dan *hold*; membaca laporan *timing*; pengaturan Quartus dan batasnya; *pipelining* dan latensi | **Lab 3:** memperbaiki *timing* pengali kompleks di Quartus, lalu satu kali uji mandiri di papan | ● | 4 |
| 7 | 1-5, 2-3 | Memori dalam chip; FIFO; aliran *ready/valid*; penelusuran di papan dengan Signal Tap | **Lab 4:** mengamati rancangan siap pakai, lalu menemukan dan memperbaiki *bug* FIFO di papan | ● | 4 |
| 8 | CLO-1, CLO-2 | **UTS** | Praktik melengkapi dan menguji modul Verilog; soal tertulis singkat | | 20 |
| 9 | 3-2, 4-1 | Arsitektur SoC: prosesor, memori, bus, dan periferal; SoC pertama dengan Nios V/m, RAM, JTAG UART, dan peta alamat | Program C mengirim teks dan mengendalikan LED; topik proyek ditetapkan | ● | – |
| 10 | 3-3, 4-1 | RTL menjadi IP: peta register, antarmuka Avalon-MM, uji bus; perbandingan dengan AXI4-Lite | Awal Lab 5; **Tahap 1 proyek:** proposal, diagram blok, peta register, rencana uji | | 5 |
| 11 | 3-3, 3-4 | *Driver* C dengan *polling*; *interrupt* sebagai demo | **Lab 5:** IP pengali kompleks dipanggil dari C pada Nios V | ● | 4 |
| 12 | 1-6, 3-4, 3-5 | Menghitung siklus dan biaya bus; set instruksi terbuka, inti tertutup: Nios V, inti RISC-V terbuka, dan Arm; lisensi dan kontrol ekspor | Hasil ukur pengali kompleks; **Tahap 2 proyek:** kerangka SoC dengan akselerator sementara | ● | 2 |
| 13 | 2-3 | Klinik proyek, tanpa materi baru | **Tahap 3 proyek:** RTL lulus regresi | | 5 |
| 14 | 3-5 | Integrasi sistem dan *timing closure* pada kedua papan (klinik proyek) | **Tahap 4 proyek:** akselerator asli menggantikan akselerator sementara; Nios V membaca hasil yang benar | ● | 4 |
| 15 | 2-4, 4-2 | Tukar repositori antartim | Versi beku proyek tim lain dibangun ulang dari repositorinya dan dijalankan di papan; laporan tinjauan | ● | 5 |
| 16 | 1-6, 3-5, 4-2 | **UAS** | Uji lisan individu (15); demo tim (5); laporan akhir dan repositori (14); kontribusi individu (5) | ● | 39 |
| | | | | **Total** | **100** |

## 7. Proyek akhir

Setiap tim membuat **satu akselerator dalam Verilog, menghubungkannya ke Nios V, dan membuktikan bahwa akselerator itu lebih cepat daripada program C untuk tugas yang sama**.

### 7.1 Luaran

1. RTL akselerator dan peta registernya
2. Rencana uji dan regresi yang dapat dijalankan dengan satu perintah
3. *Driver* C dan hasil perbandingan: jumlah siklus dan pemakaian sumber daya FPGA
4. Laporan *timing* tanpa pelanggaran
5. Demo langsung dan laporan akhir

### 7.2 Pilihan topik: lima topik terakhir LSI Design Contest

Tim memilih satu dari lima topik kontes 2022–2026. Pengali, *fixed-point*, dan aliran data dari lab pengali kompleks dipakai kembali pada proyek ini.

| Topik | Tahun | Versi wajib | Versi lanjutan (opsional) |
|---|---|---|---|
| *Deep Q-Network* (DQN) | 2022 | Inferensi jaringan Q kecil untuk mencari jalan di labirin 5×5; perangkat keras memilih aksi dengan nilai terbesar | Labirin 10×10 |
| *Regional maxima/minima* | 2023 | Mencari maksimum lokal pada citra 6×6, dimulai dari jendela 3×3 | Citra lebih besar dengan aliran data |
| *Autoencoder* | 2024 | Kompresi dan rekonstruksi citra 3×3 | Citra lebih besar |
| *Variational Autoencoder* (VAE) | 2025 | Membedakan pola ○ dan × pada citra 3×3 | Citra lebih besar atau skala abu-abu |
| *Generative Adversarial Network* (GAN) | 2026 | Generator citra 3×3 | Generator dan diskriminator, atau citra lebih besar |

**Aturan topik**

- Setiap topik diambil paling banyak dua tim. Dua tim dengan topik sama wajib memakai arsitektur yang berbeda.
- Pelatihan model dilakukan di komputer dengan Python dan tidak dinilai. Yang dinilai adalah perangkat keras inferensinya. Dosen menyediakan contoh model dan bobot.
- Versi wajib sudah cukup untuk nilai penuh pada kriteria fungsi. Versi lanjutan hanya diambil bila versi wajib sudah lulus regresi.
- Bobot, data uji, atau ukuran diganti setiap semester, karena contoh kode dan makalah kontes tersedia untuk umum. Sumber yang dipakai wajib dicantumkan.
- Data dan bobot harus muat di RAM dalam chip.
- Setiap tahun, topik kontes terbaru yang sudah selesai menggantikan topik tertua.

**Jalur kontes (sukarela).** Tim pada semester ganjil boleh memakai topik kontes tahun berjalan bila ingin mendaftar. Batas laporan kontes biasanya akhir Januari dan presentasi pada awal Maret. Sebagai gambaran tingkat finalis, tim Telkom University pada 2026 menjalankan generator GAN 32×32 di DE10-Standard; itu jauh di atas versi wajib.

### 7.3 Aturan perbandingan yang jujur

Nios V/m tidak memiliki pengali perangkat keras, sehingga akselerator jaringan saraf, yang banyak mengalikan, akan tampak sangat cepat. Tim wajib menuliskan batasan ini dan melaporkan **siklus per sampel**, bukan hanya "lebih cepat N kali".

### 7.4 Standar minimum lulus proyek

- Rancangan berjalan di DE10-Standard dan DE10-Nano (cukup satu papan bila tim hanya menerima satu).
- Regresi lulus dari salinan repositori yang bersih.
- Tidak ada pelanggaran *timing*.
- Setiap anggota dapat menjelaskan bagian mana pun dari kode timnya.

## 8. Penilaian

| Komponen | Minggu | CLO-1 | CLO-2 | CLO-3 | CLO-4 | Total |
|---|---|---|---|---|---|---|
| Lab 1 | 2–3 | 3 | – | – | – | 3 |
| Lab 2 | 4 | – | 5 | – | – | 5 |
| Lab 3 | 6 | 2 | – | 2 | – | 4 |
| Lab 4 | 7 | – | 3 | 1 | – | 4 |
| UTS | 8 | 10 | 10 | – | – | 20 |
| Proyek tahap 1 | 10 | 3 | – | – | 2 | 5 |
| Lab 5 | 10–11 | – | – | 4 | – | 4 |
| Proyek tahap 2: kerangka SoC | 12 | – | – | 2 | – | 2 |
| Proyek tahap 3: RTL lulus regresi | 13 | – | 5 | – | – | 5 |
| Proyek tahap 4: integrasi | 14 | – | – | 4 | – | 4 |
| Tukar repositori | 15 | – | – | – | 5 | 5 |
| Laporan akhir dan repositori | 16 | 2 | 2 | 7 | 3 | 14 |
| Kontribusi individu di Git | 16 | – | – | – | 5 | 5 |
| UAS: demo tim | 16 | – | – | 5 | – | 5 |
| UAS: uji lisan individu | 16 | 5 | – | 5 | 5 | 15 |
| **Total** | | **25** | **25** | **30** | **20** | **100** |

### 8.1 Rubrik ringkas

| CLO | Kurang | Cukup | Sangat baik |
|---|---|---|---|
| CLO-1 | Rancangan tidak dapat disintesis atau tidak sesuai spesifikasi | Rancangan sesuai spesifikasi; alasan pilihan masih umum | Beberapa alternatif dibandingkan dengan data; pilihan dan risikonya dijelaskan |
| CLO-2 | Hasil hanya diperiksa dengan melihat gelombang sinyal | Uji otomatis berjalan dan mencakup fungsi utama | Rencana uji lengkap, kasus batas dan uji acak tercakup, kegagalan dianalisis |
| CLO-3 | IP belum dapat diakses prosesor | Sistem berjalan di papan tanpa pelanggaran *timing* | Kinerja diukur dengan benar, hambatan dijelaskan, dan rancangan mudah dipindahkan antarpapan |
| CLO-4 | Repositori tidak dapat dijalankan pihak lain; kontribusi tidak jelas | Repositori dapat dijalankan dengan sedikit bantuan; kontribusi terlihat | Repositori langsung berjalan; semua anggota menguasai seluruh rancangan |

### 8.2 Penggunaan AI

| Kegiatan | Aturan |
|---|---|
| UTS dan uji lisan UAS | Tanpa AI |
| Lab dan proyek | Boleh dibantu AI, dengan catatan pemakaian. Mahasiswa bertanggung jawab atas setiap baris yang dikumpulkan |

### 8.3 Uji lisan individu

Uji lisan menggantikan tugas tertulis tentang pilihan teknologi, karena tugas tertulis mudah dikerjakan dengan AI. Setiap mahasiswa menjawab tiga pertanyaan tanpa catatan, dengan repositori tim ditampilkan di layar.

| Pertanyaan | Contoh | CLO | Bobot |
|---|---|---|---|
| Bagian sendiri | "Jelaskan bagaimana FSM ini tahu bahwa data sudah siap." | CLO-3 | 5 |
| Bagian rekan | "Apa yang terjadi pada register ini ketika program C menulis *start*?" | CLO-4 | 5 |
| Perubahan skenario | "Lisensi Nios V tidak lagi tersedia. Berkas mana yang harus berubah, dan mengapa?" | CLO-1 | 5 |

Dosen menyiapkan bank pertanyaan skenario dan mengacaknya, sehingga anggota satu tim mendapat skenario berbeda.

## 9. Penyelenggaraan setiap semester

- Setiap tim menerima satu DE10-Standard dan satu DE10-Nano bernomor pada minggu 1 dan mengembalikannya pada minggu 16.
- Peminjaman 10 papan Lab MCL FIT dikonfirmasi sebelum setiap semester dimulai, dengan catatan serah terima.
- Rencana dan lab tetap sama; yang diganti hanya data, bobot, atau ukuran pada proyek dan *bug* yang ditanam.
- Dosen menyediakan proyek Nios V siap pakai untuk setiap jenis papan.
- Lab 3 berurutan: temukan jalur paling lambat; coba pengaturan Quartus saja dan catat Fmax; tambahkan *pipeline* di Verilog dan catat Fmax lagi; ulangi *testbench* minggu 4 karena latensi berubah; lalu program papan satu kali. Melonggarkan batasan *clock* agar laporan lulus tidak diterima.
- **Lab 4** terdiri atas dua bagian, dengan proyek terpisah untuk setiap jenis papan. Bagian A: rancangan dan berkas Signal Tap siap pakai; mahasiswa menjalankan, membaca gelombang, dan menjelaskan *ready/valid*. Bagian B: rancangan kedua mengabaikan sinyal *full* pada FIFO, sehingga lulus simulasi tetapi kehilangan data di papan. Mahasiswa memilih sinyal dan *trigger*, menemukan penyebabnya, menambah kasus uji yang hilang, lalu memperbaikinya.
- **Kerangka SoC minggu 12:** Nios V menulis dan membaca register milik tim, sedangkan akselerator di belakangnya masih memberi jawaban tetap. Dengan begitu sambungan terbukti dua minggu sebelum integrasi.
- Setiap tim membekukan satu versi dengan *tag* Git sebelum tukar repositori minggu 15. Perbaikan setelahnya masuk ke laporan akhir.
- UAS direncanakan dua sesi, sekitar 26 menit per tim: demo 5 menit dan uji lisan 7 menit per mahasiswa. Bila hanya satu sesi, uji lisan menjadi 3 menit per mahasiswa.
- Untuk Lab 3, dosen menyediakan pembungkus uji mandiri: data uji minggu 4 tersimpan di memori dalam chip, hasil diperiksa otomatis, dan LED menunjukkan lulus atau gagal.
- Pada Lab 3, dosen menjelaskan bahwa laporan *timing* memperhitungkan kondisi terburuk. Rancangan yang melanggar *timing* dapat tampak berjalan di meja, tetapi tetap dinyatakan gagal.

## 10. Pustaka

**Utama**
1. P. P. Chu, *FPGA Prototyping by Verilog Examples*, Wiley, 2008.
2. Altera, *Nios V Embedded Processor Design Handbook* (edisi terbaru).

**Pendukung**
3. Altera, *Nios V Processor Reference Manual* (edisi terbaru).
4. D. A. Patterson dan J. L. Hennessy, *Computer Organization and Design: RISC-V Edition*, 2nd ed., Morgan Kaufmann, 2020.
5. S. Palnitkar, *Verilog HDL: A Guide to Digital Design and Synthesis*, 2nd ed., Prentice Hall, 2003.
6. Terasic, *DE10-Standard*, *DE10-Nano*, dan *DE1-SoC User Manual*.
7. Tutorial SoC Nios V di DE10-Standard, karya mahasiswa Teknik Elektro Telkom University: https://github.com/xagafax/Tutorial-SoC-Nios-V-DE10-Standard

**Sumber data pada bagian 3 dan 7**
- Studi Wilson/Siemens 2024: https://resources.sw.siemens.com/en-US/white-paper-2024-wilson-research-group-fpga-functional-verification-trend-report
- MIDA, target talenta Malaysia: https://www.mida.gov.my/media-release/mida-positions-talent-at-the-centre-of-malaysias-semiconductor-growth/
- LSI Design Contest, topik dan spesifikasi: https://www.lsi-contest.com/ (2022–2026); prosiding 2026: https://www.lsi-contest.com/2026/LSI_Contest_2026_Proceeding.pdf
