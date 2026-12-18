# Examiner's Guide: Embedded Systems Oral Test (Set 1)

**For the lecturer only. Do not distribute to students.**

## How to run the test

- **Time:** about 2 minutes per question. Stop the student at 3 minutes.
- **Selection:** 50 questions are too many for one student. Draw about **8 questions per student** (about 15–20 minutes):
  - 2 from Part A,
  - 2 from Part B,
  - 2 from Part C,
  - 2 from Part D.
  - Use different questions for students in the same team.
- **Scratch paper:** allowed for Part C. All numbers are chosen so the calculation can be done by hand in under a minute.
- **Follow-up:** each answer below has one follow-up question. Ask it only if the student answers the core correctly with time left; it separates a score of 2 from 3.

**Scoring per question (0–3):**

| Score | Meaning |
|---|---|
| 0 | No answer, or fundamentally wrong |
| 1 | Partly correct, or needs heavy prompting |
| 2 | All core points correct |
| 3 | Core points correct **and** a good answer to the follow-up |

With 8 questions, the maximum is 24 points. Scale to 100.

---

## Part A: Terms and jargon

**1. Embedded system.**
- **Core:** a computer built into a device for a dedicated function. Any three characteristics, each with an example:
  - dedicated function;
  - limited resources (memory, power);
  - interacts with sensors and actuators;
  - real-time constraints;
  - runs unattended for a long time.
- **Follow-up:** "Is a smartphone an embedded system?" Good answer: it contains many embedded systems (modem, camera, power management), but the phone itself is a general-purpose computer.

**2. Microcontroller vs microprocessor.**
- **Core:**
  - a microprocessor is the CPU only, with memory and peripherals outside;
  - a microcontroller has CPU, flash, RAM, and peripherals on one chip;
  - the ESP32-S3 is a microcontroller-class SoC, because it adds Wi-Fi/BLE radios, AI vector instructions, and a PSRAM interface.
- **Follow-up:** "What is the main practical advantage of a microcontroller for a small product?" (low cost, low power, fewer parts, boots instantly)

**3. Hard vs soft real-time.**
- **Core:**
  - hard: a missed deadline means failure or danger, e.g. airbag, motor emergency stop;
  - soft: a late result is still useful, only with lower quality, e.g. audio streaming, UI.
- **Follow-up:** "What is firm real-time?" (a late result is useless but not dangerous, e.g. a late video frame is dropped)

**4. ISR.**
- **Core:** an ISR is a function run by hardware in response to an interrupt. Keep it short because it blocks other interrupts and all tasks, adding latency and jitter. Set a flag or give a notification, then do the work in a task.
- **Follow-up:** "Name one function you should not call inside an ISR." (`delay()`, `Serial.print()`, blocking RTOS calls, `malloc`)

**5. Task, scheduler, tick.**
- **Core:**
  - task: an independent thread with its own stack and priority;
  - scheduler: picks the highest-priority ready task to run;
  - tick: a periodic timer interrupt (e.g. 1 ms) that keeps RTOS time and wakes delayed tasks.
- **Follow-up:** "What is a context switch?" (saving one task's registers and restoring another's)

**6. Semaphore vs mutex.**
- **Core:**
  - a semaphore is for signalling, e.g. an ISR tells a task that data is ready;
  - a mutex is for mutual exclusion around a shared resource, e.g. the I²C bus;
  - a mutex has an owner and supports priority inheritance.
- **Follow-up:** "What is a counting semaphore used for?" (counting events or a pool of identical resources)

**7. Priority inversion.**
- **Core:** a high-priority task waits for a resource held by a low-priority task, while a medium-priority task preempts the low task, so the high task waits indefinitely. With priority inheritance, the low task temporarily gets the high priority and releases the resource quickly.
- **Follow-up:** "Name a famous real case." (Mars Pathfinder, 1997)

**8. Watchdog timer.**
- **Core:** a hardware timer that resets the MCU unless firmware kicks it regularly; it recovers from hangs. The correct way: kick it only when all critical tasks have reported they are alive, not blindly from a timer ISR.
- **Follow-up:** "Why is kicking it from a timer interrupt a bad idea?" (the interrupt keeps running even when the tasks hang, so the watchdog never fires)

**9. PWM and duty cycle.**
- **Core:** a digital signal at a fixed frequency with variable on-time. Duty cycle is on-time divided by period, in %. Applications: motor speed, LED dimming, servo position.
- **Follow-up:** "Why does a motor driver use around 20 kHz?" (above hearing range, so no audible whine, and the motor inductance smooths the current)

