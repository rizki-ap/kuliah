# Answer Key: Embedded Systems Competency Essay Questions

**For the lecturer only. Do not distribute to students.**

Each answer lists the key points a complete answer should contain. Accept equivalent wording and reasonable alternative designs. For Part C, award most marks for correct method and units, even if the final number has a small arithmetic slip. For Part D, there is no single correct design: grade the justification.

**Suggested marking:**
- Part A: 2 points each (20 total).
- Part B: 3 points each (45 total).
- Part C: 4 points each (60 total).
- Part D: 5 points each (50 total).
- **Total: 175 points.** Scale to 100 if needed.

---

## Part A: Terms and jargon

**1. Embedded system.** A computer system built into a larger device to perform a dedicated function, usually with real-time, resource, and reliability constraints.
- **Dedicated function:** a washing-machine controller runs one program, not arbitrary apps.
- **Resource-constrained:** a smartwatch has a few hundred KB of RAM and a small battery.
- **Interacts with the physical world through sensors and actuators, often with timing constraints:** an ABS brake controller must react within milliseconds.
- Also acceptable: no or minimal user interface, long unattended operation, low cost per unit.

**2. Microprocessor, microcontroller, SoC.**
- **Microprocessor:** CPU only; memory and peripherals are external.
- **Microcontroller:** CPU, flash, SRAM, and peripherals (GPIO, timers, ADC, UART…) on one chip.
- **SoC:** a whole system on one chip, often with several cores, accelerators, radios, and memory interfaces.

Classification:
- **STM32F411:** a microcontroller.
- **ESP32-S3:** a microcontroller-class SoC, because it adds Wi-Fi/BLE radios, a vector-instruction extension for AI, and a PSRAM interface.
- **Smartphone processor:** an application SoC (multi-core CPU, GPU, NPU, modem) with external DRAM, running a full OS.

**3. Real-time classes.**
- **Hard:** a missed deadline is a system failure, possibly dangerous. Examples: airbag deployment, motor emergency stop.
- **Firm:** a late result is useless but not dangerous, and occasional misses are tolerated. Example: a video frame that arrives too late is dropped.
- **Soft:** a late result still has reduced value. Examples: UI responsiveness, audio streaming with buffering.

**4. Interrupts.**
- **Interrupt:** a hardware or software signal that makes the CPU suspend its current work.
- **ISR:** the function that runs in response to an interrupt.
- **Interrupt latency:** the time from the event to the first instruction of the ISR.

Keep ISRs short because:
- they block other interrupts of equal or lower priority and all tasks, which increases latency and jitter elsewhere;
- long ISRs risk missing events;
- many functions (`Serial.print`, `delay`, blocking RTOS calls) are unsafe in an ISR.

Best practice: set a flag or give a semaphore or notification, and do the work in a task.

**5. RTOS terms.**
- **Task:** an independent thread of execution with its own stack and priority.
- **Scheduler:** the part of the kernel that decides which ready task runs. In FreeRTOS this is the highest-priority ready task, with time-slicing among equal priorities.
- **Context switch:** saving one task's registers and stack pointer and restoring another's.
- **Tick:** a periodic timer interrupt (typically 1 ms) that advances RTOS time, wakes delayed tasks, and triggers time-slicing.

**6. Synchronisation primitives.**
- **Binary semaphore:** a signal flag (0/1). Use it for ISR-to-task signalling, e.g. "new data ready".
- **Counting semaphore:** counts events or available resources. Use it for a pool of 3 identical buffers, or to count button presses.
- **Mutex:** has an owner, so only the holder can release it. It supports priority inheritance. Use it to protect a shared resource such as the I²C bus or `Serial`.
- Key difference: a mutex is for mutual exclusion; a semaphore is for signalling.

**7. Priority inversion and priority inheritance.**
- **Priority inversion:** a high-priority task waits for a resource held by a low-priority task. Meanwhile a medium-priority task preempts the low-priority task, so the high-priority task is blocked indefinitely by an unrelated medium task. Known example: Mars Pathfinder (1997).
- **Priority inheritance:** while a low-priority task holds a mutex that a higher-priority task is waiting for, the low task temporarily inherits the higher priority. The medium task can no longer preempt it, so the low task finishes quickly and releases the mutex.

