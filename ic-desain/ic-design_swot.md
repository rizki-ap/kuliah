# SWOT Analysis: Electronics & IC Design Block, S1 Teknik Elektro Tel-U

Date: 18 Dec 2026
Scope: the elective *Electronics & IC Design Block* in the 2024 S1 TE curriculum, together with the compulsory feeder courses (Teknik Digital + Praktikum, Elektronika 1/2, Praktikum Elektronika), the people available to teach it, and the equipment and tools behind it.

## Evidence base

| # | Source | What it contributes |
|---|---|---|
| E1 | `kurikulum/Buku Kurikulum 2024 S1 TE signed ALL.pdf` (p. 100, Tabel 11.4, course descriptions) | Official block list, codes, SKS, elective slots, Teknik Digital content |
| E2 | `kurikulum/Submit RPS 2026/` | Which courses already have an RPS |
| E3 | `ic-desain/readme.md` (local version, 1066 lines, newer than the GitHub copy) | FPGA board inventory, ICDEC/Cadence note, lecturer list, and three earlier analyses: lecturer mapping, regional positioning, curriculum and capability gap analysis |
| E4 | `electronics/revising_elektronika_telu.md`, `electronics/kurikulum_elektronika_te.md` | Feeder-course redesign (Elektronika 1 final on 17 Dec 2026), regional workforce figures |
| E5 | Public web sources (checked 18 Dec 2026): LSI Design Contest 2026 results and proceedings (lsi-contest.com); Tel-U D3 Teknologi Telekomunikasi news page "1st Runner-Up LSI Design Contest, 2018" (dte.telkomuniversity.ac.id/?p=5545); Polytron–ICDeC chip-design training news (polytron.co.id, industry.co.id, telko.id, eksekutif.com) | Student track record at the LSI Design Contest; content and format of the Polytron–ICDeC MBKM programme |
| E6 | Internal information from the prodi (no public source found) | Rizki A. Priramadhi taught in the Polytron–ICDeC semiconductor MBKM programme in Kudus |

Note: the GitHub copy of `ic-desain/readme.md` is older. It does not have the feeder-course list, the ICDEC/Cadence note or the updated lecturer list. Push the local version so both copies match.

## The block as published (E1)

13 electives, 37 SKS in total: Perancangan Produk Elektronika (ABK44BB3), Teknologi Pemrosesan Semikonduktor (ABK4WMB2), Desain IC Digital (ABK4YBB3), Desain SoC dan FPGA (ABK4ZBB3), Desain IC Analog (ABK41BB3), Desain IC Back-end dan Verifikasi (ABK42BB3), Paket IC dan Desain PCB (ABK43BB3), Integritas Sinyal pada PCB (ABK4GBB3), Pengenalan VLSI (ABK4VMB1, **1 SKS**), Elektronika Indra Pembau (ABK4JBB3), Papan Sirkuit Cetak (ABK4YMB3), Karakterisasi dan Fabrikasi Perangkat Semikonduktor (ABK49BB3), Teknologi dan Perangkat Lapisan Tipis (ABK40BB3).

Each student has **3 elective slots of 3 SKS** (Pilihan 1 in semester 7, Pilihan 2 and 3 in semester 8), so 9 SKS. The other blocks compete for the same slots.

---

## SWOT summary

