# Soal Esai Kompetensi Sistem Tertanam (Set 2)

**Mata kuliah Sistem Tertanam · S1 Teknik Elektro · Telkom University**

Jawab dengan kata-kata sendiri. Tuliskan setiap langkah perhitungan beserta satuannya. Untuk soal desain, nyatakan asumsi kalian sebelum menjawab.

| Bagian | Bidang | Nomor soal |
|---|---|---|
| A | Istilah | 1–10 |
| B | Konsep dasar | 11–25 |
| C | Analisis numerik | 26–40 |
| D | Desain solusi | 41–50 |

Papan acuan di mata kuliah ini:
- **STM32F411 (BlackPill):** ARM Cortex-M4F, 100 MHz, flash 512 KB, SRAM 128 KB.
- **XIAO ESP32-S3 Sense:** Xtensa LX7 dual-core, 240 MHz, SRAM 512 KB, PSRAM 8 MB, flash 8 MB, kamera dan mikrofon.
- **RP2040 (Raspberry Pi Pico):** ARM Cortex-M0+ dual-core, 133 MHz, SRAM 264 KB, flash eksternal.

---

## Bagian A: Istilah

**1.** Jelaskan perbedaan *firmware*, *software* aplikasi, dan *Hardware Abstraction Layer (HAL)*. Berikan contoh masing-masing pada proyek Arduino dengan STM32.

**2.** Jelaskan istilah *clock tree*, *PLL (Phase-Locked Loop)*, dan *prescaler*. Mengapa mikrokontroler membutuhkan PLL padahal sudah ada kristal?

**3.** Jelaskan istilah *register*, *memory-mapped I/O*, dan *bit masking*. Tuliskan operasi C untuk men-*set*, meng-*clear*, dan men-*toggle* bit ke-5 sebuah register `REG`.

**4.** Jelaskan perbedaan keluaran *push-pull* dan *open-drain*, serta fungsi resistor *pull-up* dan *pull-down*. Mengapa jalur I²C memakai *open-drain* dengan *pull-up*?

**5.** Jelaskan istilah *race condition*, *deadlock*, dan fungsi *reentrant*. Berikan satu contoh masing-masing dalam program RTOS.

**6.** Jelaskan kegunaan *queue*, *event group*, *task notification*, dan *software timer* di FreeRTOS. Kapan *task notification* lebih tepat dipakai daripada *semaphore*?

**7.** Definisikan *WCET (Worst-Case Execution Time)*, *deadline*, *jitter*, dan *utilisasi CPU*. Mengapa yang dipakai dalam analisis *real-time* adalah WCET, bukan waktu eksekusi rata-rata?

**8.** Jelaskan istilah *endianness* (*little-endian* dan *big-endian*) dan *fixed-point* (format Q). Mengapa *fixed-point* masih dipakai pada mikrokontroler tanpa FPU seperti Cortex-M0+?

**9.** Jelaskan istilah *light sleep*, *deep sleep*, *wake-up source*, dan *RTC (Real-Time Clock)* pada mikrokontroler hemat daya. Apa yang hilang dari memori saat ESP32 masuk *deep sleep*?

**10.** Dalam machine learning untuk perangkat tertanam, jelaskan istilah *training*, *inference*, pembagian dataset *train/validation/test*, *overfitting*, *confusion matrix*, dan *transfer learning*.

---

## Bagian B: Konsep dasar

**11.** Jelaskan urutan kejadian dari saat mikrokontroler Cortex-M di-*reset* sampai fungsi `setup()` di Arduino mulai berjalan. Sebutkan peran *vector table*, *reset handler*, inisialisasi bagian `.data` dan `.bss`, serta konfigurasi *clock*.

**12.** Jelaskan bagian memori program `.text`, `.data`, `.bss`, *heap*, dan *stack*, serta di mana masing-masing disimpan (flash atau SRAM). Mengapa alokasi memori dinamis (`malloc`, `String` di Arduino) yang berulang berbahaya pada sistem yang berjalan berbulan-bulan?

**13.** Jelaskan konsep prioritas interupsi dan *nested interrupt* pada NVIC Cortex-M. Apa yang terjadi bila dua interupsi datang bersamaan, dan bila interupsi berprioritas tinggi datang saat ISR berprioritas rendah sedang berjalan?

