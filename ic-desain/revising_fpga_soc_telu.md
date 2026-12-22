# Desain SoC dan FPGA (ABK4ZBB3): curriculum revision

Working file (ideas, review, open issues). Decided items move to a clean Indonesian plan later.
Contents: competency review (§1–7) and draft 16-week plan (§8). Written 22 Dec 2026.

## 0. Open issues

Decided items are in the decision log (§10).

| # | Open item | Working assumption in the plan | Needed from |
|---|---|---|---|
| O1 | Loan of the MCL FIT boards: written agreement, and are they free in **both** semesters? | Yes; if not, one board per team and the plan still works | Lab MCL FIT |
| O2 | Quartus version. The current course guide installs 18.1, which is **too old for Nios V** | Quartus Prime Lite **25.1** with Questa Starter and the RiscFree IDE, for everyone | Teaching team, lab |
| O3 | Agreement on the revision | Novi (NVP, RPS author), Diyah (YAW), Ma'muri, Rizki | Teaching team |
| O4 | PLO mapping (4, 5, 7, 10) | As in §6 | Prodi |
| O5 | The practicum does not say which HDL it uses; its supporting book is VHDL | Verilog is taught from zero, starting in week 2 | Digital lab |
| O7 | AI rules: none for UTS and the oral, allowed with disclosure for labs and project | As written in the clean plan §8.2 | Teaching team |
| O8 | Ma'muri's lecturer code, and whether to add Ma'muri as RPS developer | Name only for now, under team teaching | Rizki |
| O9 | The template's lab and UTS rubric tops out at 80, while the project rubric goes to 100 | Kept as in the 2024 template | Prodi |
| O10 | Topic list rolls forward each year: CNN (2027) would replace DQN (2022) after March 2027 | As written in the clean plan §7.2 | Teaching team |
| O11 | Formal prerequisite: **Mikrokomputer added** to the 2024 pair (Teknik Digital, Algoritma dan Pemrograman), because weeks 9–12 need C on hardware, memory maps and interrupts. It is compulsory in semester 3, so it should not shut anyone out | Added in the plan and RPS draft | Prodi |
| O12 | Written confirmation of ICDeC as development partner | Verbal agreement from Prof. Trio (told to Rizki) | ICDeC |
| O14 | One or two UAS sessions? 10 teams do not fit well in 150 minutes | Two sessions, 25–30 minutes per team; a one-session fallback is written in | Rizki |
| O15 | Target clock for Lab 3: the multiplier must fail with Quartus settings alone and pass with pipelining | To be found on the DE10-Nano device | Lab pilot |

## 1. Main conclusion

The current RPS trains students to **write small Verilog circuits and put them on a board**. The opportunity is for people who can **build, verify and integrate a system on a chip**. "SoC" is in the course title, but no week teaches a processor, a bus or hardware/software integration.

The proposed competency, in one sentence:

> Lulusan mampu merancang, memverifikasi, dan mengintegrasikan akselerator perangkat keras ke dalam SoC berbasis FPGA hingga memenuhi target kinerja terukur, serta mempertanggungjawabkan pilihan platform, IP, dan tool-nya.

The chip war is not a lecture topic to add. It changes **which skills last**: skills that move between vendors, evidence that a design works, and the ability to justify a technology choice.

## 2. What the current RPS delivers

Source: `RPS-Sistem Chipset Tunggal-Versi 2.xlsx` (27 Aug 2024). 3 SKS, no practicum hours.

| Current CLO | PLO | Weight |
|---|---|---|
| CLO-1 Design an HDL-based digital system on FPGA or SoC | 4 | 40% |
| CLO-2 Implement and evaluate it | 9 | 45% |
| CLO-3 Work in a team | 10 | 15% |

**Keep:** the project-based second half (weeks 10–16), the staged project reports, and the rubric.

**Fix:**