**8. Watchdog, brown-out, bootloader.**
- **Watchdog timer:** a hardware timer that resets the MCU unless the firmware "kicks" it regularly. It recovers from hangs.
- **Brown-out detection:** resets or holds the MCU when the supply voltage drops below a safe level, preventing corrupted execution or flash writes.
- **Bootloader:** a small program that runs at reset and allows firmware to be loaded (over USB/UART/OTA) without a programmer.
- **Unattended product:** the watchdog and brown-out give automatic recovery, and the bootloader allows field updates.

**9. DMA, PWM, duty cycle.**
- **DMA:** a hardware block that moves data between peripherals and memory without the CPU. Example: ADC samples to a buffer, or SPI to an LED panel.
- **PWM:** a digital signal switching at a fixed frequency with a variable on-time.
- **Duty cycle:** the on-time divided by the period, in %.
- Applications: motor speed control, LED dimming, servo position (1–2 ms pulses at 50 Hz).

**10. Edge Impulse terms.**
- **Impulse:** the full pipeline from raw data, through processing (feature) blocks and a learning block, to output.
- **Processing block:** feature extraction, e.g. MFCC, spectral analysis, image resize/normalise.
- **Learning block:** the neural network or other model, e.g. a classifier, FOMO, or anomaly detection.
- **int8 quantization:** weights and activations stored as 8-bit integers instead of 32-bit floats. About 4× smaller and faster on an MCU, with a small accuracy loss.
- **Tensor arena:** the RAM buffer where TensorFlow Lite Micro places activations and intermediate tensors during inference.
- **EON Compiler:** Edge Impulse's compiler that turns the model into C++ code, reducing RAM and flash use compared with the interpreter.
- **MFCC:** Mel-Frequency Cepstral Coefficients, a compact audio feature representation modelled on human hearing.
- **FOMO:** "Faster Objects, More Objects", a lightweight object-detection model that outputs object centroids on a coarse grid instead of bounding boxes. Suitable for MCUs.

---

## Part B: Basic concepts

**11. Harvard vs von Neumann.**
- **Von Neumann:** a single memory and bus for instructions and data, so fetches compete.
- **Harvard:** separate instruction and data buses or memories, so an instruction fetch and a data access can happen at the same time.
- **Cortex-M4:** a modified Harvard architecture, with separate I-code and D-code buses and a single unified address map.
- **Benefit:** higher throughput and more predictable timing. Also, code runs directly from flash while data lives in SRAM.

**12. Portability of Arduino code.**
- **The layer:** the Arduino core, a hardware abstraction layer (HAL) for each MCU family (AVR core, STM32duino, ESP32 Arduino core, Arduino-Pico). It maps `digitalWrite`, `analogRead`, etc. onto each chip's registers or vendor HAL.
- **Still differs (any three):**
  - logic voltage (5 V on the Uno, 3.3 V on the others) and 5 V-tolerance of pins;
  - pin names and capabilities (which pins have PWM, ADC, interrupts);
  - ADC resolution (10 bits on the Uno, 12 bits on STM32/ESP32) and its non-linearity on the ESP32;
  - PWM API (`analogWrite` vs `ledcWrite` on ESP32 core 2.x);
  - memory size;
  - FreeRTOS availability (built into the ESP32 core, a library on STM32) and stack-size units;
  - clock speed and timing;
  - peripherals such as DAC, CAN, USB, Wi-Fi.

**13. Polling vs interrupts.**
- **Polling:** the CPU repeatedly checks the input. It is simple but wastes CPU time, and its latency depends on the loop time.
- **Interrupts:** the hardware notifies the CPU. Latency is low and the CPU is free otherwise, but there is ISR overhead and concurrency to handle.
- **Push button:** polling every 10–20 ms is fine, and it debounces naturally. An interrupt is also acceptable if debounced.
- **20 kHz encoder:** must use interrupts or, better, a hardware timer in encoder mode. A polling loop would miss edges.

