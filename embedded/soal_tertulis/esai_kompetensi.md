# Soal Ujian Lisan Sistem Tertanam (Set 2)

**Mata kuliah Sistem Tertanam · S1 Teknik Elektro · Telkom University**

**Format:** ujian lisan. Setiap soal dijawab dalam waktu sekitar **2 menit**. Kertas coretan boleh dipakai untuk hitungan singkat; tidak perlu kalkulator. Jelaskan alasan kalian dengan suara keras: penguji menilai cara berpikir, bukan hanya jawaban akhir.

Papan acuan:
- **STM32F411 (BlackPill):** Cortex-M4F, 100 MHz, flash 512 KB, SRAM 128 KB.
- **XIAO ESP32-S3 Sense:** dual-core 240 MHz, SRAM 512 KB, PSRAM 8 MB, flash 8 MB, 11 GPIO.

---

## Bagian A: Istilah

1. Apa beda *firmware* dan *software* aplikasi, dan apa peran HAL? Berikan contoh pada Arduino dengan STM32.
2. Untuk apa PLL di dalam mikrokontroler, padahal sudah ada kristal?
3. Sebutkan operasi C untuk men-*set*, meng-*clear*, dan men-*toggle* bit ke-5 sebuah register.
4. Mengapa jalur I²C memakai keluaran *open-drain* dengan resistor *pull-up*?
5. Apa itu *race condition*? Berikan contoh dalam program RTOS dan cara mencegahnya.
6. Kapan *task notification* lebih tepat dipakai daripada *semaphore* atau *queue*?
7. Apa itu WCET, dan mengapa analisis *real-time* memakai WCET, bukan waktu rata-rata?
8. Mengapa bilangan *fixed-point* masih dipakai pada mikrokontroler tanpa FPU?
9. Apa beda *light sleep* dan *deep sleep* pada ESP32, dan apa yang hilang saat *deep sleep*?
10. Apa itu *overfitting*, dan bagaimana dataset *validation* membantu mendeteksinya?

## Bagian B: Konsep dasar

11. Ceritakan secara singkat apa yang terjadi sejak mikrokontroler di-*reset* sampai `setup()` dijalankan.
12. Mengapa penggunaan `String` atau `malloc` berulang berbahaya untuk perangkat yang berjalan berbulan-bulan?
13. Apa yang terjadi bila interupsi berprioritas tinggi datang saat ISR berprioritas rendah sedang berjalan?
14. Mengapa pengecekan `millis()` di `loop()` tidak cocok untuk sampling tepat 1 kHz? Apa alternatifnya?
15. Apa itu *aliasing*, dan mengapa dibutuhkan filter *anti-aliasing* sebelum ADC?
16. Mengapa motor tidak boleh dihubungkan langsung ke pin GPIO? Apa fungsi dioda *flyback*?
17. Sebuah sensor 5 V akan dihubungkan ke ESP32. Apa risikonya, dan bagaimana solusinya?
18. Sebutkan status *task* di FreeRTOS. Mengapa setiap *task* harus sempat masuk status *blocked*?
19. Apa gejala *stack overflow* pada sebuah *task*, dan bagaimana cara mendeteksinya?
20. Pada ESP32-S3, mengapa *task* yang kritis terhadap waktu ditempatkan di inti yang berbeda dari Wi-Fi?
21. Apa akibatnya bila waktu sampling Ts pada kendali digital terlalu besar, dan bila terlalu kecil?
22. Bagaimana panel LED matriks yang dipindai baris demi baris bisa tampak menyala semua? Apa penyebab *ghosting*?
23. Apa itu *transfer learning*, dan mengapa berguna bila dataset kita kecil?
24. Kapan kalian memakai klasifikasi gambar, dan kapan FOMO? Berikan contoh masing-masing.
25. Kapan *state machine* lebih tepat daripada *flowchart* dalam desain *firmware*?

## Bagian C: Analisis numerik