1. **No SoC content.** "SoC" appears as a target device, never as a skill.
2. **Weeks 3–6 repeat Teknik Digital:** multiplexers, adders, flip-flops, counters, Mealy/Moore FSMs. Only the notation (Verilog) is new.
3. **Verification is almost absent.** Students simulate, but no week teaches testbenches, coverage or assertions.
4. **No timing.** Constraints, setup/hold, timing closure and clock-domain crossing are missing.
5. **The CLOs can't be measured.** "Mampu merancang sistem digital" sets no target for speed, area or correctness.
6. **Old references and tools.** The main book is from 2004. ModelSim FPGA Edition is no longer supported from Quartus Standard/Lite 21.1; Questa replaces it [1].
7. **Internal error.** The task sheet maps tasks to PLO 3, 7 and 10, while the CLOs use PLO 4, 9 and 10.

**What students know when they arrive** (checked in both RPS files):

| Course | HDL content |
|---|---|
| Teknik Digital (AZK2HAB3) | None in the weekly plan; Quartus and FPGA board "optional" |
| Praktikum Teknik Digital & Mikrokomputer (ABK2DAB1) | **One session** (week 2): FPGA, its software, and basic gates in HDL. Weeks 3–8 cover combinational and sequential circuits without mentioning HDL. Quartus is not in the software list |

So students have **seen** an FPGA and an HDL once. They have not designed with one. Verilog is therefore taught from zero, starting in week 2.

## 3. The chip war: what it changes in the course

| What happened | What it means for our graduates (my reading) |
|---|---|
| May 2025: the US ordered major EDA vendors to stop supplying China, then lifted the order [2] | Tool access can be switched off by policy. Teach **one vendor flow plus one open flow** (Quartus/Questa, plus Icarus Verilog or Verilator with Python) |
| 11–15 Dec 2026: new worldwide US controls on EDA tools for backside-power chips [3] | Controls now reach software, not only chips. This rule concerns leading-edge design, so **it does not touch our Cyclone V work** |
| 21 Dec 2026: Congress passed a bill tightening chip exports, tracking chips and pressing allies to align. **Awaiting the President's signature** [4] | Export rules are becoming part of ordinary engineering decisions |
| US-headquartered vendors hold most of the FPGA market (one estimate: over 90%); Chinese vendors are growing in low and mid densities [5] | Every FPGA board we own is a US-vendor device. Teach **portable RTL**: isolate vendor IP behind wrappers |
| RISC-V is an open standard, and its governing body is based in Switzerland [6] | Our processor, **Nios V, shows the limit of "open"**: the RISC-V instruction set is open, but the core is Altera's own IP, needs a licence file and runs only on Altera devices |

**Why FPGA suits Indonesia here:** a student can design and test real hardware without a fab or a tape-out budget. Nothing I found restricts Indonesian use of mature FPGAs such as ours. The realistic risk is dependence on one vendor, not an embargo.

PLO-4 already asks for this: design *"dengan mempertimbangkan sumber daya nasional dan perspektif global"*. No new PLO is needed.

## 4. Where the opportunities are

### Global: verification is the scarce skill
- 87% of FPGA projects in the 2024 Wilson/Siemens study let a non-trivial bug reach production [7].
- For IC/ASIC, first-silicon success fell from 14.4% (2024) to 5% (2026) [8].

### Regional: the nearest real job market
- **Malaysia:** 60,000 skilled engineers by 2030 [9]; 10,000 trained with Arm over four years; first Arm-based local chip targeted for 2030 [10].
- **Vietnam:** 50,000 engineers by 2030, 15,000 of them in design (from the funding proposal, checked 18 Dec 2026).
- **Vacancies:** one job board listed 107 FPGA results for Penang on 22 Dec 2026 [11] and 379 for Singapore on 30 Oct 2026 [12]. These are keyword matches with duplicates, so read them as "active market", not a count.
- Altera designs and verifies FPGA IP and silicon in Penang [13], using the same vendor family as our boards.
- The same programmes also train our graduates' competitors. A certificate won't stand out; **a verified, documented design will**.