| | Helpful | Harmful |
|---|---|---|
| **Internal** | **Strengths**<br>S1 IC block already in the signed 2024 curriculum<br>S2 HDL/FPGA starts in semester 2 (Teknik Digital: Quartus, VHDL, FPGA)<br>S3 Cadence access through ICDEC membership<br>S4 Lecturers who cover the whole flow on paper: digital ASIC, standard cell, analog IC, FPGA/SoC, devices<br>S5 About 35 FPGA boards, mostly Intel/Terasic, which match the Quartus teaching flow<br>S6 Feeder electronics courses being redesigned as an IC on-ramp<br>S7 Research themes (acoustic localisation, radar DSP, crypto hardware) that can supply real IP projects<br>S8 Proven student results at the LSI Design Contest (Okinawa) in 2018 and 2026<br>S9 A lecturer who has taught in industry chip-design training (Polytron–ICDeC MBKM) | **Weaknesses**<br>W1 No RPS and no course description for any IC elective<br>W2 13 electives for 3 slots, with no defined pathways<br>W3 Verification and back-end share one 3-SKS course<br>W4 Pengenalan VLSI is 1 SKS, so it doesn't fit a 3-SKS slot<br>W5 No practicum or lab hours in the block<br>W6 Boards are spread over 3 labs, marked "non praktikum", poorly tracked, and some are obsolete<br>W7 Cadence access isn't turned into a documented teaching flow<br>W8 Lecturer evidence is uneven, and two profiles are blank<br>W9 Errors in the curriculum data |
| **External** | **Opportunities**<br>O1 Strong regional demand for IC talent (Malaysia, Vietnam, Singapore)<br>O2 ICDEC ecosystem: tools, shared SoC work, links to industry<br>O3 Open-source PDKs and flows for physical design and analog layout without a licence bottleneck<br>O4 Collaboration with ITB, UI, UGM and ITS instead of competing on breadth<br>O5 Chances to build real silicon through shared shuttles<br>O6 FPGA/SoC skills also serve defence, telecom, automotive and edge AI<br>O7 Next curriculum review: name semiconductor/IC in the graduate profile and FGD<br>O8 Polytron–ICDeC MBKM (20 SKS, Cadence + FPGA) as a route to recognised credit<br>O9 The annual LSI Design Contest as a course project anchor | **Threats**<br>T1 ITB is the clear domestic benchmark (separate IC Design and Semiconductor Technology tracks)<br>T2 Regional programmes (Malaysia, Vietnam, KMITL, UTHM) train large numbers of graduates<br>T3 Few people per specialism, so one departure can stop a course<br>T4 Tool access depends on outside parties (ICDEC licence terms, PDK/shuttle availability)<br>T5 Low enrolment per elective, so courses may not run<br>T6 Indonesia's domestic market may not absorb many IC specialists yet<br>T7 FPGA hardware ageing and getting lost |

---

## Strengths

**S1. The block is official.** The signed 2024 curriculum already lists a named *Electronics & IC Design Block* with Digital IC, Analog IC, SoC/FPGA, Back-end & Verification, VLSI, packaging and semiconductor-process courses (E1). No new course codes or curriculum amendment are needed to start delivering a real IC pathway. The work is in the content.

**S2. Students meet HDL early.** Teknik Digital (semester 2) already covers basic gates with Quartus, combinational and sequential circuits, VHDL and FPGA (E1, course description). An earlier analysis in the readme recommends that Teknik Digital "introduce HDL thinking"; according to the book, it already does. The real gap is depth (RTL style, testbenches, synthesis reports) and a move toward Verilog/SystemVerilog.

**S3. Professional EDA is within reach.** Tel-U is an ICDEC member with access to Cadence (E3). The older analyses assumed commercial-tool access was a major gap. That gap is now about turning access into a working, documented classroom flow (see W7), not about buying tools.

**S4. The lecturer list is broader than the earlier mapping showed.** The updated list (E3) adds two people the older mapping missed or underrated:

| Area | Lecturer(s) | Fills the gap the earlier analyses flagged |
|---|---|---|
| Digital ASIC architecture, RTL, crypto hardware | Ma'muri | Digital IC / ASIC beyond FPGA |
| Standard-cell development, CMOS, IC industry | Estananto | Standard cells, back-end, industry practice (earlier mapping listed him only as "instrumentation, evidence unclear") |
| Analog IC, NFC/RF front ends, mixed-signal, biomedical | Sukman Harimurti | Analog IC |
| FPGA/SoC, accelerators, HW/SW co-design | Rizki A. Priramadhi | SoC/FPGA |
| Digital design, embedded, semiconductor memory | Novi Prihatiningrum | Digital design, memory |
| Radar DSP, electronic design, sensors | Diyah Widiyasari | DSP IP and applications |
| Analog IC (profile not yet filled in) | Khilda Afifah | Analog IC (second person) |
| Devices / materials (profile not yet filled in) | Rivaldi, Husneni Muktar | Semiconductor devices |

