# Panduan Proyek Akhir Sistem Tertanam

**Mata kuliah Sistem Tertanam · S1 Teknik Elektro · Telkom University**
*Tenggat pengumpulan: Senin, 11 Januari 2027, pukul 08.30 WIB*

---

## 1. Tujuan

Proyek ini menguji kemampuan kalian merancang dan membangun sistem tertanam nyata yang:
- menyelesaikan satu masalah yang jelas,
- memakai RTOS dengan beberapa *task* yang bekerja sama,
- memenuhi batasan waktu yang **terbukti dengan pengukuran**, bukan hanya diklaim.

Proyek menilai CLO-2 (merancang dan mengimplementasikan *firmware*), CLO-3 (kerja tim), dan CLO-4 (peluang bisnis).

---

## 2. Tim

- Satu tim **maksimal 3 mahasiswa**.
- Tim satu orang hanya boleh untuk kasus tertentu, dengan persetujuan dosen (diputuskan per kasus). Ajukan sebelum tenggat proposal.
- Setiap anggota harus punya bagian kerja yang jelas dan bisa menjelaskan **seluruh** sistem, bukan hanya bagiannya sendiri.
- Daftar tim dan pembagian peran dikumpulkan bersama proposal.

---

## 3. Spesifikasi wajib

| No | Syarat | Definisi | Bukti yang harus ditunjukkan |
|---|---|---|---|
| 1 | **Fungsi spesifik** | Sistem menyelesaikan satu masalah nyata yang ditulis sebagai pernyataan masalah | Pernyataan masalah, 3–5 kebutuhan fungsional, dan **minimal 2 kebutuhan kinerja yang terukur** (mis. "respons ≤ 50 ms", "akurasi ≥ 80%", "baterai ≥ 8 jam") |
| 2 | **Perangkat keras nyata** | Dibangun di papan mikrokontroler, boleh di *breadboard*; tidak perlu PCB | Foto rangkaian dan demo langsung |
| 3 | **Memakai RTOS** | FreeRTOS disarankan: bawaan ESP32 Arduino core, pustaka STM32FreeRTOS untuk STM32, atau dukungan FreeRTOS di core Arduino-Pico untuk RP2040. RTOS lain (mis. Zephyr) boleh | Kode sumber |
| 4 | **Minimal 3 *task*** | Setiap *task* punya peran berbeda yang bermakna (bukan sekadar *task* kedip LED atau *delay*) | **Diagram *task***: nama, peran, prioritas, periode (jika periodik), ukuran *stack* |
| 5 | **Komunikasi antar-*task*** | Minimal satu mekanisme: *queue*, *semaphore*, *mutex*, *event group*, atau *task notification* | Ditunjukkan di diagram *task* dan kode |
| 6 | **Minimal 1 *task* dengan batasan waktu** | *Task* periodik dengan periode dan *deadline* yang dinyatakan (mis. loop kendali tiap 10 ms), **atau** respons terhadap kejadian dalam batas waktu tertentu (mis. tombol darurat → motor berhenti ≤ 20 ms) | **Hasil ukur**: periode atau waktu respons minimum, rata-rata, dan maksimum dari pengukuran minimal 30 detik (log `micros()` atau tangkapan *logic analyzer*), dibandingkan dengan *deadline*. Jelaskan juga akibatnya bila *deadline* terlewat |
| 7 | **Minimal 1 sensor** | Komponen yang mengukur besaran fisik (suhu, jarak, cahaya, gerak, suara, gambar, *encoder*, dll.) | Demo dan data pembacaan |
| 8 | **Minimal 1 aktuator** | Komponen yang menghasilkan aksi fisik: motor, servo, relay, *buzzer*, pompa, panel LED matriks, atau layar. **LED indikator tunggal dan Serial Monitor tidak dihitung** | Demo |