### Indonesia: real momentum, still a small market
- **Talent:** Danantara and Arm plan to train 15,000 people; the first 1,000 started in May 2026 [14].
- **Roadmap:** the priority sectors are IoT, automotive, AI and data centres [15].
- **Defence:** PT Len (Bandung) named semiconductors, AI, radar and satellites as its four strategic technologies in Oct 2026 [16]. Radar and communication signal processing are classic FPGA work.
- **Caution:** the OECD puts the chip sector below 0.1% of GDP and points to assembly, test and packaging as the near-term base [15]. **Pure chip-design jobs at home are few.** Most local demand will be FPGA/embedded work inside defence, telecom, instrumentation and IoT firms.
- **No design standard found:** the national semiconductor SKKNI (No. 130/2024, 48 units) opens with packaging-equipment operation [17]. I could not open the full list, so check whether any unit covers design.

**Conclusion:** aim at Penang/Singapore entry level, and use LSI Design Contest topics as projects, which give an international yardstick. That serves both markets.

## 5. Competency gap

"Demand" comes from about ten adverts for Penang, Singapore, Indonesia and the US [11–13, 18]. It is a small sample, and many of the posts want experience.

| Competency | Demand | Current RPS | Target |
|---|---|---|---|
| RTL in Verilog or SystemVerilog | Very common | Basic | **Core, in Verilog** |
| Self-checking testbench, reference model, coverage | Very common | Missing | **Core**, Verilog driven by Python |
| Synthesis, constraints, timing closure | Very common | Missing | **Core** |
| Bus protocols (AXI, Avalon) and IP integration | Common | Missing | **Core**: build with Avalon-MM, read AXI4-Lite |
| Hardware/software integration (C driver, memory-mapped registers) | Common | Missing | **Core**, on Nios V |
| On-board debugging | Common | Not explicit | **Core** |
| Python/Tcl scripting, Git | Common | Missing | Used in every lab, not taught separately |
| Clock-domain crossing | Common in senior posts | Missing | Left out; projects use one clock |
| HLS | Some | Missing | Exposure only |
| SystemVerilog verification, assertions, UVM | Very common in verification posts | Missing | **Leave out** (→ Back-end & Verifikasi) |
| PCIe/high-speed serial | Mostly experienced posts | Missing | **Leave out** |

**Cost of the Verilog-only decision:** design skills carry over directly, but graduates applying for *verification* jobs will need SystemVerilog from another course or self-study. For the chosen target (FPGA/SoC engineer) this is acceptable.

## 6. Proposed CLOs (draft)

| CLO | Rumusan | PLO | Bloom | Bobot | Bukti |
|---|---|---|---|---|---|
| **1. Design** | Mampu merancang datapath dan pengendali RTL dalam Verilog yang sintesisabel dari spesifikasi, serta membandingkan alternatif arsitektur, platform, dan IP berdasarkan kinerja, sumber daya, lisensi, dan ketersediaan | 4 | C5–C6 | 25% | RTL, laporan sintesis, uji lisan individu (UAS) |
| **2. Verify** | Mampu memverifikasi rancangan dengan testbench Verilog *self-checking*, model acuan Python, dan rencana uji, serta menafsirkan data cakupan dan kegagalan | 5 | C4–C5 | 25% | Rencana uji, log regresi, laporan cakupan |
| **3. Integrate** | Mampu mengintegrasikan IP buatan sendiri ke SoC berbasis Nios V melalui bus standar, mencapai *timing closure*, dan membuktikan kinerjanya di papan FPGA | 7 | C5, P3 | 30% | Demo, laporan *timing*, perbandingan HW vs SW |
| **4. Deliver** | Mampu merencanakan dan menyelesaikan proyek SoC dalam tim dengan repositori yang dapat dijalankan ulang oleh pihak lain | 10 | A3 | 20% | Riwayat Git, demo, penilaian individu |

**Changes from the current RPS:** verification gets its own CLO; SoC integration becomes the largest one; PLO-9 is replaced by PLO-5 and PLO-7, which fit the evidence better. The chip-war content is assessed in the individual oral test (CLO-1 part): the student defends the choice of FPGA, processor and tools, including what happens if a supplier is lost.

**Minimum standard for a pass (proposal):** the design runs on the board, the regression passes from a clean clone, timing has no violations, and each student can explain any part of the code.

