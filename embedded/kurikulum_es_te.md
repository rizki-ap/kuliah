# Rencana Kurikulum Mata Kuliah Sistem Tertanam (Embedded System)

**Program Studi S1 Teknik Elektro – Fakultas Teknik Elektro – Telkom University**
*Kurikulum 2024 · Versi bersih (hanya hal yang sudah ditetapkan) · Pembaruan: 15 Desember 2026 (rencana mingguan: Plan B; keputusan tambahan 15 Desember 2026 sore)*

> Hal yang masih perlu diputuskan dicatat di `revising_embedded_telu.md`, bagian 0.

---

## 1. Identitas Mata Kuliah

| Komponen | Keterangan |
|---|---|
| Nama MK | Sistem Tertanam / Embedded System |
| Kode MK | ABK3HAB2 |
| Bobot | 2 SKS (Teori) |
| Semester | 5 (Ganjil) |
| Sifat | Wajib |
| Rumpun MK | Sistem Mikroprosesor |
| Prasyarat (alur) | Mikrokomputer (ABK2CAB3) dan Praktikum Teknik Digital & Mikrokomputer (ABK2DAB1), semester 3 |
| Mata kuliah terkait (semester 4) | Sensor dan Aktuator; Teknik Pengukuran dan Akuisisi Data; Praktikum Sistem Sensor & Kendali |
| Mata kuliah paralel (semester 5) | Sistem IoT; Kecerdasan Buatan; Otomatisasi Industri; Praktikum Sinyal Diskrit, Otomatisasi & IoT |

---

## 2. Deskripsi Mata Kuliah

Mata kuliah ini merupakan mata kuliah wajib yang membekali mahasiswa dengan kemampuan menganalisis, merancang, dan mengimplementasikan sistem tertanam berbasis mikrokontroler yang memenuhi batasan waktu nyata, memori, daya, dan keandalan. Mata kuliah ini melanjutkan kompetensi dari Mikrokomputer (semester 3) serta Sensor dan Aktuator dan Teknik Pengukuran dan Akuisisi Data (semester 4); sebagian besar mahasiswa sudah menggunakan Arduino Uno pada semester sebelumnya. Gagasan utama mata kuliah ini adalah memandang arsitektur mikrokontroler secara luas: berbagai jenis mikrokontroler dapat menjalankan perangkat lunak yang sama melalui lapisan abstraksi, sehingga mahasiswa didorong untuk cepat memahami perbedaan kunci antarjenis mikrokontroler. Untuk itu digunakan dua papan dengan arsitektur berbeda, STM32 (ARM Cortex-M) dan ESP32-S3, disertai pengenalan arsitektur komputer dari sudut pandang pengembang *firmware*, arsitektur RISC-V, dan kebutuhan akselerator pada SoC (tanpa perancangan RTL). Implementasi sistem kendali digital diajarkan melalui studi kasus kendali posisi/kecepatan motor DC dengan *encoder*, dan *firmware* dengan batasan waktu melalui studi kasus panel LED matriks satu warna. Rangkaian dibuat di *breadboard* atau disimulasikan di Wokwi (tanpa perancangan PCB). Di akhir perkuliahan, mahasiswa secara berkelompok merancang proyek sistem tertanam untuk menyelesaikan suatu permasalahan nyata dan mengidentifikasi peluang bisnisnya. Topik konektivitas dan protokol jaringan tidak dibahas karena sudah dicakup oleh mata kuliah Sistem IoT.

---

## 3. Capaian Pembelajaran

### 3.1 Program Learning Outcome (PLO) yang didukung

| PLO | Rumusan |
|---|---|
| PLO-03 | Mampu menggunakan konsep elektroteknik dasar dalam memahami permasalahan rekayasa yang kompleks. |
| PLO-04 | Mampu merancang komponen, sistem dan/atau proses untuk memenuhi kebutuhan aplikasi di bidang Teknik Elektro dalam batasan-batasan tertentu dengan mempertimbangkan sumber daya nasional dan perspektif global. |
| PLO-10 | Mampu bekerja sama dalam tim yang bersifat multidisiplin dan multikultural. |
| PLO-12 | Memiliki kemampuan mengidentifikasi peluang bisnis dan merancang solusi bisnis. |