**14. `volatile` and critical sections.**
- `volatile` tells the compiler that the variable can change outside the normal program flow. The compiler must therefore read it from memory every time instead of caching it in a register; otherwise the main loop may never see ISR updates.
- `volatile` does not make access atomic. On an 8-bit AVR, a 32-bit read takes 4 byte reads, and the ISR can update the variable between them, producing a corrupted value (a torn read).
- **Fix:** a critical section (disable interrupts, copy the variable, re-enable: `noInterrupts()` / `interrupts()`, or `taskENTER_CRITICAL()` in FreeRTOS). Atomic types are another option.

**15. Debouncing.**
- **Bouncing:** a mechanical contact opens and closes several times over about 1–20 ms when pressed, so one press looks like several edges.
- **Hardware method:** an RC filter plus a Schmitt trigger. It works without CPU time, but costs components and adds a delay.
- **Software method:** accept a new state only after it has been stable for, say, 20 ms, or sample periodically and use a counter. It is free, but uses CPU time and adds latency.

**16. Super-loop vs RTOS.**
- **Super-loop is enough when:**
  - the program is simple and sequential, e.g. read a sensor and show it on an LCD;
  - there is one timing-critical activity that a timer interrupt can handle.
- **An RTOS is better when:**
  - several activities have different periods and deadlines, e.g. a 10 ms control loop plus a 1 s display plus Wi-Fi;
  - blocking operations (network, SD card) must not delay time-critical work;
  - the team is splitting work into independent modules.
- Trade-off: an RTOS adds RAM, complexity, and new bug types (races, deadlocks).

**17. `vTaskDelay` vs `vTaskDelayUntil`.**
- `vTaskDelay(n)` blocks for n ticks counted from the moment it is called. The period therefore becomes work time + n, and drifts as the work time varies.
- `vTaskDelayUntil(&last, n)` wakes at fixed absolute times (last + n), so the period stays constant regardless of execution time.
- A periodic control task must use `vTaskDelayUntil`, because the discrete controller assumes a constant sampling time Ts.

**18. RMS and EDF.**
- **RMS:** fixed priorities; the shorter the period, the higher the priority. It is optimal among fixed-priority schemes, and a set is guaranteed schedulable if U ≤ n(2^(1/n) − 1).
- **EDF:** dynamic priorities; the task with the nearest absolute deadline runs first. It is schedulable if U ≤ 1 (for deadline = period).
- FreeRTOS uses fixed priorities, so it implements RMS directly. Assign priorities by period: the shortest period gets the highest priority.

**19. Serial interfaces.**

| | UART | I²C | SPI |
|---|---|---|---|
| Wires | 2 (TX, RX) + GND | 2 (SDA, SCL) + pull-ups | 4 (SCK, MOSI, MISO, CS per device) |
| Addressing | none (point-to-point) | 7-bit address | chip-select line |
| Speed | typically ≤ 1 Mbit/s | 100 k / 400 k / 1 MHz | 10s of MHz |
| Duplex | full | half | full |
| Typical devices | GPS, PC link, Bluetooth module | sensors, OLED, RTC | displays, SD card, fast ADC, flash |

Choose UART for a point-to-point link to a module or PC, I²C for many slow sensors on two wires, and SPI for high-speed data.

**20. CAN and Modbus.**
- **Use:** CAN is used in vehicles and machines and Modbus in industrial automation. Both are simple and multi-drop, and are long-established standards with wide device support.
- **CAN robustness:**
  - differential signalling (CAN_H/CAN_L) rejects common-mode noise;
  - non-destructive bitwise arbitration by ID (priority built in);
  - CRC, ACK, bit stuffing, and error counters, with automatic retransmission;
  - nodes with persistent errors switch to bus-off, isolating the faulty node.
- **Modbus (RTU):** runs over RS-485 differential lines with a simple master-slave request/response and register model.

**21. Open-loop vs closed-loop.**
- **Open-loop:** a fixed PWM is applied with no measurement.
- **Closed-loop:** the speed is measured (encoder) and compared with the setpoint, and the controller adjusts the PWM to remove the error.
- **Why open-loop speed drifts:** motor speed depends on the applied voltage minus the voltage needed to drive load torque. A heavier load or a lower battery voltage reduces speed, and nothing corrects it.

**22. Quadrature encoder.**
- Channels A and B are square waves 90° out of phase.
- **Speed:** the pulse frequency.
- **Direction:** which channel leads. If A leads B the shaft turns one way; if B leads A it turns the other way.
- **×4 decoding:** count every rising and falling edge on both channels, giving 4 counts per pulse period (4 × PPR per revolution) and four times the resolution of counting one edge on one channel.