**Papan yang boleh dipakai:** STM32 (mis. BlackPill), ESP32 (termasuk XIAO ESP32-S3), RP2040 (mis. Raspberry Pi Pico), atau papan mikrokontroler lain yang **tidak menjalankan Linux**. Papan berbasis Linux seperti Raspberry Pi 3/4/5, Orange Pi, atau Jetson **tidak diizinkan**, karena mata kuliah ini tentang *firmware* di atas RTOS, bukan aplikasi di atas sistem operasi umum.

### Contoh bukti batasan waktu

Potongan kode berikut mengukur periode nyata sebuah *task* periodik. Hasilnya dicetak oleh *task* lain agar pengukuran tidak mengganggu *task* yang diukur.

```cpp
// Di dalam task periodik (periode target 10 ms)
volatile uint32_t periodMin = UINT32_MAX, periodMax = 0, lastUs = 0;

void controlTask(void *) {
  TickType_t lastWake = xTaskGetTickCount();
  for (;;) {
    vTaskDelayUntil(&lastWake, pdMS_TO_TICKS(10));
    uint32_t now = micros();
    if (lastUs != 0) {
      uint32_t p = now - lastUs;
      if (p < periodMin) periodMin = p;
      if (p > periodMax) periodMax = p;
    }
    lastUs = now;
    // ... pekerjaan task: baca sensor, hitung, gerakkan aktuator ...
  }
}
// Task lain (prioritas rendah) mencetak periodMin dan periodMax setiap beberapa detik.
```

---

## 4. Fitur tambahan (nilai bonus, maksimal +10)

Fitur berikut **tidak wajib**. Fitur ini hanya mendapat bonus jika terintegrasi dengan RTOS dan tidak mengganggu *task* yang memiliki batasan waktu.

| Fitur | Syarat untuk mendapat bonus | Bonus |
|---|---|---|
| **AI di perangkat** | Model (mis. dari Edge Impulse) berjalan di papan sebagai *task* tersendiri; waktu inferensi diukur dan dilaporkan | hingga +5 |
| **Kemampuan IoT** | Komunikasi jaringan (Wi-Fi, BLE, MQTT, HTTP, dll.) berjalan di *task* tersendiri dan **tidak memblokir** *task* dengan batasan waktu; tunjukkan buktinya | hingga +5 |

Fokus utama tetap pada sistem tertanam dan RTOS. Fitur tambahan yang rapi tetapi membuat *task* utama melewatkan *deadline* justru mengurangi nilai.

---

## 5. Keselamatan

- **Dilarang** menyambungkan rangkaian ke listrik PLN 220 V tanpa izin dan pendampingan dosen.
- Baterai Li-ion/Li-Po wajib memakai modul pengisi dan proteksi yang sesuai; jangan dibiarkan mengisi tanpa diawasi.
- Motor dan aktuator memakai catu daya terpisah dari USB; *ground* harus disatukan.

---

## 6. Tahapan dan tenggat

| Tahap | Tenggat | Yang dikumpulkan | Umpan balik |
|---|---|---|---|
| **1. Proposal** | **Kamis, 24 Desember 2026, 23.59** | Proposal 1 halaman (format di bagian 10) di `doc/`, dan baris tim di tabel Google Sheets | Disetujui atau diminta revisi paling lambat Senin, 28 Desember 2026 |
| **2. Cek progres** | **Sabtu, 2 Januari 2027**, daring lewat Zoom (jadwal per tim dikonfirmasi di grup WhatsApp kelas) | Demo singkat lewat Zoom: minimal 2 *task* sudah berjalan di perangkat keras, plus diagram *task* terbaru | Masukan singkat dari dosen |
| **3. Pengumpulan akhir** | **Senin, 11 Januari 2027, 08.30 WIB** | Semua luaran di bagian 7 | — |
| **4. Demo, presentasi, dan tanya jawab** | **11–16 Januari 2027** (jadwal per tim diumumkan) | Presentasi + demo langsung ±10 menit, lalu tanya jawab | Nilai akhir |

Belanja komponen secara daring bisa memakan beberapa hari, dan ada libur Natal dan Tahun Baru. **Pesan komponen segera setelah proposal disetujui.** Set motor dan panel LED dari dosen terbatas (2–3 set) dan dipinjam bergiliran.