### 3.2 Course Learning Outcome (CLO)

| CLO | Rumusan | PLO | Level |
|---|---|---|---|
| CLO-1 | Mahasiswa mampu menjelaskan dan menganalisis arsitektur sistem tertanam, termasuk membandingkan berbagai jenis mikrokontroler, meliputi perangkat keras mikrokontroler, peta memori, interupsi, kebutuhan waktu nyata dan kelayakan penjadwalan tugas, serta model perangkat lunak (*superloop*, FSM, RTOS). | PLO-03 | C2–C4 |
| CLO-2 | Mahasiswa mampu merancang dan mengimplementasikan *firmware* sistem tertanam yang aman, andal, dan efisien sumber daya untuk suatu kasus: memilih komponen, memanfaatkan periferal, menyusun program dengan FSM atau RTOS, serta memenuhi batasan memori, waktu, dan daya, termasuk menjalankan model ML ringan pada perangkat. | PLO-04 | C5–C6, P3 |
| CLO-3 | Mahasiswa mampu bekerja sama dalam tim multidisiplin untuk menghasilkan proyek sistem tertanam sesuai kebutuhan permasalahan. | PLO-10 | A3 |
| CLO-4 | Mahasiswa mampu mengidentifikasi peluang bisnis dari proyek sistem tertanam, termasuk biaya per unit (*bill of materials*), umur baterai, dan kelayakan produksi. | PLO-12 | C4, A3 |

### 3.3 Sub-CLO

| Sub-CLO | Rumusan | CLO | Minggu |
|---|---|---|---|
| 1.1 | Menjelaskan karakteristik dan batasan sistem tertanam (biaya, daya, waktu, keandalan) melalui analisis produk nyata. | CLO-1 | 1 |
| 1.2 | Menjelaskan arsitektur mikrokontroler, organisasi inti (Harvard/von Neumann, *pipeline*, bus internal), peta memori, register yang dipetakan ke memori, dan urutan *boot*. | CLO-1 | 2 |
| 1.3 | Menganalisis konkurensi tanpa sistem operasi dan kesalahan akibat data bersama (*race condition*, `volatile`, atomisitas). | CLO-1 | 9 |
| 1.4 | Menganalisis kelayakan penjadwalan tugas waktu nyata (RMS/EDF, *response time*, WCET), termasuk pengaruh periode *sampling* dan *jitter* pada loop kendali. | CLO-1 | 11 |
| 1.5 | Membandingkan karakteristik kunci berbagai jenis mikrokontroler dan menjelaskan bagaimana lapisan abstraksi (Arduino core/HAL) memungkinkan perangkat lunak yang sama berjalan di arsitektur berbeda, termasuk perbandingan arsitektur set instruksi (ARM, Xtensa, RISC-V) dan SoC. | CLO-1 | 2, 9 |
| 2.1 | Menggunakan Arduino IDE (*build*, *flashing*, *debugging* dengan Serial Monitor/Plotter dan *logic analyzer*) dan mengakses register secara langsung dari sketsa. | CLO-2 | 3 |
| 2.2 | Merancang perangkat lunak sistem tertanam dengan diagram alir, DFD, dan FSM, lalu mengimplementasikan penanganan interupsi berbasis *event* dan mengukur latensinya. | CLO-2 | 4 |
| 2.3 | Mengimplementasikan *timer*, PWM, *input capture*, pembacaan *encoder*, dan *refresh* tampilan multipleks serta mengukur waktu secara presisi. | CLO-2 | 5 |
| 2.4 | Menyusun *driver* I²C/SPI/UART berdasarkan *datasheet*, serta menjelaskan prinsip umum bus industri CAN dan Modbus. | CLO-2 | 6 |
| 2.5 | Mengimplementasikan DMA dan *buffer* untuk aliran data tanpa kehilangan sampel. | CLO-2 | 7 |
| 2.6 | Mengimplementasikan program multitugas pada RTOS. | CLO-2 | 10 |
| 2.7 | Mengimplementasikan komunikasi dan sinkronisasi antartugas serta mencegah *priority inversion* dan *deadlock*. | CLO-2 | 12 |
| 2.8 | Mengelola anggaran memori, memanfaatkan hierarki memori dan instruksi vektor, menjelaskan kebutuhan akselerator, serta menjalankan model ML kecil yang dilatih dengan Edge Impulse pada perangkat. | CLO-2 | 13 |
| 2.9 | Mengukur konsumsi daya dan mengestimasi umur baterai. | CLO-2 | 14 |
| 2.10 | Menerapkan *watchdog*, penanganan kesalahan dan kondisi *fail-safe*, *bootloader*/OTA, konsep *secure boot*, serta strategi pengujian *firmware*. | CLO-2 | 15 |
| 2.11 | Mengimplementasikan kendali posisi/kecepatan motor DC secara digital (PID diskrit) sebagai tugas periodik waktu nyata. | CLO-2 | 5, 11, 12 |
| 3.1 | Bekerja sama dalam tim proyek sejak minggu pertama hingga demo akhir. | CLO-3 | 1–16 |
| 4.1 | Mengestimasi biaya per unit (BOM) dan menyusun analisis peluang bisnis produk. | CLO-4 | 1, 14, 16 |