## 7. Can we teach this?

**Boards: 10 DE10-Standard + 10 DE10-Nano (half borrowed from Lab MCL FIT), so each team gets one of each; DE1-SoC as spare and lecturer demo board.** The DE1-SoC has a smaller FPGA (about 85K logic elements), so designs must stay small enough to fit it.

| | DE10-Standard | DE10-Nano | What the plan does |
|---|---|---|---|
| FPGA | Cyclone V SoC, about 110K logic elements | Same size, slower speed grade | Timing targets must be met on the **Nano** |
| Memory the FPGA side can use directly | On-chip RAM, SDRAM | On-chip RAM only | Everything runs from **on-chip RAM** |
| User I/O | Many switches, 7-segment, VGA, audio | Few switches, LEDs, ADC, accelerometer | Results go out through **JTAG UART**, not board displays |

*(Board details from general knowledge; confirm against the Terasic manuals.)*

Each team writes one design with a thin top-level file per board. That makes both boards equal for grading, and it is real practice in portable design.

**Processor: Nios V/m.**
- It supports Cyclone V in the free Quartus Lite [19, 22]. Older tutorials use Nios II, which is discontinued [20]. The core is free but needs its own licence file [23].
- Standard/Lite support for Nios V/m starts at version 22.1 [24], so **the 18.1 installation in the current guide must be replaced**.
- It is small: roughly 700–1,250 ALMs at about 145 MHz on a Cyclone V in Altera's benchmark [25].
- **Both boards are proven.** Students of this very course published a Nios V/m system with a custom Verilog peripheral on the DE10-Standard, using Quartus Lite 25.1 [26]. Others have run it on the DE10-Nano [27].
- It avoids Linux, SD cards and the Arm boot process, which saves weeks.
- **Trade-off:** the national Danantara programme is built on Arm. Week 13 compares the two; the Arm core on our boards is not used in labs.

**Teaching material already in the repo:**

| File | Use |
|---|---|
| `old/Verilog Testbench with Python` | Week 4: already matches the Verilog + Python method |
| `ICDEC/Quartus_LED_Tutorial.pptx` | Week 1: update from 18.1 to 25.1, add DE10-Nano pins |
| `ICDEC/FPGA & SoC Introduction.pptx` | Week 1 (FPGA part) and week 9 (SoC part): the concepts fit, but most device slides are Xilinx/Zynq; replace with Cyclone V and Nios V |
| `old/yaw/` slides and Tugas 2 | Weeks 2–3: Verilog basics; board there is DE1-SoC |

**Time is the real limit:** 3 SKS with no lab hours. That is why UVM, high-speed serial, Linux and physical design are out.

**Boundary with neighbouring courses:** Desain IC Digital takes standard cells and ASIC synthesis; Back-end & Verifikasi takes UVM and sign-off; Sistem Tertanam takes RTOS and MCU firmware. Note that the current Back-end RPS actually contains semiconductor *fabrication* topics and a linear-algebra course description, so **this course may be the only place students meet verification** until it is fixed.

## 8. 16-week plan (draft, 22 Dec 2026)

### 8.1 Final project: where the plan starts from

Each team of 3 builds **one hardware accelerator in Verilog, connects it to a Nios V processor, and proves it beats a C program doing the same job on that processor**.

Every team delivers:
1. The accelerator RTL and its register map
2. A test plan and a regression that anyone can run with one command
3. A C driver and a measured comparison: software only vs with accelerator (clock cycles, FPGA resources)
4. A timing report with no violations
5. A live demo

Topics: the five latest completed LSI Design Contest themes (DQN 2022, regional maxima/minima 2023, autoencoder 2024, VAE 2025, GAN 2026) [29], each cut down to a small required version. Details are in the clean plan §7.2. **Data must fit in on-chip RAM**, so inputs are short records, not live video.

**Fair comparison rule.** Nios V/m implements the basic RV32I instruction set, without hardware multiply [28]. Any multiply-heavy accelerator will therefore look very fast. Teams must state this limit and report cycles per sample, not only "N times faster".

### 8.2 One running example