**14.** Mengapa `delay()` dan pengecekan `millis()` di `loop()` tidak cocok untuk menghasilkan sampling yang presisi, misalnya tepat 1 kHz? Apa alternatifnya?

**15.** Jelaskan teorema sampling Nyquist dan fenomena *aliasing*. Mengapa sistem akuisisi data membutuhkan filter *anti-aliasing* sebelum ADC?

**16.** Mengapa pin GPIO mikrokontroler tidak boleh langsung menggerakkan motor DC atau relay? Jelaskan peran transistor/MOSFET, dioda *flyback*, dan H-bridge.

**17.** Jelaskan masalah antarmuka antara perangkat 3,3 V dan 5 V. Kapan cukup memakai pembagi tegangan, kapan perlu *level shifter* dua arah, dan apa arti pin "5 V tolerant"?

**18.** Jelaskan empat status *task* di FreeRTOS (*Running*, *Ready*, *Blocked*, *Suspended*) dan transisi di antaranya. Apa peran *idle task*, dan mengapa *task* tidak boleh berjalan terus tanpa pernah *blocked*?

**19.** Apa yang dimaksud *stack overflow* pada *task* RTOS? Jelaskan gejalanya dan dua cara mendeteksinya di FreeRTOS.

**20.** ESP32-S3 memiliki dua inti. Jelaskan konsep *core affinity* dan fungsi `xTaskCreatePinnedToCore()`. Mengapa *task* yang kritis terhadap waktu sering ditempatkan di inti yang berbeda dari Wi-Fi?

**21.** Jelaskan pengaruh pemilihan waktu sampling Ts pada kendali digital. Apa akibatnya bila Ts terlalu besar, dan bila terlalu kecil? Jelaskan juga efek suku P, I, dan D pada respons sistem.

**22.** Jelaskan prinsip *multiplexing* (*scanning*) pada panel LED matriks dan kaitannya dengan *persistence of vision*. Apa penyebab *ghosting* dan bagaimana mencegahnya?

**23.** Jelaskan konsep *transfer learning* dan mengapa model MobileNet memiliki parameter α (*width multiplier*). Bagaimana α memengaruhi ukuran model, kecepatan, dan akurasi?

**24.** Bandingkan *image classification*, *object detection* dengan *bounding box* (mis. YOLO), dan FOMO. Untuk masing-masing, berikan satu contoh aplikasi tertanam yang cocok.

**25.** Bandingkan *flowchart*, *Data Flow Diagram (DFD)*, dan *state machine* sebagai alat desain *firmware*. Kapan masing-masing paling tepat dipakai?

---

## Bagian C: Analisis numerik

**26. Konfigurasi clock.** STM32F411 memakai kristal HSE 25 MHz dengan PLL: M = 25, N = 200, P = 2 (SYSCLK = HSE / M × N / P).
a) Hitung SYSCLK.
b) Bus APB1 maksimum 50 MHz. Berapa *prescaler* APB1 yang diperlukan?
c) Pada STM32, bila *prescaler* APB ≠ 1, *clock timer* di bus itu dua kali *clock* bus. Berapa *clock timer* di APB1?

**27. Interupsi timer.** Sebuah timer di-*clock* 100 MHz.
a) Dengan PSC = 9999 dan ARR = 9999, berapa frekuensi interupsi *update*?
b) Dengan PSC = 99, berapa ARR agar interupsi terjadi pada 1 kHz?

**28. PWM servo.** Servo membutuhkan sinyal 50 Hz dengan lebar pulsa 1 ms (0°) sampai 2 ms (180°). Timer di-*clock* 100 MHz dengan PSC = 99.
a) Berapa nilai ARR?
b) Berapa nilai CCR untuk posisi 90°?
c) Berapa resolusi sudut per *tick* timer?

**29. Pembagi tegangan.** Tegangan baterai 12 V (maksimum 13,2 V saat diisi) akan diukur dengan ADC 12-bit, referensi 3,3 V.
a) Rancang pembagi tegangan dengan R2 = 10 kΩ (ke *ground*). Berapa R1?
b) Berapa kode ADC saat baterai 12,0 V?
c) Berapa arus yang ditarik pembagi tegangan dari baterai, dan mengapa ini penting untuk perangkat berbaterai?

