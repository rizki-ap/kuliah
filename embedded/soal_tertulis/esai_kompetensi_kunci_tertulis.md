# Kunci Jawaban Soal Esai Kompetensi Sistem Tertanam (Set 2)

**Hanya untuk dosen. Jangan dibagikan kepada mahasiswa.**

Setiap jawaban memuat poin-poin yang harus ada dalam jawaban lengkap. Terima rumusan lain yang setara dan desain alternatif yang masuk akal. Untuk Bagian C, berikan sebagian besar nilai untuk metode dan satuan yang benar, walaupun ada salah hitung kecil di angka akhir. Untuk Bagian D, tidak ada satu desain yang benar: nilailah alasannya.

**Usulan penilaian:**
- Bagian A: 2 poin per soal (20).
- Bagian B: 3 poin per soal (45).
- Bagian C: 4 poin per soal (60).
- Bagian D: 5 poin per soal (50).
- **Total: 175 poin.** Skalakan ke 100 bila perlu.

---

## Bagian A: Istilah

**1. Firmware, software, HAL.**
- ***Firmware*:** program yang tersimpan di memori non-volatil perangkat dan langsung mengendalikan perangkat keras. Contoh: sketch Arduino yang diunggah ke flash STM32.
- ***Software* aplikasi:** program yang berjalan di atas sistem operasi umum. Contoh: Arduino IDE atau aplikasi Serial Plotter di laptop.
- **HAL:** lapisan pustaka yang menyembunyikan detail register di balik fungsi umum. Contoh: core STM32duino yang menerjemahkan `digitalWrite()` ke register GPIO STM32, atau STM32Cube HAL di bawahnya.

**2. Clock tree, PLL, prescaler.**
- ***Clock tree*:** jaringan sumber *clock* (kristal, osilator internal), pengali, dan pembagi yang membagikan *clock* ke CPU, bus, dan periferal.
- **PLL:** rangkaian yang mengalikan frekuensi referensi (mis. kristal 25 MHz) menjadi frekuensi tinggi (mis. 100 MHz).
- ***Prescaler*:** pembagi frekuensi untuk bus atau periferal.
- **Mengapa perlu PLL:** kristal frekuensi tinggi mahal, boros daya, dan sulit dibuat. Kristal frekuensi rendah yang stabil dikalikan dengan PLL, sehingga satu kristal bisa menghasilkan berbagai frekuensi (CPU, USB 48 MHz, dll.).

**3. Register, memory-mapped I/O, bit masking.**
- **Register:** lokasi penyimpanan kecil di CPU atau periferal yang mengatur atau melaporkan kondisi perangkat keras.
- ***Memory-mapped I/O*:** register periferal diberi alamat di ruang memori, sehingga dibaca dan ditulis seperti variabel biasa.
- ***Bit masking*:** memakai operasi bit untuk mengubah atau membaca bit tertentu tanpa mengganggu bit lain.
  - *Set*: `REG |= (1u << 5);`
  - *Clear*: `REG &= ~(1u << 5);`
  - *Toggle*: `REG ^= (1u << 5);`

**4. Push-pull, open-drain, pull-up/down.**
- ***Push-pull*:** keluaran bisa aktif menarik ke VCC dan ke GND.
- ***Open-drain*:** hanya bisa menarik ke GND. Kondisi tinggi didapat dari resistor *pull-up*.
- ***Pull-up/pull-down*:** memberi level logika tetap saat pin tidak digerakkan (mencegah *floating*).
- **I²C memakai *open-drain* karena:**
  - banyak perangkat berbagi jalur yang sama;
  - *open-drain* mencegah hubung singkat bila satu perangkat menarik rendah sementara yang lain tinggi;
  - memungkinkan *clock stretching* dan arbitrase (*wired-AND*).

**5. Race condition, deadlock, reentrant.**
- ***Race condition*:** hasil program bergantung pada urutan waktu akses bersama. Contoh: dua *task* menambah variabel `count++` tanpa proteksi sehingga ada tambahan yang hilang.
- ***Deadlock*:** dua *task* saling menunggu sumber daya yang dipegang yang lain. Contoh: *task* A memegang *mutex* I²C dan menunggu *mutex* SPI, sedangkan *task* B memegang SPI dan menunggu I²C.
- ***Reentrant*:** fungsi yang aman dipanggil bersamaan oleh beberapa *task* atau ISR karena tidak memakai data global atau statis tanpa proteksi. Contoh fungsi yang tidak *reentrant*: fungsi dengan *buffer* `static` seperti `strtok()`.

**6. Mekanisme FreeRTOS.**
- ***Queue*:** mengirim data (salinan item) antar-*task* atau dari ISR, FIFO, bisa memblokir.
- ***Event group*:** sekumpulan bit kejadian. Satu *task* bisa menunggu kombinasi beberapa kejadian (AND/OR).
- ***Task notification*:** sinyal atau nilai 32-bit langsung ke satu *task* tertentu. Paling cepat dan hemat RAM.
- ***Software timer*:** menjalankan fungsi *callback* setelah waktu tertentu atau secara periodik, di *timer service task*.
- ***Task notification* lebih tepat daripada *semaphore*** bila penerimanya hanya satu *task* yang sudah diketahui, misalnya ISR memberi tahu *task* pemroses. Notifikasi sekitar 45% lebih cepat dan tidak butuh objek terpisah.