A **complex multiplier** grows through weeks 2–12: first designed, then verified, pipelined, streamed, given registers, driven from C and measured. Students then repeat the same path with their own project, so nothing in the project is met for the first time.

### 8.3 Weekly plan

| Week | CLO | Topic | Lab or output | Board |
|---|---|---|---|---|
| 1 | 1 | Introduction, no Verilog: course overview; FPGA engineer jobs and motivation; what an FPGA and an SoC are; design workflow; tools; targets (final project, LSI Design Contest) | Teams formed; entry check (ungraded); tools and licences installed; a ready-made project running on both boards | ● |
| 2 | 1 | Combinational Verilog, signed numbers, concurrency, structural design, hierarchy, top module; running a simulation | Start of Lab 1: complex multiplier built from submodules; testbench provided | |
| 3 | 1 | Registers, counters, blocking vs non-blocking, simple FSM, clock behaviour and latency, reading waveforms | **Lab 1:** registered parallel complex multiplier | |
| 4 | 2 | Self-checking testbench, Python automation, random tests, one-command regression in Git, functional coverage checklist | **Lab 2:** write the testbench and find the planted bugs | |
| 5 | 1 | FSM + datapath, serial vs parallel, accumulator for the projects, short fixed-point intro | Serial complex multiplier (one multiplier) compared with the parallel one (four) | |
| 6 | 1, 3 | Clock constraints, setup/hold, reading a timing report, what Quartus settings can and cannot fix, pipelining | **Lab 3:** fix the complex multiplier's timing in Quartus (settings first, then pipelining), re-run the testbench, program the board once | ● |
| 7 | 1, 2, 3 | On-chip memory, FIFO, ready/valid streaming, Signal Tap | **Lab 4:** part A, observe a ready-made design; part B, find and fix a FIFO bug that passes simulation but fails on the board | ● |
| 8 | 1, 2 | **UTS:** practical (complete and verify a small Verilog module) plus a short written part | | |
| 9 | 3 | SoC architecture; first SoC in Platform Designer: Nios V/m, on-chip RAM, JTAG UART, memory map | "Hello" and LED control from C; project topics chosen | ● |
| 10 | 1, 3, 4 | Turning RTL into a reusable IP: register map, Avalon-MM wrapper, bus-level test; how AXI4-Lite compares | Start of Lab 5; **Gate 1:** proposal, block diagram, register map, test plan | |
| 11 | 3 | C driver with polling; interrupts as a demo | **Lab 5:** complex multiplier IP called from C on Nios V | ● |
| 12 | 1, 3 | Counting cycles and bus cost; open instruction set, closed core: Nios V vs an open RISC-V core vs Arm; licences and export controls | Measured software-vs-hardware result; **Gate 2:** SoC skeleton, with a dummy accelerator behind the team's registers | ● |
| 13 | 2 | Project clinic, no new lecture | **Gate 3:** project RTL passes its regression | |
| 14 | 3 | System integration and timing closure on both boards (project clinic) | **Gate 4:** the real accelerator replaces the dummy; Nios V reads a correct result | ● |
| 15 | 2, 4 | Repository swap: each team rebuilds another team's project from its repository and runs it on a board | Review report; fixes | ● |
| 16 | 1, 3, 4 | **UAS:** team demo plus individual oral test | Final report and repository | ● |

### 8.4 Assessment

| Component | CLO-1 | CLO-2 | CLO-3 | CLO-4 | Total |
|---|---|---|---|---|---|
| Labs 1–5 | 5 | 8 | 7 | – | 20 |
| UTS | 10 | 10 | – | – | 20 |
| Project: gates and final report | 5 | 7 | 13 | 5 | 30 |
| UAS: team demo | – | – | 5 | – | 5 |
| UAS: individual oral test | 5 | – | 5 | 5 | 15 |
| Repository swap and individual Git contribution | – | – | – | 10 | 10 |
| **Total** | **25** | **25** | **30** | **20** | **100** |

The UTS and the oral test keep individual work visible inside a team course.

### 8.5 Running it in both semesters