26. Kristal HSE 25 MHz, PLL dengan M = 25, N = 200, P = 2 (SYSCLK = HSE / M × N / P). Berapa SYSCLK?
27. Timer di-*clock* 100 MHz dengan PSC = 99. Berapa ARR agar interupsi terjadi pada 1 kHz?
28. Servo membutuhkan sinyal 50 Hz, dan satu *tick* timer = 1 µs. Berapa ARR, dan berapa CCR untuk posisi 90° (pulsa 1,5 ms)?
29. Tegangan baterai maksimum 13,2 V akan diukur dengan ADC 3,3 V. Dengan R2 = 10 kΩ ke *ground*, berapa R1?
30. Sinyal getaran memiliki frekuensi sampai 400 Hz. Berapa frekuensi sampling minimum? Bila disampling 2048 Hz dan dilakukan FFT 2048 titik, berapa resolusi frekuensinya?
31. Sebuah LED (Vf = 2,0 V) dihubungkan ke GPIO 3,3 V untuk arus 10 mA. Berapa resistornya?
32. Motor menarik 1,5 A. Bandingkan rugi daya pada L298N (*drop* 3 V) dan pada MOSFET dengan Rds(on) = 0,05 Ω.
33. Tick FreeRTOS 1 kHz, dan ISR tick memakan 3 µs. Berapa persen waktu CPU yang terpakai? Berapa bila tick dinaikkan menjadi 10 kHz?
34. *Task* sensor mengirim 100 item per detik ke *queue*, dan *task* Wi-Fi paling lambat mengambilnya setiap 3,5 detik. Berapa kapasitas *queue* minimum?
35. Parameter *stack* `2048` pada `xTaskCreate()` di ESP32 dan di STM32 (pustaka STM32FreeRTOS): masing-masing berapa byte?
36. Dua *task*: τ1 (C = 2 ms, T = 5 ms) dan τ2 (C = 4 ms, T = 7 ms). Berapa utilisasinya? Apakah *schedulable* dengan EDF? Dengan RMS, apakah τ2 memenuhi *deadline*?
37. *Task* H butuh 2 ms dengan *deadline* 10 ms. *Task* L memegang *mutex* selama 3 ms, dan *task* M berjalan 6 ms. Berapa waktu respons terburuk H tanpa dan dengan *priority inheritance*?
38. Bobot jaringan saraf bernilai −2 sampai +2 dikuantisasi ke int8 (−127 sampai +127). Berapa kira-kira faktor skalanya, dan berapa kali lipat penghematan memorinya?
39. Model deteksi kata diuji: TP = 45, FN = 5, FP = 10, TN = 140. Berapa *recall* dan *precision*-nya?
40. 50 perangkat masing-masing mengirim pesan 200 byte setiap 10 detik. Berapa laju data totalnya dalam byte per detik?

## Bagian D: Desain solusi

41. Pada pengendali lampu lalu lintas, bagaimana kalian menjamin dua arah tidak pernah hijau bersamaan?
42. Untuk robot penyeimbang diri, berapa periode loop kendali yang kalian pilih, dan bagaimana menggabungkan data akselerometer dan giroskop?
43. Kunci pintu pintar: *fail-safe* atau *fail-secure* saat listrik padam? Kapan masing-masing dipakai? Sebutkan juga satu proteksi terhadap penebakan PIN.
44. Sepuluh sensor suhu berjarak sampai 200 m dari pengendali: Modbus RS-485 atau CAN? Berikan alasannya, dan jelaskan cara mendeteksi sensor yang rusak.
45. Pada perangkat pendeteksi jatuh, bagaimana cara menekan alarm palsu?
46. Kalian merekam audio 16 kHz sambil menjalankan inferensi. Mengapa sebaiknya memakai DMA dan *double buffering*?
47. Tim 3 orang akan membangun *firmware* bersama. Bagaimana membagi kodenya dan bekerja di Git tanpa saling merusak pekerjaan?
48. ESP32 kalian *crash* dengan pesan "Guru Meditation Error" setelah berjalan beberapa jam. Apa tiga langkah pertama kalian?
49. Sebuah node menarik arus rata-rata 2 mA dan harus bertahan 3 hari tanpa matahari. Berapa kapasitas baterai minimum?
50. Panel LED matriks butuh sekitar 13 pin, sedangkan XIAO ESP32-S3 hanya punya 11 GPIO. Sebutkan dua solusi dan kelebihan masing-masing.