**7. WCET, deadline, jitter, utilisasi.**
- **WCET:** waktu eksekusi terlama yang mungkin untuk sebuah *task* pada perangkat keras tertentu.
- ***Deadline*:** batas waktu hasil harus selesai, relatif terhadap pemicunya.
- ***Jitter*:** variasi waktu mulai atau periode dari nilai idealnya.
- **Utilisasi:** jumlah C/T semua *task*, yaitu fraksi waktu CPU yang terpakai.
- **Alasan memakai WCET:** jaminan *real-time* harus berlaku pada kasus terburuk. Rata-rata bisa memenuhi *deadline* padahal sesekali gagal, dan pada sistem *hard real-time* satu kegagalan saja sudah tidak boleh.

**8. Endianness dan fixed-point.**
- ***Little-endian*:** byte paling tidak signifikan disimpan di alamat terendah (Cortex-M, Xtensa).
- ***Big-endian*:** byte paling signifikan disimpan pertama. Dipakai di banyak protokol jaringan dan Modbus.
- **Pentingnya:** perlu diperhatikan saat mengirim data biner antar-perangkat.
- ***Fixed-point* Q*m.n*:** bilangan pecahan yang disimpan sebagai *integer* dengan *n* bit pecahan, mis. Q15: 1 bit tanda + 15 bit pecahan, rentang −1 sampai <1.
- **Alasan dipakai:** pada MCU tanpa FPU, operasi *float* diemulasi perangkat lunak dan jauh lebih lambat. *Fixed-point* memakai instruksi *integer* yang cepat dan deterministik.

**9. Mode hemat daya.**
- ***Light sleep*:** CPU berhenti, *clock* sebagian dimatikan, RAM dan status tetap. Bangun cepat (orde µs–ms).
- ***Deep sleep*:** hampir semua dimatikan kecuali RTC dan memori RTC. Bangun hampir seperti *reset*.
- ***Wake-up source*:** pemicu bangun, mis. timer RTC, pin GPIO, sentuhan, atau ULP *co-processor*.
- **RTC:** jam berdaya rendah yang tetap berjalan saat tidur.
- **Yang hilang saat ESP32 *deep sleep*:** isi SRAM utama (variabel biasa) dan status CPU. Yang tersimpan hanya memori RTC (variabel `RTC_DATA_ATTR`), dan program dimulai lagi dari `setup()`.

**10. Istilah ML.**
- ***Training*:** proses menyesuaikan bobot model dari data. Biasanya dilakukan di PC atau *cloud*.
- ***Inference*:** memakai model terlatih untuk memprediksi data baru. Inilah yang dilakukan di MCU.
- ***Train/validation/test*:**
  - *train* untuk melatih;
  - *validation* untuk memilih *hyperparameter* dan mendeteksi *overfitting*;
  - *test* untuk penilaian akhir dengan data yang belum pernah dilihat model.
- ***Overfitting*:** model menghafal data latih sehingga akurasi latih tinggi tetapi akurasi data baru rendah.
- ***Confusion matrix*:** tabel prediksi vs label sebenarnya (TP, FP, FN, TN per kelas).
- ***Transfer learning*:** memakai model yang sudah dilatih pada dataset besar (mis. MobileNet pada ImageNet) lalu hanya melatih ulang lapisan akhir dengan data kita. Butuh data dan waktu jauh lebih sedikit.

---

## Bagian B: Konsep dasar

**11. Urutan reset sampai `setup()`.**
1. Setelah *reset*, CPU membaca *vector table* di alamat awal: entri pertama adalah nilai awal *stack pointer*, entri kedua alamat *reset handler*.
2. *Reset handler* (kode *startup*) menyalin nilai awal variabel ter-inisialisasi (`.data`) dari flash ke SRAM dan mengisi nol bagian `.bss`.
3. `SystemInit()` mengatur *clock* (HSE, PLL, *prescaler*, *wait state* flash).
4. Konstruktor C++ global dipanggil.
5. `main()` dari core Arduino menginisialisasi periferal dasar (timer `millis`, USB), lalu memanggil `setup()` sekali dan `loop()` berulang. Pada ESP32, `main` berjalan sebagai *task* FreeRTOS.

**12. Bagian memori.**
- **`.text`:** kode dan konstanta. Disimpan di flash.
- **`.data`:** variabel global/statis yang punya nilai awal. Nilai awalnya disimpan di flash, lalu disalin ke SRAM saat *startup*.
- **`.bss`:** variabel global/statis tanpa nilai awal. Di SRAM, diisi nol.
- ***Heap*:** memori dinamis di SRAM, dipakai `malloc`/`new`.
- ***Stack*:** variabel lokal dan alamat kembali di SRAM. Satu *stack* per *task* di RTOS.
- **Bahaya alokasi dinamis berulang:** menyebabkan **fragmentasi**. Total memori bebas masih banyak, tetapi tidak ada satu blok berurutan yang cukup besar, sehingga alokasi akhirnya gagal setelah berjam-jam atau berhari-hari. Gejalanya *crash* acak yang sulit direproduksi.
- **Solusi:**
  - alokasi statis saat *startup*;
  - `char[]` dengan ukuran tetap sebagai ganti `String`;
  - *memory pool*.