**10. int8 quantization and tensor arena.**
- **Core:**
  - int8 quantization: weights and activations stored as 8-bit integers instead of 32-bit floats, about 4× smaller and faster with a small accuracy loss;
  - tensor arena: the RAM buffer that holds intermediate data during inference.
- **Follow-up:** "Which is stored in flash, and which in RAM?" (weights in flash, arena in RAM)

---

## Part B: Basic concepts

**11. Harvard vs von Neumann.**
- **Core:** Cortex-M uses a (modified) Harvard architecture, with separate instruction and data buses, so it fetches code and accesses data at the same time. Result: higher throughput and more predictable timing.
- **Follow-up:** "Why 'modified'?" (there is still one unified address map)

**12. Arduino portability.**
- **Core:** each board has an Arduino core, a hardware abstraction layer that maps `digitalWrite()` and similar functions to that chip's registers. Still different (any one): 5 V vs 3.3 V logic, pin capabilities, ADC resolution, PWM API, memory size, RTOS support.
- **Follow-up:** "What can go wrong if you connect a 5 V sensor output to an ESP32 pin?" (the ESP32 is not 5 V tolerant, so the pin can be damaged)

**13. Encoder: polling or interrupt.**
- **Core:** interrupt, or better a hardware timer in encoder mode. At 20 kHz, polling would miss edges whenever the loop is busy.
- **Follow-up:** "Why is timer encoder mode even better?" (counting happens in hardware with zero CPU load and no missed edges)

**14. `volatile`.**
- **Core:** `volatile` forces the compiler to read the variable from memory each time; otherwise the main code may keep a stale copy in a register. It is not enough for multi-byte variables, because a read can be interrupted halfway (a torn read). Use a critical section.
- **Follow-up:** "How do you make a critical section in Arduino or FreeRTOS?" (`noInterrupts()`/`interrupts()`, `taskENTER_CRITICAL()`)

**15. Switch bounce.**
- **Core:** a mechanical contact opens and closes several times in about 1–20 ms. In software, accept a new state only after it has been stable for, say, 20 ms (or sample every 10 ms and use a counter).
- **Follow-up:** "What is a hardware alternative?" (an RC filter plus a Schmitt trigger)

**16. Super-loop vs RTOS.**
- **Core:**
  - super-loop is enough for simple sequential programs with one timing activity;
  - an RTOS is needed for several activities with different periods, or when blocking operations (Wi-Fi, SD card) must not delay time-critical work.
- **Follow-up:** "What does an RTOS cost you?" (RAM per task, complexity, new bugs such as race conditions and deadlocks)

**17. `vTaskDelay` vs `vTaskDelayUntil`.**
- **Core:** use `vTaskDelayUntil`. It wakes at fixed absolute times, so the period stays constant. `vTaskDelay` waits relative to when it is called, so the period becomes work time + delay and drifts.
- **Follow-up:** "Why does a discrete PI controller care?" (its gains assume a constant sampling time Ts)

**18. RMS priorities.**
- **Core:** the shorter the period, the higher the priority.
- **Follow-up:** "What if a task's deadline is shorter than its period?" (deadline-monotonic: the shorter deadline gets the higher priority)

**19. I²C vs SPI.**
- **Core:**
  - I²C: 2 wires, addressing, up to about 400 kHz–1 MHz; many slow sensors on one bus;
  - SPI: 4 wires plus a chip-select per device, tens of MHz, full duplex; displays, SD cards, fast ADCs.
- **Follow-up:** "Why does I²C need pull-up resistors?" (open-drain lines can only pull low)

**20. CAN robustness.**
- **Core:**
  - differential signalling rejects noise;
  - CRC, ACK, and automatic retransmission;
  - error counters, with a faulty node going bus-off;
  - non-destructive arbitration by message ID.
- **Follow-up:** "What happens when two nodes transmit at the same time?" (the lower ID wins arbitration without corrupting the frame; the other retries)

**21. Open-loop vs closed-loop motor.**
- **Core:** more load torque means more current and more voltage drop, so speed falls, and nothing corrects it in open loop. Closed loop measures speed (encoder) and raises the PWM until the error is zero.
- **Follow-up:** "What else changes open-loop speed?" (battery voltage)

**22. Quadrature direction.**
- **Core:** channels A and B are 90° out of phase. The direction is given by which channel leads; for example, on a rising edge of A, B low means one direction and B high means the other.
- **Follow-up:** "What does ×4 decoding mean?" (count every edge of both channels: 4 counts per pulse)