**30. Sampling getaran.** Getaran mesin memiliki komponen frekuensi sampai 400 Hz dan diukur dengan akselerometer 3 sumbu (16-bit per sumbu).
a) Berapa frekuensi sampling minimum menurut Nyquist?
b) Kalian memilih 2 kHz. Berapa byte data untuk jendela 1 detik?
c) Bila dilakukan FFT 2048 titik pada fs = 2 kHz, berapa resolusi frekuensinya?

**31. Resistor LED.** Sebuah LED (Vf = 2,0 V) dihubungkan ke GPIO 3,3 V.
a) Hitung resistor untuk arus 10 mA.
b) Bila dipakai resistor standar 150 Ω, berapa arus sebenarnya?
c) Berapa daya yang didisipasi resistor itu?

**32. Driver motor.** Motor DC 12 V menarik 1,5 A saat berjalan dan 4 A saat macet (*stall*).
a) Dengan MOSFET berhambatan Rds(on) = 0,05 Ω, berapa daya yang hilang di MOSFET saat berjalan dan saat macet?
b) Driver L298N memiliki *drop* sekitar 3 V pada 1,5 A. Berapa daya yang hilang di driver, dan berapa tegangan yang sampai ke motor?
c) Driver mana yang lebih cocok untuk robot berbaterai, dan mengapa?

**33. Overhead RTOS.** Tick FreeRTOS 1 kHz, dan ISR tick memakan 3 µs. Sistem melakukan 2000 *context switch* per detik, masing-masing 5 µs.
a) Berapa persen waktu CPU yang dipakai oleh ISR tick?
b) Berapa persen untuk *context switch*?
c) Apa akibatnya bila tick dinaikkan menjadi 10 kHz?

**34. Ukuran queue.** *Task* sensor mengirim satu item 16 byte ke *queue* 100 kali per detik. *Task* Wi-Fi mengambil semua item setiap 2 detik, tetapi pengiriman bisa tertunda sampai 1,5 detik tambahan saat jaringan lambat.
a) Berapa jumlah item minimum di *queue* agar tidak ada data hilang?
b) Berapa byte RAM yang dibutuhkan untuk isi *queue*?
c) Sebutkan satu cara mengurangi kebutuhan RAM ini.

**35. Stack task.** Panggilan `xTaskCreate(fungsi, "t", 2048, NULL, 1, NULL)` dipakai di ESP32 dan di STM32 (pustaka STM32FreeRTOS).
a) Berapa byte *stack* yang dialokasikan di masing-masing platform?
b) Bila 5 *task* seperti ini dibuat di STM32F411, berapa persen SRAM yang terpakai untuk *stack*?
c) `uxTaskGetStackHighWaterMark()` di STM32 mengembalikan 1500 (sisa minimum, dalam *word*). Berapa *stack* yang benar-benar dipakai, dan berapa ukuran yang kalian sarankan dengan margin 25%?

**36. RMS vs EDF.** Dua *task* periodik: τ1 (C = 2 ms, T = 5 ms) dan τ2 (C = 4 ms, T = 7 ms), *deadline* sama dengan periode.
a) Hitung utilisasi total dan bandingkan dengan batas Liu–Layland untuk n = 2.
b) Dengan analisis waktu respons di bawah RMS, apakah τ2 memenuhi *deadline*?
c) Apakah set ini *schedulable* dengan EDF? Jelaskan.

**37. Blocking akibat mutex.** *Task* H (prioritas tertinggi, C = 2 ms, T = D = 10 ms) memakai *mutex* yang juga dipakai *task* L (prioritas terendah, *critical section* 3 ms). *Task* M (prioritas menengah) berjalan 6 ms tanpa memakai *mutex*.
a) Berapa waktu respons terburuk H tanpa *priority inheritance*? Apakah *deadline* terpenuhi?
b) Berapa waktu respons terburuk H dengan *priority inheritance*?

**38. Kuantisasi.** Bobot jaringan saraf berada pada rentang −2,0 sampai +2,0 dan dikuantisasi simetris ke int8 (−127 sampai +127).
a) Hitung faktor skala.
b) Bobot bernilai 0,5 dikuantisasi ke bilangan bulat berapa, dan berapa nilainya setelah didekuantisasi?
c) Berapa galat kuantisasinya, dan berapa kali lipat penghematan memori dibanding float32?

