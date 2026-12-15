# Revising Sistem Tertanam (Embedded System), S1 Teknik Elektro, Telkom University

*Working notes for the RPS revision, December 2026*

---

## 0. Open issues (to be decided)

> Anything still awaiting a decision stays here. Once decided, move it into `kurikulum_es_te.md` and record it in the decision log (Section 9).

| # | Issue | Options | Who decides / with whom | Status |
|---|---|---|---|---|
| 1 | **No lab hours** (2 SKS lecture, 0 SKS lab) | (a) weekly take-home tasks on ESP32 / Wokwi; (b) Sistem Tertanam modules inside Praktikum Sinyal Diskrit, Otomatisasi & IoT; (c) 1-SKS lab in the next curriculum revision | Course lecturer; Prodi; Praktikum team (ITQ, KDF, JNT) | Open |
| 2 | **Joint semester-5 project** with Sistem IoT and Kecerdasan Buatan | Joint project with shared rubric vs. separate projects. Milestones: dataset ~Wk 7, model ~Wk 12, demo Wk 16 | Lecturers of Sistem IoT (ITQ) and Kecerdasan Buatan (WAC) | Open |
| 3 | **Programming level** | Arduino IDE only vs. Arduino → ESP-IDF/register level from Week 4 | Course lecturer | Open |
| 4 | **Assessment weights** | Draft in Section 6 (tasks 15, quiz 10, UTS 25, project 50) | Course lecturer / Prodi | Open |
| 5 | **CAN/Modbus** in the serial-bus week (Wk 10) | Include as a short topic vs. leave out | Course lecturer; Otomatisasi Industri lecturer | Open |
| 6 | **PCB/hardware design** | Leave to Perancangan Sistem Elektronika / capstone vs. small assignment here | Prodi | Open |
| 7 | **Semester mismatch**: RPS says "4 Genap", curriculum book says semester 5 | Confirm semester 5 and fix the RPS | Prodi | Open |
| 8 | **PLO label error in the Sistem IoT RPS** (design labelled "PLO 7"; it is PLO-04) | Tell the Sistem IoT RPS owner | Sistem IoT lecturer | Open |
| 9 | **More credits** in the next curriculum revision (benchmarks: 3–7 SKS with labs) | Propose 3 SKS or 2+1 | Curriculum team | Open |
| 10 | **Benchmark gap**: no current public syllabus for UI (only the 2020-era local comparison file) and no ETH/other EU course detail | Request docs from UI contacts / search further | Course lecturer | Open |
| 11 | **ML deployment tooling** for Week 13 | emlearn / micromlgen (classical ML) vs. TensorFlow Lite Micro / Edge Impulse (NN) | Course lecturer; AI lecturer | Open |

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

## 5. Revised weekly plan (2 SKS, 16 weeks)

| Week | Topic | CLO | Link to parallel courses |
|---|---|---|---|
| 1 | Introduction to embedded and real-time systems; **review of Mikrokomputer**; ESP32 architecture and memory map | 1 | — |
| 2 | System diagrams and architecture; choosing an MCU and components; reading datasheets | 1, 2 | — |
| 3 | Modeling: flowcharts, **finite state machines**, data-flow diagrams | 1 | — |
| 4 | Toolchain and HW-SW integration: **from Arduino down to ESP-IDF and registers**, build process, reading schematics | 2 | — |
| 5 | Debugging and testing: on-chip debugger, logic analyzer, unit tests, error correction | 2 | — |
| 6 | GPIO and interrupts: ISR design, debouncing, latency | 2 | — |
| 7 | Timers, PWM, input capture | 2 | — |
| 8 | **Midterm (UTS)** | — | — |
| 9 | Task management: superloop, event-triggered, time-triggered | 1 | — |
| 10 | Peripheral drivers (I²C, SPI, UART) and DMA, using the sensors from semester 4; optional CAN/Modbus | 2 | Sensor dan Aktuator; Otomatisasi Industri |
| 11 | RTOS 1: FreeRTOS tasks, scheduling, **schedulability analysis (RMS, response time, WCET)** | 1, 2 | — |
| 12 | RTOS 2: queues, semaphores, mutexes, mailboxes; priority inversion | 2 | The IoT course's communication code runs as one RTOS task |
| 13 | Managing memory and **running ML on the device**: RAM and flash budgets, exporting DT/RF/logistic models trained in the AI course to C | 2 | Kecerdasan Buatan Wk 11–14 |
| 14 | Reducing power: sleep modes, duty cycling, measuring current, battery-life estimates | 2, 4 | — |
| 15 | Updating code and reliability: bootloader, OTA, watchdog, **secure boot and flash encryption**, fail-safe states | 2 | — |
| 16 | Project demo and business case | 3, 4 | Same demo as the Sistem IoT and Kecerdasan Buatan projects |

### Main changes from the current RPS
1. RTOS moved earlier (Wk 13–14 → Wk 11–12) so the IoT and AI projects can use it.
2. New week on memory limits and running a model on the device, timed to follow the AI course.
3. Bootloader/OTA moved to Week 15 with reliability and security topics.
4. Schedulability analysis added (closes the main gap with Berkeley and CMU).
5. Shift from the Arduino IDE to ESP-IDF and register level from Week 4.
6. No connectivity or protocol topics (owned by Sistem IoT).

---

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
| 2026-12-15 | Weekly topic sequence (Section 5), without the open items in Section 0 | Within the course's own 2 SKS scope | Yes |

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
