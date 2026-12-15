# Rencana Kurikulum Mata Kuliah Sistem Tertanam (Embedded System)

**Program Studi S1 Teknik Elektro – Fakultas Teknik Elektro – Telkom University**
*Kurikulum 2024 · Versi bersih (hanya hal yang sudah ditetapkan) · Pembaruan: 15 Desember 2026*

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

Mata kuliah ini merupakan mata kuliah wajib yang membahas perancangan dan implementasi sistem tertanam berbasis mikrokontroler. Mahasiswa mempelajari arsitektur sistem tertanam dan sistem waktu nyata, pemodelan sistem dengan diagram alir dan *finite state machine*, integrasi perangkat keras dan perangkat lunak, teknik *debugging* dan pengujian, pemanfaatan periferal (GPIO, interupsi, *timer*/PWM, bus serial, DMA), manajemen tugas dengan *superloop* maupun RTOS beserta analisis penjadwalannya, manajemen memori, inferensi model *machine learning* ringan pada perangkat, perancangan hemat daya, serta pembaruan perangkat lunak dan keandalan sistem. Di akhir perkuliahan, mahasiswa secara berkelompok merancang proyek sistem tertanam untuk menyelesaikan suatu permasalahan nyata dan mengidentifikasi peluang bisnisnya. Topik konektivitas dan protokol jaringan tidak dibahas di sini karena sudah dicakup oleh mata kuliah Sistem IoT.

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
| CLO-1 | Mahasiswa mampu menjelaskan dan menganalisis arsitektur sistem tertanam, meliputi perangkat keras mikrokontroler, peta memori, interupsi, kebutuhan waktu nyata dan kelayakan penjadwalan tugas, serta model perangkat lunak (*superloop*, FSM, RTOS). | PLO-03 | C2–C4 |
| CLO-2 | Mahasiswa mampu merancang dan mengimplementasikan *firmware* sistem tertanam yang aman, andal, dan efisien sumber daya untuk suatu kasus: memilih komponen, memanfaatkan periferal, menyusun program dengan FSM atau RTOS, serta memenuhi batasan memori, waktu, dan daya, termasuk menjalankan model ML ringan pada perangkat. | PLO-04 | C5–C6, P3 |
| CLO-3 | Mahasiswa mampu bekerja sama dalam tim multidisiplin untuk menghasilkan proyek sistem tertanam sesuai kebutuhan permasalahan. | PLO-10 | A3 |
| CLO-4 | Mahasiswa mampu mengidentifikasi peluang bisnis dari proyek sistem tertanam, termasuk biaya per unit (*bill of materials*), umur baterai, dan kelayakan produksi. | PLO-12 | C4, A3 |

### 3.3 Sub-CLO