- **Same plan, labs and five topics**, but new weights, data or sizes each semester, so past repositories and public contest code can't simply be reused.
- Give each team its two numbered boards at week 1 and check them back in at week 16. Confirm the MCL FIT loan before every semester.
- **Odd semester** projects finish shortly before the LSI Design Contest final (6 March in 2026), so they could feed an entry if the team uses that year's theme. The 2027 contest (30th, Hokkaido) has the theme **CNN**, reports due **31 January 2027**, final 5 March 2027, teams of up to 4 [30]. That is before our first even-semester run.
- **Even semester** projects can supply the demo day planned for September 2027. Even 2026/27 would also meet proposal target P1.

### 8.6 Risks in this plan

| Risk | Response |
|---|---|
| A board breaks, or MCL FIT needs its boards back | Each team has a second board; DE1-SoC as spare. The plan still works with one board per team |
| Installing Quartus 25.1, Questa and RiscFree and getting licence files takes time | Send the guide two weeks before class; check everyone in week 1 |
| No lab hours in 3 SKS | Labs start in class and finish at home in simulation |
| Weeks 9–11 are the hardest step | Give students a working Nios V project for each board |
| Program too big for on-chip RAM | Use the small C library settings; limit `printf`; start from a 128 KB RAM template |

### 8.7 Next steps

1. **Pilot** weeks 9–11 on one DE10-Standard, one DE10-Nano and one DE1-SoC with Quartus Lite 25.1. This is the one test that can change the plan.
2. Teaching team agrees O1–O3 and reviews §8.3.
3. Rewrite the installation guide (18.1 → 25.1).
4. Ask two or three employers (ICDeC, PT Len, a Penang design house) to check the CLOs.
5. Review `RPS_DESAIN_SOC_FPGA_ABK4ZBB3.md`, then fill the Telkom Excel template from it.

## 9. Limits of this review

- The OECD report on Indonesia (25 Nov 2026) could not be opened. Its points come from ANTARA and search excerpts. **Read it directly before citing it**: https://doi.org/10.1787/9c789c63-en
- No alumni or employer data was used.
- Nios V on our boards is confirmed from public projects, **not yet tested by us**.
- No systematic comparison with other universities yet. One reference point: EPFL's CS-476 (Master's level) centres on accelerators and FPGA embedded systems, assessed 50% labs and 50% mini-project [21].

## 10. Decision log