**Keterlambatan:** setiap tahap yang terlambat dikurangi **5 poin per hari** dari nilai proyek (dari skala 100). Waktu pengumpulan dilihat dari *commit* terakhir di repositori.

---

## 7. Luaran yang dikumpulkan

Semua luaran dikumpulkan di **repositori GitHub milik tim**, mengikuti contoh di <https://github.com/rizki-ap/embedded/>:

1. Buat satu repositori GitHub untuk tim (publik, atau privat dengan mengundang dosen).
2. Tiru isi dan struktur folder repositori contoh:
   - `README.md`: judul, nama kelompok, anggota (nama dan NIM), tautan video YouTube, tautan Wokwi (opsional, jika ada simulasi).
   - `code/`: kode program utama dan pustaka yang dibutuhkan, dengan `readme.md` yang menjelaskan isinya.
   - `doc/`: laporan (.docx) dan slide presentasi.
   - `datasheet/`: *datasheet* papan, sensor, dan aktuator yang dipakai.
3. Isi data proyek di tabel Google Sheets yang ditautkan di README repositori contoh, termasuk tautan repositori tim.

### 7.1 Presentasi (PPT atau PDF, ±10–12 slide)

Gunakan templat `doc/Presentasi_NamaProyek.pptx` dari repositori contoh dan ganti nama berkasnya.

Wajib memuat:
1. Masalah, pengguna sasaran, dan kebutuhan (fungsional dan kinerja)
2. Diagram blok perangkat keras dan daftar komponen
3. Diagram *task* RTOS dan komunikasi antar-*task*
4. *Task* dengan batasan waktu: periode atau *deadline* dan **hasil ukurnya**
5. Hasil uji dibandingkan dengan kebutuhan kinerja
6. **Daftar komponen dan biaya (BOM)** serta peluang bisnis singkat: siapa yang mau membeli, perkiraan harga per unit
7. Pembagian kerja anggota, kendala, dan pengembangan lanjutan

### 7.2 Video YouTube (3–5 menit, boleh *unlisted*)

Wajib memuat:
- penjelasan masalah dan solusi singkat,
- **demo langsung semua fungsi** di perangkat keras nyata,
- bukti batasan waktu (tangkapan log atau *logic analyzer*),
- **setiap anggota tim tampil** dan menjelaskan bagiannya.

Jangan memakai musik berhak cipta, karena YouTube dapat memblokir video. Cantumkan tautan video di `README.md` dan di slide pertama presentasi.

### 7.3 Laporan (folder `doc/`)

Gunakan templat `doc/Laporan_NamaProyek.docx` dari repositori contoh dan ganti nama berkasnya, mis. `Laporan_PenyiramOtomatis.docx`. Laporan (±8–12 halaman) berisi: latar belakang dan kebutuhan, desain perangkat keras (diagram blok, daftar pin), desain RTOS (diagram *task*, alasan prioritas dan periode), hasil uji dan pengukuran waktu, BOM, pembagian kerja, dan daftar sumber (pustaka, tutorial, alat AI).

### 7.4 Kode sumber (folder `code/`)

- `code/readme.md` berisi: program utama, pustaka dan versinya, papan dan core Arduino yang dipakai, cara mengunggah, dan cara mengulang pengukuran waktu.
- Kode harus bisa dikompilasi apa adanya.

### 7.5 Penilaian sejawat

Setiap mahasiswa mengisi formulir penilaian kontribusi anggota timnya secara pribadi (formulir dibagikan dosen).

---

## 8. Rubrik penilaian

