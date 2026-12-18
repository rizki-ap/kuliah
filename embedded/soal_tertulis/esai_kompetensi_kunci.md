# Panduan Penguji: Ujian Lisan Sistem Tertanam (Set 2)

**Hanya untuk dosen. Jangan dibagikan kepada mahasiswa.**

## Cara menjalankan ujian

- **Waktu:** sekitar 2 menit per soal. Hentikan mahasiswa pada menit ke-3.
- **Pemilihan soal:** 50 soal terlalu banyak untuk satu mahasiswa. Ambil sekitar **8 soal per mahasiswa** (±15–20 menit):
  - 2 dari Bagian A,
  - 2 dari Bagian B,
  - 2 dari Bagian C,
  - 2 dari Bagian D.
  - Gunakan soal yang berbeda untuk mahasiswa dari tim yang sama.
- **Kertas coretan:** boleh untuk Bagian C. Semua angka dipilih agar bisa dihitung tangan dalam kurang dari satu menit.
- **Pertanyaan lanjutan:** setiap jawaban di bawah punya satu pertanyaan lanjutan. Tanyakan hanya bila inti dijawab benar dan waktu masih ada; pertanyaan ini membedakan skor 2 dan 3.

**Skor per soal (0–3):**

| Skor | Arti |
|---|---|
| 0 | Tidak menjawab, atau salah secara mendasar |
| 1 | Sebagian benar, atau perlu banyak dipancing |
| 2 | Semua poin inti benar |
| 3 | Poin inti benar **dan** menjawab pertanyaan lanjutan dengan baik |

Dengan 8 soal, skor maksimum 24. Skalakan ke 100.

---

## Bagian A: Istilah

**1. Firmware, software, HAL.**
- **Inti:**
  - *firmware*: program di memori non-volatil perangkat yang langsung mengendalikan perangkat keras, mis. sketch di flash STM32;
  - *software* aplikasi: berjalan di atas OS, mis. Arduino IDE;
  - HAL: lapisan yang menyembunyikan register di balik fungsi umum, mis. core STM32duino menerjemahkan `digitalWrite()`.
- **Lanjutan:** "Apa keuntungan HAL, dan apa kerugiannya?" (kode lebih portabel; sedikit lebih lambat dan menyembunyikan fitur khusus chip)

**2. PLL.**
- **Inti:** PLL mengalikan frekuensi kristal yang rendah dan stabil (mis. 25 MHz) menjadi frekuensi tinggi (mis. 100 MHz). Kristal frekuensi tinggi mahal dan boros daya, dan satu kristal bisa menghasilkan banyak frekuensi.
- **Lanjutan:** "Selain CPU, periferal apa yang butuh frekuensi tepat?" (USB 48 MHz, UART, I²S audio)

**3. Bit masking.**
- **Inti:** *set* `REG |= (1u << 5)`, *clear* `REG &= ~(1u << 5)`, *toggle* `REG ^= (1u << 5)`.
- **Lanjutan:** "Bagaimana membaca apakah bit 5 bernilai 1?" (`if (REG & (1u << 5))`)

**4. Open-drain I²C.**
- **Inti:** banyak perangkat berbagi jalur yang sama. *Open-drain* hanya menarik ke *ground*, sehingga tidak terjadi hubung singkat bila dua perangkat berbeda level. *Pull-up* memberi level tinggi. Ini juga memungkinkan *clock stretching* dan arbitrase.
- **Lanjutan:** "Apa akibatnya bila *pull-up* terlalu besar nilainya?" (tepi naik lambat, sehingga gagal pada kecepatan tinggi)

**5. Race condition.**
- **Inti:** hasil program bergantung pada urutan waktu akses bersama. Contoh: dua *task* melakukan `count++` tanpa proteksi sehingga ada tambahan yang hilang. Cegah dengan *mutex*, *critical section*, atau mengirim data lewat *queue*.
- **Lanjutan:** "Apa itu *deadlock*?" (dua *task* saling menunggu sumber daya yang dipegang yang lain)

