# Panduan: Pertama Kali dengan STM32 BlackPill

**Mata kuliah Sistem Tertanam (ABK3HAB2) · S1 Teknik Elektro · Telkom University**
*Pekerjaan rumah minggu 1, dikumpulkan sebelum pertemuan minggu 2. Perkiraan waktu: 60–90 menit.*

> **Catatan dosen:** kode di bagian 7 sudah di-*compile* tanpa error dengan core STM32duino 3.1.0 (Generic STM32F4 series, BlackPill F411CE (HSE 25Mhz), USB CDC): 22.896 byte *flash*, 4.676 byte RAM. Belum diuji pada perangkat keras: langkah unggah dan Serial belum dicoba. Jalankan sekali di BlackPill dan laptop Windows sebelum semester (isu #18a di `revising_embedded_telu.md`). Periksa juga bagian 9: apakah template Blue Pill di Wokwi menerima sketsa STM32duino ini. Setelah itu hapus catatan ini.

---

## 1. Tujuan

Setelah mengerjakan panduan ini, kalian:
1. Sudah memasang semua perangkat lunak yang dipakai minggu 1–7.
2. Berhasil mengunggah program ke BlackPill lewat USB (mode DFU).
3. Melihat pesan dari papan di Serial Monitor.
4. Tahu cara mengatasi masalah yang paling sering muncul.

Bagian 4–6 **tidak memerlukan papan**. Kerjakan dulu meskipun papan tim belum datang.

**Yang dikumpulkan** (lihat bagian 10):
- **Bukti A (setiap mahasiswa):** tangkapan layar sketsa yang berhasil di-*compile*.
- **Bukti B (setiap tim, oleh pemegang papan):** video singkat LED berkedip + tangkapan layar Serial Monitor.

---

## 2. Yang dibutuhkan

| Barang | Keterangan |
|---|---|
| Laptop | Windows, macOS, atau Linux; koneksi internet untuk mengunduh ±1–2 GB |
| Papan | **WeAct BlackPill V3.x dengan STM32F411CEU6** (satu per tim). Lihat tulisan di chip: harus **F411**. Papan F401 juga bisa, tetapi pilihan menu berbeda (bagian 5) |
| Kabel | USB-C **yang bisa untuk data**, bukan kabel khusus *charger*. Bila ragu, coba dulu kabel itu untuk memindahkan file dari HP |
| Tidak perlu | ST-Link, *debugger*, *breadboard* (untuk panduan ini) |

Anggota tim yang belum memegang papan: kerjakan bagian 4–6, lalu bagian 9 (Wokwi).

---

## 3. Kenali papan

| Bagian | Fungsi | Catatan |
|---|---|---|
| Chip STM32F411CEU6 | ARM Cortex-M4F, maks. 100 MHz, 512 KB *flash*, 128 KB SRAM | Dibahas di minggu 2 |
| Tombol **BOOT0** | Dipegang saat reset → chip menjalankan *bootloader* bawaan ST (mode DFU) | Dipakai untuk mengunggah |
| Tombol **NRST** | Reset | |
| Tombol **KEY** | Tombol pengguna di pin **PA0**, aktif LOW | Dipakai di langkah 4 |
| LED biru | LED pengguna di pin **PC13**, **aktif LOW** (`LOW` = menyala) | |
| Port USB-C | Daya, unggah (DFU), dan Serial (USB CDC) | Tidak ada chip USB-serial terpisah |

---

## 4. Instalasi perangkat lunak (tanpa papan)

### 4.1 Arduino IDE

Pasang **Arduino IDE 2.x** dari arduino.cc. Bila sudah ada dari semester lalu, cukup perbarui.

### 4.2 Core STM32duino

1. Buka **File → Preferences**. Pada kolom **Additional boards manager URLs**, tambahkan:
   ```
   https://github.com/stm32duino/BoardManagerFiles/raw/main/package_stmicroelectronics_index.json
   ```
   Bila sudah ada URL lain (mis. ESP32), pisahkan dengan koma atau baris baru.
2. Buka **Tools → Board → Boards Manager**, cari **STM32 MCU based boards** (dari STMicroelectronics), lalu **Install**. Unduhannya besar; tunggu sampai selesai.

### 4.3 STM32CubeProgrammer

Arduino IDE memakai program ini untuk mengunggah lewat DFU, tetapi **tidak memasangnya otomatis**.

1. Unduh **STM32CubeProgrammer** dari st.com (perlu akun myST gratis atau alamat email).
2. Pasang dengan lokasi bawaan. Bila lokasinya diubah, folder `bin` program ini harus ditambahkan ke variabel `PATH`.
3. **Windows:** penginstalnya juga memasang *driver* DFU. Biarkan opsi *driver* tercentang.
4. **Linux:** pasang `dfu-util`, lalu cek dengan `dfu-util -l` sebagai root. Bila papan hanya terdeteksi sebagai root, tambahkan aturan udev (contoh `45-maple.rules` di wiki stm32duino) lalu jalankan `sudo udevadm control --reload-rules`.

---

## 5. Pengaturan menu Tools

| Menu | Pilihan |
|---|---|
| Board | **STM32 MCU based boards → Generic STM32F4 series** |
| Board part number | **BlackPill F411CE (HSE 25Mhz)**. Kristal di papan WeAct V3.x bertulisan **25.000**; bila bertulisan **8.000**, pilih **BlackPill F411CE (HSE 8Mhz)**. Papan F401: **BlackPill F401CC** atau **F401CE** sesuai tulisan chip |
| Upload method | **STM32CubeProgrammer (DFU)** |
| USB support (if available) | **CDC (generic 'Serial' supersede U(S)ART)**: tanpa ini Serial Monitor tidak akan menampilkan apa pun |
| U(S)ART support | Biarkan bawaan |
| Port | Kosongkan dulu; dipilih di langkah 3 |

---

## 6. Langkah 1: *compile* tanpa papan (Bukti A)

1. Buat sketsa baru, salin kode di bagian 7.
2. Klik **Verify** (tanda centang). Jangan klik Upload.
3. Bila berhasil, bagian bawah menampilkan ukuran program (*Sketch uses … bytes of program storage*).
4. **Ambil tangkapan layar** yang memperlihatkan pesan itu dan menu Tools (Board part number). Ini **Bukti A**.

Bila gagal, lihat bagian 8 (baris "Error saat compile").

---

## 7. Kode contoh

Program ini: LED berkedip tanpa `delay()`, tombol KEY mengubah kecepatan kedip, dan papan memperkenalkan diri di Serial Monitor.

```cpp
// Panduan "Pertama kali dengan STM32" - BlackPill F411CE, core STM32duino
const uint32_t LED_PIN = PC13;   // LED biru, aktif LOW
const uint32_t KEY_PIN = PA0;    // tombol KEY ke GND, aktif LOW

uint32_t periodeMs = 500;        // setengah periode kedip
uint32_t tKedip = 0;
bool ledNyala = false;
bool keyLama = HIGH;
uint32_t tTombol = 0;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(KEY_PIN, INPUT_PULLUP);

  Serial.begin(115200);
  uint32_t t0 = millis();
  while (!Serial && millis() - t0 < 3000) { }   // tunggu port USB maks. 3 s, jangan selamanya

  Serial.println("Halo dari BlackPill!");
  Serial.print("Clock CPU (SystemCoreClock): ");
  Serial.print(SystemCoreClock / 1000000);
  Serial.println(" MHz");

  // ID unik 96-bit yang ditanam pabrik, dibaca dari alamat memori UID_BASE
  const uint32_t *uid = (const uint32_t *)UID_BASE;
  Serial.print("ID unik chip: ");
  Serial.print(uid[2], HEX); Serial.print('-');
  Serial.print(uid[1], HEX); Serial.print('-');
  Serial.println(uid[0], HEX);
  Serial.println("Tekan tombol KEY untuk mengubah kecepatan kedip.");
}

void loop() {
  uint32_t now = millis();

  // 1) Kedip tanpa delay(): loop tetap bebas mengerjakan hal lain
  if (now - tKedip >= periodeMs) {
    tKedip = now;
    ledNyala = !ledNyala;
    digitalWrite(LED_PIN, ledNyala ? LOW : HIGH);   // aktif LOW
  }

  // 2) Tombol dengan debouncing sederhana (abaikan perubahan < 50 ms)
  bool key = digitalRead(KEY_PIN);
  if (key != keyLama && now - tTombol > 50) {
    tTombol = now;
    keyLama = key;
    if (key == LOW) {                               // baru ditekan
      periodeMs = (periodeMs == 500) ? 100 : 500;
      Serial.print(now);
      Serial.print(" ms: periode kedip sekarang ");
      Serial.print(periodeMs);
      Serial.println(" ms");
    }
  }
}
```

Perhatikan dua hal yang akan dibahas di kelas:
- `while (!Serial && millis() - t0 < 3000)`: menunggu **dengan batas waktu**. Bila ditulis `while (!Serial);`, papan akan berhenti selamanya ketika tidak tersambung ke laptop (mis. diberi daya dari *power bank*). Aturan ini muncul lagi di minggu 15: *jangan pernah menunggu selamanya*.
- `UID_BASE` adalah alamat di peta memori chip. Minggu 2 membahas peta memori ini.

---

## 7a. Langkah 2: masuk mode DFU dan unggah (perlu papan)

1. Sambungkan papan ke laptop dengan kabel USB-C data.
2. Masuk mode DFU:
   1. **Tahan** tombol **BOOT0**.
   2. **Tekan dan lepas** tombol **NRST** (BOOT0 masih ditahan).
   3. **Lepas** BOOT0.
   - Bila gagal berulang kali: cabut kabel, **tahan BOOT0 sambil mencolokkan kabel**, lalu lepas BOOT0.
3. Cek bahwa laptop melihat papan dalam mode DFU:
   - **Windows:** Device Manager menampilkan **STM32 BOOTLOADER** (biasanya di *Universal Serial Bus devices*).
   - **Linux:** `dfu-util -l` menampilkan perangkat dengan ID `0483:df11`.
   - **macOS:** *System Information → USB* menampilkan perangkat **DFU in FS Mode**.
4. Klik **Upload** di Arduino IDE. Jendela *output* menampilkan log STM32CubeProgrammer; tunggu sampai melaporkan unduhan selesai tanpa error.
5. LED mulai berkedip. Bila tidak, tekan **NRST** sekali.

---

## 7b. Langkah 3: Serial Monitor (Bukti B)

1. **Cabut lalu colokkan lagi** kabel USB. Setelah unggah lewat DFU, port Serial sering baru muncul setelah dicolok ulang.
2. Pilih **Tools → Port**: pilih port baru yang muncul (Windows: `COMx`; Linux: `/dev/ttyACM0`; macOS: `/dev/cu.usbmodem…`).
3. Buka **Serial Monitor**, atur 115200 baud.
4. Tekan **NRST** agar pesan pembuka tercetak ulang. Tekan **KEY** beberapa kali.
5. **Bukti B:**
   - tangkapan layar Serial Monitor yang memperlihatkan **clock CPU**, **ID unik chip**, dan beberapa baris "periode kedip sekarang …";
   - video ≤ 30 detik: LED berkedip, tombol KEY ditekan, kedipan berubah cepat/lambat.

Catat angka clock CPU yang muncul. Apakah sama dengan "maks. 100 MHz" di bagian 3? Kita bahas alasannya di minggu 2.

---

## 7c. Langkah 4 (pilihan): sedikit eksplorasi

Tidak dinilai, tetapi membantu minggu 2–3:
1. Ubah `periodeMs` menjadi 1 ms. Apakah mata masih melihat kedipan?
2. Hapus batas waktu 3 s pada `while (!Serial …)`, unggah, lalu beri daya dari *charger* HP (tanpa laptop). Apa yang terjadi? Kembalikan seperti semula.
3. Ubah ukuran program (tambahkan banyak `Serial.println`) dan lihat perubahan angka *program storage* saat *compile*.

---

## 8. Mengatasi masalah

| Gejala | Kemungkinan penyebab | Coba ini |
|---|---|---|
| Error saat *compile*: board tidak dikenal / `UID_BASE` tidak dikenal | Board atau Board part number salah | Ulangi bagian 5; pastikan **Generic STM32F4 series** dan **BlackPill F411CE (HSE 25Mhz)** |
| Error saat *compile*: paket tidak ditemukan | Instalasi core belum selesai | Buka Boards Manager, pastikan **STM32 MCU based boards** terpasang; mulai ulang Arduino IDE |
| Upload gagal: STM32CubeProgrammer tidak ditemukan (`STM32_Programmer_CLI` …) | Belum terpasang, atau dipasang di lokasi lain | Pasang (bagian 4.3); bila lokasinya diubah, tambahkan folder `bin`-nya ke `PATH`; mulai ulang Arduino IDE |
| Upload gagal: tidak ada perangkat DFU | Belum masuk mode DFU | Ulangi urutan BOOT0–NRST; coba **tahan BOOT0 sambil mencolokkan kabel**; coba beberapa kali |
| Laptop sama sekali tidak bereaksi saat papan dicolok | **Kabel khusus *charger*** | Ganti kabel; coba port USB lain (hindari *hub* tanpa daya) |
| Windows: **STM32 BOOTLOADER** bertanda kuning di Device Manager | *Driver* DFU belum terpasang | Pasang ulang STM32CubeProgrammer dengan opsi *driver* tercentang |
| Linux: `dfu-util -l` hanya berhasil sebagai root | Aturan udev belum ada | Bagian 4.3 langkah 4 |
| Upload terhapus tetapi gagal menulis (mis. *write failed at address 0x08000000*) | Koneksi USB tidak stabil, atau papan terpasang ke rangkaian | Lepas papan dari *breadboard*/rangkaian, colok ulang, ganti port/kabel, coba lagi. Bila tetap gagal, laporkan ke dosen dengan log lengkap |
| Upload berhasil, LED tidak berkedip | Program belum berjalan | Tekan NRST; pastikan BOOT0 tidak tertahan |
| Program berjalan tetapi USB/Serial tidak muncul, atau waktu kedip salah | Pilihan kristal (HSE 25 MHz vs 8 MHz) tidak sesuai papan | Lihat tulisan kristal di papan, pilih Board part number yang sesuai, unggah ulang lewat DFU |
| LED terbalik (menyala saat seharusnya mati) | LED aktif LOW | Normal; lihat `digitalWrite(LED_PIN, ledNyala ? LOW : HIGH)` |
| Tidak ada port di Tools → Port | USB support belum CDC, atau port belum muncul setelah DFU | Pilih **CDC (generic 'Serial' supersede U(S)ART)** lalu unggah ulang; cabut-colok kabel |
| Serial Monitor kosong | Port salah, atau pesan pembuka terlewat | Pilih port yang benar; tekan NRST setelah Serial Monitor dibuka |
| Papan ternyata F401, bukan F411 | Penjual mengirim varian lain | Pilih **BlackPill F401CC/F401CE** sesuai tulisan chip; laporkan ke dosen (beberapa contoh minggu berikutnya memakai F411) |

Bila semua sudah dicoba, kirim ke grup kelas: sistem operasi, versi Arduino IDE, versi core STM32, log lengkap dari jendela *output*, dan foto papan.

---

## 9. Belum memegang papan: Wokwi

Wokwi (wokwi.com) **tidak menyimulasikan STM32F411 (BlackPill)**. STM32 yang tersedia di Wokwi adalah STM32F103C8 (Blue Pill), STM32C031, dan STM32L031; selain itu ada Arduino Uno (ATmega328P).

Untuk berlatih sambil menunggu papan:
1. Buat proyek baru dengan **Blue Pill** (atau Arduino Uno bila Blue Pill tidak tersedia untuk Arduino).
2. LED di Blue Pill juga ada di **PC13**. Blue Pill tidak punya tombol KEY: tambahkan komponen *pushbutton* dari PA0 ke GND.
3. Kode di bagian 7 seharusnya tetap bisa dijalankan; angka clock dan ID unik akan berbeda karena chipnya berbeda.

Ingat batasnya: Blue Pill memakai Cortex-M3 tanpa FPU dengan periferal dan peta register yang berbeda. Wokwi cukup untuk berlatih logika, **bukan** pengganti papan untuk tugas berlabel "wajib perangkat keras". Proyek Wokwi gratis bersifat publik, jadi jangan simpan pekerjaan yang dinilai di sana tanpa izin dosen.

---

## 10. Yang dikumpulkan

Kumpulkan sebelum pertemuan minggu 2 sesuai cara pengumpulan yang diumumkan dosen.

| Bukti | Siapa | Isi |
|---|---|---|
| A | Setiap mahasiswa | Tangkapan layar *compile* berhasil (bagian 6) |
| B | Setiap tim (pemegang papan) | Tangkapan layar Serial Monitor (clock CPU, ID unik chip, baris "periode kedip…") + video ≤ 30 detik (bagian 7b) |
| Catatan | Setiap mahasiswa | Sistem operasi; versi Arduino IDE, core STM32, dan STM32CubeProgrammer; masalah yang ditemui dan cara mengatasinya (boleh "tidak ada") |

Catatan masalah kalian membantu dosen memperbaiki panduan ini untuk angkatan berikutnya.

---

## Sumber

- stm32duino, *Getting Started* dan *Upload methods* (wiki Arduino_Core_STM32 di GitHub): URL Boards Manager, paket **STM32 MCU based boards**, STM32CubeProgrammer wajib dipasang manual, DFU memakai pin BOOT, tips Linux/udev.
- Panduan komunitas BlackPill F411CE (stm32duino.com, mischianti.org): pilihan menu **Generic STM32F4 series → BlackPill F411CE**, **STM32CubeProgrammer (DFU)**, **USB support: CDC**.
- WeAct Studio, dokumentasi MiniSTM32F4x1 (BlackPill): LED PC13 aktif LOW, tombol KEY PA0.
- Wokwi, *Supported hardware* (docs.wokwi.com, diperiksa 29 Desember 2026).
