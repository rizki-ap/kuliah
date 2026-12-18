# Panduan Studi Kasus: Kendali Posisi/Kecepatan Motor DC dengan Encoder

**Mata kuliah Sistem Tertanam (ABK3HAB2) · S1 Teknik Elektro · Telkom University**
*Dipakai pada minggu 5, 11, dan 12. Tema ini juga boleh dipilih untuk proyek tim.*

> **Catatan dosen:** kode contoh di panduan ini belum diuji pada perangkat keras. Uji dulu di papan dan motor yang dipakai di kelas (lihat isu #18 di `revising_embedded_telu.md`), lalu hapus catatan ini.

---

## 1. Tujuan

Setelah mengerjakan studi kasus ini, mahasiswa mampu:
1. Menggerakkan motor DC dengan PWM dan membaca posisi/kecepatannya dari *encoder* kuadratur (minggu 5).
2. Menjalankan loop kendali PI kecepatan pada periode *sampling* tetap, lalu mengamati pengaruh periode *sampling* dan *jitter* (minggu 11).
3. Memecah sistem kendali menjadi beberapa *task* RTOS yang berkomunikasi lewat *queue* (minggu 12).
4. Mengembangkan inovasi sendiri dari contoh yang ada (bagian 8).

Contoh program ditulis agar **sketsa yang sama berjalan di STM32 BlackPill dan XIAO ESP32-S3 Sense**. Bagian yang berbeda antar-arsitektur ditandai dengan `#if defined(ARDUINO_ARCH_STM32)` / `ARDUINO_ARCH_ESP32`. Perhatikan bagian-bagian ini: di situlah batas lapisan abstraksi Arduino terlihat.

---

## 2. Perangkat

| Komponen | Keterangan |
|---|---|
| Papan | STM32 BlackPill (minggu 5) atau XIAO ESP32-S3 Sense (minggu 11–12) |
| Motor DC kecil dengan *encoder* | Mis. motor gir 6–12 V dengan *encoder* Hall dua kanal (A/B). Catat **PPR** *encoder* dan **rasio gir** motor. |
| *Driver* motor | Mis. TB6612FNG (disarankan untuk motor kecil) atau L298N. Masukan logika harus menerima 3,3 V. |
| Catu daya motor | Terpisah dari USB, sesuai tegangan motor. **Ground catu daya motor, *driver*, dan papan harus disatukan.** |
| Lainnya | *Breadboard*, kabel, *logic analyzer* |

Set motor + *driver* disediakan dosen (2–3 set) dan dipakai bergiliran. **Untuk latihan di rumah tanpa motor**, aktifkan simulasi *plant* (`USE_SIM_PLANT 1`, lihat bagian 4).

### Sambungan pin

| Sinyal | STM32 BlackPill | XIAO ESP32-S3 Sense | Keterangan |
|---|---|---|---|
| Encoder A | PA6 | D0 | Bisa juga dibaca dengan mode *encoder* TIM3 (khusus STM32) |
| Encoder B | PA7 | D1 | |
| PWM *driver* | PA8 (TIM1) | D3 | 20 kHz, 10 bit |
| IN1 *driver* | PB12 | D8 | Arah putaran |
| IN2 *driver* | PB13 | D9 | Arah putaran |
| STBY (khusus TB6612) | PB14 | ke 3,3 V | Harus HIGH agar *driver* aktif |
| Pin *debug* | PB15 | D6 | Di-*toggle* saat langkah kendali, diamati dengan *logic analyzer* |

Catatan XIAO: D8–D10 dipakai juga oleh kartu SD pada papan Sense. Jika kartu SD dipakai, pindahkan IN1/IN2 ke D4/D5 (selama I²C tidak dipakai). D6 dipakai sebagai pin *debug*; pastikan menu **Tools → USB CDC On Boot: Enabled** agar `Serial` lewat USB, bukan lewat pin D6/D7.

Catatan BlackPill: unggah program lewat USB DFU (menu **Tools → Upload method: STM32CubeProgrammer (DFU)**, perlu STM32CubeProgrammer terpasang). Tahan tombol BOOT0 sambil menekan NRST untuk masuk mode DFU.

**Keselamatan:** jangan memutar motor tanpa beban terlalu lama pada tegangan penuh; lepas catu daya motor sebelum mengubah kabel; jangan sambungkan keluaran *encoder* 5 V langsung ke pin 3,3 V tanpa memeriksa tegangannya.

---

## 3. Teori singkat (pengingat dari Sistem Kendali)

**Encoder kuadratur.** Dua sinyal A dan B berbeda fase 90°. Dengan menghitung setiap perubahan A dan B (dekode ×4), jumlah hitungan per putaran poros keluaran adalah

`CPR = PPR × 4 × rasio_gir`

Kecepatan (rpm) dihitung dari selisih hitungan dalam satu periode *sampling* `Ts`:

`rpm = (Δcount / CPR) × (60 / Ts)`

**Model motor sederhana (orde satu).** Dari tegangan (*duty*) `u` ke kecepatan `ω`: `τ·dω/dt + ω = K·u`. `K` = kecepatan maksimum (rpm) pada *duty* penuh, `τ` = konstanta waktu mekanik. Keduanya bisa diperkirakan dari uji tangga pada minggu 5.

**PI diskrit (bentuk posisi) dengan *anti-windup*.**
```
e[k] = sp − ω[k]
u[k] = Kp·e[k] + I[k]
I[k+1] = I[k] + Ki·e[k]·Ts      (hanya jika u tidak jenuh)
u dibatasi pada −1 … +1
```
Titik awal penalaan untuk model orde satu: pilih `Ki/Kp = 1/τ`, lalu naikkan `Kp` sampai respons cukup cepat tanpa osilasi.

**Memilih `Ts`.** Aturan praktis: `Ts` sekitar 1/10 sampai 1/20 dari konstanta waktu sistem lingkar tertutup. `Ts` terlalu besar membuat respons lambat atau berosilasi; *jitter* (variasi waktu eksekusi langkah kendali) membuat `Ts` yang sebenarnya tidak konstan. Minggu 11 mengukur keduanya.

---

## 4. Kode bersama: `motor_hw.h`

Di Arduino IDE, buat *tab* baru (ikon ⋯ → *New Tab*) bernama `motor_hw.h` di setiap sketsa, lalu salin kode di bawah. Ketiga contoh sketsa memakai berkas ini.

```cpp
// motor_hw.h — pin, encoder, PWM, dan simulasi plant
// Dipakai bersama oleh contoh 1, 2, dan 3. Berjalan di STM32duino dan ESP32 Arduino core.
#pragma once
#include <Arduino.h>

// ---------- Pilihan ----------
#ifndef USE_SIM_PLANT
#define USE_SIM_PLANT 0      // 1 = motor disimulasikan (latihan tanpa perangkat), 0 = motor nyata
#endif
// #define USE_TIM3_ENCODER  // khusus STM32: hitung encoder dengan perangkat keras (mode encoder TIM3)

// ---------- Pin (sesuaikan dengan rangkaian) ----------
#if defined(ARDUINO_ARCH_STM32)
const int PIN_ENC_A = PA6, PIN_ENC_B = PA7;
const int PIN_PWM = PA8, PIN_IN1 = PB12, PIN_IN2 = PB13, PIN_STBY = PB14, PIN_DBG = PB15;
#elif defined(ARDUINO_ARCH_ESP32)
const int PIN_ENC_A = D0, PIN_ENC_B = D1;
const int PIN_PWM = D3, PIN_IN1 = D8, PIN_IN2 = D9, PIN_STBY = -1, PIN_DBG = D6;  // STBY ke 3,3 V
#else
#error "Contoh ini untuk STM32duino atau ESP32 Arduino core"
#endif

// ---------- Parameter motor (SESUAIKAN) ----------
const float COUNTS_PER_REV = 11.0f * 4.0f * 34.0f;  // PPR x 4 x rasio gir
const uint32_t PWM_FREQ = 20000;                     // Hz
const int PWM_BITS = 10;
const int PWM_MAX = (1 << PWM_BITS) - 1;

// ---------- Encoder dengan interupsi (portabel) ----------
#if defined(ARDUINO_ARCH_ESP32)
#define ISR_ATTR IRAM_ATTR      // ISR ESP32 sebaiknya berada di IRAM
#else
#define ISR_ATTR
#endif

volatile int32_t encCount = 0;
volatile uint8_t encState = 0;
// Tabel dekode x4: indeks = (keadaan_lama << 2) | keadaan_baru, keadaan = (A << 1) | B
const int8_t QDEC[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};

void ISR_ATTR encoderISR() {
  uint8_t s = (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B);
  encCount += QDEC[(encState << 2) | s];
  encState = s;
}

#if defined(USE_TIM3_ENCODER) && defined(ARDUINO_ARCH_STM32)
// Mode encoder TIM3 pada PA6 (TIM3_CH1) dan PA7 (TIM3_CH2), AF2, akses register langsung.
// Jangan memakai analogWrite pada pin TIM3 lain (mis. PB0, PB1, PB4, PB5) bila opsi ini aktif.
void tim3EncoderBegin() {
  RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;
  RCC->APB1ENR |= RCC_APB1ENR_TIM3EN;
  GPIOA->MODER = (GPIOA->MODER & ~((3u << 12) | (3u << 14))) | (2u << 12) | (2u << 14);  // mode AF
  GPIOA->AFR[0] = (GPIOA->AFR[0] & ~((0xFu << 24) | (0xFu << 28))) | (2u << 24) | (2u << 28);  // AF2
  GPIOA->PUPDR = (GPIOA->PUPDR & ~((3u << 12) | (3u << 14))) | (1u << 12) | (1u << 14);  // pull-up
  TIM3->CR1 = 0;
  TIM3->CCMR1 = (1u << TIM_CCMR1_CC1S_Pos) | (1u << TIM_CCMR1_CC2S_Pos)    // CH1<-TI1, CH2<-TI2
              | (3u << TIM_CCMR1_IC1F_Pos) | (3u << TIM_CCMR1_IC2F_Pos);   // filter masukan
  TIM3->CCER &= ~(TIM_CCER_CC1P | TIM_CCER_CC2P);                         // polaritas normal
  TIM3->SMCR = (TIM3->SMCR & ~TIM_SMCR_SMS) | (3u << TIM_SMCR_SMS_Pos);   // mode encoder 3 (x4)
  TIM3->ARR = 0xFFFF;
  TIM3->CNT = 0;
  TIM3->CR1 |= TIM_CR1_CEN;
}
#endif

void encoderBegin() {
#if defined(USE_TIM3_ENCODER) && defined(ARDUINO_ARCH_STM32)
  tim3EncoderBegin();
#else
  pinMode(PIN_ENC_A, INPUT_PULLUP);
  pinMode(PIN_ENC_B, INPUT_PULLUP);
  encState = (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B);
  attachInterrupt(digitalPinToInterrupt(PIN_ENC_A), encoderISR, CHANGE);
  attachInterrupt(digitalPinToInterrupt(PIN_ENC_B), encoderISR, CHANGE);
#endif
}

// Posisi encoder dalam hitungan. Membaca int32 yang sejajar bersifat atomik di Cortex-M4 dan Xtensa,
// jadi tidak perlu mematikan interupsi. (Bahas di minggu 9: kapan ini TIDAK cukup?)
int32_t encoderRead() {
#if defined(USE_TIM3_ENCODER) && defined(ARDUINO_ARCH_STM32)
  static uint16_t last = 0;
  static int32_t total = 0;
  uint16_t now = (uint16_t)TIM3->CNT;
  total += (int16_t)(now - last);   // menangani limpahan (wrap) pencacah 16-bit
  last = now;
  return total;
#else
  return encCount;
#endif
}

// ---------- PWM: API berbeda per arsitektur ----------
void pwmBegin() {
#if defined(ARDUINO_ARCH_STM32)
  analogWriteResolution(PWM_BITS);
  analogWriteFrequency(PWM_FREQ);
#elif defined(ESP_ARDUINO_VERSION_MAJOR) && ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcAttach(PIN_PWM, PWM_FREQ, PWM_BITS);       // ESP32 Arduino core 3.x
#else
  ledcSetup(0, PWM_FREQ, PWM_BITS);               // ESP32 Arduino core 2.x
  ledcAttachPin(PIN_PWM, 0);
#endif
}

void pwmWrite(int duty) {
#if defined(ARDUINO_ARCH_STM32)
  analogWrite(PIN_PWM, duty);
#elif defined(ESP_ARDUINO_VERSION_MAJOR) && ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcWrite(PIN_PWM, duty);
#else
  ledcWrite(0, duty);
#endif
}

void motorBegin() {
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  pinMode(PIN_DBG, OUTPUT);
  if (PIN_STBY >= 0) { pinMode(PIN_STBY, OUTPUT); digitalWrite(PIN_STBY, HIGH); }
  pwmBegin();
}

// u = -1.0 ... +1.0 (tanda = arah, besar = duty)
void setMotor(float u) {
  static int lastDuty = -1;
  static bool lastFwd = true;
  u = constrain(u, -1.0f, 1.0f);
  bool fwd = (u >= 0);
  int duty = (int)(fabsf(u) * PWM_MAX);
  if (fwd != lastFwd || lastDuty < 0) {
    digitalWrite(PIN_IN1, fwd ? HIGH : LOW);
    digitalWrite(PIN_IN2, fwd ? LOW : HIGH);
    lastFwd = fwd;
  }
  if (duty != lastDuty) { pwmWrite(duty); lastDuty = duty; }   // hanya tulis bila berubah
}

// ---------- Simulasi plant motor (orde satu) ----------
// Dipakai bila USE_SIM_PLANT = 1. Ubah K dan TAU agar mirip motor hasil uji tangga.
const float SIM_K = 300.0f;    // rpm pada duty penuh
const float SIM_TAU = 0.15f;   // detik
float simRpm = 0.0f, simRev = 0.0f;

void simStep(float u, float dt) {
  simRpm += (SIM_K * u - simRpm) * dt / SIM_TAU;
  simRev += simRpm / 60.0f * dt;
}

// Ukur kecepatan (rpm) dan posisi (derajat) satu kali per periode sampling dt (detik).
// Mode nyata: dari encoder. Mode simulasi: dari model (u = keluaran langkah sebelumnya).
void measure(float uPrev, float dt, float &rpm, float &deg) {
#if USE_SIM_PLANT
  simStep(uPrev, dt);
  rpm = simRpm;
  deg = simRev * 360.0f;
#else
  static int32_t lastCount = 0;
  int32_t c = encoderRead();
  rpm = ((c - lastCount) / COUNTS_PER_REV) * (60.0f / dt);
  deg = (c / COUNTS_PER_REV) * 360.0f;
  lastCount = c;
#endif
}
```

---

## 5. Contoh 1 (minggu 5): uji loop terbuka, baca encoder

Tujuan: memastikan arah putaran dan tanda hitungan *encoder* cocok, mengukur `K` dan `τ` dari uji tangga.

```cpp
// contoh1_loop_terbuka.ino — Minggu 5 (STM32 BlackPill; juga jalan di XIAO ESP32-S3)
#include "motor_hw.h"

const uint32_t TS_US = 20000;        // periode pengukuran 20 ms
uint32_t nextT;
float uNow = 0.0f;

void setup() {
  Serial.begin(115200);
  motorBegin();
  encoderBegin();
  setMotor(0);
  nextT = micros();
}

void loop() {
  // Urutan duty: 0 -> 30% -> 60% -> -60%, masing-masing 2 detik (uji tangga)
  static const float steps[] = {0.0f, 0.3f, 0.6f, -0.6f};
  uNow = steps[(millis() / 2000) % 4];
  setMotor(uNow);

  if ((int32_t)(micros() - nextT) >= 0) {
    nextT += TS_US;
    float rpm, deg;
    measure(uNow, TS_US * 1e-6f, rpm, deg);
    Serial.print("duty:"); Serial.print(uNow * 100.0f);
    Serial.print(" rpm:"); Serial.println(rpm);   // buka Serial Plotter
  }
}
```

**Tugas minggu 5 (opsi a)**
1. Jalankan, buka Serial Plotter. Jika rpm bernilai negatif saat duty positif, tukar kabel A/B *encoder* (atau IN1/IN2).
2. Dari respons tangga 0 → 60%, perkirakan `K` (rpm per duty penuh) dan `τ` (waktu mencapai 63% kecepatan akhir).
3. Aktifkan `#define USE_TIM3_ENCODER` (STM32) dan bandingkan hasilnya dengan versi interupsi. Ukur beban CPU: *toggle* `PIN_DBG` di dalam `encoderISR()` dan amati dengan *logic analyzer* pada kecepatan tinggi.
4. Laporkan: grafik, nilai `K` dan `τ`, serta perbandingan interupsi vs mode *encoder* perangkat keras.

---

## 6. Contoh 2 (minggu 11): kendali PI kecepatan dengan periode *sampling* tetap

Tujuan: menjalankan loop kendali sebagai tugas periodik, mengukur *jitter*, dan membandingkan beberapa periode *sampling*.

```cpp
// contoh2_kendali_pi.ino — Minggu 11 (XIAO ESP32-S3; juga jalan di STM32 BlackPill)
// Perintah Serial (akhiri dengan Enter):
//   s 150        -> setpoint 150 rpm
//   t 20         -> periode sampling 20 ms
//   k 0.003 0.02 -> Kp Ki
#define USE_SIM_PLANT 1      // ubah ke 0 bila memakai motor nyata
#include "motor_hw.h"

float sp = 0.0f;              // setpoint (rpm)
float Kp = 0.003f, Ki = 0.02f;
float integ = 0.0f, u = 0.0f;
uint32_t tsUs = 10000;        // 10 ms
uint32_t nextT;

float piStep(float e, float dt) {
  float uUnsat = Kp * e + integ + Ki * e * dt;
  float uSat = constrain(uUnsat, -1.0f, 1.0f);
  if (uSat == uUnsat) integ += Ki * e * dt;   // anti-windup: integrasi bersyarat
  return uSat;
}

void readCommand() {
  if (!Serial.available()) return;
  String line = Serial.readStringUntil('\n');
  char c = line.charAt(0);
  if (c == 's') sp = line.substring(2).toFloat();
  else if (c == 't') { tsUs = (uint32_t)(line.substring(2).toFloat() * 1000); nextT = micros(); }
  else if (c == 'k') {
    int sp2 = line.indexOf(' ', 2);
    Kp = line.substring(2, sp2).toFloat();
    Ki = line.substring(sp2 + 1).toFloat();
    integ = 0;
  }
}

void setup() {
  Serial.begin(115200);
  Serial.setTimeout(20);
  motorBegin();
  encoderBegin();
  setMotor(0);
  nextT = micros();
}

void loop() {
  readCommand();
  uint32_t now = micros();
  if ((int32_t)(now - nextT) >= 0) {
    int32_t jitterUs = (int32_t)(now - nextT);   // keterlambatan terhadap jadwal
    nextT += tsUs;
    digitalWrite(PIN_DBG, HIGH);                 // awal langkah kendali (lihat di logic analyzer)
    float dt = tsUs * 1e-6f;
    float rpm, deg;
    measure(u, dt, rpm, deg);
    u = piStep(sp - rpm, dt);
    setMotor(u);
    digitalWrite(PIN_DBG, LOW);                  // akhir langkah kendali -> lebar pulsa = waktu eksekusi
    Serial.print("sp:"); Serial.print(sp);
    Serial.print(" rpm:"); Serial.print(rpm);
    Serial.print(" u%:"); Serial.print(u * 100.0f);
    Serial.print(" jitter_us:"); Serial.println(jitterUs);
  }
}
```

**Tugas minggu 11**
1. Dengan simulasi (di rumah) lalu dengan motor nyata (bergiliran): beri setpoint tangga 0 → 150 rpm, catat waktu naik dan *overshoot*.
2. Ulangi untuk `t 2`, `t 10`, `t 50`, `t 100`. Pada periode berapa respons mulai memburuk? Hubungkan dengan `τ` dari minggu 5.
3. Ukur waktu eksekusi langkah kendali (lebar pulsa `PIN_DBG`) dan *jitter*. Mengapa `Serial.print` memperbesar *jitter*? Coba cetak hanya setiap 10 sampel.
4. Masukkan langkah kendali ke analisis kelayakan penjadwalan tugas proyek (periode = `Ts`, waktu eksekusi = hasil ukur).

---

## 7. Contoh 3 (minggu 12): kendali motor dengan FreeRTOS

Tujuan: memisahkan sistem menjadi *task* kendali (periodik, prioritas tinggi), *task* perintah, dan *task* telemetri yang berkomunikasi lewat *queue*.

```
 Serial ──► [commandTask] ──qCmd (panjang 1, overwrite)──► [controlTask, periodik Ts] ──► PWM
                                                               │
                                                               └─qTel (panjang 32)──► [telemetryTask] ──► Serial
```

```cpp
// contoh3_kendali_rtos.ino — Minggu 12 (XIAO ESP32-S3; STM32 perlu pustaka STM32FreeRTOS)
// Perintah Serial:  s 150  -> kecepatan 150 rpm     p 360 -> posisi 360 derajat
#define USE_SIM_PLANT 1
#if defined(ARDUINO_ARCH_STM32)
#include <STM32FreeRTOS.h>
#endif
#include "motor_hw.h"

const uint32_t TS_MS = 10;                 // periode task kendali

struct Command { uint8_t mode; float value; };          // mode 0 = kecepatan (rpm), 1 = posisi (derajat)
struct Sample  { uint32_t tMs; uint8_t mode; float sp, rpm, deg, u; int32_t jitterUs; };

QueueHandle_t qCmd, qTel;
volatile uint32_t droppedSamples = 0;

// Pengendali
float Kp = 0.003f, Ki = 0.02f, integ = 0.0f;     // PI kecepatan
float Kpp = 0.01f, Kdp = 0.002f;                 // PD posisi (per derajat, per rpm)

float speedPI(float e, float dt) {
  float uUnsat = Kp * e + integ + Ki * e * dt;
  float uSat = constrain(uUnsat, -1.0f, 1.0f);
  if (uSat == uUnsat) integ += Ki * e * dt;
  return uSat;
}

void controlTask(void *) {
  Command cmd = {0, 0.0f};
  float u = 0.0f;
  const float dt = TS_MS * 1e-3f;
  TickType_t lastWake = xTaskGetTickCount();
  uint32_t expected = micros() + TS_MS * 1000;
  for (;;) {
    vTaskDelayUntil(&lastWake, pdMS_TO_TICKS(TS_MS));
    uint32_t now = micros();
    int32_t jitter = (int32_t)(now - expected);
    expected += TS_MS * 1000;
    digitalWrite(PIN_DBG, HIGH);

    Command c;
    if (xQueuePeek(qCmd, &c, 0) == pdTRUE) {
      if (c.mode != cmd.mode) integ = 0.0f;     // reset integrator saat ganti mode
      cmd = c;
    }
    float rpm, deg;
    measure(u, dt, rpm, deg);
    if (cmd.mode == 0) u = speedPI(cmd.value - rpm, dt);
    else               u = constrain(Kpp * (cmd.value - deg) - Kdp * rpm, -1.0f, 1.0f);
    setMotor(u);

    digitalWrite(PIN_DBG, LOW);
    Sample s = {millis(), cmd.mode, cmd.value, rpm, deg, u, jitter};
    if (xQueueSend(qTel, &s, 0) != pdTRUE) droppedSamples++;   // jangan pernah menunggu di task kendali
  }
}

void commandTask(void *) {
  char buf[32];
  uint8_t n = 0;
  for (;;) {
    while (Serial.available()) {
      char ch = Serial.read();
      if (ch == '\n' || ch == '\r') {
        if (n > 0) {
          buf[n] = 0;
          Command c = {(uint8_t)(buf[0] == 'p' ? 1 : 0), (float)atof(buf + 1)};
          if (buf[0] == 's' || buf[0] == 'p') xQueueOverwrite(qCmd, &c);
          n = 0;
        }
      } else if (n < sizeof(buf) - 1) {
        buf[n++] = ch;
      }
    }
    vTaskDelay(pdMS_TO_TICKS(20));
  }
}

void telemetryTask(void *) {
  Sample s;
  uint32_t k = 0;
  for (;;) {
    if (xQueueReceive(qTel, &s, portMAX_DELAY) == pdTRUE && (k++ % 5) == 0) {   // cetak 1 dari 5
      Serial.print("sp:"); Serial.print(s.sp);
      Serial.print(s.mode == 0 ? " rpm:" : " deg:"); Serial.print(s.mode == 0 ? s.rpm : s.deg);
      Serial.print(" u%:"); Serial.print(s.u * 100.0f);
      Serial.print(" jitter_us:"); Serial.print(s.jitterUs);
      Serial.print(" dropped:"); Serial.println(droppedSamples);
    }
  }
}

void setup() {
  Serial.begin(115200);
  motorBegin();
  encoderBegin();
  setMotor(0);
  qCmd = xQueueCreate(1, sizeof(Command));
  qTel = xQueueCreate(32, sizeof(Sample));
  Command c0 = {0, 0.0f};
  xQueueOverwrite(qCmd, &c0);
#if defined(ARDUINO_ARCH_ESP32)
  xTaskCreatePinnedToCore(controlTask, "ctrl", 4096, NULL, 3, NULL, 1);    // inti 1, prioritas tinggi
  xTaskCreatePinnedToCore(commandTask, "cmd", 4096, NULL, 1, NULL, 0);
  xTaskCreatePinnedToCore(telemetryTask, "tel", 4096, NULL, 1, NULL, 0);
#else
  xTaskCreate(controlTask, "ctrl", 512, NULL, 3, NULL);                    // ukuran stack dalam word
  xTaskCreate(commandTask, "cmd", 384, NULL, 1, NULL);
  xTaskCreate(telemetryTask, "tel", 512, NULL, 1, NULL);
  vTaskStartScheduler();                                                   // STM32: tidak kembali
#endif
}

void loop() {
#if defined(ARDUINO_ARCH_ESP32)
  vTaskDelete(NULL);   // loop() tidak dipakai; semua pekerjaan ada di task
#endif
}
```

**Tugas minggu 12**
1. Jalankan mode kecepatan (`s 150`) lalu posisi (`p 360`, `p 0`). Amati respons di Serial Plotter.
2. Ukur *jitter* task kendali dengan dan tanpa beban tambahan: buat *task* keempat berprioritas rendah yang menghitung sesuatu terus-menerus. Apa yang terjadi bila prioritasnya dinaikkan melebihi *task* kendali?
3. Kecilkan `qTel` menjadi 4. Kapan `dropped` naik? Mengapa *task* kendali tidak boleh menunggu *queue*?
4. Ubah `TS_MS` (mis. 2, 10, 50) dan hubungkan hasilnya dengan analisis minggu 11.

---

## 8. Eksplorasi dan inovasi (bahan proyek)

Pilih satu atau lebih, atau usulkan ide sendiri:

| Ide | Konsep yang dilatih |
|---|---|
| Profil gerak trapesium (percepatan terbatas) untuk kendali posisi | Perencanaan gerak, kendali posisi |
| *Feedforward* dari model `K`, `τ` ditambah PI | Desain kendali, identifikasi sistem |
| Penalaan otomatis sederhana (mis. relay *auto-tune*) | Identifikasi sistem, FSM |
| PID dengan aritmetika *fixed-point* (Q15) dan perbandingan waktu eksekusi | Matematika di sistem tertanam (White bab 12) |
| Sinkronisasi dua motor (master–slave) | RTOS, beberapa loop kendali |
| Deteksi anomali motor dari suara dengan mikrofon XIAO + Edge Impulse | Inferensi ML di perangkat (minggu 13) |
| Mode hemat daya: motor berhenti → MCU *light sleep*, bangun dari *encoder* | Manajemen daya (minggu 14) |
| *Watchdog* dan kondisi *fail-safe* (motor berhenti jika *encoder* hilang/macet) | Keandalan (minggu 15) |
| Menampilkan kecepatan/posisi di panel LED matriks | Gabungan dua studi kasus (STM32) |
| *Porting* `encoderRead()` ESP32 ke periferal *pulse counter* (PCNT) | Perbedaan periferal antar-arsitektur |

Untuk proyek tim, ingat aturannya: STM32 BlackPill atau XIAO ESP32-S3 Sense, **wajib memakai RTOS**.

---

## 9. Yang dikumpulkan setiap minggu

- Grafik dari Serial Plotter (tangkapan layar) dan tabel hasil ukur.
- Tangkapan *logic analyzer* (pulsa `PIN_DBG`) untuk waktu eksekusi dan *jitter*.
- Sketsa yang dipakai (termasuk perubahan pada `motor_hw.h`) dan penjelasan singkat apa yang diubah dan mengapa.