**13. Prioritas interupsi dan NVIC.**
- Setiap sumber interupsi punya tingkat prioritas yang bisa diatur.
- **Dua interupsi datang bersamaan:** yang prioritasnya lebih tinggi dilayani dulu; yang lain menunggu (*pending*).
- **Interupsi berprioritas lebih tinggi datang saat ISR berprioritas rendah berjalan:** ISR rendah disela (*preempted*), ISR tinggi berjalan, lalu ISR rendah dilanjutkan. Ini *nested interrupt*.
- **Prioritas sama atau lebih rendah:** menunggu ISR yang sedang berjalan selesai.
- **Tambahan:** *tail-chaining* mempercepat perpindahan antar-ISR tanpa memulihkan konteks penuh.

**14. `delay()` vs timer.**
- **Masalah `delay()`:** memblokir CPU, dan waktu kerja dalam loop menambah periode, sehingga periode menjadi delay + waktu kerja dan bergeser.
- **Masalah `millis()`:** resolusinya 1 ms dan pengecekan di `loop()` bergantung pada seberapa cepat loop berputar. Bila ada pekerjaan lama (`Serial.print`, I²C), sampel terlambat (*jitter* besar).
- **Alternatif:**
  - interupsi timer perangkat keras pada 1 kHz;
  - ADC yang dipicu timer + DMA;
  - *task* RTOS dengan `vTaskDelayUntil` berprioritas tinggi. Masih punya *jitter* dari ISR lain, tetapi jauh lebih baik.

**15. Nyquist dan aliasing.**
- **Nyquist:** untuk merekonstruksi sinyal, frekuensi sampling harus lebih dari dua kali frekuensi tertinggi di sinyal (fs > 2·fmax).
- ***Aliasing*:** komponen di atas fs/2 "terlipat" dan muncul sebagai frekuensi rendah palsu yang tidak bisa dibedakan dari sinyal asli. Contoh: getaran 900 Hz yang disampling 1 kHz tampak sebagai 100 Hz.
- **Filter *anti-aliasing*:** filter *low-pass* analog sebelum ADC yang membuang komponen di atas fs/2. Setelah sinyal disampling, *alias* tidak bisa dihapus lagi secara digital.

**16. Menggerakkan beban induktif.**
- **Mengapa tidak langsung dari GPIO:**
  - arus GPIO hanya sekitar 10–40 mA, sedangkan motor/relay butuh ratusan mA sampai ampere;
  - tegangan GPIO 3,3 V, sedangkan motor sering 6–12 V;
  - beban induktif menghasilkan tegangan balik besar saat dimatikan, yang merusak pin.
- **Transistor/MOSFET:** saklar yang dikendalikan GPIO untuk mengalirkan arus besar dari catu terpisah.
- **Dioda *flyback*:** dipasang paralel terbalik dengan beban induktif, menyalurkan arus induktor saat saklar mati sehingga lonjakan tegangan dipotong.
- **H-bridge:** empat saklar yang memungkinkan arah arus motor dibalik (maju/mundur) dan pengereman. Contoh: L298N, TB6612, DRV8833.

**17. Antarmuka 3,3 V dan 5 V.**
- **Masalah:** keluaran 5 V ke masukan 3,3 V bisa merusak pin yang tidak toleran. Keluaran 3,3 V ke masukan 5 V kadang tidak terbaca sebagai logika tinggi (VIH perangkat 5 V bisa sekitar 3,5 V).
- **Pembagi tegangan:** cukup untuk sinyal satu arah 5 V → 3,3 V yang tidak terlalu cepat, mis. pin *echo* HC-SR04 atau TX modul 5 V.
- ***Level shifter* dua arah (MOSFET BSS138):** untuk jalur dua arah seperti I²C, atau sinyal cepat.
- **"5 V tolerant":** pin tahan tegangan masukan 5 V walaupun MCU bertegangan 3,3 V. Contoh: pin FT pada STM32 (cek *datasheet*). ESP32 dan RP2040 **tidak** 5 V tolerant.

**18. Status task FreeRTOS.**
- ***Running*:** sedang dieksekusi CPU.
- ***Ready*:** siap jalan, menunggu giliran.
- ***Blocked*:** menunggu kejadian (delay, *queue*, *semaphore*) dengan atau tanpa *timeout*.
- ***Suspended*:** dihentikan secara eksplisit dengan `vTaskSuspend` sampai di-*resume*.
- **Transisi:**
  - Ready → Running saat dipilih *scheduler*;
  - Running → Ready saat disela *task* lebih tinggi;
  - Running → Blocked saat menunggu;
  - Blocked → Ready saat kejadian terjadi atau *timeout*.
- ***Idle task*:** berprioritas terendah. Berjalan saat tidak ada *task* lain yang siap, membersihkan memori *task* yang dihapus, dan bisa dipakai untuk mode hemat daya (*tickless idle*).
- **Mengapa *task* harus sempat *blocked*:** *task* yang terus berjalan tanpa *blocked* membuat *task* berprioritas lebih rendah, termasuk *idle*, kelaparan (*starvation*). Pada ESP32, ini juga memicu *task watchdog*.