**23. Integrator windup.**
- When the output is saturated (PWM at 100%), the actual output can't increase. If the error persists, the integrator keeps accumulating.
- Once the error changes sign, the large integral keeps the output saturated until it "unwinds". The result is large overshoot and slow recovery.
- **Anti-windup methods (any one):**
  - clamping: stop integrating when the output is saturated and the error would push it further;
  - back-calculation: feed the difference between the saturated and unsaturated output back into the integrator;
  - limit the integrator to the output range.

**24. ESP32-S3 memory hierarchy.**
- **Order:** registers (fastest, a few bytes) → cache (fast, tens of KB, mirrors flash/PSRAM) → internal SRAM (512 KB, fast, no wait) → PSRAM (8 MB external, slower, accessed through the cache) → flash (8 MB, slowest, non-volatile, read mostly).
- **Model weights:** in flash, because they are constant, read-only, and must survive power-off. They are read through the cache.
- **Tensor arena:** internal SRAM if it fits, because it is accessed heavily during inference. Use PSRAM if it is too big, at a speed cost.
- **Camera frame (320×240 RGB565 = 150 KB):** PSRAM, because it is too large for comfortable use of internal SRAM alongside everything else. The camera driver allocates frame buffers there.

**25. RISC-V and accelerators.**
- **RISC-V:** an open, royalty-free instruction set architecture. Anyone can implement it and add custom extensions without a licence fee (unlike ARM), which encourages custom and low-cost chips.
- **Why accelerators instead of a faster clock:**
  - power rises steeply with frequency and voltage;
  - memory bandwidth, not the CPU, often limits performance;
  - a dedicated unit (MAC array for neural networks, AES/SHA crypto engine) completes a specific job many times faster per joule than a general CPU.
- **Example:** the ESP32-S3 vector instructions speed up neural-network kernels.

---

## Part C: Numerical analysis

**26. PWM timer.**
- a) f_PWM = f_timer / ((PSC+1)(ARR+1)). ARR + 1 = 100,000,000 / 20,000 = 5000, so **ARR = 4999**.
- b) **5000 steps**. log₂(5000) ≈ **12.3 bits**.
- c) CCR = 0.30 × 5000 = **1500**.

**27. ADC conversion.**
- a) LSB = 3.3 V / 4096 = **0.806 mV**. Accept 3.3/4095 = 0.806 mV.
- b) V = 25 × 10 mV = 0.25 V. Code = 0.25 / 3.3 × 4095 ≈ **310**.
- c) 0.806 mV ÷ 10 mV/°C ≈ **0.081 °C per count**.
- d) Any one:
  - amplify the sensor signal (e.g. gain 4 to use the full range for 0–80 °C);
  - use a lower reference voltage;
  - oversample and average (each 4× oversampling adds about 1 bit, if there is noise).

**28. UART throughput.**
- a) 8N1 = 10 bits per byte. 64 × 10 = 640 bits. 640 / 115200 = **5.56 ms**.
- b) 100 packets/s × 5.56 ms = 556 ms/s = **55.6%** of capacity.
- c) 200 × 5.56 ms = 1.11 s per second, which is **111%**, so **not possible**. Options: raise the baud rate (e.g. 230400 or 921600), make the packet smaller (binary instead of text), or send less often.

**29. I²C read time.**
- a) Bytes: address+W, register, address+R, and 6 data bytes = 9 bytes. 9 × 9 = 81 clocks. 81 / 400,000 = **202.5 µs ≈ 0.2 ms**.
- b) 1 / 202.5 µs ≈ **4.9 kHz**.
- c) The practical rate is lower because of:
  - start/stop and bus turnaround time;
  - software overhead (Wire library, task switching);
  - clock stretching;
  - the sensor's own maximum output data rate (the MPU6050 gyro outputs up to 8 kHz, the accelerometer 1 kHz);
  - other devices sharing the bus.