**6. Task notification.**
- **Inti:** dipakai bila penerimanya satu *task* yang sudah diketahui, misalnya ISR membangunkan satu *task* pemroses. Lebih cepat dan hemat RAM daripada *semaphore*. *Queue* tetap dipakai bila perlu mengirim data atau penerimanya bisa lebih dari satu.
- **Lanjutan:** "Apa keterbatasan *task notification*?" (hanya satu penerima dan hanya satu nilai 32-bit)

**7. WCET.**
- **Inti:** WCET adalah waktu eksekusi terlama yang mungkin. Jaminan *real-time* harus berlaku pada kasus terburuk; rata-rata bisa terpenuhi padahal sesekali terlambat, dan itu tidak boleh pada sistem *hard real-time*.
- **Lanjutan:** "Bagaimana mengukur WCET secara praktis?" (ukur berulang dengan GPIO + *logic analyzer* atau `micros()` pada kondisi beban terberat, lalu tambahkan margin)

**8. Fixed-point.**
- **Inti:** tanpa FPU, operasi *float* diemulasi perangkat lunak dan lambat. *Fixed-point* menyimpan pecahan sebagai *integer* dengan skala tetap, sehingga cepat dan deterministik.
- **Lanjutan:** "Apa risikonya?" (*overflow* dan rentang/presisi terbatas, jadi harus memilih skala dengan cermat)

**9. Light sleep vs deep sleep.**
- **Inti:**
  - *light sleep*: CPU berhenti, RAM dan status tetap, bangun cepat;
  - *deep sleep*: hampir semua mati kecuali RTC; SRAM utama dan status CPU hilang, dan program mulai lagi dari `setup()`. Hanya memori RTC (`RTC_DATA_ATTR`) yang tersimpan.
- **Lanjutan:** "Sebutkan dua sumber bangun." (timer RTC, pin GPIO, sentuhan)

**10. Overfitting.**
- **Inti:** model menghafal data latih sehingga akurasi latih tinggi tetapi akurasi data baru rendah. Dataset *validation* yang tidak dipakai untuk melatih menunjukkan celah ini: akurasi latih naik, akurasi *validation* turun.
- **Lanjutan:** "Sebutkan satu cara mengurangi *overfitting*." (data lebih banyak atau augmentasi, model lebih kecil, *dropout*, *early stopping*)

---

## Bagian B: Konsep dasar

**11. Reset sampai `setup()`.**
- **Inti:**
  1. CPU membaca *vector table* (nilai awal *stack pointer* dan alamat *reset handler*).
  2. Kode *startup* menyalin `.data` dari flash ke SRAM dan mengisi nol `.bss`.
  3. *Clock* diatur (PLL).
  4. `main()` dari core Arduino memanggil `setup()` lalu `loop()`.
- **Lanjutan:** "Di ESP32, `loop()` berjalan di mana?" (sebagai *task* FreeRTOS di inti 1)

**12. Fragmentasi heap.**
- **Inti:** alokasi dan pelepasan berulang membuat *heap* terfragmentasi. Memori bebas masih banyak, tetapi tidak ada blok berurutan yang cukup besar, sehingga alokasi gagal setelah berjam-jam dan terjadi *crash* acak. Solusi: alokasi statis atau *buffer* tetap.
- **Lanjutan:** "Bagaimana memantaunya saat berjalan?" (cetak memori bebas minimum, mis. `esp_get_minimum_free_heap_size()`)

**13. Nested interrupt.**
- **Inti:** ISR rendah disela, ISR tinggi dijalankan dulu, lalu ISR rendah dilanjutkan. Bila prioritasnya sama atau lebih rendah, interupsi baru menunggu sampai ISR yang berjalan selesai.
- **Lanjutan:** "Apa yang terjadi bila dua interupsi datang bersamaan?" (yang prioritasnya lebih tinggi dilayani dulu)