**19. Stack overflow.**
- **Arti:** *task* memakai lebih banyak *stack* daripada yang dialokasikan (variabel lokal besar, rekursi, `printf`), sehingga menimpa memori di sebelahnya.
- **Gejala:** *crash* atau *reset* acak, variabel berubah sendiri, *HardFault*, atau "Guru Meditation" di ESP32.
- **Deteksi:**
  - `configCHECK_FOR_STACK_OVERFLOW` = 1 atau 2 dengan *hook* `vApplicationStackOverflowHook`;
  - `uxTaskGetStackHighWaterMark()` untuk melihat sisa minimum *stack* tiap *task* selama berjalan;
  - pada ESP32, *stack canary* atau *watchpoint* bawaan ESP-IDF.

**20. Core affinity ESP32-S3.**
- ***Core affinity*:** menentukan di inti mana sebuah *task* boleh berjalan.
- **`xTaskCreatePinnedToCore()`:** membuat *task* yang dikunci ke inti 0 atau 1, atau bebas dengan `tskNO_AFFINITY`.
- **Alasan memisahkan dari Wi-Fi:** *stack* Wi-Fi/BLE ESP32 berjalan di inti 0 dengan prioritas tinggi dan aktivitasnya meledak-ledak. Menaruh *task* kritis (kendali, *refresh* LED) di inti 1, yaitu inti `loop()` Arduino, membuatnya tidak disela Wi-Fi, sehingga *jitter* jauh lebih kecil.

**21. Waktu sampling dan PID.**
- **Ts terlalu besar:** kendali lambat bereaksi, keterlambatan fase bertambah, bisa berosilasi atau tidak stabil, dan *aliasing* dinamika sistem.
- **Ts terlalu kecil:**
  - beban CPU tinggi;
  - pengukuran kecepatan dari *encoder* menjadi kasar (sedikit *count* per periode) dan berisik;
  - suku D sangat sensitif terhadap *noise*.
- **Aturan praktis:** Ts sekitar 1/10–1/20 dari konstanta waktu sistem.
- **Efek suku PID:**
  - **P:** respons sebanding dengan galat. Mempercepat respons, tetapi menyisakan *steady-state error*, dan bila terlalu besar menimbulkan *overshoot*.
  - **I:** menghilangkan *steady-state error*, tetapi menambah *overshoot* dan berisiko *windup*.
  - **D:** meredam *overshoot* dengan bereaksi pada laju perubahan, tetapi memperkuat *noise*.

**22. Multiplexing LED matriks.**
- **Prinsip:** hanya satu (atau dua) baris yang menyala pada satu waktu. Baris dipindai bergantian dengan cepat (mis. 1/16 *scan*). Mata mempersepsikan semua baris menyala karena *persistence of vision*, asalkan seluruh panel diperbarui lebih dari sekitar 100 kali per detik.
- **Keuntungan:** jumlah pin dan arus puncak berkurang drastis.
- ***Ghosting*:** baris berikutnya samar-samar menampilkan data baris sebelumnya. Terjadi bila alamat baris diganti saat LED masih menyala, atau data baru di-*latch* sebelum baris lama dimatikan.
- **Pencegahan:** matikan keluaran (pin OE tinggi), ganti alamat, *latch* data, lalu nyalakan lagi.

**23. Transfer learning dan MobileNet α.**
- ***Transfer learning*:** fitur umum (tepi, tekstur, bentuk) yang dipelajari dari jutaan gambar dipakai ulang. Hanya lapisan klasifikasi akhir yang dilatih dengan dataset kecil kita, sehingga ratusan gambar sudah cukup.
- **α (*width multiplier*):** mengecilkan jumlah *channel* setiap lapisan. Jumlah parameter dan komputasi turun kira-kira sebanding α².
  - **α kecil** (mis. 0,1 atau 0,05): model sangat kecil dan cepat, cocok untuk MCU, tetapi akurasinya lebih rendah.
  - **α besar** (mis. 1,0): akurasi tinggi, tetapi jauh terlalu besar untuk MCU.

**24. Classification, detection, FOMO.**
- ***Classification*:** satu label untuk seluruh gambar. Contoh: menyortir buah "matang/mentah" di konveyor, satu buah per foto.
- ***Object detection* dengan *bounding box* (YOLO, SSD):** lokasi dan ukuran setiap objek. Akurat, tetapi berat, biasanya butuh MPU atau akselerator. Contoh: kamera parkir yang menghitung mobil dengan ukurannya.
- **FOMO:** pusat (*centroid*) objek pada grid kasar tanpa ukuran kotak. Ringan untuk MCU. Contoh: menghitung jeruk atau serangga di atas meja dengan ESP32-S3.

**25. Flowchart, DFD, state machine.**
- ***Flowchart*:** urutan langkah dan percabangan logika satu proses. Cocok untuk algoritma di dalam satu fungsi atau satu *task*, mis. inisialisasi atau pembacaan sensor.
- **DFD:** aliran dan transformasi data antar-proses dan penyimpanan, tanpa urutan waktu. Cocok untuk melihat data apa yang lewat antar-modul dan antar-*task*, lalu menurunkan *queue* yang dibutuhkan.
- ***State machine*:** status sistem dan transisi akibat kejadian. Cocok untuk perilaku yang bergantung pada riwayat, seperti mode operasi, protokol, antarmuka tombol, atau lampu lalu lintas.