**30. Encoder resolution.**
- a) 11 × 4 × 30 = **1320 counts per output revolution**.
- b) 300 RPM = 5 rev/s → 5 × 1320 = **6600 counts/s**. Per 10 ms: **66 counts**.
- c) One count per 10 ms = 100 counts/s = 100/1320 rev/s = 0.0758 rev/s = **4.55 RPM**.
- d) 6600 × 2 µs = 13.2 ms per second = **1.32% CPU**. A timer in encoder mode would reduce this to almost 0.

**31. Discrete PI controller.**

Ki·Ts = 5 × 0.01 = 0.05, so I increases by 0.05 × 20 = 1.0 per sample. Kp·e = 0.8 × 20 = 16.

- a) u[1] = 16 + 1 = **17%**, u[2] = 16 + 2 = **18%**, u[3] = 16 + 3 = **19%**.
- b) 16 + k = 100 → **k = 84 samples** (0.84 s).
- c) A 2-second stall is 200 samples, so I grows to about 200 while the output stays clamped at 100%. When the motor is released, speed overshoots far above the setpoint. The error must stay negative for a long time before I unwinds back to a normal value (about 100 samples or more), giving large overshoot. Anti-windup would hold I near 84.

**32. RMS schedulability.**
- a) U = 1/5 + 2/10 + 4/20 = 0.2 + 0.2 + 0.2 = **0.60**.
- b) Bound for n = 3: 3(2^(1/3) − 1) = **0.780**. Since 0.60 ≤ 0.780, the set is **schedulable**.
- c) Iterate R = C3 + Σ ⌈R/Tj⌉·Cj over the higher-priority tasks:
  - R₀ = 4 + 1 + 2 = 7
  - R₁ = 4 + ⌈7/5⌉·1 + ⌈7/10⌉·2 = 4 + 2 + 2 = 8
  - R₂ = 4 + ⌈8/5⌉·1 + ⌈8/10⌉·2 = 4 + 2 + 2 = 8 (converged)
  - **R3 = 8 ms ≤ 20 ms.** Deadline met.

**33. Response-time analysis.**
- a) U = 0.60 + 5/25 = **0.80**. The bound for n = 4 is 4(2^(1/4) − 1) = **0.757**. Since 0.80 > 0.757, the test is **inconclusive**: it neither proves nor disproves schedulability.
- b) Iterate for τ4:
  - R₀ = 5 + 1 + 2 + 4 = 12
  - R₁ = 5 + ⌈12/5⌉·1 + ⌈12/10⌉·2 + ⌈12/20⌉·4 = 5 + 3 + 4 + 4 = 16
  - R₂ = 5 + ⌈16/5⌉·1 + ⌈16/10⌉·2 + ⌈16/20⌉·4 = 5 + 4 + 4 + 4 = 17
  - R₃ = 5 + ⌈17/5⌉·1 + ⌈17/10⌉·2 + ⌈17/20⌉·4 = 5 + 4 + 4 + 4 = 17 (converged)
  - **R4 = 17 ms ≤ 25 ms**, so the set **is schedulable**.
  - Key insight: the utilization bound is sufficient but not necessary; response-time analysis is exact.

**34. Task jitter.**
- a) 10.4 − 9.8 = **0.6 ms**, which is **6%** of the period.
- b) Any two:
  - preemption by higher-priority tasks or ISRs, e.g. Wi-Fi;
  - interrupts disabled in critical sections;
  - tick granularity;
  - variable execution time before the measurement point;
  - cache misses or flash wait states;
  - logging (`Serial.print`) inside the task.
- c) The allowed range is 9.5–10.5 ms, and the measured 9.8–10.4 ms is inside it, so it **is met**. The margin is only 0.1 ms on the upper side, so the team should investigate the cause.

**35. LED matrix refresh.**
- a) 1 / (100 Hz × 16) = **625 µs per row address**.
- b) 64 pulses at 1 MHz = **64 µs**. 64 / 625 = **10.2%** of the row time. Latch and address changes add a little more.
- c) The refresh rate drops below 100 Hz, causing **visible flicker**. If rows are lit for unequal times, brightness also becomes **uneven** between rows. This is why the refresh task needs the highest priority, or a hardware timer/DMA.