On paper, digital front-end, back-end/standard cell, analog and devices each have at least one named owner.

**Update (18 Dec 2026), wider lecturer pool** (from the IC group's profile review; full tables in `ic-design_executive_summary.md` §5):
- **Industry experience:** Estananto (Infineon/Qimonda, standard cells), Willy A. Cahyadi (Versatile Silicon Technologies), Teddy Sjafrizal (Chartered Semiconductor, metrology), Novi (Xirka internship)
- **ITB microelectronics:** Sukman, Hasbi Ash Shiddieqy (FPGA ML hardware, SoC), Willy, Diyah
- **ICDeC:** Fairuz Azmi (VLSI Front-end Design Division since 2024)
- **Semiconductor manufacturing education:** Ashif Aminulloh Fathnan (Asia University, Taiwan; PhD UNSW)
- **Materials and devices:** Abrar Ismardi, Ismudiati Puri Handayani, M. Rivaldi Ali Septian, Faisal Budiman, Mamat Rokhmat, Memoria Rosi, Husneni Mukhtar
- **Other campuses:** Jangkung Raharjo (Tel-U Surabaya; semiconductor manufacturing and chip metrology), Herryawan Pujiharsono (Tel-U Purwokerto; microelectronics, to verify)

This weakens T3: most core courses can now have two lecturers.

**S5. A usable FPGA fleet.** About 35 boards (E3): Lab Ideas P312 has 14 (DE1-SoC, DE10-Lite, 5× DE10-Standard, 5× DE10-Nano, 2× DE2-115), plus 2 Kintek DSP kits with ADC and FMCOMM1 add-ons. Lab MCL FIT has 14 (4× FPGA Cloud Connectivity Kit, 5× DE10-Standard, 5× DE10-Nano). TK has 7 (2× DE1-SoC, 5× Elbert V2). Most are Intel/Terasic SoC-FPGA boards, so a single Quartus + HPS (ARM) flow covers Teknik Digital, SoC/FPGA and HW/SW co-design.

**S6. The feeder courses are already being aligned.** The Elektronika 1 redesign, final since 17 Dec 2026, explicitly adds the CMOS inverter, puts the MOSFET first and adds frequency response as an IC Design Block feeder (E4). Current mirrors, active loads and the differential pair are planned for Elektronika 2. These are the prerequisites for Desain IC Analog and Digital.

**S7. Research can supply project content.** Acoustic localisation and drone detection (GCC-PHAT, FFT), radar DSP and cryptographic hardware give realistic accelerator and IP targets (E3). Projects like these give Tel-U a distinctive profile that course titles alone can't.

**S8. Students have already competed internationally in LSI design.** The LSI Design Contest in Okinawa (University of the Ryukyus) runs every year and is a regular target for ITB's VLSI class (E5).
- **2018: 1st Runner-Up.** "Low-Cost FPGA Blood Type Detector through Image Processing and Neural Network Algorithm" by Muhammad Valian Masdani, Dimas Bayu Maulana and Arfan Jacky Purwanto. The NIMs start with 6705, and the result is posted on the D3 Teknologi Telekomunikasi site, so they were **diploma (D3) students**, not S1 TE. The design was presented by teleconference as alumni work.
- **2026 (29th contest, 6 Mar 2026): finalist and Fighting-Spirit Award (敢闘賞).** Team "Pecinta Jukut" from the School of Electrical Engineering: Muhammad Hafiz, Rega Arzula Akbar and Ersha Anandita Larasati. Their proceedings paper is "Quantized 16-bit 32×32 RGB GAN Generator on Low-end FPGA" (the summary of the results page gave a different title; check the title with the team). There were 11 finalists: 5 from Japan, 4 from Indonesia (2 ITB, 1 Tel-U, 1 UGM) and 2 from Vietnam. ITB's "Mantap GAN" was runner-up.

So twice, eight years apart, Tel-U students got an FPGA design into an international LSI design final, once from the D3 programme and once from S1 TE. The FPGA/SoC route (S5) already produces work at international level.

**S9. Experience teaching industry chip-design training.** Rizki A. Priramadhi taught in the Polytron–ICDeC semiconductor MBKM programme at PT Hartono Istana Teknologi (Polytron), Kudus (E6; internal information, no public source found, so record the batch/year and modules taught). The programme's first batch (Oct–Dec 2024) was 900 hours, counted as 20 SKS. It selected 50 students from 333 applicants and covered semiconductor fundamentals, ASIC/FPGA design, analog and digital IC design and an ANN-processor final project, using Cadence and FPGA boards (E5). That is the same industry-style content the IC block needs (W1, W7), and a direct link to S3.

## Weaknesses

**W1. The specialist courses have no documented content.** The 2024 book has course descriptions for compulsory courses such as Teknik Digital, but **none** for any IC-block elective (E1). `Submit RPS 2026` has 50+ RPS files, including PCB and Elektronika Daya electives, but **none** for Desain IC Digital, Desain IC Analog, Desain SoC dan FPGA, Back-end & Verifikasi or Pengenalan VLSI (E2). For now the block is a list of titles.

**W2. Too many options and no pathways.** There are 13 courses (37 SKS) for 3 slots (9 SKS), and other blocks compete for the same slots. A student can legitimately pick Elektronika Indra Pembau + Integritas Sinyal + Lapisan Tipis and graduate "from the IC block" with no IC design skill. Nothing defines a coherent 3-course combination or prerequisite chain.

**W3. Verification and back-end are crammed together.** One 3-SKS course is meant to cover functional verification (testbenches, assertions, coverage) and implementation (synthesis, STA, P&R, sign-off). Industry treats these as two separate careers, and the regional analysis in E3 gives verification its own 20% share of the pathway.

**W4. Pengenalan VLSI is 1 SKS.** ABK4VMB1 is the only 1-SKS course in the block. It can't fill a 3-SKS elective slot on its own, so few students are likely to take it. It probably needs to be merged into Desain IC Digital, or expanded to 3 SKS at the next review.

**W5. No practicum in the block.** Every IC course is a plain elective with no lab component, while the practicums in the compulsory sequence stop at Praktikum Elektronika and Praktikum Teknik Digital. Tool skills (Cadence, Quartus, simulators) then depend on each lecturer's goodwill.

**W6. Equipment is scattered and poorly tracked.** The boards sit in three labs and are partly marked "non praktikum". One DE1-SoC lent to an S2 student through the lab assistant can't be traced (E3). The Elbert V2 (Spartan-3A) needs Xilinx ISE, which is discontinued. There are about 5 boards of each type, enough for 2–3 students per board in a small elective but not for a full practicum cohort.

**W7. Cadence access isn't a teaching flow yet.** There's no documented setup (servers, licences, seat count, PDK, student accounts) and no lab handouts. Access through a membership doesn't mean students can run synthesis → STA → P&R → DRC/LVS in a course week.

**W8. Lecturer evidence is uneven.** Khilda Afifah and Rivaldi have no expertise listed in the updated list. The earlier mapping (E3) contradicts the new list on Estananto and leaves out Ma'muri. Neither version has the evidence matrix that E3 itself recommends: degree, courses taught, tape-outs, tools used.

**W9. Errors in the curriculum data.** ABK4WMB2 (Teknologi Pemrosesan Semikonduktor) has a code ending in "2" but is listed as 3 SKS. The earlier analysis in E3 reports 10 courses and a "30-SKS block" with VLSI at 3 SKS; the book has 13 courses and VLSI at 1 SKS. These errors will spread if the analysis text is reused.

## Opportunities

**O1. Regional demand.** Malaysia's National Semiconductor Strategy targets 60,000 high-skilled engineers by 2030, and an Arm–Malaysia programme trains up to 10,000 IC design engineers. Vietnam targets ≥50,000 semiconductor engineers by 2030, 15,000 of them in IC design (figures from E4; recheck before formal use). Penang/KL, Ho Chi Minh City/Hanoi and Singapore hire juniors for RTL, verification, physical design and analog layout.

**O2. The ICDEC ecosystem.** Membership already gives Cadence access. It can also bring shared SoC projects, industry-defined capstones, guest lecturers for back-end/DFT, and internships.

**O3. Open-source silicon flows.** Open PDKs (SKY130, GF180) with open tools (Xschem + ngspice for analog, Yosys/OpenROAD-style flows for digital) let every student go from RTL to GDS or schematic → layout → LVS without waiting for licence seats. They work well alongside Cadence: open tools for mass practicum, Cadence for capstones and industry-style projects. The Elektronika review (E4) already proposes the analog half as a [beyond 2024] Praktikum module.

**O4. National collaboration rather than competition.** ITB (IC Design Center), UI (NICE), UGM and ITS can share advanced supervision, tape-out access and fabrication/packaging labs. Tel-U then doesn't need to build a fab (E3 explicitly advises against one).

**O5. Real-silicon experience.** Shuttle and MPW programmes, whether through ICDEC, partners or open-PDK shuttles, can take the best student IP to silicon. Availability of specific programmes changes, so verify before committing.

**O6. Wider market for FPGA/SoC skills.** Defence, telecom, automotive, drones, edge AI and instrumentation all hire FPGA/SoC engineers. This protects graduates if the semiconductor job market is slow.

**O7. The next curriculum review.** E4 already recommends naming semiconductor/IC design in the PEO 1 description and adding ICDEC plus an IC design or OSAT company to the FGD. Doing this would also fix W2–W4 structurally: pathways, a split verification/back-end course and a 3-SKS VLSI course.

**O8. The Polytron–ICDeC MBKM programme as a credit route.** A 20-SKS, 900-hour industry programme using Cadence and FPGA boards is bigger than the whole 9-SKS elective allowance. If the prodi recognises it (for example as Pilihan 1–3 plus Kerja Praktik), students get an industry-grade IC semester without Tel-U building every lab. Tel-U's teaching role in the programme (S9) makes the case for credit conversion easier.

**O9. The LSI Design Contest as an annual course anchor.** ITB has run its VLSI course partly as preparation for this contest for over a decade. Tel-U could make the contest's yearly theme the project of Desain SoC dan FPGA or Desain IC Digital, so the 2018 and 2026 results (S8) become a regular outcome instead of one-off efforts.

## Threats

**T1. ITB as the benchmark.** ITB offers separate IC Design and Semiconductor Technology specialisations, targets tape-out and has the IC Design Center. Competing on breadth or number of course titles will lose. Tel-U has to compete on demonstrable graduate output. The 2026 LSI Design Contest shows this: ITB had two finalists and took runner-up, UGM also had a finalist, and Tel-U had one team (S8).

**T2. Regional supply.** The same Malaysian and Vietnamese programmes that create demand (O1) also produce large numbers of local graduates, often with lab-heavy dedicated degrees (UTHM, UniMAP, KMITL). Tel-U graduates without portfolio evidence will lose out to them.

**T3. Few people per specialism** (reduced by the wider pool in S4; still applies to verification, physical-design sign-off and analog layout). Before the update, each sub-field had 1–2 people: back-end/standard cell has Estananto, analog IC has Sukman (+ Khilda), digital ASIC has Ma'muri. Study leave, a change in duties or a departure can take a course offline.

**T4. Dependence on outside tool access.** Cadence through ICDEC depends on membership and licence terms Tel-U doesn't control. Open PDK and shuttle programmes have shut down or changed before. A course built on a single access route is fragile.

**T5. Low enrolment.** With 13 courses and 3 slots, plus competing blocks, a given IC elective may get too few students to run. Without a defined pathway, the block can't build a stable cohort.

**T6. Domestic absorption.** Indonesia's IC industry is still emerging, so many graduates would need to move abroad. Expectations about language, relocation and visas affect how many students choose the pathway.

**T7. Equipment loss and obsolescence.** The untraced DE1-SoC is an early warning. Older boards (Spartan-3A, DE2-115/Cyclone IV) are reaching end of tool support.

---

## Strategy matrix (what the SWOT implies)

| | Opportunities | Threats |
|---|---|---|
| **Strengths** | **SO (use strengths to capture opportunities)**<br>• Make **Digital IC + SoC/FPGA + Back-end & Verifikasi** the flagship 3-course pathway (S2, S4, S5 → O1, O6)<br>• Build a combined Cadence (ICDEC) + open-PDK flow so every student reaches GDS, and the best go to silicon (S3 → O3, O5)<br>• Turn GSL/ADL, radar and crypto research into ASIC-ready IP capstones (S7 → O2, O5)<br>• Use the LSI Design Contest theme as the yearly SoC/FPGA project and enter at least one team every year (S8 → O9)<br>• Seek credit recognition for the Polytron–ICDeC MBKM, building on Tel-U's teaching role there (S9 → O8) | **ST (use strengths to reduce threats)**<br>• Differentiate from ITB on applied output: every pathway graduate leaves with verified IP, synthesis/STA reports and an FPGA demo (S4, S7 → T1, T2)<br>• Pair lecturers per course (Ma'muri + Rizki for digital, Estananto + Novi for back-end, Sukman + Khilda for analog) so each course has two people who can teach it (S4 → T3)<br>• Keep both a commercial and an open toolchain (S3 + O3 → T4) |
| **Weaknesses** | **WO (fix weaknesses by using opportunities)**<br>• Write RPS for the five core IC courses first, with ICDEC/industry review (W1 → O2)<br>• At the next review, split Back-end & Verifikasi, make VLSI 3 SKS, and add a 1-SKS IC practicum (W3, W4, W5 → O7)<br>• Use open-PDK labs to run practical exercises at scale without depending on licences (W5, W7 → O3) | **WT (minimise weaknesses and avoid threats)**<br>• Publish 2–3 recommended combinations (Digital IC, Analog IC, Semiconductor/Packaging) so cohorts are large enough for courses to run (W2 → T5)<br>• Centralise the FPGA inventory with check-out records and retire boards whose tools are no longer supported (W6 → T7)<br>• Build the lecturer evidence matrix before assigning courses (W8 → T3) |