**23. Integrator windup.**
- **Core:** when the output saturates at 100%, the integrator keeps accumulating error. Later it causes large overshoot and slow recovery. Fix: clamp the integrator (stop integrating while saturated) or use back-calculation.
- **Follow-up:** "Give a situation where it happens." (motor stalled, or a large setpoint step)

**24. ESP32-S3 memory placement.**
- **Core:**
  - weights → flash (constant, non-volatile);
  - tensor arena → internal SRAM if it fits (fast, accessed heavily);
  - camera frame → PSRAM (large, e.g. 150 KB for 320×240 RGB565).
- **Follow-up:** "Why not put everything in PSRAM?" (it is slower and accessed through the cache)

**25. Accelerators vs clock.**
- **Core:** power rises steeply with frequency and voltage, and memory bandwidth often limits performance. A dedicated unit (neural network, crypto) does its specific job many times faster per joule.
- **Follow-up:** "Give an example in a chip you know." (ESP32-S3 vector instructions, AES engine, NPU in phones)

---

## Part C: Numerical analysis

**26.**
- **Core:** ARR + 1 = 100 MHz / 20 kHz = 5000, so **ARR = 4999**. CCR = 25% × 5000 = **1250**.
- **Follow-up:** "How many bits of resolution is that?" (5000 steps ≈ 12 bits)

**27.**
- **Core:** LSB = 3.3 / 4096 ≈ **0.8 mV**. At 25 °C the sensor gives 0.25 V, so 0.25 / 0.0008 ≈ **310**. Accept 300–320.
- **Follow-up:** "How would you get finer temperature resolution?" (amplify the signal, lower the reference, or oversample)

**28.**
- **Core:** 8N1 is 10 bits per byte, so 115200 / 10 ≈ **11,500 bytes/s**. 200 × 100 = 20,000 bytes/s is needed, so **no**.
- **Follow-up:** "What would you change?" (higher baud rate, binary instead of text, smaller or fewer packets)

**29.**
- **Core:** 11 × 4 × 30 = **1320 counts per revolution**.
- **Follow-up:** "Why is it better to count on the motor side, before the gearbox?" (resolution is multiplied by the gear ratio)

**30.**
- **Core:** 300 RPM = 5 rev/s, so 5 × 1320 = 6600 counts/s, which gives **66 counts per 10 ms**.
- **Follow-up:** "What is the speed resolution of one count?" (about 4.5 RPM)

**31.**
- **Core:** Kp·e = 16, and I grows by 0.05 × 20 = 1 per sample. **u₁ = 17**, **u₃ = 19**.
- **Follow-up:** "When would u reach 100?" (after 84 samples)

**32.**
- **Core:** U = 0.6, which is ≤ 0.78, so it is **schedulable**.
- **Follow-up:** "What does the bound guarantee?" (every deadline is met under RMS, in the worst case)

**33.**
- **Core:** **No.** The bound is sufficient but not necessary, so exceeding it only means the test is inconclusive. Next step: response-time analysis or measurement on the target.
- **Follow-up:** "What is the EDF limit?" (U ≤ 1)

**34.**
- **Core:** jitter = 10.4 − 9.8 = **0.6 ms (6%)**. The allowed range is 9.5–10.5 ms, so **yes, it is met**.
- **Follow-up:** "Name a likely cause of the jitter." (a higher-priority task or ISR such as Wi-Fi, or a critical section)

**35.**
- **Core:** 1 / (100 × 16) = **625 µs per row**.
- **Follow-up:** "What happens if refreshing is late?" (flicker and uneven brightness)

**36.**
- **Core:** 110 / 500,000 ≈ **0.22 ms per frame**. 1000 × 0.22 ms = 220 ms per second, so **22% load**.
- **Follow-up:** "Why keep the load well below 100%?" (bit stuffing, retries, and delay for low-priority messages)

**37.**
- **Core:** float32: 250,000 × 4 = **1 MB**. int8: **250 KB**.
- **Follow-up:** "Does the int8 model fit in STM32F411 flash?" (yes, in 512 KB, but the tensor arena must still fit in 128 KB of SRAM)

**38.**
- **Core:** sequential: 350 ms per frame → **about 2.9 fps**. Pipelined: limited by the slowest stage, 300 ms → **about 3.3 fps**.
- **Follow-up:** "How would you reach 5 fps?" (smaller model or input, FOMO, optimised kernels)

**39.**
- **Core:** 16,000 × 2 = **32,000 bytes**. 50 × 13 = **650 features**.
- **Follow-up:** "Why use MFCC instead of raw audio?" (about 50× less data, and it captures what matters for speech)