**36. CAN bus load.**
- a) 111 bits / 500,000 bit/s = **222 µs**.
- b) 10 nodes × 100 frames/s = 1000 frames/s. 1000 × 222 µs = 0.222 s per second = **22.2% load**.
- c) Keep headroom for:
  - bit stuffing (adds up to about 20%);
  - retransmissions after errors;
  - low-priority (high-ID) messages, which may wait a long time at high load;
  - future nodes or messages.
  - A typical design limit is 50–70%.

**37. Model memory.**
- a) float32: 250,000 × 4 = **1,000,000 bytes ≈ 977 KB**. int8: **250,000 bytes ≈ 244 KB**.
- b) **STM32F411:** the 244 KB of weights fit in its 512 KB flash, leaving about 268 KB for code. However, the tensor arena must fit in 128 KB of SRAM together with everything else; this is the more likely limit. **XIAO ESP32-S3:** 8 MB flash, so it fits easily.
- c) 320 × 240 × 2 bytes = **153,600 bytes ≈ 150 KB**. Store it in **PSRAM**: it would take about 30% of internal SRAM, which is needed for stacks, Wi-Fi, and the tensor arena.

**38. Inference frame rate.**
- a) 40 + 15 + 317 = 372 ms → **2.69 fps**.
- b) The pipeline is limited by its slowest stage, 317 ms → **3.15 fps**.
- c) 5 fps needs ≤ 200 ms per frame. Options:
  - a smaller or faster model (e.g. MobileNetV2 α0.05 measured about 135 ms in the mlsysbook lab, or FOMO);
  - a smaller input resolution;
  - grayscale input;
  - EON Compiler and optimised kernels (ESP-NN);
  - skip frames with no change.

**39. Audio features.**
- a) 16,000 samples × 2 bytes = **32,000 bytes**.
- b) 1000 ms / 20 ms = **50 frames**. 50 × 13 = **650 features**.
- c) 650 bytes as int8. 32,000 / 650 ≈ **49× smaller**.

**40. Battery life.**
- a) Charge per minute = 80 mA × 0.5 s + 0.02 mA × 59.5 s = 40 + 1.19 = 41.19 mA·s. Average = 41.19 / 60 = **0.687 mA**.
- b) Usable capacity 800 mAh / 0.687 mA ≈ 1165 h ≈ **48.6 days**.
- c) Active current dominates (40 of 41.19 mA·s), so the biggest gain comes from reducing active energy, not sleep current. Either change below gives about 0.153 mA and roughly **217 days**, **about 4.5× longer**:
  - cut the active time from 0.5 s to 0.1 s (faster Wi-Fi connect, or send in batches);
  - measure every 5 minutes instead of every minute.
  - Halving the sleep current would gain almost nothing.

---

## Part D: Solution design

Grade each design on:
- correct task decomposition and priorities (1);
- appropriate communication and synchronisation (1);
- timing or resource reasoning with numbers (1);
- safety and robustness (1);
- a verification plan (1).

**41. Motor speed control with RTOS.** Example design:

| Task | Role | Priority | Period / trigger |
|---|---|---|---|
| E-stop (ISR + task, or ISR only) | Detects button, sets PWM to 0 and disables the driver | highest (or in the ISR itself) | button interrupt |
| Control | Reads encoder count, runs PI, updates PWM | high | 10 ms, `vTaskDelayUntil` |
| Setpoint | Reads potentiometer, filters | medium | 50 ms |
| Display | Updates LCD | low | 200 ms |

- **Communication:**
  - setpoint → control through a queue of length 1 (overwrite) or a mutex-protected variable;
  - control → display through a telemetry queue;
  - E-stop → control through a task notification or event flag, so control stays at 0 until reset.
- **Proof of the 20 ms requirement:**
  - toggle a GPIO in the button ISR and another when the PWM goes to 0;
  - measure with a logic analyzer over at least 30 presses and report min/avg/max;
  - test with the display and Wi-Fi active (worst case).
  - Stopping the motor directly in the ISR gives a response in microseconds.
- **Safety:** the driver's enable pin is pulled low by hardware on reset, and the watchdog covers a firmware hang.

