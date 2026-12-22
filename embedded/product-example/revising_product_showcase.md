# Revising: Embedded Product Showcase Deck (Indonesian market)

*Draft outline before building the PPT. Dirty file: decisions still open.*
*Version 2 (22 Dec 2026): restructured so every product is read through the course weeks, Sub-CLOs, and weekly tasks of `kurikulum_es_te.md`.*

## Decisions (22 Dec 2026)

- **Language:** English first; Indonesian version only on request.
- **Purpose:** real product analysis, BOM and business analysis (Week 1, Sub-CLO 1.1 and 4.1; callbacks in Weeks 14 and 16).
- **BOM:** estimates, labelled as such.
- **Engineering numbers:** as real as possible: vendor datasheets and regulations where available (soundbox: WISEASY/Mantra datasheets; GPS tracker: Teltonika FMC920; e-motorcycle: Gesits G1; anthropometry: KMK HK.01.07/MENKES/51/2022; HX711 datasheet). Where no public figure exists, a design calculation labelled "design example".
- **Hydroponic market:** bottom-up estimate with stated assumptions.
- **Story depth:** QRIS soundbox = full story (need → requirement → spec → subsystem → numbers → software → BOM/business); anthropometry kit = three-quarter story (no RTOS task set); the other five = the needed story (2 slides each).
- **product-example/ documents are not used.**
- Requirements storyline adopted (former open issue #6).

## Open issues

- None blocking. Indonesian version pending request.

---

## Teaching idea

The course says connectivity is covered by Sistem IoT, and the project runs from Week 1. So the deck does three things:

1. **Week 1 teardown on paper:** for each product, students see which MCU class, peripherals and constraints are inside, i.e. the Week 1 weekly task done as a worked example.
2. **A map of the semester:** every block in every product is labelled with the week that teaches it (W2…W15), so students see why each week matters.
3. **A model for the project:** every product ends with the same four questions students must answer in Milestones 1–3 (task design, scheduling, power, BOM, business).

Communication modules (4G, Wi-Fi, BLE, PLC) are shown as a black box labelled "MK Sistem IoT", consistent with design principle 3 of the curriculum and the joint-project Scenario A.

---

## Deck structure (~36 slides; Week 1 lecture uses the core, the rest is reference)

| Part | Slides | Content |
|---|---|---|
| Opening | 1–4 | Title; why study real products; how to read a product (5 lenses); the course map |
| Products | 5–32 | 7 products × 4 slides |
| Closing | 33–36 | Product × week matrix; five lessons; your project uses the same template; weekly task brief |

### Opening slides

**Slide 2: Why look at real products?** Sub-CLO 1.1: explain the constraints of embedded systems (cost, power, time, reliability) by analysing real products. Every product in this deck is sold or deployed in Indonesia.

**Slide 3: Five lenses for reading any embedded product** (used on every product):

| Lens | Question | Course weeks |
|---|---|---|
| Architecture | Which MCU class, memory, peripherals? | W2, W3, W9, W13 |
| Time | What must happen on time, and how fast? | W4, W5, W7, W11 |
| Software structure | Superloop, FSM or RTOS? Which tasks? | W4, W9, W10, W12 |
| Energy and reliability | Battery or mains? What if something fails? | W14, W15 |
| Cost and business | BOM, price, who pays, regulation | W1, W14, W16 (CLO-4) |

**Slide 4: Course map.** The 16-week plan as a strip (STM32 phase W1–7, UTS, ESP32-S3 phase W9–16) with the two running case studies (motor, LED panel). Products later "light up" the weeks they use.

### Four slides per product

1. **Problem, market, buyer** (one slide; short).
2. **Block diagram labelled with course weeks:** every block carries a week tag, e.g. `PWM 3-fasa · W5`. Communication module shown as a grey box "MK Sistem IoT".
3. **Engineering in numbers + RTOS task set:** one worked calculation in the style of the weekly tasks, plus an example task table (task, period/trigger, priority, deadline) for the W11/W12 analysis.
4. **Business and "what this means for your project":** BOM estimate vs price, business model, regulation, the lesson, plus a **design question** students can answer (usable as a quiz or oral question).

---

## Product 1: PLN smart kWh meter (AMI)

**1. Problem and market**
- Manual meter reading is slow and error-prone; PLN wants remote reading and real-time usage.
- About 1.2 million AMI meters in 8 provinces (pilot with State Grid Corporation of China, AMI managed-services contract); Jakarta replaced 175,100 postpaid meters in 125 days.
- One buyer (PLN), huge volume.

**2. Inside the device (week tags)**
- Voltage divider + current shunt/CT → metering ADC or metering IC — **W6** (SPI/UART driver to metering IC), **W7** (sampled data stream with DMA).
- MCU computes energy, keeps registers in non-volatile memory — **W2** (memory map, flash vs SRAM), **W13** (memory budget).
- RTC for time-of-use and token validity — **W14**.
- Tamper inputs (cover open, magnet) as interrupts — **W4**.
- Keypad + display for prepaid tokens, modelled as an FSM — **W4**.
- Disconnect relay with fail-safe logic, watchdog, secure firmware update — **W15**.
- PLC/RF/cellular module — *MK Sistem IoT*.

**3. Engineering in numbers (contoh desain)**
- Example: sample voltage and current at 4 kHz each (80 samples per 50 Hz cycle), 16-bit → 2 × 4000 × 2 B = 16 KB/s of raw data, so DMA into a double buffer (W7).
- Energy accumulation once per cycle (20 ms); register saved to flash on power-fail interrupt (W4 + W15).
- Example task set (W11–12): metering 20 ms (highest), tamper (event), display/keypad 100 ms, comms 1 s (lowest).

**4. Business and your project**
- B2G tender / managed service; long sales cycle; strict specs; local content.
- Design question: *"The mains fails. How much time does the MCU have to save the energy register, and how do you detect the failure?"* (W4, W15)

---

## Product 2: Electric motorcycle electronics (BMS, motor controller, VCU)

**1. Problem and market**
- About 6.4 million motorcycles sold in 2025, but electric ones are tiny: 63,146 in 2024, then sales fell about 75% in H1 2025 after the IDR 7 million subsidy ended (it had supported about 90% of sales).
- Local makers: Gesits, Polytron, Alva, United E-Motor, Volta.

**2. Inside the device (week tags)** — *this is the course's motor case study at full scale*
- **Motor controller:** 3-phase complementary PWM with dead time — **W5**; phase-current sampling synchronised to PWM, ADC + DMA — **W7**; encoder/Hall input capture — **W5**; FOC current loop as a hard real-time task — **W11**; speed control PI as in the course motor guide — **W11–12**.
- **BMS:** cell-monitor IC over SPI — **W6**; balancing and protection logic as FSM — **W4**; state-of-charge estimation (coulomb counting) — **W14**.
- **VCU/dashboard:** CAN bus between BMS, controller and display — **W6** (CAN overview); ride-mode FSM — **W4**; RTOS tasks — **W10–12**.
- Cortex-M4F/M7 with FPU for FOC maths — **W2**; watchdog and limp-home mode — **W15**.

**3. Engineering in numbers (contoh desain)**
- Example task set (W11): current loop 50 µs (20 kHz, in a timer ISR), speed loop 1 ms, BMS read 100 ms, CAN status 10–100 ms, dashboard 100 ms.
- RMS check: compare with the course examples; the current loop runs in an ISR, so its WCET must be subtracted from what is left for tasks.
- Link: the course motor kit (encoder 11 PPR × 4 × 30 = 1320 counts/rev) is the same control problem at a smaller scale.

**4. Business and your project**
- B2C via dealers; battery swapping adds subscription revenue; demand very sensitive to subsidies.
- Design question: *"The throttle sensor wire breaks. What should the controller do, and within how many milliseconds?"* (W4, W11, W15)

---

## Product 3: QRIS payment soundbox

**1. Problem and market**
- Merchants get fake transfer screenshots; the soundbox announces each verified QRIS payment aloud.
- About 72 million QRIS users and 51 million merchants by October 2026, about 97% MSMEs.
- BCA, BRI, Mandiri, DANA, OVO and GoPay (Spiker) offer soundboxes; Telkomsel sells it as a bundled service to QR acquirers.

**2. Inside the device (week tags)**
- Low-cost MCU or 4G Cat-1 module running the app; module controlled with UART AT commands — **W6**.
- Voice prompts ("Rp", digits, "ribu", "juta") stored in flash and concatenated — **W13** (flash budget).
- Audio out via DAC/I2S with DMA and double buffering — **W7**.
- Device states (booting, connecting, idle, announcing, low battery) as FSM — **W4**.
- Battery and standby current — **W14**; OTA update and secure boot — **W15**.
- 4G link and server push — *MK Sistem IoT*.

**3. Engineering in numbers (contoh desain)**
- Voice prompts: ~30 clips × 0.6 s × 16 kHz × 1 B (8-bit) ≈ 290 KB of flash; with 16-bit audio ≈ 580 KB, so compression or a lower rate matters (W13).
- Audio buffer: 16 kHz × 2 B = 32 KB/s; a 20 ms DMA half-buffer = 640 B (W7).
- Example task set: audio feeder (highest, DMA half-complete), message parser, network, battery monitor (lowest).

**4. Business and your project**
- B2B2C: banks give or rent the device; revenue comes from transaction volume and merchant loyalty, so the device is a customer-acquisition cost.
- Design question: *"Two payments arrive 0.5 s apart while the first is still being announced. How does your design avoid losing or mixing them?"* (W7 ring buffer, W12 queue)

---

## Product 4: GPS tracker / fleet telematics

**1. Problem and market**
- Theft protection and fleet management.
- Prices from about IDR 140–230k (imported, marketplace) to about IDR 2 million all-in for local brands with installation and data; subscription from IDR 99,000/month (GPS.id Recca) with remote engine cut-off.
- Local players: Super Spring, StartGPS, GPS.id; imported hardware (Concox/Jimi, Teltonika).

**2. Inside the device (week tags)**
- GNSS receiver over UART, NMEA parsing — **W6**.
- Accelerometer over I²C with motion-wake interrupt — **W4, W6**.
- Store-and-forward ring buffer when out of coverage — **W7**.
- Tasks: GNSS, sensor, logger, modem — **W10–12**.
- Deep sleep and duty cycling, battery-life estimate — **W14**.
- Engine cut-off relay with safety interlock; watchdog — **W15**.
- Cellular modem — *MK Sistem IoT*.

**3. Engineering in numbers (contoh desain)**
- Battery life (same method as the W14 task): 1000 mAh backup battery; 30 mA for 5 s every 5 min + 0.2 mA sleep → (30×5 + 0.2×295)/300 ≈ 0.70 mA → ~1400 h ≈ 2 months on battery alone.
- Store-and-forward: 1 position per 10 s × 32 B = 11.5 KB per hour of no coverage (W7, W13).

**4. Business and your project**
- Hardware + subscription; SDPPI certification; 4G devices need ≥35% TKDN.
- Design question: *"When is it safe to cut the engine remotely? Write the condition as an FSM transition."* (W4, W15)

---

## Product 5: Smart hydroponic / irrigation controller

**1. Problem and market**
- Urban farming on limited land; manual EC/pH control is tedious.
- Many prototypes (ITB, Telkom University's SIMPONI, UGM) and small sellers; no reliable market size → bottom-up estimate.

**2. Inside the device (week tags)** — *closest to a student final project*
- EC/pH/temperature/level sensors; I²C/UART sensor modules — **W6**.
- Dosing pumps and main pump with PWM/timers — **W5**.
- Dosing logic with hysteresis as FSM — **W4**.
- Tasks: sensing, control, display, logging — **W10–12**.
- Fail-safe: maximum pump run time, sensor-fault state — **W15**.
- Wi-Fi app — *MK Sistem IoT*; an ML model for leaf disease from camera images could link to **W13**.

**3. Engineering in numbers (contoh desain)**
- Dosing: pump 2 ml/s, target EC +0.2 mS/cm needs 10 ml in a 50 L tank (example) → 5 s pulse, then wait 10 min for mixing before measuring again (W4 FSM with timer, W5).
- Example task set: sensor 1 s, control 1 s (event-driven by new data), UI 200 ms, logger 1 min.

**4. Business and your project**
- One-off sale + consumables (probes, nutrients); pH-probe drift and calibration decide customer satisfaction.
- Design question: *"The pH reading suddenly jumps to 14. Is it the water or the sensor? How does your firmware decide?"* (W15)

---

## Product 6: eFishery smart feeder (cautionary case)

**1. Problem and market**
- Feed is the largest cost in fish/shrimp farming; overfeeding wastes money.
- eFishery (Bandung, 2013) built an IoT feeder that sensed water movement (fish) and acoustics (shrimp) to adjust feeding; became a unicorn; collapsed in 2025 after its finances were found far worse than reported; investors may recover about 10 cents per dollar.

**2. Inside the device (week tags)**
- Spreader motor and hopper with PWM — **W5**; feeding schedule with RTC — **W14**.
- Appetite sensing: vibration/acoustic sampling with DMA — **W7**; features or a small ML model on the device — **W13** (same pipeline as the keyword-spotting lab).
- Feeding FSM (wait, feed, measure appetite, stop) — **W4**.
- Solar/battery power at the pond — **W14**; watchdog, jammed-motor detection — **W15**.
- Connectivity — *MK Sistem IoT*.

**3. Engineering in numbers (contoh desain)**
- Acoustic sampling at 8 kHz, 1 s window = 16 KB (16-bit); 32 MFCC frames × 13 = 416 features (W13 method).
- Example task set: audio capture (DMA, highest), inference 1 s, motor control 10 ms, schedule 1 min.

**4. Business and your project**
- Hardware + platform + feed + financing; lesson about honest unit economics and governance (facts only).
- Design question: *"How would you prove, with measurements, that your feeder really saves feed?"* (testing and evidence, W15/W16)

---

## Product 7: Digital anthropometry kit for posyandu

**1. Problem and market**
- Stunting detection at posyandu needs standardised weight and length/height measurement.
- Kemenkes target: 313,737 kits for 303,416 posyandu by 2024; budget about IDR 1.3 trillion; average price about IDR 10.19 million/unit.
- Procurement barrier: only 73 providers (22%) listed in the first consolidated e-katalog phase (KPK study 2023).

**2. Inside the device (week tags)**
- Load cells + 24-bit ADC (HX711-class, custom 2-wire serial) — driver from the datasheet, **W6**.
- Averaging, tare, motion detection (baby moving) — **W5/W7** (timed sampling, buffer).
- Length/height with a distance sensor over I²C — **W6**.
- Measurement procedure as FSM (tare → place child → stable → record) — **W4**.
- Z-score vs WHO tables: float vs fixed-point, FPU — **W2**; tables in flash — **W13**.
- Battery for field use — **W14**; calibration check and error states — **W15**.
- BLE to the reporting app — *MK Sistem IoT*.

**3. Engineering in numbers (contoh desain)**
- Scale 0–25 kg with 10 g resolution needs 2500 steps (~12 bits effective); a 24-bit ADC gives margin for noise and averaging.
- Averaging 16 samples at 10 Hz → 1.6 s per stable reading; "stable" = spread < 20 g over the window.

**4. Business and your project**
- B2G via e-katalog; Kemenkes izin edar; training and after-sales in remote areas.
- Design question: *"A baby keeps moving on the scale. How does your firmware decide when the reading is valid?"* (W4, W7)

---

## Closing slides

**Slide 33: product × week matrix** (● = central, ○ = supporting)

| Week / topic | Meter | E-moto | Soundbox | Tracker | Hydro | Feeder | Anthropo |
|---|---|---|---|---|---|---|---|
| W2 architecture, memory | ○ | ● | ○ | ○ | ○ | ○ | ● |
| W4 interrupts, FSM | ● | ● | ● | ● | ● | ● | ● |
| W5 timers, PWM, encoder | ○ | ● | ○ | | ● | ● | ○ |
| W6 drivers, CAN | ● | ● | ● | ● | ● | ○ | ● |
| W7 DMA, buffers | ● | ● | ● | ● | | ● | ○ |
| W9 porting, concurrency | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| W10–12 RTOS | ● | ● | ● | ● | ● | ● | ○ |
| W11 real-time analysis | ● | ● | ○ | ○ | ○ | ○ | |
| W13 memory, edge AI | ○ | | ● | ○ | ○ | ● | ○ |
| W14 energy, BOM | ○ | ● | ● | ● | ○ | ● | ● |
| W15 reliability, OTA | ● | ● | ● | ● | ● | ● | ● |
| W16 business | ● | ● | ● | ● | ● | ● | ● |

**Slide 34: five lessons**
1. The buyer decides the design (B2G spec vs consumer price).
2. Hardware is often a cost of acquiring customers; revenue comes from service.
3. Regulation (SDPPI, TKDN, izin edar) is part of the product plan.
4. Policy can create or destroy demand overnight.
5. Honest unit economics beat a good story.

**Slide 35: your project uses the same template**

| Product slide | Your deliverable |
|---|---|
| Block diagram with week tags | Report ch. 3 + presentation slide 2 |
| Task set table | Milestone 1 (W12): RTOS design + RMS/WCET analysis |
| Engineering numbers | Timing evidence (min/avg/max) + power measurement, Milestone 2 (W14) |
| Business slide | BOM + business case, Milestone 2–3 (W14, W16) |

**Slide 36: Week 1 weekly task brief.** Each team picks one product from the deck (or another product in their home), and fills in the five-lens table: MCU class guess, peripherals, timing-critical function, likely task list, power source, BOM guess, business model. Due Week 2.

---

## Sources gathered so far
- PLN AMI: VOI (SGCC contract, 1.2 million pilot, UID Jakarta 175,100 meters), Suara Surabaya, RMOL (2026).
- Motorcycles: Trading Economics (2025 sales), Indonesia Investments (2024 sales, subsidy), Jakarta Post, Ken Research (local makers).
- QRIS: Bisnis.com (Oct 2026), detikInet and Telkomsel Enterprise (soundbox).
- GPS tracker: detikOto (Recca), JawaPos and Carmudi (Super Spring), Tokopedia listings.
- TKDN: Permenkominfo 13/2021 (inews, detik).
- eFishery: The Fish Site, Undercurrent News, Wikipedia.
- Anthropometry: Kemenkes releases (2022–2023), Katadata (budget, unit price), KPK Kajian Stunting 2023.
- Course: `kurikulum_es_te.md` (Sub-CLO table, weekly plan 4.2, project milestones 5.2).