---

## 4. Rencana Pembelajaran Mingguan

### 4.1 Prinsip rancangan
1. **Dimulai dari perangkat keras**: register, peta memori, dan urutan *boot* dibahas lebih dulu.
2. **Melanjutkan semester sebelumnya**: Arduino sudah dikuasai sehingga tidak diajarkan dari awal; ADC dan prinsip sensor tidak diulang; sensor yang sudah dikenal dipakai untuk latihan menyusun *driver*.
3. **Tanpa topik konektivitas** (dicakup Sistem IoT) dan **tanpa perancangan PCB**: rangkaian dibuat di *breadboard* dengan sensor, atau disimulasikan di Wokwi.
4. **Satu tugas terukur setiap minggu** (di papan sesuai fase atau simulator Wokwi) yang dikerjakan sebagai praktik mandiri dalam beban SKS (lihat 4.3) dan menjadi bagian proyek.
5. **Debugging dan pengujian di setiap tugas**: setiap tugas wajib menyertakan hasil pengukuran (*logic analyzer*, catatan waktu, atau arus).
6. **Dua papan, dua fase**: STM32 BlackPill sebelum UTS (minggu 1–7: dasar perangkat keras dan periferal), XIAO ESP32-S3 Sense setelah UTS (minggu 9–16: RTOS, inferensi ML, daya, keandalan). Proyek akhir boleh memakai salah satu papan.
7. **Satu perangkat lunak, banyak arsitektur**: mahasiswa didorong cepat memahami perbedaan kunci antarjenis mikrokontroler dan melihat bagaimana perangkat lunak yang sama dapat berjalan di arsitektur berbeda.
8. **Studi kasus berjalan: kendali motor DC dengan *encoder***: motor dan *encoder* diperkenalkan pada minggu 5, loop kendali dianalisis pada minggu 11, dan diimplementasikan dengan RTOS pada minggu 12. **Studi kasus alternatif: panel LED matriks satu warna 64×32** pada minggu 5 dan 7 (*refresh* dengan *timer*, lalu DMA) sebagai contoh *firmware* dengan batasan waktu yang terlihat langsung. Kedua studi kasus memiliki panduan dan contoh program; mahasiswa mengembangkan inovasi dari contoh tersebut.
9. **Proyek dimulai sejak minggu 1**; minggu 13–15 (batasan produk) langsung mendukung proyek.

### 4.2 Rencana mingguan