| Date | Decision |
|---|---|
| 22 Dec 2026 | Target job: **junior FPGA/SoC engineer** |
| 22 Dec 2026 | The course is offered in **both odd and even semesters** (the RPS lists *ganjil* only; correct it) |
| 22 Dec 2026 | HDL: **Verilog only** |
| 22 Dec 2026 | Boards: **5 DE10-Standard + 5 DE10-Nano**; **DE1-SoC** also available, used as spare |
| 22 Dec 2026 | **All boards work** (Rizki). DE1-SoC count from `readme.md`: 1 at Lab Ideas P312 and 2 at TK, with a note that one was lent out and not traced. The plan counts on **2**: one spare, one for demos |
| 22 Dec 2026 | **All MCL FIT boards can be borrowed** (Rizki): 5 DE10-Standard + 5 DE10-Nano. Each team now gets one of each type; the project must run on both |
| 22 Dec 2026 | RPS is written in Markdown first (`RPS_DESAIN_SOC_FPGA_ABK4ZBB3.md`), Excel after review |
| 22 Dec 2026 | Project topics: **the last five LSI Design Contest topics** (2022–2026), replacing the radar/audio/crypto/AI themes |
| 22 Dec 2026 | Prerequisite **competencies** added (P1–P6 required, R1–R4 recommended), each traced to an existing RPS; clean plan §4.3 |
| 22 Dec 2026 | Head of KK in the RPS: Ramdhan Nugraha. Ma'muri joins the teaching team. Development partner: ICDeC, agreed verbally by Prof. Trio |
| 22 Dec 2026 | Pass thresholds: student **50%**, course **80%** |
| 22 Dec 2026 | Lab example: **complex multiplier**, not FIR |
| 22 Dec 2026 | Week 2 = sequential design only (testbench provided); testbench and Python automation move to week 3; random tests and **functional** coverage also in week 3, **code** coverage only in week 6 on the FIFO. Lab 1 = 3%, Lab 2 = 5%; CLO totals unchanged |
| 22 Dec 2026 | At least **two graded hardware labs before UTS**: Lab 3 (week 5) and Lab 4 (week 7), plus the ungraded week 1 board session. Simulation must pass first. Teams form in week 1 |
| 22 Dec 2026 | **Weeks 1–7 = FPGA only, UTS tests FPGA, weeks 9–16 = SoC.** SoC architecture and the choice of project topic move to week 9 |
| 22 Dec 2026 | Lab 3 timing work is done in Quartus (settings, then pipelining); the board is programmed once at the end |
| 22 Dec 2026 | Weeks 9–16: SoC skeleton with dummy accelerator in week 12 (2%, taken from integration, now 4%); DMA dropped; platform comparison in week 12; week 13 is clinic only; repositories frozen before the week 15 swap; CLO totals unchanged |
| 22 Dec 2026 | **Technology choice memo removed** (too easy to write with AI). Replaced by an **individual oral test** in the UAS, 15% (CLO-1, 3 and 4, 5% each); team demo 5% |
| 22 Dec 2026 | **Week 1 is introduction only, no Verilog** (jobs, FPGA, SoC, workflow, tools, LSI contest target, installation). Verilog starts in week 2; FSM + datapath move from week 2 to week 4 |
| 22 Dec 2026 | **New order for weeks 2–7** (replaces earlier entries): 2 combinational + hierarchy, 3 sequential, 4 testbench + regression + functional coverage, 5 FSM + datapath, 6 timing (Lab 3, board), 7 FIFO + Signal Tap (Lab 4, board). Clock-domain crossing and the code coverage demo are dropped |
| 22 Dec 2026 | Lab 4: ready-made Signal Tap design for part A; part B has a hidden FIFO-full bug that the provided testbench misses |
| 22 Dec 2026 | Class size: **30 students** (10 teams of 3) |
| 22 Dec 2026 | Processor: **Nios V** (replaces the earlier Arm-first proposal) |
| 22 Dec 2026 | Clean Indonesian plan written: `kurikulum_fpga_soc_te.md`. From now on **that file is the reference**; §8 here is its draft |

## Sources (checked 22 Dec 2026)

Internal: current RPS files in `kurikulum/Submit RPS 2026`; Buku Kurikulum 2024 S1 TE; `ic-desain/readme.md`; `semiconductor_executive_summary.md`.