**42. Choosing a microcontroller.** Keyword spotting needs a microphone, 16 kHz sampling, MFCC, and about 20–100 KB of RAM for the model plus 32 KB for the audio window.
- **Arduino Uno:** 2 KB SRAM and 16 MHz, so it cannot hold even the audio window. **Unsuitable.**
- **STM32F411:** 128 KB SRAM, 100 MHz with FPU and DSP instructions. Feasible with a small KWS model, but needs an external I²S/PDM microphone. No wireless.
- **RP2040:** 264 KB SRAM, but the Cortex-M0+ has no FPU or DSP, so MFCC and inference are slower. Feasible but tight. External microphone needed.
- **XIAO ESP32-S3 Sense:** 512 KB SRAM + 8 MB PSRAM, 240 MHz dual core, vector instructions, **built-in PDM microphone**, Wi-Fi/BLE, small size. **Best choice.**
- **Power:** use light sleep between detections. Edge Impulse supports this board directly.
- Accept the STM32 if well justified for lower cost and no wireless need.

**43. LED matrix information board.**
- **Refresh:** a highest-priority task (or a hardware timer ISR, or DMA/I2S-driven output) refreshes one row every 625 µs (from question 35).
- **Pinning:** on the ESP32-S3, pin the refresh task to core 1. Wi-Fi runs on core 0, so Wi-Fi bursts cannot delay it.
- **Wi-Fi/MQTT task:** low priority, receives messages and puts them in a queue.
- **Render task:** medium priority. It reads the queue and draws the scrolling text into a back buffer.
- **Double buffering:** the refresh task reads only the front buffer, and the buffers swap at the end of a frame (signalled with a semaphore or flag). This avoids tearing and race conditions.
- **Verification:** measure the row period jitter with a logic analyzer while sending messages continuously.

**44. High-rate data logger.**
- **Data rate:** 1000 samples/s × 3 axes × 2 bytes = **6 KB/s**. In 10 minutes: 600,000 samples = **3.6 MB**.
- **Sampling:** a 1 kHz timer interrupt, or a 1 ms high-priority task, reads the sensor over SPI or I²C. A sensor FIFO with a watermark interrupt is better.
- **Buffering:** write samples into a ring buffer or a set of blocks. A low-priority SD task writes full blocks (e.g. 512 bytes) to the card.
- **Minimum buffer size:**
  - a 100 ms block × 6 KB/s = **600 bytes** must be absorbed;
  - with the block currently being written plus margin, use at least 2 × 512 B, or better 4 × 512 B = 2 KB;
  - with a timestamp (4 B), each sample is 10 B, so 1 KB per 100 ms; scale accordingly.
- **Robustness:** count overflows to prove no samples are lost, and close or flush the file periodically.

**45. Automatic plant watering.**
- **States and transitions:**
  - IDLE → (moisture < threshold) → WATERING
  - WATERING → (moisture ≥ upper threshold, or max time 60 s reached) → SOAK (wait 10 min for water to spread) → IDLE
  - Any state → (override button) → MANUAL → (button again, or timeout) → IDLE
  - Any state → (sensor fault) → FAULT (pump off, send alert)
  - Hysteresis between the two thresholds prevents rapid on/off cycling.
- **Tasks:**
  - sensor (1 s, filtering);
  - control/state machine (event-driven or 100 ms);
  - pump-safety cutoff (highest priority, ≤ 100 ms);
  - IoT publish (low priority, every 1 min);
  - button (interrupt + debounce).
- **Safety:**
  - maximum pump run time and maximum daily water volume;
  - sensor-fault detection (reading out of range, or stuck value);
  - pump off on reset and on brown-out;
  - watchdog;
  - relay rated for the pump, with a flyback diode;
  - no 220 V without supervision.

**46. Reliable unattended operation.**
- **Hardware:**
  - brown-out detection enabled;
  - proper power supply with a margin, battery protection, and transient suppression;
  - stable supply decoupling;
  - an external watchdog or supervisor chip is optional.
- **Firmware:**
  - **Watchdog:** feed it only when all critical tasks have reported healthy (task check-in), not from a timer ISR that keeps running even when tasks hang.
  - **Timeouts:** on every blocking call (I²C, network). On a sensor timeout, reset the I²C bus or power-cycle the sensor through a GPIO-controlled supply, then mark the data invalid.
  - **Reset logging:** read and log the reset reason after every boot.
  - **Config safety:** store configuration with a CRC; use a fallback/OTA update with rollback.
  - **Scheduled reboot:** optionally reboot periodically as a last resort.