| Komponen | Bobot | Baik | Cukup | Kurang |
|---|---|---|---|---|
| Fungsi dan kebutuhan | 20 | Masalah jelas, semua kebutuhan fungsional tercapai, kebutuhan kinerja terukur dan diuji | Sebagian kebutuhan tercapai atau kinerja tidak diukur | Fungsi tidak jelas atau tidak berjalan |
| Desain RTOS | 20 | ≥ 3 *task* bermakna, komunikasi antar-*task* tepat, prioritas beralasan, diagram lengkap | *Task* ada tetapi perannya lemah atau komunikasi minim | < 3 *task* bermakna atau tanpa RTOS |
| Bukti batasan waktu | 15 | *Deadline* dinyatakan, diukur (min/rata-rata/maks), dianalisis, dan terpenuhi | Diukur tetapi tidak dianalisis, atau *deadline* tidak jelas | Hanya diklaim tanpa pengukuran |
| Integrasi perangkat keras | 15 | Sensor dan aktuator bekerja andal di demo langsung | Bekerja tetapi tidak stabil | Tidak memenuhi syarat sensor/aktuator |
| Dokumentasi (PPT, video, laporan, repositori) | 15 | Lengkap sesuai bagian 7, rapi, dan bisa diulang orang lain | Ada yang kurang | Banyak yang hilang |
| BOM dan peluang bisnis | 5 | Biaya per unit dihitung, pengguna sasaran dan alasan membeli jelas | Hanya daftar komponen | Tidak ada |
| Tanya jawab dan kerja tim | 10 | Semua anggota menjawab dengan benar tentang bagian mana pun | Sebagian anggota ragu | Tidak bisa menjelaskan sistemnya |
| **Bonus AI / IoT** | **+10** | Sesuai syarat bagian 4 | | |

**Nilai individu** dapat berbeda dari nilai tim, berdasarkan penilaian sejawat dan hasil tanya jawab.

---

## 9. Integritas akademik

- Boleh memakai pustaka, contoh kode, tutorial, dan alat AI (mis. asisten pemrograman), **asalkan sumbernya dicantumkan** di laporan dan `code/readme.md`.
- Kalian harus bisa menjelaskan setiap bagian kode yang kalian kumpulkan. Bagian yang tidak bisa dijelaskan saat tanya jawab dianggap bukan karya tim.
- Menyalin proyek tim lain atau proyek daring secara utuh tanpa pengembangan berarti tidak lulus komponen proyek.

---

## 10. Format proposal (1 halaman)

1. **Nama proyek dan anggota tim** (nama, NIM, peran)
2. **Masalah dan pengguna sasaran** (2–3 kalimat)
3. **Kebutuhan fungsional** (3–5 butir) dan **kebutuhan kinerja terukur** (≥ 2 butir)
4. **Daftar *task* rencana**: nama, peran, periodik atau berbasis kejadian, mana yang punya batasan waktu dan berapa *deadline*-nya
5. **Perangkat keras**: papan, sensor, aktuator, dan apakah perlu meminjam set dosen
6. **Tautan repositori GitHub tim** (boleh masih kosong, cukup README berisi judul dan anggota)
7. **Rencana fitur tambahan** (AI/IoT), jika ada
8. **Risiko terbesar** dan rencana cadangannya

---

## 11. Contoh ide proyek

| Ide | Sensor | Aktuator | *Task* dengan batasan waktu |
|---|---|---|---|
| Kendali kecepatan/posisi motor (lihat `panduan_studi_kasus_kendali_motor.md`) | *Encoder* | Motor DC + *driver* | Loop kendali PI tiap 10 ms |
| Penyiram tanaman otomatis | Kelembapan tanah | Pompa (lewat relay) | Pompa mati ≤ 100 ms setelah batas kelembapan atau tombol darurat |
| Papan skor / informasi berjalan | Tombol, sensor jarak | Panel LED matriks | *Refresh* panel tiap 1–2 ms tanpa kedip |
| Alarm deteksi suara/benda | Mikrofon atau kamera | *Buzzer*, servo | Inferensi + respons alarm ≤ 500 ms |
| Penghitung barang di konveyor mini | Sensor IR/ultrasonik | Servo pemilah | Servo bergerak ≤ 50 ms setelah barang terdeteksi |

Ide sendiri sangat dianjurkan, selama memenuhi spesifikasi wajib.