---

## Bagian C: Analisis numerik

**26. Konfigurasi clock.**
- a) SYSCLK = 25 MHz / 25 × 200 / 2 = **100 MHz**.
- b) 100 / 50 = **prescaler 2** (APB1 = 50 MHz).
- c) Karena prescaler ≠ 1, *clock* timer = 2 × 50 = **100 MHz**.

**27. Interupsi timer.**
- a) f = 100 MHz / ((9999+1)(9999+1)) = 100,000,000 / 100,000,000 = **1 Hz**.
- b) Setelah PSC = 99, *tick* = 1 MHz. ARR + 1 = 1 MHz / 1 kHz = 1000, jadi **ARR = 999**.

**28. PWM servo.**
- *Tick* = 100 MHz / (99+1) = 1 MHz, jadi satu *tick* = 1 µs.
- a) Periode 20 ms = 20,000 *tick*, jadi **ARR = 19,999**.
- b) 90° = 1,5 ms = 1500 *tick*, jadi **CCR = 1500**.
- c) Rentang 1–2 ms = 1000 *tick* untuk 180°, jadi **0,18° per *tick***.

**29. Pembagi tegangan.**
- a) Rasio maksimum = 3,3 / 13,2 = 0,25. R2 / (R1 + R2) = 0,25 dengan R2 = 10 kΩ, jadi **R1 = 30 kΩ**.
- b) Vadc = 12,0 × 0,25 = 3,0 V. Kode = 3,0 / 3,3 × 4095 ≈ **3723**.
- c) I = 12 V / 40 kΩ = **0,3 mA**, yaitu sekitar 7,2 mAh per hari, terus-menerus. Untuk perangkat berbaterai dengan arus tidur beberapa µA, arus ini justru dominan.
  - **Solusi:** resistor lebih besar (mis. 300 kΩ/100 kΩ ditambah kapasitor ke ADC), atau memutus pembagi dengan MOSFET saat tidak mengukur.

**30. Sampling getaran.**
- a) fs > 2 × 400 = **800 Hz**. Dalam praktik dipilih jauh lebih tinggi karena filter tidak ideal.
- b) 2000 sampel × 3 sumbu × 2 byte = **12,000 byte** (≈ 11,7 KB).
- c) Δf = fs / N = 2000 / 2048 ≈ **0,98 Hz**.

**31. Resistor LED.**
- a) R = (3,3 − 2,0) / 0,010 = **130 Ω**.
- b) I = 1,3 / 150 ≈ **8,7 mA**.
- c) P = I²R = (0,00867)² × 150 ≈ **11,3 mW**. Resistor 1/4 W lebih dari cukup.

**32. Driver motor.**
- a) Berjalan: 1,5² × 0,05 = **0,11 W**. Macet: 4² × 0,05 = **0,8 W**. Saat macet perlu pendingin kecil atau pembatas arus.
- b) Daya hilang di L298N = 3 V × 1,5 A = **4,5 W**. Tegangan ke motor 12 − 3 = **9 V**, jadi motor lebih lambat dan driver panas (butuh *heatsink*).
- c) **Driver MOSFET modern** (mis. TB6612, DRV8871, BTS7960, sesuai arusnya). Rugi daya jauh lebih kecil, sehingga baterai lebih awet, panas lebih sedikit, dan motor mendapat tegangan hampir penuh.

**33. Overhead RTOS.**
- a) 1000 × 3 µs = 3 ms per detik = **0,3%**.
- b) 2000 × 5 µs = 10 ms per detik = **1%**.
- c) Tick 10 kHz menaikkan *overhead* tick menjadi **3%**, ditambah lebih banyak *context switch*. Resolusi waktu lebih halus (0,1 ms), tetapi CPU lebih sibuk dan konsumsi daya naik. Untuk timing presisi lebih baik memakai timer perangkat keras daripada menaikkan tick.

**34. Ukuran queue.**
- a) Jeda terburuk antar-pengambilan = 2 + 1,5 = 3,5 s. 100 item/s × 3,5 s = **350 item**. Tambahkan margin, mis. 400.
- b) 350 × 16 byte = **5600 byte** (≈ 5,5 KB), atau 6400 byte untuk 400 item. FreeRTOS menambah sedikit *overhead* struktur *queue*.
- c) Pilihan:
  - rata-ratakan atau kompres data sebelum masuk *queue* (mis. kirim rata-rata per 100 ms, jadi 10 item/s);
  - perkecil item;
  - simpan *buffer* besar di PSRAM;
  - kirim per *batch*.

**35. Stack task.**
- a) ESP32: parameter dalam **byte**, jadi **2048 byte**. STM32FreeRTOS: dalam ***word*** (4 byte), jadi **8192 byte**.
- b) 5 × 8192 = 40,960 byte. Dari 131,072 byte SRAM, itu **31,25%**.
- c) Terpakai = 2048 − 1500 = **548 *word*** (2192 byte). Dengan margin 25%: 548 × 1,25 ≈ 685, dibulatkan menjadi **sekitar 768 *word*** (3 KB). Ini menghemat sekitar 5 KB per *task*.