**47. Porting from Arduino Uno to STM32.**
- **Voltage levels:** the HC-SR04 echo is a 5 V output. Check that the STM32 pin is 5 V-tolerant (FT pins), or use a divider or level shifter. Many 5 V sensors need 5 V power.
- **Pin mapping:** use PA/PB names, and check which pins support PWM, input capture, and interrupts.
- **I²C pins and pull-ups:** check the pins and pull-up resistors to 3.3 V.
- **Servo:** the PWM signal at 3.3 V usually works, but the servo needs a **separate 5 V supply with a common ground**.
- **Timing:** `pulseIn()` blocks the CPU, so replace it with a timer input capture or an interrupt.
- **Libraries:** check that the OLED and servo libraries support STM32duino and FreeRTOS (thread safety: protect `Wire` with a mutex).
- **Stack size:** in STM32FreeRTOS it is in **words** (×4 bytes), unlike ESP32, where it is in bytes.
- **Uploading:** BlackPill uploads via DFU or STM32CubeProgrammer, and needs the BOOT0 button.

**48. Edge AI vs cloud AI.**
- **Latency:** edge is about 100–400 ms locally with no network dependency. Cloud adds network round-trip time and fails when the network is down.
- **Bandwidth:** edge sends only results (bytes). Cloud sends images (KB per frame, continuously).
- **Privacy:** on the edge, images never leave the factory.
- **Cost:** edge has a one-time cost per device. Cloud has recurring compute and bandwidth costs.
- **Power:** the edge device draws a few hundred mW. With the cloud, the device needs Wi-Fi active continuously.
- **Accuracy:** cloud models can be much larger and more accurate. The edge model is limited by RAM/flash, so int8 and small networks may lose some accuracy.
- **Recommended:** run detection on the edge for real-time reject decisions. Send only uncertain cases or periodic samples to the cloud for retraining and monitoring (a hybrid approach).
- Accept any well-justified recommendation.

**49. Priority inversion in practice.**
- **Cause:** classic priority inversion.
  1. The logging task (low) holds the I²C mutex.
  2. The Wi-Fi task (medium) preempts it for a long time.
  3. The control task (high) waits for the mutex until the Wi-Fi task yields.
  - If a binary semaphore is used instead of a mutex, there is no priority inheritance at all.
- **Fixes (any two):**
  1. Use a real FreeRTOS mutex (`xSemaphoreCreateMutex`), which has priority inheritance, and keep the critical section short.
  2. Give the I²C bus a single owner, a "bus manager" task, that others request data from through queues, so no long locks are needed.
  3. Have the logging task copy data from a shared buffer and never touch I²C itself.
  4. Move the control-loop sensor to a separate bus (I²C/SPI) or read it from an ISR or DMA.
  5. Make the Wi-Fi task block more often (`vTaskDelay`), or pin it to the other core on the ESP32.

**50. From prototype to product.**
- **Requirements:** freeze the requirements and the target price. A rule of thumb: BOM ≈ 25–35% of the selling price, so IDR 300,000 implies a BOM of about IDR 75,000–100,000.
- **Components:**
  - replace development boards with a bare module or MCU (e.g. an ESP32-S3 module instead of the XIAO);
  - cheaper equivalent sensors;
  - consider second-source parts.
- **Cost estimation:**
  - get a quote for each part at 100 and at 1,000 units; prices typically drop 20–40% at volume;
  - add PCB fabrication and assembly, enclosure, packaging, testing labour, and certification spread over the units.
- **PCB:** design a PCB, then design for manufacturing and test (test points, a programming header).
- **Enclosure:** 3D-printed for a small run, injection-moulded at high volume (high mould cost, low unit cost). Consider IP rating, heat, and mounting.
- **Testing:**
  - functional test jig;
  - burn-in;
  - firmware version tracking;
  - OTA updates.
- **Certification:**
  - **SDPPI/Postel** type approval for Wi-Fi/BLE devices in Indonesia;
  - **TKDN** local-content rules may also apply to some products;
  - **SNI** may apply for electrical safety;
  - pre-certified radio modules simplify this.
- **Business:** warranty, support, and a target customer and channel.
