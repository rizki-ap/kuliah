# Rencana Kurikulum Elektronika — Prodi S1 Teknik Elektro, Telkom University

Dokumen bersih (keputusan final). Ide, diskusi, dan isu terbuka ada di `revising_elektronika_telu.md`; setiap keputusan yang dipindahkan ke sini dicatat di log keputusan file tersebut.

Acuan tetap: Buku Kurikulum 2024 S1 TE (kode MK, SKS, semester, pemetaan MK→PLO Tabel 6.3, bahan kajian ES-06 dengan kedalaman C3–C4, A2, P2).

Status per 17 Desember 2026:
- **Elektronika 1** — final (bagian 1). RPS: `RPS_ELEKTRONIKA_1_ABK2FAB3_baru.xlsx`.
- **Elektronika 2** — dibahas kemudian.
- **Praktikum Elektronika** — dibahas kemudian (garis besar sudah diputuskan di `revising_elektronika_telu.md` bagian 5E).
- Kurikulum lama (dasar pembanding): `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.

---

## 1. Elektronika 1

### 1.1 Identitas

| Item | Isi |
|---|---|
| Nama MK | Elektronika (Elektronika 1) |
| Kode MK | ABK2FAB3 |
| Bobot | 3 SKS (T = 3, P = 0) |
| Semester | 4 (Genap), berlaku mulai Genap 2026/2027 |
| Rumpun MK | Elektronika (bahan kajian ES-06 Electronic Device) |
| Mitra pengembang | ICDEC |
| Prasyarat | Rangkaian Listrik 1 dan Rangkaian Listrik 2 |
| Ko-requisit | Praktikum Elektronika (ABK2GAB1) |
| Pengembang RPS | Rizki Ardianto Priramadhi (RZD) |
| Tim pengajar | MRM, ISW, RZD |

### 1.2 Deskripsi

Elektronika merupakan mata kuliah wajib Program Studi S1 Teknik Elektro pada semester 4 (3 SKS) yang membekali mahasiswa dengan dasar analisis rangkaian elektronika berbasis piranti semikonduktor. Mata kuliah ini membahas bahan semikonduktor dan dioda beserta rangkaian aplikasinya, karakteristik dan prategangan DC transistor BJT dan MOSFET, model sinyal kecil dan penguat satu tingkat, penguat bertingkat dan diferensial, tanggapan frekuensi penguat (frekuensi rendah, frekuensi tinggi, dan efek Miller), serta rangkaian dasar op-amp ideal. Mahasiswa dilatih menganalisis rangkaian secara analitis, menentukan nilai komponen agar memenuhi spesifikasi, dan memverifikasinya dengan simulator LTspice, termasuk melalui tugas kelompok. Mata kuliah ini diambil bersamaan dengan Praktikum Elektronika dan menjadi dasar bagi Elektronika 2, yang membahas op-amp nyata dan aplikasinya, umpan balik, osilator, filter aktif, dan catu daya.

### 1.3 CPL (PLO) yang didukung

| PLO | Rumusan (Buku Kurikulum 2024) |
|---|---|
| PLO-3 | Mampu menggunakan konsep elektroteknik dalam memahami permasalahan rekayasa yang kompleks. |
| PLO-7 | Mampu menggunakan perangkat keras dan/atau perangkat lunak dengan menerapkan metode dan keterampilan keteknikelektroan secara tepat guna. |
| PLO-10 | Mampu bekerja sama dalam tim yang bersifat multidisiplin dan multikultural. |

### 1.4 CPMK (CLO)

| CLO | PLO | Level | Rumusan |
|---|---|---|---|
| CLO-1 | PLO-3 | C3, C4 | Mampu menerapkan model bahan semikonduktor dan dioda serta menganalisis rangkaian aplikasi dioda. |
| CLO-2 | PLO-3 | C4 | Mampu menganalisis prategangan DC, model sinyal kecil, penguat satu tingkat BJT/FET, serta penguat bertingkat dan diferensial. |
| CLO-3 | PLO-3 | C4 | Mampu menganalisis tanggapan frekuensi penguat satu transistor dan rangkaian dasar op-amp ideal. |
| CLO-4 | PLO-7 | C4 | Mampu menentukan nilai komponen penguat transistor atau op-amp agar memenuhi spesifikasi dan memverifikasinya dengan simulasi LTspice. |
| CLO-5 | PLO-10 | A2 | Mampu bekerja sama dalam tim untuk menyelesaikan dan mempresentasikan tugas perancangan. |

### 1.5 Bobot penilaian

Kuis 20% · Tugas 25% (individu 15% termasuk 2 tugas desain, kelompok 10%) · UTS 25% · UAS 30%.

| CLO | Kuis | Tugas | UTS | UAS | Total |
|---|---|---|---|---|---|
| CLO-1 | 7 | 3 | 10 | – | 20 |
| CLO-2 | 7 | 5 | 11 | 14 | 37 |
| CLO-3 | 6 | 2 | – | 12 | 20 |
| CLO-4 | – | 10 | 4 | 4 | 18 |
| CLO-5 | – | 5 | – | – | 5 |
| **Total** | **20** | **25** | **25** | **30** | **100** |

Ambang batas kelulusan mahasiswa 50,01; MK dinyatakan berhasil bila ≥ 85,50% mahasiswa melampaui ambang batas tersebut.

### 1.6 Rencana mingguan

| Mg | Materi | CLO | Asesmen | Bobot Sub-CLO |
|---|---|---|---|---|
| 1 | Bahan semikonduktor: pita energi, pembawa muatan, doping, drift dan difusi | 1 | Tugas 1 | 4 |
| 2 | Sambungan PN, karakteristik I-V, dan model dioda | 1 | Tugas 2 | 4 |
| 3 | Aplikasi dioda I: penyearah dan filter, clipper, clamper, pelipat tegangan | 1 | Tugas 3 | 6 |
| 4 | Aplikasi dioda II: Zener/TVS, LED, fotodioda, logika dioda | 1 | Kuis 1 | 6 |
| 5 | BJT: struktur dan daerah kerja | 2 | Tugas 4 | 5 |
| 6 | BJT: prategangan DC dan model sinyal kecil | 2 | Tugas 5 | 6 |
| 7 | Penguat CE/CB/CC; penentuan nilai komponen penguat BJT | 2, 4 | Kuis 2; Tugas Desain 1 | 6 + 6 |
| 8 | UTS | | UTS | |
| 9 | MOSFET: struktur, daerah kerja, prategangan DC | 2 | Tugas 6 | 5 |
| 10 | Model sinyal kecil MOSFET; penguat CS/CG/CD | 2 | Tugas 7 | 6 |
| 11 | Pengaruh sumber dan beban pada penguat MOSFET; penentuan nilai komponen | 2, 4 | Tugas Desain 2 | 5 + 6 |
| 12 | Penguat bertingkat (cascade, cascode) dan penguat diferensial | 2 | Tugas 8 | 4 |
| 13 | Tanggapan frekuensi I: kapasitor kopling/bypass, frekuensi sudut rendah, diagram Bode | 3 | Tugas 9 | 7 |
| 14 | Tanggapan frekuensi II: model frekuensi tinggi, efek Miller, lebar pita CE/CS | 3 | Kuis 3 | 7 |
| 15 | Op-amp ideal: inverting, non-inverting, penjumlah, pengurang; tugas kelompok | 3, 4, 5 | Tugas Kelompok | 6 + 6 + 5 |
| 16 | UAS | | UAS | |

Catatan:
- Tanggapan frekuensi memakai pendekatan jω dan diagram Bode dari Rangkaian Listrik 2; transformasi Laplace (Sinyal dan Sistem Waktu Kontinu) berjalan di semester yang sama sehingga belum diasumsikan.
- Op-amp nyata dan aplikasinya (integrator, diferensiator, penguat instrumentasi, NIC/GIC, ADC/DAC) dipindahkan ke Elektronika 2.
- Inverter CMOS dibahas di Praktikum Elektronika, bukan di kuliah.

### 1.7 Tugas

| Tugas | Isi | CLO | Minggu |
|---|---|---|---|
| Tugas 1 | Ringkasan bahan semikonduktor tipe-n dan tipe-p | 1 | 1 |
| Tugas 2 | Titik kerja dioda dengan model ideal, tegangan konstan, eksponensial | 1 | 2 |
| Tugas 3 | Tegangan keluaran dan bentuk gelombang rangkaian aplikasi dioda | 1 | 3 |
| Tugas 4 | Daerah kerja BJT pada rangkaian contoh | 2 | 5 |
| Tugas 5 | Prategangan DC BJT | 2 | 6 |
| Tugas 6 | Prategangan DC MOSFET | 2 | 9 |
| Tugas 7 | Penguatan, Rin, Rout penguat CS/CG/CD | 2 | 10 |
| Tugas 8 | Penguat bertingkat dan diferensial | 2 | 12 |
| Tugas 9 | Frekuensi sudut rendah dan diagram Bode, perhitungan vs LTspice | 3 | 13 |
| Tugas Desain 1 | Nilai komponen penguat BJT sesuai spesifikasi, verifikasi LTspice | 4 | 7 |
| Tugas Desain 2 | Nilai komponen penguat MOSFET sesuai spesifikasi, verifikasi LTspice | 4 | 11 |
| Tugas Kelompok | Rangkaian op-amp gabungan sesuai spesifikasi, LTspice, presentasi, penilaian rekan | 4, 5 | 15 |

Rubrik analitik lima tingkat: ≤40 Sangat Kurang · 41–50 Kurang · 51–65 Cukup Mampu · 66–80 Mampu · 81–100 Sangat Mampu (rincian per tugas di sheet *Rencana Tugas Mhs*).

### 1.8 Pustaka dan media

- Utama: Sedra, A. S., Smith, K. C., Chan Carusone, T., & Gaudet, V. (2020). *Microelectronic Circuits* (8th ed.). Oxford University Press.
- Pendukung: Razavi, B. (2014). *Fundamentals of Microelectronics* (2nd ed.). Wiley · Neamen, D. A. (2010). *Microelectronics: Circuit Analysis and Design* (4th ed.). McGraw-Hill · Boylestad, R. L., & Nashelsky, L. (2013). *Electronic Devices and Circuit Theory* (11th ed.). Pearson · Herdiana, B. (2025). *Seni Mendesain Rangkaian Elektronika Dasar*. Penerbit BRIN (akses terbuka).
- Sumber terbuka: Fiore, J. M. *Semiconductor Devices: Theory and Application* (OER) · materi Electronics I & II Analog Devices University Program.
- Perangkat lunak: LTspice (utama), Falstad CircuitJS (demonstrasi di kelas).

### 1.9 Tindak lanjut (di luar dokumen ini)

- RZD: menyampaikan ke prodi — konflik pemetaan PLO ES-06 (Tabel 6.3 vs 7.2), silabus "Elektronika A 4 SKS" yang usang, fokus semikonduktor pada profil lulusan/FGD, usulan Praktikum Rangkaian Listrik beralih ke LTspice.
- RVD + RZD: cek ketersediaan Sedra 8e dan Razavi di Open Library.

---

## 2. Elektronika 2

*(Dibahas kemudian.)*

## 3. Praktikum Elektronika

*(Dibahas kemudian.)*