**36. RMS vs EDF.**
- a) U = 2/5 + 4/7 = 0,4 + 0,571 = **0,971**. Batas n = 2: 2(√2 − 1) = **0,828**. Karena 0,971 > 0,828, uji **tidak memberi kesimpulan**.
- b) Analisis waktu respons τ2 (prioritas lebih rendah karena periode lebih panjang):
  - R₀ = 4 + 2 = 6
  - R₁ = 4 + ⌈6/5⌉·2 = 4 + 4 = 8
  - 8 > 7, jadi **τ2 melewatkan deadline**. Set **tidak *schedulable*** dengan RMS.
- c) EDF *schedulable* jika U ≤ 1. Karena 0,971 ≤ 1, set **schedulable dengan EDF**. Ini contoh EDF lebih unggul daripada prioritas tetap.

**37. Blocking akibat mutex.**
- a) Tanpa *priority inheritance*: H menunggu L, L disela M. Waktu respons terburuk = 2 + 3 + 6 = **11 ms > 10 ms**, jadi **deadline terlewat**.
- b) Dengan *priority inheritance*, L mewarisi prioritas H sehingga M tidak bisa menyela. Waktu respons terburuk = 2 + 3 = **5 ms**, jadi memenuhi.

**38. Kuantisasi.**
- a) Skala = 2,0 / 127 ≈ **0,01575**.
- b) 0,5 / 0,01575 = 31,75, dibulatkan menjadi **32**. Didekuantisasi: 32 × 0,01575 ≈ **0,5039**.
- c) Galat ≈ **0,0039** (sekitar 0,8%; galat maksimum adalah setengah skala ≈ 0,0079). Memori **4× lebih kecil** (1 byte vs 4 byte per bobot).

**39. Confusion matrix.**
- a)
  - *Accuracy* = (45 + 140) / 200 = **92,5%**.
  - *Precision* = 45 / (45 + 10) = **81,8%**.
  - *Recall* = 45 / (45 + 5) = **90%**.
  - F1 = 2 × 0,818 × 0,9 / (0,818 + 0,9) ≈ **0,857**.
- b) Untuk alarm keamanan, ***recall*** biasanya lebih penting, karena kejadian berbahaya yang terlewat (FN) lebih mahal daripada alarm palsu. Namun *precision* yang terlalu rendah membuat pengguna mengabaikan atau mematikan alarm, jadi keduanya tetap harus dijaga. Terima jawaban lain bila alasannya jelas.

**40. Data IoT.**
- a) 50 × 200 byte / 10 s = **1000 byte/s = 8 kbit/s**.
- b) 1000 × 30 × 86,400 = **2,59 × 10⁹ byte ≈ 2,6 GB per bulan**.
- c) 50 × 10 × 200 byte × 30 hari = **3 MB per bulan**, sekitar 860× lebih kecil. Pesan *heartbeat* berkala tetap disarankan untuk mendeteksi perangkat mati.

---

## Bagian D: Desain solusi

Nilai setiap desain dari:
- dekomposisi *task* dan prioritas yang tepat (1);
- komunikasi dan sinkronisasi yang sesuai (1);
- penalaran timing atau sumber daya dengan angka (1);
- keselamatan dan ketangguhan (1);
- rencana verifikasi (1).

**41. Lampu lalu lintas.**
- **Status:**
  - NS_HIJAU → NS_KUNING → SEMUA_MERAH → EW_HIJAU → EW_KUNING → SEMUA_MERAH → … (dengan waktu tetap);
  - PEJALAN_KAKI, diaktifkan oleh tombol setelah fase hijau minimum selesai;
  - DARURAT: semua arah menjadi merah kecuali arah kendaraan darurat, kembali ke siklus setelah sinyal hilang;
  - GANGGUAN: kuning berkedip.
- ***Task*:**
  - *state machine* (prioritas tinggi, berbasis kejadian dan timer);
  - masukan tombol dan sensor darurat (ISR + *debounce*, kirim *event* ke *queue*);
  - *output* lampu (dipanggil dari *state machine*);
  - *logging*/IoT (prioritas rendah).
- **Jaminan tidak ada dua hijau:**
  - hanya satu fungsi yang boleh menulis lampu, dan ia menerima status, bukan perintah per lampu;
  - tabel keluaran per status tidak pernah berisi dua hijau;
  - fase SEMUA_MERAH di setiap pergantian;
  - pemeriksaan (*assert*) sebelum menulis, dan bila gagal masuk GANGGUAN;
  - opsional: *interlock* perangkat keras (gerbang logika).
- **Verifikasi:** uji setiap transisi termasuk tombol yang ditekan di setiap status.

**42. Robot penyeimbang diri.**
- **Laju:** IMU 200–1000 Hz. Loop kendali sudut 5 ms (200 Hz). Loop kecepatan/posisi lebih lambat (mis. 20–50 ms).
- ***Task*:**
  - IMU + estimasi sudut (prioritas tertinggi, dipicu interupsi *data-ready* IMU);
  - kendali keseimbangan PID (tinggi, 5 ms);
  - kendali kecepatan dari *encoder* (menengah);
  - komunikasi BLE/remote (rendah);
  - telemetri (terendah).
  - Di ESP32, *task* kendali dikunci di inti 1.