| Minggu | Papan | Tema | Materi | Sub-CLO | Tugas mingguan (contoh) |
|---|---|---|---|---|---|
| 1 | STM32 BlackPill | Apa yang membuat sistem disebut "tertanam" | Batasan biaya, daya, waktu, keandalan; studi kasus pembongkaran produk nyata; *kick-off* proyek dan pembentukan tim | 1.1, 3.1, 4.1 | Analisis pembongkaran produk: identifikasi MCU, periferal, dan batasannya |
| 2 | STM32 BlackPill | Di dalam mikrokontroler | Arsitektur mikrokontroler STM32 (ARM Cortex-M), peta memori, register yang dipetakan ke memori, urutan *reset* dan *boot*; organisasi inti: Harvard vs von Neumann, *pipeline*, bus internal (AHB/APB), *wait state flash* dan akselerator *flash*; *checklist* perbedaan kunci antarjenis mikrokontroler (*core*, lebar bit, *clock*, memori, periferal, mode daya, *toolchain*, harga) | 1.2, 1.5 | Membaca dan memberi anotasi peta memori; menelusuri *boot* dari *reset* hingga `main`; mengisi *checklist* untuk tiga cip: Arduino Uno (ATmega328P, AVR 8-bit) yang dipakai di semester sebelumnya, STM32, dan ESP32-S3 |
| 3 | STM32 BlackPill | Di balik Arduino: *build* dan akses register | Review singkat Arduino IDE (sudah dipakai di semester sebelumnya); yang disembunyikan Arduino: proses *build* (*compile*, *link*), *flashing*, akses register langsung dari sketsa; *debugging* tanpa *debugger on-chip*: Serial Monitor/Plotter, *assert*, *toggle* pin yang diamati dengan *logic analyzer* | 2.1 | LED dan tombol dengan akses register langsung (tanpa `digitalWrite`/`digitalRead`); menelusuri alur program dengan Serial Monitor dan *toggle* pin |
| 4 | STM32 BlackPill | Perancangan perangkat lunak: interupsi dan rancangan berbasis *event* | Perancangan perangkat lunak dengan diagram alir, *data flow diagram* (DFD), dan FSM; aturan ISR, latensi, *debouncing* | 2.2 | Merancang (diagram alir, DFD, FSM) lalu mengimplementasikan pengendali berbasis interupsi; mengukur latensi ISR |
| 5 | STM32 BlackPill | Bekerja dengan waktu | *Timer* perangkat keras, PWM, *input capture*, mode *encoder* pada *timer*; pengukuran waktu yang presisi; studi kasus: penggerak motor DC dengan *encoder* atau *refresh* panel LED 64×32 | 2.3, 2.11 | Pilih salah satu: (a) menggerakkan motor DC dengan PWM dan mengukur posisi/kecepatannya dari *encoder*; atau (b) me-*refresh* panel LED matriks satu warna 64×32 dengan interupsi *timer* (*row scan*, pengaturan kecerahan lewat OE/PWM) |
| 6 | STM32 BlackPill | Dari *datasheet* ke *driver* | Menyusun *driver* I²C/SPI/UART untuk sensor dari semester 4; pengenalan bus industri CAN dan Modbus (gambaran umum) | 2.4 | *Driver* buatan sendiri untuk sensor yang sudah dikenal, diverifikasi dengan *logic analyzer* |
| 7 | STM32 BlackPill | Memindahkan data secara efisien | DMA, *ring buffer*, pola *producer–consumer*, aliran data; studi kasus alternatif: *refresh* panel LED 64×32 dengan DMA | 2.5 | Pilih salah satu: (a) mengalirkan data sensor pada laju tetap tanpa kehilangan sampel; atau (b) memindahkan *refresh* panel LED dari interupsi *timer* ke DMA dan membandingkan beban CPU |
| 8 | — | **Ujian Tengah Semester (UTS)** | | 1.1, 1.2, 1.5, 2.1–2.5 | |
| 9 | XIAO ESP32-S3 Sense | Konkurensi tanpa sistem operasi | Transisi ke ESP32-S3: perbandingan arsitektur set instruksi (ARM Thumb-2 vs Xtensa LX7), pengenalan singkat arsitektur RISC-V, ESP32-S3 sebagai studi kasus SoC (dua inti, periferal, radio, koprosesor ULP); porting perangkat lunak antararsitektur; *superloop*, penjadwal kooperatif dan *time-triggered*; kesalahan data bersama | 1.3, 1.5 | Memindahkan program *driver* sensor STM32 minggu 6 (beserta aliran data minggu 7 bila memilih opsi a) ke ESP32-S3 dengan API Arduino yang sama dan mencatat apa yang harus diubah (pin, *timer*, register, DMA); lalu menemukan dan memperbaiki *race condition* yang sengaja ditanam di program hasil porting |
| 10 | XIAO ESP32-S3 Sense | Dasar RTOS | *Task*, status *task*, penjadwalan *preemptive*, ukuran *stack* | 2.6 | Memindahkan program minggu 9 ke *task* FreeRTOS |
| 11 | XIAO ESP32-S3 Sense | Analisis waktu nyata | Model tugas periodik, RMS/EDF, analisis *response time*, pengukuran WCET; studi kasus: loop kendali kecepatan motor sebagai tugas periodik (periode *sampling*, pengaruh *jitter* dan *delay*); demo kelas: panel LED 64×32 yang sengaja melewatkan *deadline* *refresh* (*flicker* terlihat) | 1.4, 2.11 | Memeriksa kelayakan penjadwalan tugas-tugas proyek; membandingkan respons kendali kecepatan motor pada beberapa periode *sampling* |
| 12 | XIAO ESP32-S3 Sense | Komunikasi dan sinkronisasi | *Queue*, *semaphore*, *mutex*; *priority inversion* dan *deadlock*; studi kasus: kendali posisi/kecepatan motor dengan *task* terpisah | 2.7, 2.11 | *Pipeline* *encoder* → kendali (PID diskrit) → PWM dengan *queue* untuk kendali posisi/kecepatan motor; **Milestone proyek 1**: rancangan sistem dan *task* RTOS |
| 13 | XIAO ESP32-S3 Sense | Batasan memori dan inferensi pada perangkat | Anggaran RAM/*flash*, alokasi statis vs dinamis; hierarki memori (SRAM, PSRAM, *cache*) dan instruksi vektor ESP32-S3; mengapa SoC membutuhkan akselerator; menjalankan model ML kecil dengan Edge Impulse (mengacu pada lab XIAO ESP32-S3 di mlsysbook.ai) | 2.8 | Melatih model kecil (gambar atau suara) di Edge Impulse, mengekspornya sebagai pustaka Arduino, lalu menjalankan dan mengukurnya di papan (ukuran, latensi, akurasi) |
| 14 | XIAO ESP32-S3 Sense | Energi | Mode daya, *duty cycling*, koprosesor ULP, pengukuran arus; estimasi umur baterai dan biaya BOM | 2.9, 4.1 | Mengukur arus di tiap mode; mengestimasi umur baterai dan biaya per unit produk; **Milestone proyek 2**: demo integrasi dan pengukuran daya/biaya |
| 15 | XIAO ESP32-S3 Sense | Keandalan (*dependability*) | *Watchdog*, penanganan kesalahan dan kondisi *fail-safe*, *bootloader* dan OTA, konsep *secure boot*, strategi pengujian *firmware* | 2.10 | Pemulihan dari kesalahan yang disuntikkan; pembaruan OTA |
| 16 | XIAO ESP32-S3 Sense | Demo proyek dan analisis bisnis | Demo, laporan, presentasi | 3.1, 4.1 | **Milestone proyek 3**: demo akhir, laporan, presentasi, analisis bisnis |

### 4.3 Beban belajar dan praktik mandiri

- Mata kuliah ini tidak memiliki jam praktikum khusus.
- Setiap pertemuan tatap muka diisi **materi 20–30 menit sebagai pengantar dan panduan** untuk praktik mandiri minggu tersebut.
- Beban 2 SKS mengikuti definisi 1 SKS = 45 jam per semester (Permendikbudristek No. 53 Tahun 2023), sehingga total beban belajar = **90 jam per semester**.
- **Praktik mandiri: 1 jam per SKS per minggu, yaitu 2 jam per minggu**, untuk mengerjakan tugas mingguan di papan sesuai fase (STM32 BlackPill sebelum UTS, ESP32-S3 Sense setelah UTS) atau simulator Wokwi dan mengerjakan proyek.
- Setiap tugas mingguan dirancang agar dapat diselesaikan dalam alokasi waktu mandiri tersebut.
- Perangkat studi kasus (motor DC + *encoder* + *driver*, panel LED matriks) **disediakan dosen 2–3 set per studi kasus** dan dipakai bergiliran. Untuk praktik di rumah, contoh program kendali motor menyediakan simulasi *plant* motor sehingga dapat dicoba tanpa perangkat.

---

## 5. Asesmen

### 5.1 Bobot per CLO dan bentuk asesmen

| CLO | Tugas mingguan | Kuis | UTS | Proyek tim | Total |
|---|---|---|---|---|---|
| CLO-1 | 5 | 10 | 15 | — | 30 |
| CLO-2 | 10 | — | 10 | 20 | 40 |
| CLO-3 | — | — | — | 20 | 20 |
| CLO-4 | — | — | — | 10 | 10 |
| **Total** | **15** | **10** | **25** | **50** | **100** |

### 5.2 Proyek tim (asesmen akhir), dinilai bertahap di minggu-minggu akhir

| Tahap | Minggu | Isi penilaian | CLO-2 | CLO-3 | CLO-4 | Bobot |
|---|---|---|---|---|---|---|
| Milestone 1 | 12 | Rancangan sistem, pembagian *task* RTOS, analisis kelayakan penjadwalan | 10 | — | — | 10 |
| Milestone 2 | 14 | Demo integrasi; pengukuran daya dan estimasi biaya (BOM) | 10 | — | 5 | 15 |
| Milestone 3 | 16 | Demo akhir, laporan, presentasi, analisis peluang bisnis | — | 15 | 5 | 20 |
| Penilaian sejawat | 12–16 | Kontribusi anggota tim (*peer review*) | — | 5 | — | 5 |
| **Total** | | | **20** | **20** | **10** | **50** |

- Tim bebas memilih papan (STM32 BlackPill atau XIAO ESP32-S3 Sense) dan **wajib menggunakan RTOS** (FreeRTOS).
- Tema yang dapat dipilih antara lain kendali posisi/kecepatan motor DC dan tampilan panel LED matriks satu warna 64×32 dengan RTOS (papan yang didukung untuk tema panel LED: lihat isu #28).
- Proyek **diupayakan menjadi proyek bersama** dengan Sistem IoT dan Kecerdasan Buatan (semester 5): satu produk, setiap mata kuliah menilai aspeknya sendiri, dan aturan proyek Sistem Tertanam di atas tetap berlaku.

Ambang batas kelulusan: *belum ditetapkan* (lihat isu #14).

---

## 6. Media Pembelajaran

| Perangkat lunak | Perangkat keras |
|---|---|
| Arduino IDE (satu-satunya IDE) dengan core STM32duino (minggu 1–7; unggah program BlackPill melalui USB DFU) dan ESP32 Arduino core dengan FreeRTOS (minggu 9–16; versi core mengikuti yang kompatibel dengan pustaka Edge Impulse); pustaka STM32FreeRTOS untuk proyek berbasis STM32; Edge Impulse Studio; simulator Wokwi | STM32 BlackPill (ARM Cortex-M), sebelum UTS; Seeed Studio XIAO ESP32-S3 Sense (kamera dan mikrofon), setelah UTS; *breadboard*, kabel, dan sensor; *logic analyzer*; alat ukur arus. Disediakan dosen 2–3 set per studi kasus: motor DC kecil dengan *encoder* dan *driver* motor; panel LED matriks satu warna 64×32 dengan catu daya 5 V terpisah. Tidak memerlukan *debugger* ST-Link/JTAG. |

---

## 7. Pustaka

**Utama:** *belum ditetapkan* (lihat isu #14).

**Pendukung**
1. Elecia White, *Making Embedded Systems: Design Patterns for Great Software*, 2nd ed., O'Reilly, 2024 (bukan pustaka utama; dipakai per topik, lihat pemetaan bab di `revising_embedded_telu.md`).
2. V. J. Reddi dkk., *Machine Learning Systems* (mlsysbook.ai), beserta lab perangkat keras Seeed XIAO ESP32-S3 (klasifikasi gambar, deteksi objek, *keyword spotting*, klasifikasi gerak) yang memakai Edge Impulse dan Arduino IDE.
3. Panduan studi kasus kendali motor DC (`panduan_studi_kasus_kendali_motor.md`).