**39. Confusion matrix.** Model deteksi kata "nyala" diuji pada 200 sampel: TP = 45, FN = 5, FP = 10, TN = 140.
a) Hitung *accuracy*, *precision*, *recall*, dan F1-*score*.
b) Untuk alarm keamanan, mana yang lebih penting: *precision* atau *recall*? Jelaskan.

**40. Data IoT.** 50 perangkat masing-masing mengirim pesan MQTT 200 byte setiap 10 detik.
a) Berapa laju data total (byte/s dan kbit/s)?
b) Berapa volume data per bulan (30 hari)?
c) Bila tiap perangkat menjalankan *edge AI* dan hanya mengirim pesan saat ada anomali (rata-rata 10 kali sehari), berapa volume per bulan sekarang?

---

## Bagian D: Desain solusi

**41. Lampu lalu lintas.** Rancang pengendali lampu lalu lintas perempatan dengan tombol penyeberang jalan dan mode prioritas kendaraan darurat (sinyal dari sensor). Berikan *state machine* (status dan transisi), daftar *task* RTOS, dan cara menjamin tidak pernah ada dua arah yang hijau bersamaan.

**42. Robot penyeimbang diri.** Rancang *firmware* robot beroda dua yang menyeimbangkan diri (*self-balancing*) dengan IMU dan dua motor ber-*encoder*. Tentukan laju sampling IMU dan periode loop kendali, daftar *task* dan prioritasnya, metode penggabungan data akselerometer dan giroskop, serta penanganan saat robot jatuh.

**43. Kunci pintu pintar.** Rancang kunci pintu dengan *keypad*, pembaca RFID, servo pengunci, log akses, dan BLE ke ponsel. Jelaskan arsitektur *task*, penyimpanan data pengguna, aspek keamanan (mis. serangan tebak PIN), dan perilaku saat listrik padam (*fail-safe* atau *fail-secure*).

**44. Monitoring suhu industri.** Sepuluh sensor suhu di ruang produksi yang berjarak sampai 200 m harus dibaca setiap detik oleh satu pengendali. Bandingkan Modbus RTU (RS-485) dan CAN untuk keperluan ini. Pilih salah satu, lalu jelaskan desain *master*, penanganan *timeout*, dan deteksi sensor yang rusak.

**45. Pendeteksi jatuh.** Rancang perangkat *wearable* pendeteksi jatuh untuk lansia dengan IMU dan *edge AI* di XIAO ESP32-S3. Jelaskan alur data (sampling, jendela, fitur, model), cara mengumpulkan dataset, cara menekan alarm palsu, dan strategi hemat daya.

**46. Akuisisi audio 16 kHz.** Kalian perlu merekam audio 16 kHz terus-menerus sambil menjalankan inferensi *keyword spotting*. Bandingkan pendekatan sampling di dalam *task* biasa dengan pendekatan I²S/ADC + DMA + *double buffering*. Gambarkan aliran datanya dan jelaskan mengapa pendekatan kedua lebih andal.

**47. Arsitektur firmware tim.** Tim 3 orang akan membangun proyek akhir. Usulkan struktur *firmware* berlapis (*driver*, *service*, aplikasi), antarmuka antar-modul, alur kerja Git, dan cara menguji logika tanpa perangkat keras (mis. Wokwi atau model *plant* tersimulasi).

**48. Debugging tanpa debugger.** ESP32 kalian kadang *reset* sendiri dengan pesan "Guru Meditation Error" setelah berjalan beberapa jam. Kalian hanya punya Serial Monitor dan *logic analyzer*. Susun strategi sistematis untuk menemukan penyebabnya.

**49. Node bertenaga surya.** Sebuah node sensor menarik arus rata-rata 2 mA (3,7 V) dan harus tetap hidup 3 hari tanpa matahari. Rancang kapasitas baterai dan ukuran panel surya (anggap 4 jam matahari efektif per hari dan efisiensi pengisian 70%). Tunjukkan perhitungannya dan sebutkan komponen pengisian yang dibutuhkan.

**50. Papan antarmuka LED matriks.** Panel LED matriks 64×32 membutuhkan sekitar 13 pin, sedangkan XIAO ESP32-S3 hanya punya 11 GPIO. Usulkan dua alternatif papan antarmuka untuk mengurangi jumlah pin (mis. *shift register* atau mikrokontroler kecil sebagai *co-processor*). Bandingkan dari sisi jumlah pin, laju *refresh*, beban CPU utama, biaya, dan kerumitan.