- **Fusi sensor:**
  - *complementary filter*: sudut = 0,98 × (sudut + gyro·dt) + 0,02 × sudut_akselerometer;
  - atau Kalman/Madgwick;
  - giroskop akurat jangka pendek tetapi *drift*, akselerometer stabil jangka panjang tetapi berisik.
- **Saat jatuh:** bila |sudut| > 45°, motor dimatikan dan PID di-*reset* (integrator nol). Mulai lagi hanya setelah robot ditegakkan dan stabil.
- **Verifikasi:** log sudut dan *jitter* periode loop.

**43. Kunci pintu pintar.**
- ***Task*:**
  - masukan *keypad* dan RFID → *task* autentikasi lewat *queue*;
  - *task* aktuator servo;
  - *task* log (menulis ke flash);
  - *task* BLE.
  - Akses ke data pengguna dilindungi *mutex*.
- **Penyimpanan:** daftar UID dan PIN di flash/NVS. PIN disimpan sebagai *hash*, bukan teks biasa. Log dalam *ring buffer* dengan *timestamp* dari RTC.
- **Keamanan:**
  - batas percobaan, mis. kunci 5 menit setelah 5 PIN salah;
  - BLE memakai *pairing* dan enkripsi;
  - perlu diketahui bahwa UID RFID (MIFARE Classic) mudah disalin, jadi gunakan kartu yang aman atau gabungkan dengan PIN;
  - *firmware* dan *debug port* dikunci.
- **Listrik padam:**
  - ***fail-safe***: terbuka saat padam, untuk pintu darurat atau evakuasi;
  - ***fail-secure***: tetap terkunci, untuk ruang penyimpanan;
  - pilih sesuai kebutuhan, dan sediakan kunci mekanis atau baterai cadangan.

**44. Monitoring suhu industri.**
- **Modbus RTU (RS-485):**
  - diferensial, sampai sekitar 1200 m;
  - *master-slave* sederhana, banyak sensor industri siap pakai;
  - 10 sensor × satu permintaan per detik mudah dicapai pada 9600–19200 baud.
- **CAN:**
  - *multi-master* dan berbasis prioritas, deteksi galat kuat;
  - jarak sekitar 200 m tercapai pada ≤ 250 kbit/s;
  - sensor industri siap pakai lebih jarang, dan butuh *transceiver* di tiap node.
- **Pilihan wajar: Modbus RTU** karena sederhana, jauh, dan banyak sensor tersedia. Terima CAN bila alasannya baik.
- **Desain *master*:**
  - satu *task* *polling* bergiliran;
  - setiap permintaan dengan *timeout* (mis. 100 ms) dan *retry* 2 kali;
  - hasil disimpan dalam tabel status.
- **Sensor rusak:** gagal 3 kali berturut-turut, nilai di luar rentang fisik, atau nilai tidak berubah lama (*stuck*). Tandai sebagai FAULT dan kirim alarm.
- **Kabel:** terminasi 120 Ω di kedua ujung, topologi *daisy chain*, kabel *twisted pair*.

**45. Pendeteksi jatuh.**
- **Alur data:**
  - IMU disampling 100 Hz;
  - jendela 2 detik dengan pergeseran 0,5 detik;
  - fitur: magnitudo akselerasi, fitur spektral, atau data mentah ke model 1D-CNN;
  - klasifikasi: jatuh / aktivitas normal (jalan, duduk, berbaring).
- **Dataset:**
  - simulasi jatuh yang aman di atas matras oleh sukarelawan muda;
  - aktivitas harian yang mirip jatuh (duduk cepat, berbaring);
  - dataset publik (mis. SisFall);
  - bagi data per orang untuk *train/test* agar tidak bocor.
- **Menekan alarm palsu:**
  - konfirmasi setelah kejadian (tidak bergerak beberapa detik setelah benturan);
  - ambang kepercayaan;
  - tombol batal 10–30 detik sebelum notifikasi dikirim.
- **Hemat daya:**
  - IMU dengan FIFO dan interupsi gerak (*wake-on-motion*);
  - MCU tidur, bangun hanya saat ada lonjakan;
  - BLE hanya saat mengirim alarm;
  - estimasi umur baterai.

**46. Akuisisi audio 16 kHz.**
- **Sampling di *task* biasa:** satu pembacaan per 62,5 µs. Tidak mungkin akurat dengan tick 1 ms, dan setiap penundaan oleh *task* lain atau Wi-Fi membuat sampel hilang atau terdistorsi.
- **I²S/PDM + DMA + *double buffering*:**
  - perangkat keras mengambil sampel dengan *clock* tepat dan DMA mengisi *buffer* A;
  - saat A penuh, DMA pindah ke *buffer* B dan interupsi memberi tahu *task* pemroses (*notification*);
  - *task* memproses A (MFCC + inferensi) selama B terisi, lalu bergantian.
- **Mengapa lebih andal:** CPU tidak terlibat per sampel, *jitter* sampling hampir nol, dan CPU punya satu periode *buffer* penuh untuk memproses.
- **Syarat:** waktu proses per *buffer* harus lebih kecil dari durasi *buffer*. Ini sama dengan pola *continuous inference* di Edge Impulse.