**14. millis() vs timer.**
- **Inti:** resolusi `millis()` 1 ms, dan pengecekannya bergantung pada kecepatan `loop()`. Pekerjaan yang lama membuat sampel terlambat (*jitter*). Alternatif: interupsi timer perangkat keras, ADC dipicu timer + DMA, atau *task* `vTaskDelayUntil` berprioritas tinggi.
- **Lanjutan:** "Mana yang *jitter*-nya paling kecil?" (timer perangkat keras + DMA)

**15. Aliasing.**
- **Inti:** sinyal di atas fs/2 terlipat dan muncul sebagai frekuensi rendah palsu yang tidak bisa dibedakan dari sinyal asli. Filter *low-pass* analog harus membuangnya sebelum disampling, karena *alias* tidak bisa dihapus setelahnya.
- **Lanjutan:** "Getaran 900 Hz disampling 1 kHz akan tampak sebagai berapa Hz?" (100 Hz)

**16. Motor dan dioda flyback.**
- **Inti:** arus GPIO hanya puluhan mA dan tegangannya 3,3 V, sedangkan motor butuh arus besar. Saat dimatikan, beban induktif menimbulkan tegangan balik yang merusak pin. Gunakan transistor/MOSFET atau H-bridge. Dioda *flyback* menyalurkan arus induktor dan memotong lonjakan tegangan.
- **Lanjutan:** "Kapan perlu H-bridge, bukan satu MOSFET?" (bila arah putaran motor harus bisa dibalik)

**17. Sensor 5 V ke ESP32.**
- **Inti:** ESP32 tidak toleran 5 V, sehingga pin bisa rusak. Solusi: pembagi tegangan untuk sinyal satu arah, *level shifter* dua arah (mis. untuk I²C), atau sensor versi 3,3 V.
- **Lanjutan:** "Bagaimana dengan STM32?" (sebagian pin bertanda FT toleran 5 V; cek *datasheet*)

**18. Status task.**
- **Inti:** *Running*, *Ready*, *Blocked*, *Suspended*. *Task* yang tidak pernah *blocked* membuat *task* berprioritas lebih rendah, termasuk *idle task*, tidak pernah jalan (*starvation*). Di ESP32 ini juga memicu *task watchdog*.
- **Lanjutan:** "Apa tugas *idle task*?" (membersihkan *task* yang dihapus, mode hemat daya)

**19. Stack overflow.**
- **Inti:** gejalanya *crash* atau *reset* acak, variabel berubah sendiri, dan *HardFault*/Guru Meditation. Deteksi dengan `configCHECK_FOR_STACK_OVERFLOW` + *hook*, atau dengan `uxTaskGetStackHighWaterMark()`.
- **Lanjutan:** "Apa yang biasanya membuat *stack* cepat habis?" (*array* lokal besar, `printf`/`String`, rekursi)

**20. Core affinity.**
- **Inti:** Wi-Fi berjalan di inti 0 dengan aktivitas yang meledak-ledak dan prioritas tinggi. *Task* kritis yang dikunci di inti 1 dengan `xTaskCreatePinnedToCore` tidak disela Wi-Fi, sehingga *jitter* kecil.
- **Lanjutan:** "Bagaimana membuktikannya?" (ukur *jitter* periode dengan Wi-Fi sibuk, sebelum dan sesudah)

**21. Pemilihan Ts.**
- **Inti:**
  - Ts terlalu besar: reaksi lambat, keterlambatan fase, berisiko berosilasi atau tidak stabil;
  - Ts terlalu kecil: beban CPU tinggi, ukuran kecepatan dari *encoder* kasar dan berisik.
  - Aturan praktis: Ts sekitar 1/10–1/20 konstanta waktu sistem.
- **Lanjutan:** "Suku PID mana yang paling sensitif terhadap *noise*?" (D)