| Sub-CLO | Rumusan | CLO |
|---|---|---|
| 1.1 | Menjelaskan definisi, karakteristik, dan contoh sistem tertanam dan sistem waktu nyata. | CLO-1 |
| 1.2 | Menjelaskan arsitektur mikrokontroler (ESP32) dan peta memorinya. | CLO-1 |
| 1.3 | Memodelkan sistem dengan diagram alir, FSM, dan *data flow diagram*. | CLO-1 |
| 1.4 | Membandingkan model manajemen tugas: *superloop*, *event-triggered*, *time-triggered*. | CLO-1 |
| 1.5 | Menganalisis kelayakan penjadwalan tugas (RMS, *response time*, WCET). | CLO-1 |
| 2.1 | Memilih mikrokontroler dan komponen berdasarkan *datasheet* dan kebutuhan kasus. | CLO-2 |
| 2.2 | Mengintegrasikan perangkat keras dan perangkat lunak berdasarkan skematik dan *toolchain*. | CLO-2 |
| 2.3 | Melakukan *debugging* dan pengujian *firmware*. | CLO-2 |
| 2.4 | Mengimplementasikan GPIO, interupsi, *timer*, PWM, dan *input capture*. | CLO-2 |
| 2.5 | Mengimplementasikan *driver* I²C, SPI, UART, dan DMA. | CLO-2 |
| 2.6 | Mengimplementasikan sinkronisasi antartugas pada RTOS (*queue*, *semaphore*, *mutex*). | CLO-2 |
| 2.7 | Mengelola anggaran RAM/*flash* dan menjalankan model ML ringan pada perangkat. | CLO-2 |
| 2.8 | Menerapkan teknik hemat daya dan menghitung estimasi umur baterai. | CLO-2 |
| 2.9 | Menerapkan *bootloader*, pembaruan OTA, *watchdog*, dan *secure boot*. | CLO-2 |
| 3.1 | Bekerja sama dalam tim untuk merancang, mengintegrasikan, dan mendemonstrasikan proyek. | CLO-3 |
| 4.1 | Mengidentifikasi peluang bisnis dan menyusun analisis biaya serta kelayakan produk. | CLO-4 |

---

## 4. Rencana Pembelajaran Mingguan

| Minggu | Materi | Sub-CLO | Bentuk Asesmen |
|---|---|---|---|
| 1 | Pengenalan sistem tertanam dan sistem waktu nyata; review Mikrokomputer; arsitektur dan peta memori ESP32 | 1.1, 1.2 | Tugas |
| 2 | Diagram dan arsitektur sistem; pemilihan mikrokontroler dan komponen; membaca *datasheet* | 2.1 | Tugas |
| 3 | Pemodelan sistem: diagram alir, *finite state machine*, *data flow diagram* | 1.3 | Tugas, Kuis |
| 4 | *Toolchain* dan integrasi HW-SW: proses *build*, membaca skematik | 2.2 | Tugas |
| 5 | *Debugging* dan pengujian: *debugger*, *logic analyzer*, *unit test* | 2.3 | Tugas |
| 6 | GPIO dan interupsi: perancangan ISR, *debouncing*, latensi | 2.4 | Tugas |
| 7 | *Timer*, PWM, *input capture* | 2.4 | Tugas, Kuis |
| 8 | **Ujian Tengah Semester (UTS)** | 1.1–1.3, 2.1–2.4 | UTS |
| 9 | Manajemen tugas: *superloop*, *event-triggered*, *time-triggered* | 1.4 | Tugas |
| 10 | Komunikasi dengan periferal: *driver* I²C, SPI, UART; DMA dan *buffering* (memakai sensor dari semester 4) | 2.5 | Tugas |
| 11 | RTOS 1: *task*, penjadwalan, analisis kelayakan penjadwalan (RMS, *response time*, WCET) | 1.5 | Tugas, Kuis |
| 12 | RTOS 2: *queue*, *semaphore*, *mutex*, *mailbox*; *priority inversion* | 2.6 | Tugas, Tugas Besar |
| 13 | Manajemen memori dan inferensi ML pada perangkat: anggaran RAM/*flash*, ekspor model ke C | 2.7 | Tugas, Tugas Besar |
| 14 | Pengurangan konsumsi daya: mode *sleep*, *duty cycling*, pengukuran arus, estimasi umur baterai | 2.8, 4.1 | Tugas, Tugas Besar |
| 15 | Pembaruan kode dan keandalan: *bootloader*, OTA, *watchdog*, *secure boot*, *fail-safe* | 2.9 | Tugas, Tugas Besar |
| 16 | Presentasi dan demo proyek; analisis peluang bisnis | 3.1, 4.1 | Tugas Besar (laporan, demo, presentasi) |

Setiap pertemuan: kuliah 3×50 menit (pemaparan, diskusi, *self-directed learning*).

---

## 5. Asesmen per CLO

| CLO | Tugas | Kuis | UTS | Tugas Besar |
|---|---|---|---|---|
| CLO-1 | ✓ | ✓ | ✓ | |
| CLO-2 | ✓ | | ✓ | ✓ |
| CLO-3 | | | | ✓ |
| CLO-4 | | | | ✓ |

Ambang batas kelulusan mahasiswa: 50,01. Ambang batas keberhasilan MK: 85,5% mahasiswa di atas ambang batas.

---

## 6. Media Pembelajaran

| Perangkat lunak | Perangkat keras |
|---|---|
| Arduino IDE; FreeRTOS (bawaan ESP32); simulator Wokwi | ESP32 DevKit; sensor dari praktikum semester 4; *logic analyzer* |

---

## 7. Pustaka

**Utama**
1. Elecia White, *Making Embedded Systems*, 2nd ed., O'Reilly, 2024.

**Pendukung**
1. E. A. Lee dan S. A. Seshia, *Introduction to Embedded Systems: A Cyber-Physical Systems Approach*, 2nd ed., MIT Press, 2017 (tersedia gratis).
2. J. W. Valvano, *Embedded Systems: Real-Time Interfacing to ARM Cortex-M Microcontrollers*.
3. Dokumentasi resmi FreeRTOS dan ESP-IDF (Espressif).