1. Altera licensing Q&A: https://www.altera.com/support/support-resources/licensing/q-and-a
2. Arm Form 20-F FY2026: https://www.sec.gov/Archives/edgar/data/0001973239/000197323926000097/arm-20260331.htm
3. Tom's Hardware, 14 Dec 2026: https://www.tomshardware.com/tech-industry/semiconductors/u-s-imposes-worldwide-export-curbs-on-backside-power-delivery-eda-tools-and-process-node-recipes-rules-hit-intels-overseas-fabs-and-tsmc-a16-customers
4. SCMP, Dec 2026: https://www.scmp.com/news/china/diplomacy/article/3378908/us-congress-passes-sweeping-chip-export-controls-targeting-china-pending-trumps-signature
5. SemiconductorX (secondary source): https://semiconductorx.com/chip-type-fpga.html . Another guide gives about 80% for five Western brands: https://fpga.io/fpga-brand/
6. CSIS: https://www.csis.org/analysis/what-risc-v-means-future-chip-development ; Swiss base: https://www.techtimes.com/articles/327750/20260920/china-chip-startup-evas-raises-295m-risc-v-architecture-built-export-control-bypass.htm
7. Wilson/Siemens FPGA study 2024: https://resources.sw.siemens.com/en-US/white-paper-2024-wilson-research-group-fpga-functional-verification-trend-report
8. Wilson/Siemens study 2026: https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/
9. MIDA: https://www.mida.gov.my/media-release/mida-positions-talent-at-the-centre-of-malaysias-semiconductor-growth/
10. The Sun Malaysia: https://thesun.my/business/malaysia-eyes-first-locally-developed-chip-by-2030-under-arm-deal
11. foundit Penang: https://www.foundit.my/search/fpga-jobs-in-penang
12. foundit Singapore: https://www.foundit.sg/search/fpga-jobs-in-singapore
13. Altera Penang (search excerpts only): https://altera.wd1.myworkdayjobs.com/Altera/job/Penang-15-Penang-Malaysia/FPGA-IP-Solution-Design---Verification-Engineer_R03388 ; https://altera.wd1.myworkdayjobs.com/Altera/job/Penang-15-Penang-Malaysia/FPGA-Silicon-Design-Verification-Engineer_R02828
14. Danantara: https://www.danantaraindonesia.co.id/media-center/press-releases/building-indonesias-chip-future-danantara-indonesia-launch-training-program-with-arm-to-build-world-class-semiconductor-talents
15. ANTARA on the OECD report: https://en.antaranews.com/news/447863/indonesia-strengthens-chip-ecosystem-following-oecd-recommendations
16. ANTARA on PT Len: https://www.antaranews.com/berita/5775858/len-bidik-penguasaan-empat-teknologi-strategis-pertahanan
17. SKKNI 130/2024: https://sidia.kemenperin.go.id/competency/skkni/view/e02f69e8-451d-41ef-99bb-ce6aaba54373/skkni-industri-semikonduktor ; https://jdih.kemnaker.go.id/asset/data_puu/2024kmnaker130.pdf
18. Other adverts: https://malaysia.indeed.com/Fpga-jobs-in-Malaysia ; https://dealls.com/loker/randd-engineer-fpga-and-firmware~karirbangunbersama ; https://www.fpgajobs.com/company/intel/job/design-verification-engineer/6AYK8D4FdB/ ; https://www.fpgajobs.com/company/qualcomm/job/system-fpga-engineer/pQz42aZ3FL/
19. Quartus: https://www.intel.com/content/www/us/en/software/programmable/quartus-prime/download.html
20. Nios II: https://community.intel.com/t5/Intel-Quartus-Prime-Software/Nios-II-Nios-V-future-on-Intel-FPGAs/td-p/1588346
21. EPFL CS-476: https://edu.epfl.ch/coursebook/en/embedded-system-design-CS-476
22. Nios V on Cyclone V in Lite/Standard: https://annabooks.com/Articles/Articles_FPGA/Altera-FPGA-NIOS-V.pdf
23. Nios V licence: https://www.macnica.co.jp/en/business/semiconductor/articles/altera/113961/
24. Nios V versions per Quartus edition: https://www.macnica.co.jp/en/business/semiconductor/articles/intel/140701/
25. Nios V Processor Reference Manual (benchmark table, read from a search excerpt): https://faculty-web.msoe.edu/johnsontimoj/ELE3510/files3510/NIOS_V_Processor_Reference_Manual.pdf
26. Tel-U student tutorial, SoC & FPGA course: https://github.com/xagafax/Tutorial-SoC-Nios-V-DE10-Standard
27. Nios V on DE10-Nano: https://github.com/ziyehia/fpga-soft-processor-spirit-level ; https://malt.zendesk.com/hc/en-us/articles/46946146594713-Debugging-Nios-V-with-VS-Code-Ashling-Visual-Studio-Code-Extension-for-Altera-FPGAs
28. Nios V Developer Center (instruction sets): https://www.intel.com/content/www/us/en/support/programmable/support-resources/support-centers/nios-v-support.html
29. LSI Design Contest themes: https://www.lsi-contest.com/2026/LSI_Contest_2026_Proceeding.pdf . Task levels: https://www.lsi-contest.com/2022/shiyou_5e.html ; https://www.lsi-contest.com/2023/shiyou_5e.html ; https://www.lsi-contest.com/2024/shiyou_1e.html ; https://www.lsi-contest.com/2025/shiyou_5e.html
30. LSI Design Contest 2027: https://www.lsi-contest.com/