**47. Arsitektur firmware tim.**
- **Lapisan:**
  - *driver* (sensor, motor, display: hanya akses perangkat keras);
  - *service* (filter, kendali, komunikasi, logging);
  - aplikasi (*state machine*, *task* RTOS).
  - Setiap modul punya *header* dengan antarmuka yang jelas dan tidak mengakses variabel global modul lain. Data lewat *queue* atau fungsi.
- **Pembagian kerja:** per modul.
- **Git:**
  - satu repositori;
  - *branch* per fitur, *pull request* dan *review* sebelum *merge* ke `main`;
  - *commit* kecil dengan pesan jelas;
  - `main` selalu bisa dikompilasi.
- **Uji tanpa perangkat keras:**
  - Wokwi untuk ESP32/STM32 dengan sensor virtual;
  - model *plant* tersimulasi (motor orde 1) untuk menguji PI;
  - *unit test* logika murni (*state machine*, filter) di PC;
  - *driver* tiruan (*mock*) yang mengembalikan data rekaman.

**48. Debugging tanpa debugger.**
1. Baca dan catat ***reset reason*** (`esp_reset_reason()`) dan seluruh pesan *panic*: jenis eksepsi, alamat PC, *backtrace*.
2. Terjemahkan *backtrace* ke baris kode dengan alat *decoder* (ESP Exception Decoder, `addr2line`).
3. Cek ***stack*** setiap *task* dengan `uxTaskGetStackHighWaterMark()`, dicetak berkala, dan cek ***heap*** dengan `esp_get_free_heap_size()` / `esp_get_minimum_free_heap_size()`. Bila memori bebas turun terus, ada kebocoran atau fragmentasi.
4. Tambahkan *log* dengan *timestamp* di titik penting, dan *assert*.
5. Pakai GPIO + *logic analyzer* untuk melihat urutan *task* dan ISR sebelum *crash*.
6. Persempit masalah: matikan modul satu per satu (Wi-Fi, sensor), lalu percepat reproduksi dengan *stress test*.
7. Penyebab yang sering ditemukan:
   - *stack* kecil;
   - akses *pointer* invalid;
   - fungsi tidak aman dipanggil dari ISR;
   - *task watchdog* karena *task* tidak pernah *blocked*;
   - fragmentasi `String`;
   - tegangan *drop* saat Wi-Fi menyala (*brownout*).

**49. Node bertenaga surya.**
- **Kebutuhan harian:** 2 mA × 24 jam = **48 mAh/hari**.
- **Otonomi 3 hari:** 144 mAh. Dengan kedalaman pengosongan aman 80% dan cadangan untuk penuaan dan suhu rendah: 144 / 0,8 = 180 mAh minimum. Pilih sel Li-ion **≥ 500 mAh** (mis. 18650 2000 mAh memberi margin besar).
- **Panel:**
  - setelah periode mendung, panel harus memulihkan defisit sambil memasok kebutuhan harian. Misal pemulihan dalam 3 hari: 48 + 48 = 96 mAh/hari ke baterai;
  - dengan efisiensi 70%: 96 / 0,7 ≈ 137 mAh/hari dari panel;
  - dengan 4 jam matahari efektif: arus sekitar **35 mA**;
  - pilih panel 5–6 V, 100 mA (0,5–0,6 W). Ini memberi sekitar 4 × 100 × 0,7 = 280 mAh/hari, margin untuk debu dan sudut.
- **Komponen pengisian:**
  - pengisi Li-ion untuk panel surya (mis. CN3791 dengan MPPT, atau TP4056 dengan dioda);
  - proteksi baterai (BMS);
  - regulator LDO/*buck* dengan arus diam rendah;
  - opsional: pemantau tegangan baterai.

**50. Papan antarmuka LED matriks.**
- **Alternatif 1: *shift register* atau *IO expander*.** Sinyal data, *clock*, *latch*, alamat, dan OE dihasilkan lewat 74HC595 dan sejenisnya, dikendalikan dengan SPI.
  - Pin MCU turun menjadi sekitar 3–4 (SPI + *latch*).
  - *Refresh* masih dikerjakan MCU utama, tetapi SPI + DMA bisa membuatnya ringan.
  - Biaya rendah, rangkaian sederhana.
  - CPU utama tetap terikat waktu *refresh* (625 µs per baris).
- **Alternatif 2: MCU kecil sebagai *co-processor*.** Contoh: RP2040 dengan PIO, atau STM32 kecil. Ia menyimpan *framebuffer* dan menjalankan *refresh* sendiri. MCU utama hanya mengirim gambar atau teks lewat UART/I²C/SPI.
  - Pin MCU utama hanya 2–4.
  - Beban *refresh* di CPU utama nol.
  - *Refresh* stabil walaupun Wi-Fi aktif.
  - Biaya dan kerumitan lebih tinggi: dua *firmware* dan protokol perintah.
- **Rekomendasi:** pilihan 2 bila ESP32-S3 juga menjalankan Wi-Fi dan AI, pilihan 1 untuk biaya minimum. Terima pilihan lain dengan alasan yang baik.