**22. Scanning LED.**
- **Inti:** hanya satu atau dua baris menyala bergantian dengan cepat. Mata melihat semua menyala karena *persistence of vision*, asal seluruh panel diperbarui ≥ 100 kali per detik. *Ghosting* terjadi bila alamat atau data diganti saat LED masih menyala. Cegah dengan mematikan OE dulu.
- **Lanjutan:** "Apa keuntungan *scanning*?" (jumlah pin dan arus puncak jauh lebih kecil)

**23. Transfer learning.**
- **Inti:** fitur umum yang dipelajari model dari dataset besar (mis. MobileNet dari ImageNet) dipakai ulang; hanya lapisan akhir yang dilatih dengan data kita. Ratusan sampel sudah cukup dan pelatihan cepat.
- **Lanjutan:** "Apa pengaruh α kecil pada MobileNet?" (model lebih kecil dan cepat, akurasi turun)

**24. Klasifikasi vs FOMO.**
- **Inti:**
  - klasifikasi: satu label untuk seluruh gambar, mis. menyortir satu buah per foto;
  - FOMO: lokasi pusat banyak objek di grid kasar, mis. menghitung jeruk atau serangga.
- **Lanjutan:** "Apa yang tidak diberikan FOMO dibanding YOLO?" (ukuran objek / *bounding box*)

**25. State machine vs flowchart.**
- **Inti:** *state machine* cocok bila perilaku bergantung pada status dan kejadian (mode operasi, tombol, protokol, lampu lalu lintas). *Flowchart* cocok untuk urutan langkah satu algoritma atau satu fungsi.
- **Lanjutan:** "Untuk apa DFD?" (aliran data antar-modul, lalu menurunkan *queue* antar-*task*)

---

## Bagian C: Analisis numerik

**26.**
- **Inti:** 25 / 25 × 200 / 2 = **100 MHz**.
- **Lanjutan:** "APB1 maksimum 50 MHz. *Prescaler*-nya berapa?" (2)

**27.**
- **Inti:** 100 MHz / 100 = 1 MHz. ARR + 1 = 1000, jadi **ARR = 999**.
- **Lanjutan:** "Bila PSC = 9999 dan ARR = 9999?" (1 Hz)

**28.**
- **Inti:** 20 ms / 1 µs = 20,000, jadi **ARR = 19,999**. **CCR = 1500**.
- **Lanjutan:** "Berapa resolusi sudut per *tick*?" (180° / 1000 = 0,18°)

**29.**
- **Inti:** rasio 3,3 / 13,2 = 1/4. R2 / (R1 + R2) = 1/4, jadi **R1 = 30 kΩ**.
- **Lanjutan:** "Berapa arus yang ditarik dari baterai?" (12 / 40 kΩ = 0,3 mA, besar untuk perangkat yang tidur; pakai resistor lebih besar atau MOSFET pemutus)

**30.**
- **Inti:** fs minimum **> 800 Hz**. Resolusi = 2048 / 2048 = **1 Hz**.
- **Lanjutan:** "Mengapa dalam praktik fs dipilih jauh di atas 800 Hz?" (filter *anti-aliasing* tidak ideal)

**31.**
- **Inti:** (3,3 − 2,0) / 0,01 = **130 Ω**.
- **Lanjutan:** "Bila dipakai resistor 150 Ω, berapa arusnya?" (≈ 8,7 mA)

**32.**
- **Inti:** L298N: 3 V × 1,5 A = **4,5 W**. MOSFET: 1,5² × 0,05 ≈ **0,11 W**.
- **Lanjutan:** "Berapa tegangan yang sampai ke motor 12 V dengan L298N?" (≈ 9 V)

**33.**
- **Inti:** 1000 × 3 µs = 3 ms per detik = **0,3%**. Pada 10 kHz: **3%**.
- **Lanjutan:** "Mengapa tidak menaikkan tick untuk timing presisi?" (lebih baik pakai timer perangkat keras; tick tinggi boros CPU dan daya)