**40.**
- **Core:** 80 mA × 0.5 s = 40 mA·s per 60 s, so average ≈ **0.67 mA**. 1000 / 0.67 ≈ 1500 h ≈ **62 days**. Accept "about two months".
- **Follow-up:** "What is the best way to extend it?" (reduce the active time or how often it wakes; sleep current matters little here)

---

## Part D: Solution design

For each design question, score 2 if the core decision is sound and justified, and 3 if the student also handles the follow-up well.

**41. Motor with emergency stop.**
- **Core:**
  - E-stop as an interrupt that cuts the PWM or driver enable directly (highest priority);
  - control task at 10 ms (high);
  - setpoint (medium);
  - display (low).
  - Proof: toggle a GPIO in the ISR and when the PWM goes to 0, then measure with a logic analyzer over many presses while all tasks run.
- **Follow-up:** "What if the firmware hangs?" (watchdog, and the driver enable pulled off by hardware on reset)

**42. Board for voice commands.**
- **Core:** **XIAO ESP32-S3**. It has 512 KB SRAM + 8 MB PSRAM, 240 MHz, and a built-in microphone. The Uno has only 2 KB RAM, less than one second of audio (32 KB). The STM32 is possible but needs an external microphone.
- **Follow-up:** "How would you save battery?" (light sleep between detections, Wi-Fi off)

**43. LED flicker with Wi-Fi.**
- **Core (any two):**
  - pin the refresh task to core 1, since Wi-Fi runs on core 0;
  - give it the highest priority;
  - drive the refresh from a hardware timer, DMA, or I2S;
  - use double buffering;
  - use a co-processor board.
- **Follow-up:** "How would you prove it is fixed?" (measure the row-period jitter with a logic analyzer while Wi-Fi is busy)

**44. SD-card buffer.**
- **Core:** 1000 samples/s × 6 bytes = 6 KB/s. 100 ms of blocking = **600 bytes minimum**. Use double buffering or a ring buffer (e.g. 2–4 × 512 bytes): the sampling side fills one buffer while the SD task writes the other.
- **Follow-up:** "How do you prove no samples are lost?" (count overflows, add sample sequence numbers)

**45. Plant-watering states.**
- **Core:**
  - IDLE → WATERING when soil is dry;
  - WATERING → SOAK when wet or at maximum time;
  - SOAK → IDLE;
  - MANUAL (button);
  - **FAULT** (sensor fault or pump ran too long → pump off and alert);
  - hysteresis between the on and off thresholds.
- **Follow-up:** "Why a maximum pump time?" (protects against a failed sensor or a dry tank flooding or burning out the pump)

**46. Unattended recovery (any three).**
- **Core:**
  - watchdog fed only when all tasks are healthy;
  - brown-out detection;
  - timeouts on every I²C or network call;
  - reset or power-cycle a stuck sensor;
  - log the reset reason;
  - configuration with CRC;
  - OTA updates with rollback.
- **Follow-up:** "How do you power-cycle a sensor from firmware?" (power it through a GPIO-controlled MOSFET)

**47. Uno to STM32 (any three).**
- **Core:**
  - 5 V sensor output into a 3.3 V pin: use a 5 V-tolerant pin, a voltage divider, or a level shifter;
  - servo needs a separate 5 V supply with a common ground;
  - pin mapping and PWM-capable pins;
  - library compatibility;
  - replace the blocking `pulseIn()`;
  - FreeRTOS stack size is in words.
- **Follow-up:** "Why replace `pulseIn()`?" (it blocks the CPU; timer input capture or interrupts do not)

**48. Edge vs cloud.**
- **Core:** a reasonable recommendation is edge, or a hybrid. Any two reasons:
  - low latency for reject decisions;
  - works without the network;
  - little bandwidth;
  - privacy;
  - no recurring cost.
  - Cloud gives better accuracy and easier updates.
- **Follow-up:** "What does the hybrid approach send to the cloud?" (uncertain cases or periodic samples for retraining)

**49. Priority inversion.**
- **Core:** the cause is priority inversion. Fixes (any one):
  - use a real mutex with priority inheritance;
  - keep the critical section short;
  - use a single I²C manager task;
  - move the Wi-Fi task to the other core.
- **Follow-up:** "Why does a binary semaphore make this worse than a mutex?" (it has no priority inheritance)

**50. Product cost.**
- **Core:** BOM about 25–35% of price, so **IDR 75,000–100,000**. Any two steps:
  - bare module instead of a development board;
  - cheaper equivalent parts;
  - buy at volume;
  - custom PCB;
  - fewer components.
- **Follow-up:** "What certification does a Wi-Fi device need in Indonesia?" (SDPPI/Postel type approval; a pre-certified module helps)
