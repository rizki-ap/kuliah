# Revising Sistem Tertanam (Embedded System), S1 Teknik Elektro, Telkom University

*Working notes for the RPS revision, December 2026*

---

## 0. Open issues (to be decided)

> Anything still awaiting a decision stays here. Once decided, move it into `kurikulum_es_te.md` and record it in the decision log (Section 9).

| # | Issue | Options | Who decides / with whom | Status |
|---|---|---|---|---|
| 2 | **Joint semester-5 project** with Sistem IoT and Kecerdasan Buatan | Decided to pursue (see log). Still needs the other lecturers' agreement: one product per team, each course grades its own part; propose aligning their checkpoints with our milestones (Wk 12 design, Wk 14 integration, Wk 16 final demo) | Course lecturer with Sistem IoT (ITQ) and Kecerdasan Buatan (WAC) lecturers | In progress — coordination |
| 9 | **3-SKS version of the curriculum** | Next piece of work: propose a 3-SKS plan (e.g. 2 SKS lecture + 1 SKS lab, or 3 SKS with more face-to-face practice) based on the current 2-SKS plan | Course lecturer, then curriculum team | Next |
| 18 | **Practical checks before the semester** | (a) BlackPill upload over USB DFU in Arduino IDE needs STM32CubeProgrammer installed on student laptops; (b) mlsysbook.ai's XIAO labs pin an older ESP32 Arduino core version for the Edge Impulse library, so fix one core version for the class (the motor-control examples support both core 2.x and 3.x); (c) STM32FreeRTOS library on the BlackPill for project teams; (d) compile and run the guide's example code on real hardware (not yet tested) | Course lecturer (bench test) | Open. (b) decided 29 Dec: ESP32 Arduino core 2.0.x for the whole class; exact version (e.g. 2.0.11 as in the Edge Impulse labs, or 2.0.17) still to fix after a bench test |
| 24 | **Curriculum gap audit** (e.g. no course builds a simple CPU core in HDL) | Deferred by the lecturer; bridging advice in Section 11 | Curriculum team | Deferred |
| 28 | **LED-matrix board support and interface board** | See analysis in Section 12. Single-colour panels need far fewer pins, so the XIAO ESP32-S3 Sense can probably drive one directly; an interface board (5 V level shifting, connector, power) is useful for every board; ESP32-CAM possible only with the 6-pin panel type and care with boot-strapping pins | Course lecturer | Open — idea; panel now fixed as 4× P10 HUB12 (6-pin type), so the XIAO and ESP32-CAM options can be checked |
| 31 | **Guide and example code for the LED-matrix case study** | Write it like the motor-control guide for the decided panel: four P10 HUB12 32×16 modules chained to 64×32 (about 6 GPIO) | Course lecturer / Claude | Next — unblocked |
| 32 | **Week 13 lab and slides** (lecturer's material in `D:\GitHub\kuliah\ai\mlsysbook-labwork`: Lab 1 setup, Lab 2 image classification, Lab 3 FOMO object detection, Lab 4 keyword spotting, Lab 4 motion classification/anomaly; Labs 2–4 also in Indonesian) | Proposal: Lab 1 setup as Week 12 homework; Week 13 self-practice = Lab 2 (image classification) comparing two model sizes (MobileNetV1 α0.10 vs MobileNetV2 α0.35), EON on/off, measuring RAM, flash, latency, accuracy; Lab 3/4 as project options. To fit 2 h, lecturer prepares a ready Edge Impulse project/dataset so students focus on deploy + measure. Motion lab needs an extra MPU6050 IMU (XIAO Sense has none) → link to the motor case study (vibration anomaly) as a project idea. Note: the labs recommend ESP32 core 2.0.11 (written when 3.x was alpha) → settle with #18b | Course lecturer | Open — proposal |
| 33 | **Final project guideline (lecturer draft, 2026-12-17)** — teams of max 3; real hardware; specific function; RTOS with ≥3 tasks incl. ≥1 time-constrained task; AI and IoT "good if"; ≥1 sensor + ≥1 actuator; outputs: PPT + video/YouTube; deadline 11 Jan 2027 | Critique: (1) "time-constrained" undefined and no required evidence (period/deadline, measured jitter/response time); (2) "3 tasks" gameable without inter-task communication and a task diagram; (3) PPT + video cannot verify code, timing or individual contribution — add source code, short report/README, live demo or Q&A, peer review; (4) drops CLO-4 (BOM/business) and CLO-3 evidence that the plan assesses; (5) ~3.5 weeks incl. Christmas/New Year with no checkpoint — add proposal (~22–23 Dec) and progress check (~5 Jan); (6) bonus for AI/IoT undefined; (7) boards/RTOS/actuator not defined; (8) no rubric; (9) team size max 3 vs plan fallback 3–4. Also unclear whether this is for the current cohort (old RPS) or the new plan | Course lecturer | Guideline updated 17 Dec with lecturer decisions: proposal 24 Dec, progress 2 Jan (Sat, online), demo/presentation 11–16 Jan; boards STM32/ESP32/RP2040/any non-Linux MCU; rubric and +10 bonus OK; late −5 points/day; submission via team GitHub repo cloned from rizki-ap/embedded template + Google Sheet. Round 2: progress via Zoom (schedule in WhatsApp group), all deliverables due 11 Jan 08:30 WIB, solo teams case-by-case, report template `Laporan_NamaProyek.docx` created (lecturer to upload to rizki-ap/embedded/doc/). Resolved |
| 36 | **Week 1 hook product** (hardware part decided 29 Dec: everything per team) | Must represent the TelU EE minors (electronics, embedded, control, biomedical, power). Proposal: PLN prepaid meter ("meter token") as the main story + 1-min montage (motor controller, pulse oximeter / digital anthropometry, solar charge controller, QRIS soundbox); alternatives: course motor kit + montage, or five equal mini-stories. Meter facts to be checked from public sources before building | Course lecturer | Open |
| 38 | **Consequences of the 29 Dec decisions (to do)** | (a) W15 decks (`W15_Dependability_EN.pptx`, `P15_Keandalan_ID.pptx`): core 2.0.x was chosen, so slide 16 should show the core 2.x watchdog API (`esp_task_wdt_init(3, true)`) as the main code and 3.x as the side note; rollback/OTA API is the same. (b) Product decks (W14/P14): change the "Week 1 task, due Week 2" slide into a Week 14 task (P14 has the lecturer's own images: edit carefully). (c) W14 now holds products/business + the SoC case study (moved from W13): check it fits 25 min + 2 h. (d) Kits only in class: 2–3 sets for about 15 teams in ~60 min of studio gives each team only a few minutes per session; the motor-kit weeks (5, 11) may need a rota inside the studio. (e) Hardware per team: only the board holder can practise at home; the "first time with STM32" guide should tell other members to use Wokwi (Blue Pill/Uno) meanwhile. (f) Write the "first time with STM32" guide and the new Week 1 deck | Course lecturer / Claude | Open |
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
- **Debugger**: decided not needed (many Arduino-IDE examples for STM32 exist). Debugging uses Serial Monitor/Plotter, asserts and pin toggling watched on the logic analyzer. ESP32-S3 USB-JTAG can still be shown as an optional demo.
- **DMA (Week 7)**: on the BlackPill, STM32duino exposes the STM32 HAL, so DMA can be configured directly from a sketch; on the ESP32-S3 it is reached through core APIs that use DMA internally (I2S, continuous ADC).
- **Register access (Week 3)**: possible from sketches through the ESP32 register definitions included with the core.

## 6. Assessment and delivery

**Decided and moved to `kurikulum_es_te.md` (Section 5):** weights per CLO (tasks 15, quiz 10, UTS 25, project 50) and the project graded in three milestones (Wk 12, 14, 16) plus peer review.

**Hands-on work**: no lab hours; 20–30 min intro/guide in class, 2 h/week self-practice on breadboard + sensors or Wokwi; 2–3 kit sets per case study from the lecturer.

**Joint semester-5 project (being pursued, open issue #2)**
- Sistem IoT, Kecerdasan Buatan and Sistem Tertanam all assess PLO-10 and PLO-12 through a team project. One shared product can serve all three:
  - Sistem Tertanam grades firmware, RTOS design, power and on-device inference (CLO-2), teamwork and business case.
  - Sistem IoT grades network, cloud, app and system architecture.
  - Kecerdasan Buatan grades dataset, model and accuracy (Edge Impulse is a natural shared tool).
- Our project rule still applies: STM32 or ESP32-S3, RTOS required.
- Example themes: smart agriculture node, fall-detection wearable, machine-sound monitor (XIAO microphone + Edge Impulse), motor speed control with anomaly detection.
- Proposal to the other lecturers: align their checkpoints with our milestones (Wk 12 design, Wk 14 integration, Wk 16 final demo).

---

## 7. Benchmark against top universities

> Only publicly available documents are used (lecturer's rule, 2026-12-15). The UI entry, which came from a local comparison file, has been removed.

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

### Coverage comparison

| Area | Top international | Top Indonesian | Our plan |
|---|---|---|---|
| Hours | Lecture + 3–6 h lab a week | 3–4 SKS | **2 SKS, no lab; 2 h/week self-practice** ⚠️ |
| Abstraction level | Register level, ARM, some assembly | Mixed | Arduino IDE with direct register access |
| FSM and modeling | Strong (Berkeley) | ITS, ITB | ✅ |
| Peripherals and interrupts | All | All | ✅ |
| RTOS | All; CMU and UT build a kernel | ITS elective | ✅ (uses an RTOS, doesn't build one) |
| Schedulability (RMS/EDF, WCET) | Core (Berkeley, CMU) | Rare | ✅ after revision (Wk 11) |
| Power management | CMU | Rare | ✅ |
| Bootloader, OTA, memory | Partial | Rare | ✅ ahead of most |
| Safety and security | Berkeley, CMU | ITB (standards) | ✅ after revision (Wk 15) |
| Testing and documentation | CMU, ITB | ITB | ✅ (Wk 5) |
| PCB and hardware design | CMU, UT | — | ❌ by decision: breadboard + sensors or Wokwi only |
| ML on the device | Rare | Rare | ✅ **stands out** (Edge Impulse, mlsysbook.ai labs) |
| Business case | None | None | ✅ **unique (PLO-12)** |

### Open course resources (public)

| Resource | Use for this course |
|---|---|
| **mlsysbook.ai** (Harvard, *Machine Learning Systems*) — hardware kit labs for the Seeed XIAO ESP32S3: image classification, object detection, keyword spotting, motion classification and anomaly detection; the image-classification lab trains with Edge Impulse (transfer learning, int8 quantisation) and deploys as an Arduino library | Week 13 and ML project themes; same board as ours. Note: the lab keeps an older ESP32 Arduino core version (open issue #18b) |

### Conclusions
1. **Topics are on par** with leading programs. After the revision the course covers modeling, RTOS, schedulability, power, reliability and security.
2. **Hands-on hours are the biggest gap.** Every benchmark course has a weekly lab; we have none.
3. **Strengths to highlight** (e.g. for IABEE): the shared semester-5 project with IoT and AI, ML on the device, and the business case.

---

## 8. Action items

- [ ] Coordinate the joint project with the Sistem IoT and Kecerdasan Buatan lecturers (#2).
- [ ] Put the clean plan (`kurikulum_es_te.md`) into the RPS template; RPS semester = 5.
- [ ] Bench-test the practical checks (#18), including the motor-control example code.
- [ ] Decide the panel type (#30), then write the LED-matrix guide (#31).
- [ ] Plan kit booking for 2–3 sets per case study (#29).
- [ ] Next: propose the 3-SKS version (#9).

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
| 2026-12-15 | **Joint project with Sistem IoT and Kecerdasan Buatan: pursue it** | Lecturer's decision; agreement with the other lecturers still pending (#2) | Yes ("diupayakan") |
| 2026-12-15 | **Weights accepted** (tasks 15, quiz 10, UTS 25, project 50); **project graded in milestones** Wk 12 (10), Wk 14 (15), Wk 16 (20) + peer review (5) | Lecturer's decision (closes #4); milestone split proposed by Claude per the instruction to spread the evaluation over the last weeks | Yes |
| 2026-12-15 | **No PCB design**: breadboard + sensors or Wokwi only | Lecturer's decision (closes #6) | Yes |
| 2026-12-15 | **Semester 5** | Lecturer's confirmation (closes #7) | Yes |
| 2026-12-15 | **Sistem IoT RPS label error ignored** — not this course's concern | Lecturer's decision (closes #8) | — |
| 2026-12-15 | **Stay at 2 SKS now; a 3-SKS proposal comes next** | Lecturer's decision (#9 becomes the next task) | — |
| 2026-12-15 | **Benchmark only with publicly available documents**; UI entry removed | Lecturer's decision (closes #10) | — |
| 2026-12-15 | **Edge Impulse** for on-device ML; follow the **mlsysbook.ai** XIAO ESP32-S3 labs | Lecturer's decision (closes #11) | Yes |
| 2026-12-15 | **White (2024) is a supporting reference, not the main one**; its contribution mapped in Section 10 | Lecturer's decision (narrows #14) | Yes |
| 2026-12-15 | **20–30 min of face-to-face material per week as intro/guide to self-practice** | Lecturer's decision (narrows #16) | Yes |
| 2026-12-15 | **No ST-Link/JTAG debugging needed**; Serial Monitor/Plotter + logic analyzer | Lecturer's decision (replaces part of #18) | Yes |
| 2026-12-15 | **Most students used Arduino Uno** last semester; Week 2 checklist uses the Uno (ATmega328P) | Fact from the lecturer (closes #20) | Yes |
| 2026-12-15 | **Curriculum gap audit deferred**; only bridging advice for now (Section 11) | Lecturer's decision (#24 deferred) | — |
| 2026-12-15 | **Guide and examples for the control case study**; students innovate from the examples → `panduan_studi_kasus_kendali_motor.md` | Lecturer's request | Yes (referenced) |
| 2026-12-15 | **Lecturer provides 2–3 hardware sets per case study** (LED matrix; motor + driver) | Lecturer's decision (closes #27) | Yes |
| 2026-12-15 | **LED matrix is single-colour only** (64×32) | Lecturer's constraint; the RGB/HUB75 wording replaced | Yes |
| 2026-12-29 | **Week order follows the decks (#34)**: W10 RTOS + communication/sync, W11 real-time analysis (motor control with separate tasks), W12 energy, W13 memory + edge AI, W14 embedded products/business, W15 dependability; W1 gets a new deck | Lecturer's decision | Yes |
| 2026-12-29 | **Week 1 (#35)**: class needs no hardware or installation; content = characteristics mapped to weeks, parameters in numbers, Arduino framework vs chip; task = teardown from public internal photos (e.g. FCC ID) or an old device; setup via the "first time with STM32" guide as homework | Lecturer's decisions (29 Dec) | Yes |
| 2026-12-29 | **Hardware bought per team (#36)**: BlackPill for W1–7, XIAO ESP32-S3 Sense after UTS, plus sensors | Lecturer's decision | Yes |
| 2026-12-29 | **Wokwi policy (#37)**: each weekly task labelled "Wokwi OK" or "hardware required"; measured work, kits and project need hardware; submit Wokwi link + short video/screenshot | Lecturer's decision; Wokwi has no STM32F411 (docs.wokwi.com, checked 29 Dec) | Yes |
| 2026-12-29 | **ESP32 Arduino core 2.0.x for the whole class (#18b)** | Lecturer's decision (Edge Impulse compatibility) | Yes |
| 2026-12-29 | **Session = intro + short quiz (~5 min) + studio (#16)** | Lecturer's decision | Yes |
| 2026-12-29 | **Shared kits used only in class (#29)** | Lecturer's decision | Yes |
| 2026-12-29 | **LED panel = four P10 HUB12 32×16 modules chained to 64×32 (#30)** | Lecturer's decision | Yes |
| 2026-12-29 | **Workload (#25)**: SoC case study moves to W14; W11 sampling-period comparison becomes part of the project | Lecturer's decision | Yes |
| 2026-12-29 | **No single main textbook; per-topic readings; pass thresholds follow the prodi standard (#14)** | Lecturer's decision | Yes |

---

## 10. What White (2024) contributes to our plan

*Making Embedded Systems*, 2nd ed. is a supporting reference, used chapter by chapter. Chapter list from the author's public companion repository.

| White chapter | Where it supports our plan |
|---|---|
| 1 Introduction | Wk 1 (what makes a system embedded, constraints) |
| 2 Creating a System Architecture | Wk 1 kickoff, Wk 4 software design (diagrams) |
| 3 Getting Your Hands on the Hardware | Wk 3 (bring-up, what Arduino hides) |
| 4 Outputs, Inputs, and Timers | Wk 3, Wk 5 |
| 5 Interrupts | Wk 4 |
| 6 Managing the Flow of Activity (main loops, state machines) | Wk 4 (FSM), Wk 9 (superloop, schedulers) |
| 7 Communicating with Peripherals | Wk 6, Wk 7 |
| 8 Putting Together a System (displays, ADCs, sensors) | Wk 6; LED-matrix case study |
| 9 Getting Into Trouble (debugging, causing problems on purpose) | Wk 3 debugging without a debugger; Wk 9 planted race condition; Wk 15 fault injection |
| 10 Building Connected Devices (updates, security) | Wk 15 (OTA, secure boot concept) |
| 11 Doing More with Less (RAM, code space, cycles) | Wk 13 |
| 12 Math (incl. floating point) | Wk 11–12 (discrete PID, fixed vs floating point) |
| 13 Reducing Power Consumption | Wk 14 |
| 14 Motors and Movement | Wk 5, 11, 12 motor case study |

**What White does not cover for us:** schedulability analysis (RMS/EDF, response time), multi-architecture comparison (ARM vs Xtensa vs RISC-V), RTOS-specific practice, Edge Impulse workflow. These come from lecture notes, mlsysbook.ai and vendor documentation.

---

## 11. Bridging curriculum gaps (advice only; full audit deferred)

| Gap | What this course can do now | What other courses / later work can do |
|---|---|---|
| No course builds a CPU core in HDL | Wk 9 short RISC-V intro; Wk 13 why SoCs need accelerators; point interested students to free tools such as the Ripes RISC-V pipeline simulator for self-study | Suggest a "simple RISC-V core" lab to the Desain SoC dan FPGA / Desain IC Digital lecturers |
| Control theory (sem 4) vs. implementation | Motor case study (Wk 5, 11, 12) with a short PID refresher in the guide | Robotika (sem 6) builds on it |
| ML theory vs. deployment | Edge Impulse + mlsysbook.ai labs (Wk 13) | Joint project with Kecerdasan Buatan |
| Connectivity | Not taught here | Sistem IoT; joint project |
| PCB / hardware design | Breadboard + Wokwi only | Perancangan Sistem Elektronika, capstone |
| Hands-on hours | 2 h/week self-practice, shared kits, simulated motor plant | 3-SKS proposal (#9) |
| Industrial buses | CAN/Modbus overview (Wk 6) | Otomatisasi Industri |

---

## 12. LED-matrix interface board idea (lecturer's idea, 2026-12-15)

**Goal:** fewer pins on the MCU side, so smaller boards (even an ESP32-CAM) can drive a **single-colour** 64×32 panel.

**Pin needs by panel type** (check against the actual panel, #30):

| Panel type | Signals | GPIO |
|---|---|---|
| Mono HUB75 64×32 (1/16 scan) | R1, R2, A, B, C, D, CLK, LAT, OE | 9 |
| P10-type HUB12 32×16 modules (1/4 scan), four chained to 64×32 | A, B, CLK, LAT (SCLK), OE, R (data) | 6 |

**What each board can do**
- **BlackPill:** plenty of GPIO for either type.
- **XIAO ESP32-S3 Sense:** 11 edge GPIO; either type fits if the SD-card SPI pins are not in use. So the ESP32-CAM is probably not needed.
- **ESP32-CAM:** with the SD card unused, about 6 GPIO are free and several are boot-strapping pins (2, 12, 15) that must sit at the right level during reset → only the 6-pin HUB12 type, with care.

**Interface board (suggested contents)**
- 3.3 V → 5 V level shifter (e.g. 74HCT245) for the panel inputs; most panels expect 5 V logic.
- Panel connector and a separate 5 V power input with a fuse/polyfuse and a bulk capacitor.
- Optional 74HC595 shift register for the row-address lines to save 2–4 more GPIO (costs extra time per row change — itself a nice timing exercise).
- Same board works with BlackPill, XIAO and ESP32-CAM, so the LED case study can be done on any of them.

**Open questions:** panel type (#30); whether to make the board on stripboard/breadboard (no PCB design in this course) or have the lecturer prepare it; board support for the LED project theme (#28).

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
- [mlsysbook.ai hardware kits](https://mlsysbook.ai/kits/) and [XIAO ESP32S3 image-classification lab](https://mlsysbook.ai/kits/contents/seeed/xiao_esp32s3/image_classification/image_classification.html)
- [Making Embedded Systems companion repository (chapter list)](https://github.com/eleciawhite/making-embedded-systems)
- [Permendikbudristek 53/2023 summary: 1 SKS = 45 hours per semester](https://sevima.com/kemendikbud-ubah-aturan-1-sks-setara-45-jam-per-semester/)