**34.**
- **Inti:** 100 × 3,5 = **350 item**, ditambah margin.
- **Lanjutan:** "Bagaimana mengurangi RAM-nya?" (rata-ratakan data sebelum masuk *queue*, item lebih kecil, kirim per *batch*)

**35.**
- **Inti:** ESP32: **2048 byte**. STM32FreeRTOS: dalam *word*, jadi **8192 byte**.
- **Lanjutan:** "Bagaimana menentukan ukuran yang tepat?" (ukur *high water mark*, lalu tambahkan margin)

**36.**
- **Inti:**
  - U = 0,4 + 0,57 ≈ **0,97**;
  - EDF: U ≤ 1, jadi **schedulable**;
  - RMS: dalam 7 ms, τ2 disela τ1 dua kali, sehingga waktu respons 4 + 2 + 2 = **8 ms > 7 ms**, jadi **gagal**.
- **Lanjutan:** "Mengapa FreeRTOS tetap memakai prioritas tetap?" (sederhana dan bisa diprediksi, dan perilaku saat beban berlebih lebih terkendali)

**37.**
- **Inti:** tanpa *priority inheritance*: 2 + 3 + 6 = **11 ms**, *deadline* terlewat. Dengan *priority inheritance*: 2 + 3 = **5 ms**, memenuhi.
- **Lanjutan:** "Objek FreeRTOS apa yang punya *priority inheritance*?" (*mutex*, bukan *binary semaphore*)

**38.**
- **Inti:** skala ≈ 2 / 127 ≈ **0,016**. Memori **4× lebih kecil**.
- **Lanjutan:** "Bobot 0,5 menjadi bilangan bulat berapa?" (≈ 32)

**39.**
- **Inti:** *recall* = 45 / 50 = **90%**. *Precision* = 45 / 55 ≈ **82%**.
- **Lanjutan:** "Untuk alarm keamanan, mana yang lebih penting?" (*recall*, agar kejadian tidak terlewat; tetapi *precision* yang rendah membuat alarm diabaikan)

**40.**
- **Inti:** 50 × 200 / 10 = **1000 byte/s** (8 kbit/s).
- **Lanjutan:** "Berapa per bulan?" (≈ 2,6 GB; dengan *edge AI* yang hanya mengirim anomali jauh lebih kecil)

---

## Bagian D: Desain solusi

Untuk soal desain, beri skor 2 bila keputusan intinya masuk akal dan beralasan, dan 3 bila pertanyaan lanjutan juga dijawab baik.

**41. Lampu lalu lintas.**
- **Inti:**
  - hanya satu fungsi yang boleh menulis lampu, berdasarkan status;
  - tabel keluaran per status tidak pernah berisi dua hijau;
  - ada fase SEMUA_MERAH di setiap pergantian;
  - pemeriksaan sebelum menulis, dan bila gagal masuk mode kuning berkedip.
- **Lanjutan:** "Bagaimana dengan perlindungan perangkat keras?" (*interlock* logika atau relay)

**42. Robot penyeimbang.**
- **Inti:**
  - loop kendali sekitar **5 ms (200 Hz)**, *task* prioritas tertinggi;
  - *complementary filter*: sudut = 0,98 × (sudut + gyro·dt) + 0,02 × sudut_akselerometer (atau Kalman);
  - giroskop akurat jangka pendek tetapi *drift*, akselerometer stabil jangka panjang tetapi berisik.
- **Lanjutan:** "Apa yang terjadi saat robot jatuh?" (motor dimatikan bila sudut > ±45°, dan integrator di-*reset*)

**43. Kunci pintu pintar.**
- **Inti:**
  - *fail-safe* (terbuka saat padam) untuk pintu evakuasi;
  - *fail-secure* (tetap terkunci) untuk gudang atau ruang berharga;
  - proteksi PIN: batasi percobaan, mis. kunci 5 menit setelah 5 kali salah.