## Priority actions (first two semesters)

1. **Write the RPS for the five core courses:** Desain IC Digital, Desain SoC dan FPGA, Desain IC Back-end dan Verifikasi, Desain IC Analog, Pengenalan VLSI. Each needs lab exercises and a named tool flow. This is the biggest single gap (W1).
2. **Define and publish pathways.** Recommended first pathway: SoC/FPGA (sem 7) → Digital IC + Back-end & Verifikasi (sem 8). Second: Teknologi Pemrosesan Semikonduktor / Pengenalan VLSI → Desain IC Analog.
3. **Document the Cadence setup at ICDEC:** seats, PDK, servers, student accounts. Pilot one RTL → synthesis → STA exercise and one analog schematic → layout → LVS exercise.
4. **Consolidate the FPGA inventory** into one register with check-out records, and standardise on Intel/Terasic + Quartus.
5. **Fill in the lecturer evidence matrix**, starting with Khilda Afifah, Rivaldi, Ma'muri and Estananto. Then update the lecturer-mapping section of `readme.md` so it no longer contradicts the new list.
6. **Correct the analysis text in `readme.md`:** the block has 13 courses / 37 SKS, not 10 / 30; Pengenalan VLSI is 1 SKS; Teknik Digital already teaches VHDL/FPGA. Also check the ABK4WMB2 code/SKS mismatch with the prodi.
7. **Build on proven results:** record the 2018 (D3) and 2026 (S1) LSI Design Contest results as programme evidence, plan a 2027 entry from the SoC/FPGA course, and draft a credit-conversion scheme for the Polytron–ICDeC MBKM (record Rizki's teaching role: batch, year, modules).
8. **Queue for the next curriculum review (O7):** split verification and back-end, make VLSI 3 SKS, add an IC practicum, and name semiconductor/IC in the graduate profile.
