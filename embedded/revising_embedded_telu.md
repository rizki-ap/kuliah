# Revising Sistem Tertanam (Embedded System), S1 Teknik Elektro, Telkom University

*Working notes for the RPS revision, December 2026*

---

## 0. Open issues (to be decided)

> Anything still awaiting a decision stays here. Once decided, move it into `kurikulum_es_te.md` and record it in the decision log (Section 9).

| # | Issue | Options | Who decides / with whom | Status |
|---|---|---|---|---|
| 2 | **Joint semester-5 project** with Sistem IoT and Kecerdasan Buatan | Joint project with shared rubric vs. separate projects. Milestones: dataset ~Wk 7, model ~Wk 12, demo Wk 16 | Lecturers of Sistem IoT (ITQ) and Kecerdasan Buatan (WAC) | Open — note: own project rule is now fixed (team, STM32 or ESP32-S3, RTOS required); a joint project must respect it |
| 4 | **Assessment weights** | Draft in Section 6 (tasks 15, quiz 10, UTS 25, project 50) | Course lecturer / Prodi | Open |
| 6 | **PCB/hardware design** | Leave to Perancangan Sistem Elektronika / capstone vs. small assignment here | Prodi | Open |
| 7 | **Semester mismatch**: RPS says "4 Genap", curriculum book says semester 5 | Confirm semester 5 and fix the RPS | Prodi | Open |
| 8 | **PLO label error in the Sistem IoT RPS** (design labelled "PLO 7"; it is PLO-04) | Tell the Sistem IoT RPS owner | Sistem IoT lecturer | Open |
| 9 | **More credits** in the next curriculum revision (benchmarks: 3–7 SKS with labs) | Propose 3 SKS or 2+1 | Curriculum team | Open |
| 10 | **Benchmark gap**: no current public syllabus for UI (only the 2020-era local comparison file) and no ETH/other EU course detail | Request docs from UI contacts / search further | Course lecturer | Open |
| 11 | **ML deployment tooling** for Week 13 (must work in Arduino IDE) | emlearn / micromlgen (classical ML → C header) vs. Arduino TFLite Micro libraries / Edge Impulse Arduino export (NN; fits the ESP32-S3 Sense camera and microphone) | Course lecturer; AI lecturer | Open |
| 14 | Items taken out of `kurikulum_es_te.md` because they came from the existing RPS: main reference (White, 2024), pass thresholds (50.01; 85.5%), 3×50-minute sessions | Keep vs. revise | Course lecturer / Prodi (thresholds may be a prodi standard) | Open |
| 16 | **Rest of the 90-hour split** (self-practice is now fixed at 2 h/week) | Face-to-face minutes and structured-assignment time per week, per TelU rule | Prodi / university rule | Open |
| 18 | **Verify Arduino IDE support** for the two boards | STM32duino debugging via ST-Link (SWD) in Arduino IDE 2 (Weeks 1–7); ESP32-S3 built-in USB-JTAG (Weeks 9–16); **STM32FreeRTOS library on the BlackPill** (needed because project teams may choose STM32 with RTOS) | Course lecturer (quick bench test) | Open |
| 20 | **Which Arduino board did students use last semester?** | Needed to pitch the Week 2 comparison (e.g. Arduino Uno/AVR vs. ESP32) | Course lecturer | Open — info needed |
| 24 | **Gap for the curriculum team** (from #23) | No course in the core path or the IC Design electives builds a simple CPU core (e.g. RISC-V) in HDL; could be added to Desain SoC dan FPGA or Desain IC Digital | Curriculum team / IC Design lecturers | Open — info for prodi |
| 25 | **Workload check after the additions** | Weeks 2, 5, 7, 9, 11, 12 and 13 now carry extra architecture/control content on top of their main topic; check each fits one 2-SKS session + 2 h self-practice. If not: move the SoC case study from Wk 9 to Wk 14, or make the Wk 11 sampling-period comparison part of the project | Course lecturer | Open |
| 27 | **How many LED panels / motor kits** | One per team vs. a shared set; panels also need 5 V supplies | Course lecturer / Prodi (procurement) | Open |
| 28 | **ESP32 board alternatives** (idea kept, 2026-12-15) | Current decision stays: XIAO ESP32-S3 Sense. **ESP32-CAM (AI-Thinker) not recommended**: original ESP32 (no S3 vector instructions for ML), camera/SD use most GPIO (still can't drive the 64×32 panel), no onboard USB (needs a USB-serial adapter), no built-in USB-JTAG. **If the LED panel should also run on the ESP32 side**: an ESP32-S3 board with many pins, e.g. ESP32-S3-DevKitC-1 (enough GPIO for HUB75, USB-JTAG, PSRAM, but no camera/mic), or a full-size ESP32-S3 camera board with more pins broken out | Course lecturer | Open — idea, no change for now |

---


## 1. Where the course sits (Kurikulum 2024)

| Item | Value |
|---|---|
| Course | ABK3HAB2 Sistem Tertanam / Embedded System |
| Credits | **2 SKS lecture, 0 SKS lab** |
| Semester | **5 (ganjil)** |
| Mapped PLOs (curriculum book, Tabel 6.3 and current RPS) | PLO-03 Engineering Knowledge, PLO-04 Engineering Design, PLO-10 Teamwork, PLO-12 Entrepreneurship |
| Current platform (RPS) | ESP32 DevKit + Arduino IDE |
| Current main reference | Elecia White, *Making Embedded Systems*, 2nd ed., O'Reilly, 2024 |

### Prerequisite chain

| Semester | Related courses |
|---|---|
| 3 | Mikrokomputer (ABK2CAB3, 3 SKS); Praktikum Teknik Digital & Mikrokomputer (1 SKS) |
| 4 | Sensor dan Aktuator (3); Teknik Pengukuran dan Akuisisi Data (3); Praktikum Sistem Sensor & Kendali (1) |
| **5 (same semester)** | **Sistem IoT (3)**; **Kecerdasan Buatan (3)**; Otomatisasi Industri (3); Praktikum Sinyal Diskrit, Otomatisasi & IoT (1); Sistem Tertanam (2) |
| 6 and later | Robotika; capstone; Tugas Akhir |

**Implications**
- A full semester passes between Mikrokomputer and this course, so Week 1 should include a short review.
- Sensors, ADCs and data acquisition were covered in semester 4. Reuse them; don't re-teach them.
- The course runs alongside Sistem IoT and Kecerdasan Buatan, which gives a natural three-course project.

---

## 2. Overlap with the parallel courses (from their RPS files)

| Course | What it already covers | What it means for Sistem Tertanam |
|---|---|---|
| **Sistem IoT** (ABK3DAB3) | IoT architecture, IoT hardware, connectivity (Wi-Fi, BLE, LoRa, NB-IoT), protocols (HTTP, MQTT, CoAP), IoT security, ESP32 BLE peer-to-peer, mobile apps, AIoT (Week 14) | **No connectivity or protocol topics.** The IoT course's communication code runs as one task inside our RTOS design. |
| **Praktikum Sinyal Diskrit, Otomatisasi & IoT** | PLC/HMI, BLE, HTTP/Firebase, MQTT, LoRa, MATLAB DSP | Same as above. A possible place to add Sistem Tertanam lab modules. |
| **Kecerdasan Buatan** (ABK3FAB3) | Search, expert systems, fuzzy logic, metaheuristics, KNN, Naive Bayes, decision tree/random forest (Wk 11), SVM (Wk 12), logistic regression (Wk 13), NN/CNN (Wk 14), autoencoder/GAN (Wk 15). Google Colab; MCU board optional. | **Run models on the device:** export classical models (DT/RF/logistic) to C with emlearn or micromlgen and run them on the ESP32. Timed for Week 13, after the AI course covers them. |
| **Otomatisasi Industri** | PLC, industrial automation | Optional: short CAN/Modbus mention in the serial-bus week. |

---

## 3. Issues in the current RPS (`RPS Sistem Tertanam.xlsx`)

- [ ] Header says semester **"4 Genap"**, but the curriculum book places it in **semester 5 (ganjil)**.
- [ ] Course code is the placeholder **ABC123**; it should be **ABK3HAB2**.
- [ ] Course description is unfinished ("Mata kuliah ini merupakan mata kuliah yang bersifat wajib…").
- [ ] "Pustaka Pendukung" is empty.
- [ ] The project rubric ("Rencana Tugas Mhs") labels the teamwork outcome **CLO-1**; it should be **CLO-3**.
- [ ] Week 16 Sub-CLO is written as "3-x".
- [ ] (In the Sistem IoT RPS) the design PLO is labelled "PLO 7"; in the 2024 book design is **PLO-04**. PLO-07 is Modern Tools.

---

## 4. Proposed CLOs (same PLO mapping as the curriculum book)

| CLO | Description | PLO | Bloom |
|---|---|---|---|
| **CLO-1** | Explain and **analyze** embedded system architecture: MCU hardware, memory map, interrupts, **timing and schedulability of real-time tasks**, and software models (superloop, FSM, RTOS). | PLO-03 | C2–C4 |
| **CLO-2** | **Design and implement safe, reliable and resource-efficient** embedded firmware for a given case: choose components, use peripherals (GPIO, timers/PWM, interrupts, serial buses, DMA), structure the code with FSMs or an RTOS, meet memory, timing and power limits, including running a lightweight ML model on the device. | PLO-04 | C5–C6, P3 |
| **CLO-3** | Work in a multidisciplinary team to build an integrated embedded + IoT + AI product. | PLO-10 | A3 |
| **CLO-4** | Identify a business opportunity from the project, including **unit cost (bill of materials), battery life and how feasible it is to manufacture**. | PLO-12 | C4, A3 |

### Sub-CLO themes, grouped under the CLOs

- **CLO-1:** embedded and real-time concepts; MCU architecture and memory map; system modeling (flowchart, FSM, data-flow diagram); task models; RTOS concepts; schedulability (rate-monotonic scheduling, response time, worst-case execution time).
- **CLO-2:** datasheet and schematic reading; toolchain (Arduino → ESP-IDF → registers); debugging and testing; GPIO and ISRs; timers, PWM, input capture; I²C, SPI and UART drivers; DMA and buffering; FreeRTOS synchronization; RAM and flash budgets; running a model on the device; low-power design; bootloader, OTA, watchdog, secure boot.
- **CLO-3:** team roles, Git, progress reporting, integration with the IoT and AI teams.
- **CLO-4:** bill of materials and unit cost, power budget turned into product battery life, market and user needs.

---

## 5. Weekly plan, Draft B (designed from scratch) — ADOPTED 2026-12-15, now in `kurikulum_es_te.md`

> The earlier draft (Draft A) followed the weekly sequence and wording of the existing `RPS Sistem Tertanam.xlsx`. It has been **removed** at the lecturer's request: the weekly plan is to be revised, not inherited. Draft B is built only from the CLOs (Section 4), the prerequisite and parallel-course constraints (Sections 1–2) and the benchmark (Section 7). Adopted by the lecturer on 2026-12-15 ("Plan B").

### Design principles
1. **Start at the hardware.** Registers, memory map and the boot sequence come first (as at CMU and UT Austin), so later topics rest on how the chip actually works.
2. **Build on semesters 3–4.** No re-teaching of ADC or sensor physics; sensors students already know are reused to practise writing drivers.
3. **No connectivity.** Owned by Sistem IoT.
4. **One measurable task per week.** There is no lab slot, so every week ends with a small hands-on deliverable (board or Wokwi) that feeds the project.
5. **Debugging and testing run throughout** rather than being a single week; each task requires a measurement (logic analyzer, timing log, current reading).
6. **The project starts in Week 1** and the product-constraint weeks (13–15) feed it directly.

### Draft B

| Week | Theme | Content | CLO | Weekly task (example) |
|---|---|---|---|---|
| 1 | What makes a system "embedded" | Constraints: cost, power, timing, reliability; teardown case study of a real product; project kickoff and team forming | 1, 4 | Teardown analysis of a product: list MCU, peripherals, constraints |
| 2 | Inside the microcontroller | ESP32 architecture, memory map, memory-mapped registers, reset and boot sequence | 1 | Read and annotate the memory map; trace boot from reset to `main` |
| 3 | Bare-metal workflow | Toolchain, build and link, flashing, on-chip debugger; first register-level GPIO | 2 | Blink + button using registers only; step through it in the debugger |
| 4 | Interrupts and event-driven design | ISR rules, latency, debouncing; FSMs to organise event handling | 1, 2 | Interrupt-driven FSM controller; measure ISR latency |
| 5 | Working with time | Hardware timers, PWM, input capture; measuring timing precisely | 2 | Servo/LED control by PWM; measure a pulse width with input capture |
| 6 | From datasheet to driver | Writing I²C/SPI/UART drivers for a sensor from semester 4 | 2 | Own driver for a known sensor, verified on a logic analyzer |
| 7 | Moving data efficiently | DMA, ring buffers, producer–consumer, streaming data | 2 | Stream sensor data at a fixed rate without losing samples |
| 8 | **UTS** | | | |
| 9 | Concurrency without an OS | Superloop, cooperative and time-triggered schedulers; shared-data bugs (races, `volatile`, atomicity) | 1 | Find and fix a planted race condition |
| 10 | RTOS fundamentals | Tasks, task states, preemptive scheduling, stack sizing | 1, 2 | Port the Week 9 program to FreeRTOS tasks |
| 11 | Real-time analysis | Periodic task model, RMS/EDF, response-time analysis, measuring WCET | 1 | Check schedulability of the project's task set; compare with measurements |
| 12 | Communication and synchronisation | Queues, semaphores, mutexes; priority inversion and deadlock | 2 | Sensor → processing → output pipeline with queues |
| 13 | Memory limits and on-device inference | RAM/flash budgets, static vs dynamic allocation, running a small ML model | 2 | Fit and benchmark a small model on the ESP32 (size, latency) |
| 14 | Energy | Power modes, duty cycling, measuring current; battery-life and BOM-cost estimate | 2, 4 | Measure current in each mode; estimate product battery life and unit cost |
| 15 | Dependability | Watchdog, fault handling and fail-safe states, bootloader and OTA, secure boot basics, firmware test strategy | 2 | Recover from an injected fault; perform an OTA update |
| 16 | Project demo and business case | Demo, report, presentation | 3, 4 | — |

### How Draft B differs from the existing RPS
- No separate "system diagram" and "modeling" weeks: system architecture moves into the Week 1 kickoff and FSMs into the interrupt week (4). Flowcharts and DFDs are no longer a topic of their own (see open issue #13).
- New: boot sequence and memory map (Wk 2), bare-metal workflow (Wk 3), DMA as its own week (Wk 7), concurrency bugs (Wk 9), a full week of real-time analysis (Wk 11).
- Debugging is a requirement in every task instead of one week.
- The project runs from Week 1 rather than only at the end.

### Notes: consequences of "Arduino IDE only" (ideas, to watch)
- **Secure boot / flash encryption** need ESP-IDF tooling, so Week 15 treats secure boot as a concept only (already reflected in `kurikulum_es_te.md`).
- **Debugger**: BlackPill needs an ST-Link probe (SWD); the ESP32-S3 has built-in USB-JTAG. Serial Monitor/Plotter is the fallback (see open issue #18).
- **DMA (Week 7)**: on the BlackPill, STM32duino exposes the STM32 HAL, so DMA can be configured directly from a sketch; on the ESP32-S3 it is reached through core APIs that use DMA internally (I2S, continuous ADC).
- **Register access (Week 3)**: possible from sketches through the ESP32 register definitions included with the core.

## 6. Assessment and delivery

**Hands-on work without a lab**
- Short **weekly take-home tasks** on the ESP32 boards students already have from Sistem IoT and the Praktikum, or in the **Wokwi** simulator. These count as "Tugas" and build up into the project.
- Ask for Sistem Tertanam modules inside **Praktikum Sinyal Diskrit, Otomatisasi & IoT**, or a 1-SKS lab in the next curriculum revision.

**Joint semester-5 project**
- Sistem IoT, Kecerdasan Buatan and Sistem Tertanam **all assess PLO-10 and PLO-12** through a team project. One shared project can serve all three:
  - Sistem Tertanam grades firmware, RTOS design, power use and how well the model runs on the device (CLO-2), plus team and business outcomes.
  - Sistem IoT grades network, cloud, app and system architecture.
  - Kecerdasan Buatan grades dataset, model and accuracy.
- Example themes: smart agriculture node, fall-detection wearable, machine-vibration monitor.
- Dates to agree among the three lecturers: datasets around Week 7, trained models around Week 12, integrated demo in Week 16.

**Suggested weights** (similar structure to the current RPS)

| Component | CLO-1 | CLO-2 | CLO-3 | CLO-4 | Total |
|---|---|---|---|---|---|
| Weekly tasks | 5 | 10 | — | — | 15 |
| Quiz | 10 | — | — | — | 10 |
| UTS | 15 | 10 | — | — | 25 |
| Project (report, demo, presentation) | — | 20 | 20 | 10 | 50 |
| **Total** | 30 | 40 | 20 | 10 | **100** |

---

## 7. Benchmark against top universities

### International

| University / course | Format | Main emphasis |
|---|---|---|
| **UC Berkeley EECS 149** | 4 units; 3 h lecture + 3 h lab a week | Models of computation (FSM, hybrid systems), analysis and verification, RTOS, execution-time analysis, scheduling, distributed systems and security. Goal: safe, reliable, resource-efficient systems. Textbook: Lee & Seshia (free PDF). |
| **CMU 18-349** | 12 units with labs | PCB design and manufacturing, ARM architecture and assembly, memory-mapped I/O, serial, ADC/DAC, timers and interrupts, syscalls, memory management, real-time scheduling, students build an **RTOS kernel**, power management, wireless, embedded control, RT-Linux, safety-critical systems. |
| **MIT 6.115** | 3-6-3 units (lab-heavy) | Building complete systems (robot arm, lamp ballast, tomography, calculator); designing systems "from scratch". |
| **UT Austin ECE 445L** | 4 h with lab, PCB production | Register-level ARM Cortex-M, interfacing to LCDs, motors, analog sensors, speakers; design competition. |

### Indonesia

| University / course | Format | Main emphasis |
|---|---|---|
| **ITS** Sistem Elektronika Tertanam (EE184542 → EE234751) | 4 SKS (sem 5 in 2018; sem 7 in 2023) | MCS51, AVR, ARM 32-bit, Raspberry Pi; GPIO, timers, interrupts, serial, I2C, CAN, OneWire. |
| **ITS** Sistem Pengaturan Embedded (EE184929) | 3 SKS elective | Embedded and real-time concepts, system design, models, embedded C, development techniques, schedulers, RTOS, ARM. **Closest to our RPS.** |
| **ITB** ET4241 Cyber Physical System (Kur 2024) | 3 SKS | Systems-engineering approach and standards; hardware blocks; drivers, OS, middleware; architecture, documentation, implementation, testing. |
| **UI** Sistem Benam 1 + 2 + Praktikum | 3 + 3 + 1 = **7 SKS** | (From our local comparison file `Kurikulum2020-S1TE.xlsx`; no current public syllabus found.) |

### Coverage comparison

| Area | Top international | Top Indonesian | Our plan |
|---|---|---|---|
| Hours | Lecture + 3–6 h lab a week | 3–7 SKS, usually with a lab | **2 SKS, no lab** ⚠️ |
| Abstraction level | Register level, ARM, some assembly | Mixed | Arduino IDE → ESP-IDF (after revision) |
| FSM and modeling | Strong (Berkeley) | ITS, ITB | ✅ |
| Peripherals and interrupts | All | All | ✅ |
| RTOS | All; CMU and UT build a kernel | ITS elective | ✅ (uses an RTOS, doesn't build one) |
| Schedulability (RMS/EDF, WCET) | Core (Berkeley, CMU) | Rare | ✅ after revision (Wk 11) |
| Power management | CMU | Rare | ✅ |
| Bootloader, OTA, memory | Partial | Rare | ✅ ahead of most |
| Safety and security | Berkeley, CMU | ITB (standards) | ✅ after revision (Wk 15) |
| Testing and documentation | CMU, ITB | ITB | ✅ (Wk 5) |
| PCB and hardware design | CMU, UT | — | ❌ leave to Perancangan Sistem Elektronika or the capstone |
| ML on the device | Rare | Rare | ✅ **stands out** |
| Business case | None | None | ✅ **unique (PLO-12)** |

### Conclusions
1. **Topics are on par** with leading programs. After the revision the course covers modeling, RTOS, schedulability, power, reliability and security.
2. **Hands-on hours are the biggest gap.** Every benchmark course has a weekly lab; we have none.
3. **Strengths to highlight** (e.g. for IABEE): the shared semester-5 project with IoT and AI, ML on the device, and the business case.

---

## 8. Action items

- [ ] Fix the RPS errors (Section 3).
- [ ] Put the new CLOs, Sub-CLOs and weekly plan (Sections 4–5) into the RPS template.
- [ ] Agree project dates and shared rubric with the Sistem IoT and Kecerdasan Buatan lecturers.
- [ ] Propose Sistem Tertanam modules in the Praktikum, or a 1-SKS lab in the next curriculum revision.
- [ ] Prepare ESP-IDF and register-level starter code plus Wokwi templates for the weekly tasks.
- [ ] Add supporting references: Lee & Seshia, *Introduction to Embedded Systems* (free); Valvano, *Embedded Systems: Real-Time Interfacing to ARM Cortex-M*; FreeRTOS and ESP-IDF documentation; emlearn / TensorFlow Lite Micro documentation.

---

---

## 9. Decision log

Items treated as settled because the curriculum book fixes them or they need no outside agreement. Reopen any of them by moving it back to Section 0.

| Date | Settled item | Basis | Moved to `kurikulum_es_te.md` |
|---|---|---|---|
| 2026-12-15 | PLO mapping PLO-03, 04, 10, 12 with 4 CLOs | Fixed by Buku Kurikulum 2024 (Tabel 6.3) | Yes |
| 2026-12-15 | No connectivity/protocol topics in Sistem Tertanam | Already covered by Sistem IoT and the Praktikum RPS | Yes |
| 2026-12-15 | ~~Weekly topic sequence (Draft A)~~ | **Withdrawn**: it was based on the existing RPS xlsx; weekly plan reopened as issue #12 | Removed |
| 2026-12-15 | **Weekly plan = Draft B ("Plan B")**, with its Sub-CLOs | Chosen by the lecturer | Yes |
| 2026-12-15 | Flowcharts/DFDs not a separate topic (FSMs inside Week 4) | Part of Plan B as chosen | Yes |
| 2026-12-15 | Register-level / bare-metal programming from Week 3 | Part of Plan B as chosen; toolchain still open (#3) | Yes |
| 2026-12-15 | Measurement tools: logic analyzer and current measurement; Wokwi for weekly tasks | Required by Plan B weekly tasks | Yes |
| 2026-12-15 | Flowcharts and DFDs taught in the software-design week (Week 4, with FSMs) | Lecturer's decision | Yes |
| 2026-12-15 | **Arduino IDE only** (ESP32 Arduino core, FreeRTOS included); register access done from sketches | Lecturer's decision (replaces open issue #3) | Yes |
| 2026-12-15 | CAN and Modbus introduced at overview level (Week 6) | Lecturer's decision (replaces open issue #5) | Yes |
| 2026-12-15 | No dedicated lab hours; SKS hours outside face-to-face used for self-practice (2 SKS = 90 h/semester) | Lecturer's decision (replaces open issue #1) | Yes |
| 2026-12-15 | **Boards: STM32 BlackPill and XIAO ESP32-S3 Sense** | Lecturer's decision (replaces open issue #15) | Yes |
| 2026-12-15 | **Self-practice = 1 h per SKS per week (2 h/week)** | Lecturer's decision (narrows open issue #16) | Yes |
| 2026-12-15 | **STM32 BlackPill before UTS (Wk 1–7), XIAO ESP32-S3 Sense after UTS (Wk 9–16)**; Week 9 opens with a short ESP32-S3 transition | Lecturer's decision (replaces proposal #17) | Yes |
| 2026-12-15 | Students already used Arduino last semester: Arduino is reviewed, not taught from scratch (Week 3 = "what Arduino hides") | Fact from the lecturer | Yes |
| 2026-12-15 | **Course idea: broad view of MCU architecture — the same software can run on different MCUs; quick grasp of key differences between MCU types is pushed** | Lecturer's decision (how to implement: open issue #19) | Yes (description and principles) |
| 2026-12-15 | **Final assessment = team project**, board of choice (STM32 or ESP32-S3), **RTOS required** | Lecturer's decision | Yes |
| 2026-12-15 | **Weekly plan in `kurikulum_es_te.md` confirmed as good** (16 weeks, two boards, Week 3 "what Arduino hides", Week 9 ESP32-S3 transition) | Lecturer's confirmation | Already there |
| 2026-12-15 | **"Same software, many MCU architectures" implemented**: (a) Week 2 key-difference checklist for three chips; (b) Week 9 porting task STM32 → ESP32-S3, combined with the race-condition task; (c) new Sub-CLO 1.5 (C4); (d) CLO-1 adds "termasuk membandingkan berbagai jenis mikrokontroler" | Lecturer accepted the recommendation (closes open issue #19) | Yes |
| 2026-12-15 | **Control: A + C + running case study of DC motor position/speed control with encoder** (Wk 5 PWM + encoder, Wk 11 control loop as periodic task, Wk 12 RTOS pipeline encoder → PID → PWM; motor control allowed as a project theme; new Sub-CLO 2.11) | Lecturer's decision (closes #21) | Yes |
| 2026-12-15 | **Hardware: small DC motor + encoder** (with a motor driver, needed to drive it) | Lecturer's decision (closes #22; procurement left to prodi) | Yes |
| 2026-12-15 | **Architecture: A + short B, no RTL coding** — Wk 2 core organisation; Wk 9 ISA comparison, short RISC-V intro, ESP32-S3 as SoC case study; Wk 13 memory hierarchy, vector instructions and why SoCs need accelerators; Wk 14 ULP coprocessor | Lecturer's decision (closes #23). Split of B: RISC-V in Wk 9, accelerator need in Wk 13 to keep Wk 9 manageable | Yes |
| 2026-12-15 | **64×32 LED matrix: A + B + C** — (A) project theme for STM32 + FreeRTOS teams only (XIAO lacks GPIO); (B) alternative weekly task in Wk 5 (timer-ISR refresh) and Wk 7 (DMA refresh), chosen instead of the motor/sensor task so no extra load; (C) Wk 11 class demo of missed refresh deadlines. Consequence: Wk 9 porting now uses the Wk 6 sensor driver (plus the Wk 7 stream for option-a students), since the matrix cannot be ported to the XIAO | Lecturer's decision (closes #26) | Yes |

---

## Sources

**Local files**
- `D:\GitHub\kuliah\kurikulum_te\Buku Kurikulum 2024 S1 TE signed ALL.pdf`
- `D:\GitHub\kuliah\kurikulum_te\RPS Sistem Tertanam.xlsx`
- `D:\GitHub\kuliah\kurikulum_te\[RPS] ABK3DAB3 - SISTEM IOT.xlsx`
- `D:\GitHub\kuliah\kurikulum_te\RPS Kecerdasan Buatan_v0.xlsx`
- `D:\GitHub\kuliah\kurikulum_te\RPS Praktikum Sinyal Digital, Otomasi, & IoT V.2.xlsx`
- `D:\TelkomUniversity\Kurikulum\Kurikulum2020-S1TE.xlsx`, `Kurikulum FORTEI.xlsx`

**Web**
- [UC Berkeley EECS 149 catalog](https://www2.eecs.berkeley.edu/Courses/EECS149) and [course overview](https://ptolemy.berkeley.edu/projects/chess/eecs149/overview.html)
- [CMU 18-349 course page](https://courses.ece.cmu.edu/18349) and [Fall 2019 schedule](https://www.andrew.cmu.edu/user/gkesden/ece349/f19/docs/schedule.pdf)
- [MIT 6.115 Microcomputer Project Laboratory](https://ee6115b.mit.edu/page/course-objectives.html)
- [UT Austin ECE 445L syllabus](https://users.ece.utexas.edu/~valvano/EE445L/EE445L_SPRING_2025.htm)
- [ITS EE184542 Sistem Elektronika Tertanam](https://its.ac.id/telektro/EE184542), [ITS EE234751](https://www.its.ac.id/telektro/wp-content/uploads/sites/27/2018/03/EE234751.pdf), [ITS EE184929 Sistem Pengaturan Embedded](https://its.ac.id/telektro/EE184929)
- [ITB ET4241 Cyber Physical System (Kur 2024)](https://six.itb.ac.id/pub/kur2024/matakuliah/53399)