- **Lanjutan:** "Bagaimana menyimpan PIN dengan aman?" (sebagai *hash*, bukan teks biasa)

**44. Monitoring suhu industri.**
- **Inti:**
  - Modbus RS-485 cocok: jarak sampai ±1200 m, sederhana, banyak sensor industri siap pakai. CAN juga diterima bila alasannya baik;
  - sensor rusak: *timeout* dan *retry*, gagal 3 kali berturut-turut, nilai di luar rentang, atau nilai tidak berubah lama → tandai FAULT.
- **Lanjutan:** "Apa yang dibutuhkan di ujung kabel RS-485?" (resistor terminasi 120 Ω di kedua ujung)

**45. Pendeteksi jatuh.**
- **Inti (dua atau lebih):**
  - konfirmasi tidak ada gerakan beberapa detik setelah benturan;
  - ambang kepercayaan model;
  - tombol batal 10–30 detik sebelum notifikasi;
  - dataset berisi aktivitas mirip jatuh (duduk cepat, berbaring).
- **Lanjutan:** "Bagaimana menghemat baterai?" (IMU dengan *wake-on-motion*, MCU tidur, BLE hanya saat alarm)

**46. DMA dan double buffering.**
- **Inti:** satu sampel setiap 62,5 µs tidak bisa diambil akurat oleh *task* biasa. Dengan DMA, perangkat keras mengisi *buffer* A dengan *clock* tepat. Saat penuh, DMA pindah ke B dan *task* memproses A. Tidak ada sampel hilang, dan CPU punya satu periode *buffer* untuk memproses.
- **Lanjutan:** "Apa syaratnya?" (waktu proses per *buffer* harus lebih kecil dari durasi *buffer*)

**47. Kerja tim firmware.**
- **Inti:**
  - lapisan *driver* / *service* / aplikasi, dengan antarmuka jelas per modul;
  - satu orang per modul;
  - Git: *branch* per fitur, *pull request* dan *review*, `main` selalu bisa dikompilasi.
- **Lanjutan:** "Bagaimana menguji tanpa perangkat keras?" (Wokwi, model *plant* tersimulasi, *mock driver*)

**48. Guru Meditation.**
- **Inti (tiga langkah):**
  1. catat *reset reason* dan *backtrace*, lalu terjemahkan ke baris kode dengan *exception decoder*;
  2. pantau *stack high water mark* tiap *task* dan memori bebas minimum;
  3. tambahkan log/GPIO, lalu matikan modul satu per satu untuk mempersempit penyebab.
- **Lanjutan:** "Sebutkan dua penyebab yang sering ditemukan." (*stack* kecil, fragmentasi *heap*, *pointer* invalid, *brownout* saat Wi-Fi menyala)

**49. Baterai node.**
- **Inti:** 2 mA × 72 jam = **144 mAh**. Dengan margin (DoD 80%, penuaan), sekitar **180 mAh atau lebih**; pilih mis. ≥ 500 mAh.
- **Lanjutan:** "Apa komponen pengisian yang dibutuhkan?" (pengisi Li-ion untuk panel surya, mis. CN3791 atau TP4056 dengan dioda, proteksi baterai, regulator arus diam rendah)

**50. Antarmuka LED matriks.**
- **Inti:**
  - ***shift register*/*IO expander* lewat SPI:** pin turun ke 3–4 dan murah, tetapi CPU utama tetap mengurus *refresh*;
  - **MCU kecil sebagai *co-processor*** (mis. RP2040 dengan PIO): menyimpan *framebuffer* dan melakukan *refresh* sendiri, MCU utama hanya mengirim perintah lewat UART/I²C. Beban CPU utama nol, tetapi lebih mahal dan ada dua *firmware*.
- **Lanjutan:** "Mana yang kalian pilih bila ESP32-S3 juga menjalankan Wi-Fi dan AI?" (*co-processor*)
