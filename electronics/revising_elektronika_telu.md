# Revising Elektronika (Telkom University, S1 Teknik Elektro)

Working file (dirty). Open issues on top, decision log at the bottom.
Decided items move to the clean plan (to be created, in Indonesian) and get a line in the decision log.

Courses in scope:
- Elektronika 1 — ABK2EAB3 (file: `RPS_ELEKTRONIKA 1_RZD.xlsx`)
- Elektronika 2 — ABK3AAB3 (file: `[RPS] ABK3AAB3 - ELEKTRONIKA 2.xlsx`)
- Praktikum Elektronika — ABK2GAB1, 1 SKS, semester 4 (file: `Praktikum Elektronika 2026.xlsx`)

Benchmark: public documents only (ITB EL2005/EL2205, ITS EE234406, NUS EE2021/EE2031/EE3407, NTU EE2002).

---

## 0. Constraints from Buku Kurikulum 2024 S1 TE (signed)

Source: `kurikulum_te/Buku Kurikulum 2024 S1 TE signed ALL.pdf` (repo rizki-ap/kuliah). Keep the prodi PLOs, Telkom RPS template and semester placement; content can change. Proposals that go beyond the book are marked **[beyond 2024]**.

| Item | What the book says | Where | Effect on our files |
|---|---|---|---|
| Codes, SKS, semester | Elektronika **ABK2FAB3**, 3 SKS, sem 4; Praktikum Elektronika ABK2GAB1, 1 SKS, sem 4; Elektronika 2 / Elektronika Lanjut / Advanced Electronics ABK3AAB3, 3 SKS, sem 5 | Struktur kurikulum p. 98–99; Tabel 8.4; Tabel 11.2–11.3 | Elektronika 1 RPS uses **ABK2EAB3** (wrong; ABK2EAB2 is Fisika 3A). 3 SKS settles the "T=4, P=1" header error. |
| Course → PLO | Elektronika 1 and 2: **PLO-3, PLO-7, PLO-10**. Praktikum Elektronika: **PLO-5, PLO-7, PLO-10, PLO-12** | Tabel 6.3 (p. 82) | Each course needs at least one CLO per listed PLO, so teamwork (PLO-10) stays in both lecture courses and PLO-12 stays in the Praktikum. |
| Bahan kajian ES-06 Electronic Device, minimum material | Dioda, BJT, FET, **respon frekuensi**, power amplifier, **differential amplifier**, oscillator, power supply | Tabel BK (p. 77) | Frequency response is already **required** by the book, but neither RPS teaches it. Strongest argument for the restructure. |
| ES-06 depth | **C3–C4, A2, P2** | Tabel 7.2 (p. 88) | CLOs at C5 (design) and lab CLOs at P3/P4 go beyond the book → mark [beyond 2024] or rewrite at C4/P2. |
| ES-06 → PLO (BK level) | PLO-5, PLO-7, PLO-10, PLO-12 | Tabel 7.2 (p. 88) | Conflicts with Tabel 6.3 (course level lists PLO-3, not PLO-5/12, for Elektronika 1/2). Book is internally inconsistent; follow Tabel 6.3 for the RPS and raise it with the prodi. |
| Syllabus text | Only "23. Elektronika A" exists: says **4 SKS**, topics diode → BJT/FET → multistage → op-amp, CPMK placeholders "CPMK1-redaksi", Sedra 2004. No syllabus for Elektronika 2 or Praktikum. | p. 156–158 | Book syllabus is out of date with its own structure (3 SKS). Our new description can replace it at the next revision. |

---

## 0B. Prerequisite competencies (from Buku Kurikulum 2024 syllabi)

Elektronika 1 is in sem 4. Courses before it: Kalkulus 1–2, Fisika 1–2 (+ lab), Variabel Kompleks, Aljabar Linier, Teknik Digital (sem 2), Rangkaian Listrik 1 (sem 2), Rangkaian Listrik 2 + Praktikum RL, Persamaan Diferensial, Elektromagnetika, Fisika 3A (sem 3).

Semester placement: standard structure (Bab 9) puts RL1 in sem 2, RL2 in sem 3, Elektronika in sem 4, so RL2 and Elektronika are **not** in the same semester. The transition package for tingkat II, TA 2024/2025 (Tabel 11.2), puts RL1 and RL2 **together** in the odd semester (sem 3), with Elektronika in the next even semester; those students take RL1 and RL2 in parallel, so RL2 cannot build on RL1. Sinyal dan Sistem Waktu Kontinu runs in the **same** semester as Elektronika (sem 4), so Laplace/poles are not yet available in Elektronika 1.

| Competency needed by Elektronika 1 | Used for | Delivered by (book syllabus) | Status |
|---|---|---|---|
| KCL/KVL, nodal/mesh **with dependent sources** | small-signal models (gm·vgs, β·ib) | RL1/RL2 (node, supernode, mesh with "sumber tak bebas") | ✔ |
| Thevenin/Norton, superposition | Rin/Rout; DC + AC separation | RL1/RL2 | ✔ |
| First-order RC transients | rectifier ripple, clamper, switching | RL (orde 1, orde 2, respon peralihan) | ✔ |
| Phasors, impedance, transfer function, Bode, filters, resonance, bandwidth | frequency response of amplifiers | RL2 (fungsi transfer, respon frekuensi magnituda & fasa, filter, Q, bandwidth); Tabel 10.1 example lists Bode plot | ✔ — so Elektronika 1 only needs a short review, not a full Bode lesson |
| Two-port parameters (Z, Y, hybrid) | amplifier models, h-parameters | RL2 + Praktikum RL (kutub empat) | ✔ |
| Exponential/log, derivative as linearisation | diode equation, small-signal approximation | Kalkulus 1–2 | ✔ (must be connected explicitly in class) |
| Complex numbers | phasors, poles | Variabel Kompleks | ✔ |
| Electric field, potential, capacitance | depletion region, junction capacitance | Fisika 2 | ✔ |
| **Semiconductor physics** (bands, carriers, doping, drift/diffusion) | pn junction, MOSFET operation | **none** — Fisika 3A is heat & fluids; no materials course | ✘ gap → Elektronika 1 week 1 must cover it (ITB has a separate Material Teknik Elektro course; NUS EE2021 includes it) |
| Logic gates, logic levels | transistor switch, CMOS inverter | Teknik Digital (sem 2) | ✔ |
| Multimeter, oscilloscope, function generator; circuit simulator | Praktikum Elektronika | Praktikum Fisika, Praktikum RL (uses **Multisim**) | ✔, but tool switches to LTspice |

Elektronika 2 (sem 5) also builds on: Elektronika 1 + Praktikum; Sinyal dan Sistem Waktu Kontinu (sem 4, Laplace/poles) and Sistem Kendali (sem 4, stability) → feedback/stability can lean on these (syllabi not yet checked).

Proposed formal prerequisites (to write in RPS "Matakuliah Syarat"):
- Elektronika 1: Rangkaian Listrik 1 **and** Rangkaian Listrik 2 (list both: in the transition package RL1 does not come before RL2); corequisite Praktikum Elektronika (as ITB EL2005 ↔ EL2205).
- Praktikum Elektronika: Praktikum Rangkaian Listrik; corequisite Elektronika 1.
- Elektronika 2: Elektronika 1; recommended Sinyal dan Sistem Waktu Kontinu, Sistem Kendali.

Open issues:
- [x] Semiconductor physics gap: keep 1 week in Elektronika 1, or ask Fisika 3A/another course to cover it? → **Decided:** keep 1 week in Elektronika 1 (week 1), supported by Sedra 8e ch. 3.
- [x] Align simulator: Multisim (RL lab) vs LTspice (Elektronika)? → **Decided:** propose that the Rangkaian Listrik lab moves to LTspice (RZD raises it).

---

## 1. Open issues

### 1A. Document errors (fix regardless of content decisions)

**Elektronika 1**
- [x] Two conflicting versions in one workbook: `RPS MK-Draft 1` (5 CLOs, weights total 100) and `RPS MK` (8 CLOs, weights total only 40; CLO 6–8 = 0). Decide which is current and delete the other. → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
- [x] CLO→PLO mapping in Draft 1 is wrong: → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
  - CLO-2 (BJT/FET analysis) → PLO-7; should be PLO-3
  - CLO-3 (multistage/op-amp analysis) → PLO-7; should be PLO-3
  - CLO-4 (design & implement) → PLO-10 (teamwork); should be PLO-7
- [x] Weekly Sub-CLO weights sum to 110 (extra 5 on the week-11 CLO-4 row); the total cell is hard-coded 100. → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
- [x] 35% of the grade is "Desain Rangkaian" + "Implementasi dan Presentasi", but no project week exists and Hardware = "-". → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
- [x] Header says T=4, P=1; the book says 3 SKS (see section 0). Also fix the course code: ABK2EAB3 → **ABK2FAB3**. → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
- [x] Course description is a placeholder ("…bersifat wajib"). → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
- [x] Main textbook cited as Sedra & Smith 2004; folder has the 8th ed. (2020). Update the citation. → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.
- [x] Week 14 has three CLO rows in one week; week 15 packs integrator, differentiator, instrumentation amp, NIC, GIC, ADC and DAC into one session. → **Decided:** fixed in the old-curriculum baseline `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx`.

**Elektronika 2**
- [ ] Template placeholders left in: prodi "DIPLOMA/SARJANA…", fakultas "…", description "[deskripsi MK – minimal 70 kata]", week-1 Sub-CLO is the template example ("dasar-dasar penelitian"), Ketua KK "[ketua KK]", team teaching "[nama-nama dosen pengampu]".
- [ ] Weekly weights sum to 90 and most are still marked "CONTOH".
- [ ] Week 13 has "Quiz 2" in the CLO column; weeks 13–15 have no CLO.
- [ ] `Rencana Tugas Mhs` and `Rubrikasi Penilaian` are copies of Elektronika 1 (semiconductor/diode tasks), titled "Elektronika Terapan".
- [ ] 35% project weight (Desain 20 + Implementasi 15) with P=0 and no project weeks; hardware list exists though.

**Praktikum Elektronika**
- [ ] Course description is about microprocessors/microcontrollers (copied from another course).
- [ ] CLO-4 (present final project) → PLO-12 (business opportunity), but there is no business content. Either add a costing/BOM element or remap.
- [ ] "Total bobot per CLO" column shows 58, 134, 8.
- [ ] Passing threshold: 50 in the cell, 40.01 in the note.
- [ ] Prerequisite "Rangkaian Listrik 1, 2" vs. lecture prerequisite "Rangkaian Listrik": check consistency.

**All three**
- [x] Rubrics are holistic and only restate the CLO with "sangat kurang … sangat mampu"; no observable criteria. Scale tops out at 80. Replace with analytic rubrics (3–4 criteria each, e.g. correct DC operating point, correct small-signal model, gain within ±10% of simulation, documentation). → **Decided:** new curriculum: analytic rubrics (as in the E1 rev2026 baseline); still to do for the old E2/Praktikum baselines.
- [x] Sub-CLOs mostly at C2 ("menjelaskan", "memahami"). Target C3–C5 for analysis/design weeks. → **Decided:** new curriculum: C3–C4/P2 per section 5.

### 1B. Content gaps vs. benchmark (need decisions)

- [x] **Frequency response missing in both courses** (Bode plots, coupling/bypass capacitor corners, high-frequency transistor models, Miller effect). ITB EL2005 has it as a CPMK (C4); NTU EE2002 lists it; NUS EE3407 covers it. Proposal: 2 weeks in Elektronika 1. → **Decided:** adopted — 2 weeks in new Elektronika 1 (weeks 13–14), jω/Bode approach (Laplace not yet available).
- [x] **IC building blocks missing**: current mirrors/current sources, active load, CMOS inverter. ITB EL2005 has MOS logic families + CMOS design; NUS EE2021 has CMOS inverters and current sources/sinks. Proposal: 1 week in Elektronika 1 (current mirror + active load), CMOS inverter in lab. → **Decided:** current mirror/active load **not** added to lecture; CMOS inverter as a Praktikum module only (CD4007, ADI E-II 15).
- [x] **Op-amp too compressed in Elektronika 1, non-idealities never taught**: offset, bias current, GBW, slew rate, CMRR. Comparators/Schmitt trigger absent (ITS EE234406 has them). → **Decided:** new Elektronika 2 adds op-amp non-idealities and comparators/Schmitt trigger.
- [x] **Duplicate topics**: cascode + differential amplifier in Elektronika 1 (wk 12–13) and Elektronika 2 (wk 2–3). → **Decided:** removed from Elektronika 2 (stays in Elektronika 1, merged into one week).
- [x] **Project**: decide whether the 35% design/implementation lives in the lecture courses (needs weeks + hardware) or moves to the Praktikum. → **Decided:** design tasks (paper + LTspice) in Elektronika 1, hardware design-build in the Praktikum project.

### 1C. Lab (Praktikum) ideas

- Keep: PCB final project, LTspice, AI-use levels per module (strengths vs. benchmark).
- [x] Add: Bode-plot measurement module (function generator + scope) once frequency response is in the lecture. → **Decided:** not adopted for now (no Bode lab module).
- [x] Consider: power amplifier module and MOS inverter module (both in ITB EL2205). → **Decided:** CMOS inverter module adopted; power amplifier module not adopted.
- [x] Rewrite lab CLOs to C4–C5 like ITB EL2205 ("characterise with instruments and SPICE", "prove circuit properties from simulation + measurement"). → **Decided:** lab CLOs at book level C4/P2.

---

## 2. Draft restructure (proposal, not decided)

**Elektronika 1 (14 teaching weeks + UTS + UAS)**

| Wk | Topic | Change |
|---|---|---|
| 1 | Semiconductor materials, pn junction | merge current wk 1 + part of wk 2 |
| 2 | Diode models and characteristics | |
| 3 | Diode applications: rectifier, clipper, clamper, multiplier | |
| 4 | Zener, LED/photodiode, regulator basics; Quiz 1 | was 2 weeks of diode applications, now 1 |
| 5 | BJT structure, regions, DC bias | |
| 6 | BJT small-signal model, CE amplifier | |
| 7 | CB/CC, Rin/Rout; Quiz 2 | |
| 8 | UTS | |
| 9 | MOSFET structure, regions, DC bias | |
| 10 | MOSFET small-signal, CS/CG/CD | |
| 11 | Current mirrors, current-source biasing, active load | **new** |
| 12 | Multistage (cascade, cascode), differential pair | |
| 13 | Frequency response I: low-frequency corners, Bode | **new** |
| 14 | Frequency response II: high-frequency models, Miller, CS/CE bandwidth | **new** |
| 15 | Ideal op-amp: inverting, non-inverting, summing, difference; Quiz 3 | advanced applications → Elektronika 2 |
| 16 | UAS | |

**Elektronika 2 (outline)**
- Replace wk 2–3 (cascode/differential repeat) with: op-amp non-idealities (offset, bias, GBW, slew rate, CMRR); multistage frequency response + compensation.
- Keep: feedback topologies, loop gain & stability, oscillators, active filters, regulators, power amplifier classes, transistor switches, ADC/DAC.
- Add: comparators, Schmitt trigger, 555/relaxation oscillator (can share a week with oscillators).
- Move in: integrator/differentiator, instrumentation amplifier, NIC/GIC from Elektronika 1 wk 15.

---

## 2B. Proposed CLOs (draft, not decided)

Rules used:
- Keep the prodi PLOs already used in the RPS files (PLO-3, PLO-5, PLO-7, PLO-10, PLO-12).
- One measurable verb per CLO, Bloom level in brackets (C = cognitive, P = psychomotor, A = affective), as ITB does.
- Book depth for ES-06 is C3–C4, A2, P2 (section 0). Items above that are marked [beyond 2024] with a C4/P2 fallback.
- Each course has at least one CLO for every PLO the book assigns to it (Tabel 6.3).
- Indonesian wording is ready to paste into the RPS; English is for discussion.

### Elektronika 1 (3 SKS)

| CLO | PLO | Level | Proposed CLO (EN) | Usulan CPMK (ID) | Weeks (draft plan) | Benchmark | Current Tel-U |
|---|---|---|---|---|---|---|---|
| CLO-1 | PLO-3 | C3 | Apply diode, BJT and MOSFET models (ideal, constant-drop, exponential, square-law) to find the DC operating point of diode and transistor circuits, including transistor switches. | Menerapkan model dioda, BJT, dan MOSFET untuk menentukan titik kerja DC rangkaian dioda dan transistor, termasuk transistor sebagai saklar. | 1–5, 9 | ITB EL2005 CPMK 1; NUS EE2021; NTU EE2002 | CLO-1/CLO-2 at C2 ("memahami", "menjelaskan") |
| CLO-2 | PLO-3 | C4 | Analyze single-stage and multistage BJT/MOSFET amplifiers (CE/CB/CC, CS/CG/CD, cascade, cascode, differential pair, current-mirror biasing) for gain, input and output resistance using small-signal models. | Menganalisis penguat BJT/MOSFET satu tingkat dan bertingkat (termasuk penguat diferensial dan bias cermin arus) untuk menentukan penguatan, Rin, dan Rout menggunakan model sinyal kecil. | 6–7, 10–12 | ITB EL2005 CPMK 1; NUS EE2021 (multistage, current sources); NTU EE2002 | CLO-2/CLO-3; current mirrors missing |
| CLO-3 | PLO-3 | C4 | Analyze the frequency response of single-transistor amplifiers (coupling/bypass corners, high-frequency models, Miller effect) and sketch Bode plots. | Menganalisis tanggapan frekuensi penguat satu transistor (frekuensi sudut rendah dan tinggi, efek Miller) dan menggambarkan diagram Bode. | 13–14 | ITB EL2005 CPMK 2 (C4); NTU EE2002 | **missing** |
| CLO-4 | PLO-7 | C5 | Design a transistor or ideal op-amp amplifier to meet a given specification and verify it by hand calculation and LTspice simulation. | Merancang penguat berbasis transistor atau op-amp ideal sesuai spesifikasi dan memverifikasinya dengan perhitungan dan simulasi LTspice. | 7, 11, 15 (design tasks) + tugas | ITB EL2005 CPMK 1 (C6 analyze and design) | CLO-4 maps to PLO-10 (wrong); no project weeks |
| CLO-5 | PLO-10 | A2 | Work in a team on the design task(s) of CLO-4 and present the result. *(Required: the book maps Elektronika 1 to PLO-10.)* | Bekerja sama dalam tim untuk menyelesaikan tugas perancangan dan mempresentasikan hasilnya. | 7, 11, 15 + tugas | ITB EL2205 CPMK 3 | CLO-5 (teamwork) |

CMOS inverter: lab module, not a lecture CLO (decision pending).
Book depth for ES-06 is C3–C4: CLO-4 at C5 is **[beyond 2024]**. C4 fallback: "Menganalisis dan memilih nilai komponen penguat agar memenuhi spesifikasi, diverifikasi dengan LTspice" (analyse and size an amplifier to a specification).

### Elektronika 2 (3 SKS)

| CLO | PLO | Level | Proposed CLO (EN) | Usulan CPMK (ID) | Benchmark | Current Tel-U |
|---|---|---|---|---|---|---|
| CLO-1 | PLO-3 | C4 | Analyze how real op-amp limits (offset, bias current, gain-bandwidth, slew rate, CMRR) and multistage frequency response affect circuit performance. | Menganalisis pengaruh keterbatasan op-amp nyata (offset, arus bias, GBW, slew rate, CMRR) dan tanggapan frekuensi penguat bertingkat terhadap kinerja rangkaian. | ITS EE234406 (op-amp IC characteristics); NUS EE3408C (op-amp design) | **missing** |
| CLO-2 | PLO-3 | C4 | Analyze negative-feedback amplifiers (four topologies) for gain, impedance and bandwidth, and assess stability using loop gain and phase/gain margin. | Menganalisis penguat umpan balik negatif (empat topologi) dan menilai kestabilannya menggunakan loop gain serta margin fasa/penguatan. | NUS EE3407 (negative-feedback amplifiers); ITS EE234406 CLO 1 | in one broad CLO-1 |
| CLO-3 | PLO-7 | C5 | Design signal-conditioning and waveform circuits (active filters, oscillators, comparators/Schmitt triggers, instrumentation amplifiers) to a specification and verify by simulation. | Merancang rangkaian pengkondisi sinyal dan pembangkit gelombang (filter aktif, osilator, komparator/Schmitt trigger, penguat instrumentasi) sesuai spesifikasi dan memverifikasinya dengan simulasi. | ITS EE234406 CLO 2–5; NUS EE3407 | in one broad CLO-1/CLO-2 |
| CLO-4 | PLO-3 | C4 | Analyze power stages and power-supply circuits (class A/B/AB/D efficiency and thermal limits, linear and switching regulators) and the transistor switch/ADC-DAC interface to digital systems. | Menganalisis tahap daya dan catu daya (efisiensi dan batas termal penguat kelas A/B/AB/D, regulator linear dan switching) serta antarmuka saklar transistor dan ADC/DAC. | ITB EL2005 CPMK 4 (output stage + thermal); NUS EE3407 (power amps, power supplies) | in one broad CLO-1 |
| CLO-5 | PLO-10 | A2 | Work in a team to design and present an electronic subsystem. *(Required: the book maps Elektronika 2 to PLO-10.)* | Bekerja sama dalam tim untuk merancang dan mempresentasikan subsistem elektronika. | – | CLO-3 (teamwork) |

CLO-3 at C5 is **[beyond 2024]**; C4 fallback: analyse and size filters/oscillators/comparators to a specification.

### Praktikum Elektronika (1 SKS)

| CLO | PLO | Level | Proposed CLO (EN) | Usulan CPMK (ID) | Benchmark | Current Tel-U |
|---|---|---|---|---|---|---|
| CLO-1 | PLO-5 | C4, P3 | Characterize diodes, BJTs, MOSFETs and op-amp circuits using lab instruments and LTspice. | Mengkarakterisasi dioda, BJT, MOSFET, dan rangkaian op-amp menggunakan instrumen laboratorium dan LTspice. | ITB EL2205 CPMK 1 (C4, P3, A3) | CLO-1 at C2 ("memahami") |
| CLO-2 | PLO-5 | C5 | Verify circuit properties (operating point, gain, Rin/Rout, bandwidth) by comparing calculation, simulation and measurement, and explain the differences. | Memverifikasi sifat rangkaian (titik kerja, penguatan, Rin/Rout, lebar pita) dengan membandingkan perhitungan, simulasi, dan pengukuran, serta menjelaskan perbedaannya. | ITB EL2205 CPMK 2 (C5) | **missing** |
| CLO-3 | PLO-7 | C5, P4 | Design, simulate and build on PCB a multistage amplifier that meets a specification. | Merancang, menyimulasikan, dan merealisasikan penguat bertingkat pada PCB sesuai spesifikasi. | NUS EE2031 (system projects); exceeds ITB EL2205 | CLO-2 + final project (strength) |
| CLO-4 | PLO-10 | A3 | Work in a team on the final project and document and present it in a technical report. | Bekerja sama dalam tim pada proyek akhir serta mendokumentasikan dan mempresentasikannya dalam laporan teknis. | ITB EL2205 CPMK 3–4 (documentation, ethics) | CLO-3 |
| CLO-5 | PLO-12 | C4 | Select components for the final project under a cost target and justify the bill of materials. *(Required: the book maps the Praktikum to PLO-12.)* | Memilih komponen proyek akhir dengan target biaya dan menjustifikasi daftar komponen (BOM). | – | CLO-4 → PLO-12 with no business content |

Book depth for ES-06 is C3–C4, P2: CLO-2 (C5), CLO-3 (C5, P4) and the P3 level of CLO-1 are **[beyond 2024]**. C4/P2 fallbacks: "membandingkan hasil perhitungan, simulasi, dan pengukuran" (C4); "merealisasikan penguat bertingkat pada PCB mengikuti rancangan" (P2).

### Decisions needed
- [x] Keep the design CLO in Elektronika 1 (needs graded design tasks) or move all design to the Praktikum? → **Decided:** both — E1 design tasks (CLO-4, C4) + Praktikum project.
- [x] ~~Elektronika 2 team CLO / Praktikum PLO-12~~: settled by the book (Tabel 6.3) — both are required.
- [x] Elektronika 2: the PLO-10 CLO needs a real team task; is it the 35% project or a smaller team assignment? → **Decided:** small team assignment (2-week filter/oscillator design with LTspice + presentation).
- [x] Levels: write CLOs within the book's C3–C4/P2, or keep C5 design CLOs as [beyond 2024]? → **Decided:** book levels C3–C4/P2; C5 versions kept only as [beyond 2024] notes.
- [x] Raise with prodi: Tabel 6.3 vs Tabel 7.2 PLO mapping for ES-06; outdated "Elektronika A, 4 SKS" syllabus text. → **Decided:** RZD (Rizki Ardianto Priramadhi) raises these with the prodi.
- [x] CMOS inverter: lab module only, or add to Elektronika 1 CLO-1? → **Decided:** Praktikum module only.

---

## 2C. Alignment with Profil Lulusan (PEO, Buku Kurikulum 2024 Tabel 4.1)

- **PEO 1 Perekayasa/Profesional**: identify, analyse, design and implement solutions; use current tools.
- **PEO 2 Peneliti/Studi Lanjut**: research, analyse and interpret data, scientific communication, lifelong learning.
- **PEO 3 Entrepreneur/Technopreneur**: business opportunities, resources, multidisciplinary teamwork.

| Course | CLO | PLO | PEO 1 | PEO 2 | PEO 3 | Adjustment for the profile |
|---|---|---|---|---|---|---|
| Elektronika 1 | CLO-1 DC models | PLO-3 | ● | ○ | | – |
| | CLO-2 small-signal amplifiers | PLO-3 | ● | ○ | | Use datasheet parameters (β, Vt, kn, λ) instead of textbook values: closer to PEO 1 practice |
| | CLO-3 frequency response | PLO-3 | ● | ● | | Interpret Bode plots from simulation data (PEO 2: interpret data) |
| | CLO-4 design + LTspice | PLO-7 | ● | | ○ | Spec sheet written like a product requirement (gain, bandwidth, supply, cost) |
| | CLO-5 team design | PLO-10 | ● | | ● | Team roles + short pitch of the design (PEO 3: lead, communicate) |
| Elektronika 2 | CLO-1 real op-amp | PLO-3 | ● | ○ | | Choose a real op-amp from datasheets for a target spec |
| | CLO-2 feedback, stability | PLO-3 | ● | ○ | | – |
| | CLO-3 filters/oscillators/comparators | PLO-7 | ● | | ○ | – |
| | CLO-4 power stages, regulators, ADC/DAC | PLO-3 | ● | | ○ | Efficiency/thermal/cost trade-off in one task |
| | CLO-5 team subsystem | PLO-10 | ● | | ● | Subsystem chosen from a real product or prodi research topic |
| Praktikum | CLO-1 characterise | PLO-5 | ● | ● | | – |
| | CLO-2 calc vs sim vs measurement | PLO-5 | | ● | | Short technical report in paper format (IEEE style) for the final module: PEO 2 communication |
| | CLO-3 PCB amplifier | PLO-7 | ● | | ○ | – |
| | CLO-4 team, report, presentation | PLO-10 | ● | ● | ● | – |
| | CLO-5 BOM under cost target | PLO-12 | | | ● | Only explicit PEO 3 link in the electronics series; keep it |

● = main support, ○ = partial.

Findings:
- PEO 1 is well covered. PEO 2 rests almost only on the Praktikum; the "interpret data" and "report" adjustments above fix that cheaply.
- PEO 3 relies on the Praktikum PLO-12 CLO and the team CLOs; nothing else is needed at course level.
- The PEO 1 attribute "merancang komponen, sistem…" is PLO-4, which the book does **not** map to any electronics course. Our design CLOs therefore sit under PLO-7. Raise with prodi: should Elektronika 1/2 or the Praktikum support PLO-4?

---

## 2D. Semiconductor push in Southeast Asia — effect on profile and courses

Evidence (Dec 2026):
- Malaysia NSS: target 60,000 high-skilled engineers by 2030; 22,849 trained by Q3 2026; Arm–Malaysia programme trains up to 10,000 IC design engineers.
- Vietnam: national programme to train ≥50,000 university-level semiconductor engineers by 2030 (15,000 IC design, 35,000 manufacturing/packaging).
- Indonesia: government chose chip design as the entry point; Arm partnership to train ~15,000 people; ICDEC (the RPS "mitra pengembang") is the national hub; national roadmap being prepared (IoT, automotive, AI, data centres).

What the book has / lacks:
- Has an elective **Electronics & IC Design Block** (Desain IC Analog, Desain IC Digital, Back-end & Verifikasi, Paket IC & PCB, Teknologi Pemrosesan Semikonduktor, Karakterisasi & Fabrikasi, Pengenalan VLSI).
- PEOs, vision and market-signal FGD (Tabel 3.7–3.8: PT DI, PLN, eFishery, Icon+, alumni) do not mention semiconductors; no chip/semiconductor company was consulted.

Recommendation:
1. **Profile (prodi level, next curriculum review):** keep the three PEOs (they are role-based and IABEE-aligned), but add semiconductor/IC design as a named target field in the PEO 1 description and the market-signal analysis; add ICDEC and at least one IC design / OSAT company to the FGD. This is a prodi decision, not a course decision.
2. **Courses (now, within the book):** make Elektronika 1/2 the real feeder for the IC Design Block. The ES-06 material already allows it: MOSFET-first treatment, current mirrors and active loads, differential pair, CMOS inverter, frequency response. These are exactly the prerequisites of Desain IC Analog/Digital.
3. **[beyond 2024] options:** one Praktikum module with an open-source PDK (e.g. SKY130/GF180 + ngspice/Xschem) to simulate a CMOS inverter and a current mirror with real process models; IC-design mini case in Elektronika 2 CLO-5.

Open issues:
- [x] Teach MOSFET before BJT (IC-oriented, as Razavi/Sedra 8e allow) or keep BJT first? → **Decided:** BJT first (as in the old curriculum).
- [x] Include the open-source PDK lab module [beyond 2024]? → **Decided:** not included now.
- [x] Bring the profile/FGD recommendation to the prodi (Kaprodi Husneni Mukhtar, Ketua KK) — who owns it? → **Decided:** RZD.

---

## 2E. Consolidated CLO set v2 (after book, PEO and semiconductor review)

Supersedes the wording in 2B. Same count, PLOs and levels as 2B; changes are in the wording only. Levels within the book (C3–C4, A2, P2) unless marked [beyond 2024]. Still a proposal: needs the decisions listed in 2B–2D.

**Elektronika 1 — ABK2FAB3, 3 SKS, sem 4**

| CLO | PLO | Level | CPMK (siap tempel ke RPS) | Change vs 2B |
|---|---|---|---|---|
| CLO-1 | PLO-3 | C3 | Menerapkan model dioda, MOSFET, dan BJT untuk menentukan titik kerja DC, termasuk transistor sebagai saklar dan inverter CMOS. | + CMOS inverter (IC Design Block feeder); MOSFET named first |
| CLO-2 | PLO-3 | C4 | Menganalisis penguat MOSFET/BJT satu tingkat dan bertingkat, termasuk penguat diferensial, cermin arus, dan beban aktif, menggunakan model sinyal kecil dengan parameter dari datasheet. | + active load; datasheet parameters (PEO 1) |
| CLO-3 | PLO-3 | C4 | Menganalisis tanggapan frekuensi penguat satu transistor dan menginterpretasikan diagram Bode hasil perhitungan dan simulasi. | + interpret simulated data (PEO 2) |
| CLO-4 | PLO-7 | C4 (C5 [beyond 2024]) | Menganalisis dan menentukan nilai komponen penguat agar memenuhi spesifikasi (penguatan, lebar pita, catu daya), diverifikasi dengan simulasi LTspice. | written at C4 to fit the book; spec like a product requirement |
| CLO-5 | PLO-10 | A2 | Bekerja sama dalam tim untuk menyelesaikan tugas perancangan dan mempresentasikan hasilnya. | – |

**Elektronika 2 — ABK3AAB3, 3 SKS, sem 5**

| CLO | PLO | Level | CPMK | Change vs 2B |
|---|---|---|---|---|
| CLO-1 | PLO-3 | C4 | Menganalisis pengaruh keterbatasan op-amp nyata (offset, arus bias, GBW, slew rate, CMRR) dan tanggapan frekuensi penguat bertingkat, serta memilih op-amp dari datasheet sesuai spesifikasi. | + choose op-amp from datasheet (PEO 1) |
| CLO-2 | PLO-3 | C4 | Menganalisis penguat umpan balik negatif dan menilai kestabilannya menggunakan loop gain serta margin fasa/penguatan. | – |
| CLO-3 | PLO-7 | C4 (C5 [beyond 2024]) | Menganalisis dan menentukan parameter filter aktif, osilator, komparator/Schmitt trigger, dan penguat instrumentasi sesuai spesifikasi, diverifikasi dengan simulasi. | written at C4 |
| CLO-4 | PLO-3 | C4 | Menganalisis tahap daya dan catu daya (efisiensi, batas termal, regulator linear dan switching) serta antarmuka ADC/DAC, termasuk pertimbangan efisiensi–biaya. | + efficiency/cost trade-off |
| CLO-5 | PLO-10 | A2 | Bekerja sama dalam tim untuk menganalisis dan merancang subsistem elektronika dari produk nyata atau topik riset/IC prodi, serta mempresentasikannya. | + real product / IC case |

**Praktikum Elektronika — ABK2GAB1, 1 SKS, sem 4**

| CLO | PLO | Level | CPMK | Change vs 2B |
|---|---|---|---|---|
| CLO-1 | PLO-5 | C4, P2 | Mengkarakterisasi dioda, MOSFET, BJT, dan rangkaian op-amp menggunakan instrumen laboratorium dan simulator SPICE. | P3 → P2 (book) |
| CLO-2 | PLO-5 | C4 | Membandingkan hasil perhitungan, simulasi, dan pengukuran serta menjelaskan perbedaannya dalam laporan teknis berformat artikel ilmiah. | C5 → C4; + IEEE-style report (PEO 2) |
| CLO-3 | PLO-7 | C4, P2 | Merealisasikan penguat bertingkat pada PCB mengikuti rancangan dan spesifikasi. | P4 → P2 (book) |
| CLO-4 | PLO-10 | A2 | Bekerja sama dalam tim pada proyek akhir serta mempresentasikan hasilnya. | – |
| CLO-5 | PLO-12 | C4 | Memilih komponen proyek akhir dengan target biaya dan menjustifikasi daftar komponen (BOM). | – |

Optional [beyond 2024]: open-source PDK module (SKY130/GF180) assessed under Praktikum CLO-1; no extra CLO needed.

---

## 2F. References / textbooks (proposal)

Current (same list in all three RPS + book syllabus): Sedra & Smith 2004 (5th ed.) main; Boylestad & Nashelsky 2013; Jaeger & Blalock; Neamen 2010; Razavi. Praktikum adds the lab module and two IEEE/AEU research papers.
In the repo `books/`: Sedra et al. 8th ed. (2020), Razavi Fundamentals (2013/2014), Neamen (2009), Jaeger & Blalock (2015), Boylestad 11th ed., Hart Power Electronics, Rashid Power Electronics Handbook, Whitaker Microelectronics (CRC handbook).

Benchmark references found (public):
- UGM Elektronika Dasar: Boylestad; Sedra & Smith 6th ed. (2011); Razavi Fundamentals (2014); Agarwal & Lang.
- ITS Rangkaian Analog: Coughlin & Driscoll; Fiore (Creative Commons, free); Gayakwad. ITS Rangkaian Elektronika lanjutan (EE185740): Boylestad 11th ed.
- ITS IC-oriented course (EE185241): Baker CMOS; Sedra & Smith 6th ed.; Streetman & Banerjee (device physics).
- UM Malaysia KIE4021: Neamen 4th ed. (2016); Sedra & Smith.
- SUTD 30.106: Fonstad (free PDF). NTU advanced analog: Razavi, Design of Analog CMOS ICs.
- ITB EL2005: no reading list published.

Proposed list:

| Course | Main | Supporting | Why |
|---|---|---|---|
| Elektronika 1 | Sedra, Smith, Chan Carusone & Gaudet, *Microelectronic Circuits*, 8th ed., 2020 | Razavi, *Fundamentals of Microelectronics*, 2nd ed. (MOSFET-first, IC view); Neamen, *Microelectronics*, 4th ed. (worked examples; frequency response ch. 7); Boylestad & Nashelsky 11th ed. (numerical drill); Herdiana, *Seni Mendesain Rangkaian Elektronika Dasar*, Penerbit BRIN 2025 (free, Indonesian, CC) | update 2004 → 2020; 8th ed. has its own semiconductors chapter (covers the physics gap in 0B) |
| Elektronika 2 | Sedra et al. 8th ed. (feedback, output stages, filters, oscillators, op-amp limits) | Fiore, *Operational Amplifiers & Linear ICs* (free, CC; used by ITS); Franco, *Design with Operational Amplifiers and Analog ICs*; Hart, *Power Electronics* (switching regulators chapter only) | one main book for both courses; free op-amp text lowers cost |
| Praktikum | Modul Praktikum Elektronika (lab) | Gaudet & Smith, *Laboratory Explorations* (Sedra companion); Horowitz & Hill, *The Art of Electronics*, 3rd ed.; LTspice docs; component datasheets | lab-oriented texts instead of the two research papers |
| [beyond 2024] IC feeder | – | Razavi, *Design of Analog CMOS ICs* (for the IC Design Block, not these courses); open-source PDK docs (SKY130/GF180) | only if the PDK module is adopted |

Drop from the course lists: Jaeger & Blalock (overlaps Sedra/Neamen), Whitaker (handbook, not a course text), Rashid handbook (power-electronics elective), the two IEEE/AEU papers (keep as optional enrichment at most).

Open issues:
- [x] Library: does Tel-U Open Library hold Sedra 8th ed. and Razavi 2nd ed. in enough copies? → **Decided:** RVD and RZD check.
- [x] Update the book syllabus (Elektronika A) reference list at the next revision. → **Decided:** RZD, together with the other prodi items.

---

## 2G. Simulation and lab software (proposal, free tools first)

Current: Elektronika 1/2 RPS list LTspice; Praktikum RPS lists "LTspice, Circuit Simulator"; Praktikum Rangkaian Listrik (book) uses **Multisim** (commercial); PCB tool for the Praktikum final project not named.

Benchmark evidence: ITB EL2205 CPMK requires SPICE simulators + lab instruments; ADI University Program publishes Electronics I/II lab sets with LTspice files for ADALM1000/ADALM2000; UIUC ECE343 and MIT PCB lab use LTspice; BITS analog lab lists LTspice, PSpice, Multisim; NTU final-year projects use LTspice.

| Tool | Free? | Use | Course / CLO |
|---|---|---|---|
| **LTspice** (Analog Devices) | yes | main SPICE simulator: DC op, AC/Bode, transient, .step sweeps, real part models | E1 CLO-3/4, E2 CLO-1/3, Praktikum CLO-1/2 |
| **KiCad 10** (built-in ngspice) | yes, open source | schematic → simulation → PCB in one tool; imports LTspice models | Praktikum CLO-3 (PCB final project); replaces any paid PCB tool |
| **Falstad CircuitJS** (browser) | yes | live animated circuits for lectures and phones; intuition before SPICE | E1 lectures (diode, transistor switch, CMOS inverter) |
| **Python (Jupyter + numpy/scipy/matplotlib)** or GNU Octave | yes | Bode plots from hand calculation, plotting calc vs sim vs measurement, report figures | E1 CLO-3, Praktikum CLO-2 |
| **ADALM2000 + Scopy** (or Digilent Analog Discovery + WaveForms) | software free; low-cost hardware | portable scope/generator/supply; Bode analyser for the frequency-response lab; take-home labs; ADI provides ready lab material with LTspice files | Praktikum (new Bode module), E2 project |
| Multisim (NI) | no (commercial) | currently in Praktikum RL | migrate RL lab to LTspice so students use one simulator from sem 3 |
| [beyond 2024] **Xschem + ngspice + open PDK (SKY130/GF180)** | yes, open source | CMOS inverter, current mirror with real process models; feeder for IC Design Block | optional Praktikum module (2D) |

Recommended minimum set: LTspice + KiCad + Python/Octave (all free). Add ADALM2000/Scopy if the lab can buy boards; add Xschem/open PDK only if the IC module is adopted.

Open issues:
- [x] Agree with the Rangkaian Listrik lab to move from Multisim to LTspice (one simulator sem 3 → sem 5)? → **Decided:** yes, propose (RZD).
- [x] Budget for ADALM2000 / Analog Discovery boards (ADI University Program may help)? → **Decided:** no board budget requested now.
- [x] LTspice runs natively on Windows/macOS only; Linux users need Wine or use KiCad/ngspice. → **Decided:** noted; KiCad/ngspice is the Linux fallback.

---

## 2H. ADI University Program "Electronics I & II" (wiki.analog.com/university/courses/electronics)

What it is: free text chapters + ~45 short lab activities for ADALM2000/Scopy (ADALM1000/ALICE with changes), most with LTspice files. Free for non-commercial education if ADI attribution is kept. Course page last updated 4 Sep 2022.

Assessment:
- **Fits our gaps well (labs):** MOS + BJT side by side; current mirrors; differential pairs; amplifier frequency response; loop gain; CD4007 CMOS logic; oscillators; DC-DC; ADC/DAC; LTspice files match our simulator choice.
- **Not a replacement for Sedra (text):** order is op-amp/diode first, transistors in part II; app-note style, few graded problems; not at Sedra/Razavi depth for analysis CLOs.
- **Practical limits:** needs ADALM2000 boards + ADALP2000 parts kit; English only; content not refreshed since 2022; activities are short and have no rubrics.

Proposed use: lab backbone, not lecture text. Translate/adapt with attribution into Modul Praktikum Elektronika.

| Our need | ADI lab activity |
|---|---|
| Praktikum: Bode / frequency-response module (new) | E-I 16 "Amplifier Frequency Response"; E-I 4–8 RC filters (review) |
| Praktikum: current mirror / IC building blocks | E-I 17 BJT & MOS current mirror; E-I 19 stabilized current source |
| Praktikum: differential pair | E-I 24 BJT & MOS differential pair |
| CMOS inverter (lab only, 2B decision) | E-II 15 CMOS logic with CD4007 |
| Praktikum: MOSFET characterisation | E-I 14–15 BJT/MOS as diode, device I/V curves |
| Elektronika 2: feedback/stability demo | E-I 9 op-amp loop gain; E-I 16 CE loop gain |
| Elektronika 2: oscillators, regulators, power, converters | E-II 6–7 oscillators; E-I 21–22 reference/shunt regulator; E-I 26 output stages; E-II 11–12 DC-DC; E-II 4 ADC/DAC |

Open issues:
- [x] Adopt ADI labs as the base for the revised modules (needs ADALM2000 boards + kits)? → **Decided:** adopt ADI circuits adapted to bench instruments (no ADALM2000 boards), combined with Fiore.
- [x] Who translates/adapts, keeping ADI attribution? → **Decided:** RVD and RZD.

### 2H-b. Lab material for standard bench equipment (scope, function generator, DMM, dual supply)

| Option | Cost / licence | Content | Fit |
|---|---|---|---|
| **Fiore, *Laboratory Manual for Semiconductor Devices*** (v1.4.12, Oct 2024; also on LibreTexts) | free, CC BY-NC-SA | 28 exercises: diodes, rectifiers, clippers/clampers, Zener, BJT/FET bias, small-signal amplifiers, class A/B; station = dual supply, dual-trace scope, function generator, DMM | best base for Praktikum Elektronika; weak on MOS IC blocks (current mirror, diff pair) and Bode measurement |
| **Fiore, *Laboratory Manual for Op-Amps & Linear ICs* 3e** | free, CC BY-NC-SA | 22 exercises: op-amp limits, filters, oscillators, regulators, ADC/DAC | lab support for Elektronika 2 topics |
| **MIT OCW 6.101 Introductory Analog Electronics Lab** | free, CC BY-NC-SA (OCW) | design-build-debug labs, handouts (feedback, high-frequency cutoff), final project; 2007 | project-style ideas for the final project and E2 team CLO |
| **TI Analog System Lab Kit PRO manual** | manual free; needs ASLK PRO board + bench scope/FG | 14 experiments: op-amp systems, comparators/multivibrators, filters, PLL, LDO, DC-DC | Elektronika 2 system-level labs; English only, thin theory |
| **Keysight oscilloscope lab guide + fundamentals slides** | free download | scope skills (trigger, probing, bandwidth); training signals on Keysight InfiniiVision; Bode training kit with 1000X-G models | "Module 0" instrument skills; full use needs Keysight scopes |
| **Gaudet & Smith, *Laboratory Explorations*** (Sedra companion) | commercial | labs mapped to Sedra chapters | if Sedra 8e is the main text |
| **Hayes & Horowitz, *Learning the Art of Electronics*** | commercial | lab-centred course book | design intuition, instructor reference |

Note: ADI activities (2H) are breadboard circuits; they can be run with bench instruments by replacing the Scopy steps with scope/FG/DMM steps. So the IC-block labs (current mirror, diff pair, CD4007) can come from ADI and the device/amplifier labs from Fiore.

Proposed mix for Modul Praktikum Elektronika: Module 0 = Keysight/Tek scope guide (or own); modules 1–6 adapted from Fiore (diodes → BJT/MOSFET amplifiers); modules 7–9 adapted from ADI E-I 16, 17, 24 + E-II 15 (Bode, current mirror, diff pair, CMOS); final project per MIT 6.101 style. All adaptations keep author attribution (CC BY-NC-SA / ADI terms).

---

## 5. New curriculum — decided outline (from 17 Dec 2026)

The revised file `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx` represents the **old curriculum** (baseline). This section is the **new** curriculum as decided; it supersedes sections 2, 2B and 2E where they differ. Next step: move it into the clean plan (Indonesian) and build the new RPS files.

### 5A. Decisions in force
| Topic | Decision |
|---|---|
| Elektronika 1 content | Old topics kept; **frequency response added (2 weeks)**. Multistage weeks 12–13 merged into one week; op-amp applications (old week 15) move to Elektronika 2. No current mirror/active load in lecture. |
| Transistor order | BJT first |
| CMOS inverter | Praktikum module only |
| Semiconductor physics | Week 1 of Elektronika 1 |
| Design | E1 design tasks (paper + LTspice, CLO-4 at C4) + Praktikum hardware project |
| Bloom levels | Book levels C3–C4 / A2 / P2; C5 only as [beyond 2024] notes |
| Elektronika 2 content | Drop repeated cascode/differential; add op-amp non-idealities and comparators/Schmitt trigger; take in integrator, differentiator, instrumentation amp, NIC/GIC, ADC/DAC |
| E2 teamwork (PLO-10) | Small 2-week team assignment (filter or oscillator design, LTspice, presentation) |
| Lecture weights (E1, E2) | Kuis 20 / Tugas 25 (incl. 10% team) / UTS 25 / UAS 30 |
| Praktikum base | Fiore lab manuals + ADI activities, adapted to bench instruments (scope, function generator, DMM, supply) |
| Praktikum PLO-12 | BOM/cost CLO in the final project |
| Tools | LTspice (main), KiCad (PCB), Python/Octave, Falstad CircuitJS; propose RL lab → LTspice. No ADALM2000 boards, no open-source PDK module for now. No Bode lab module for now. |
| Owners | RZD: prodi items (book PLO-mapping conflict, outdated "Elektronika A 4 SKS" syllabus, semiconductor focus in profile/FGD, RL lab simulator, book reference list). RVD + RZD: adapt Fiore/ADI lab material, check library copies of Sedra 8e / Razavi. |

### 5B. Elektronika 1 (ABK2FAB3, 3 SKS, sem 4) — CLOs

| CLO | PLO | Level | CPMK |
|---|---|---|---|
| CLO-1 | PLO-3 | C3–C4 | Menerapkan model bahan semikonduktor dan dioda serta menganalisis rangkaian aplikasi dioda. |
| CLO-2 | PLO-3 | C4 | Menganalisis prategangan DC, model sinyal kecil, penguat satu tingkat BJT/FET, serta penguat bertingkat dan diferensial. |
| CLO-3 | PLO-3 | C4 | Menganalisis tanggapan frekuensi penguat satu transistor dan rangkaian dasar op-amp ideal. |
| CLO-4 | PLO-7 | C4 | Menentukan nilai komponen penguat transistor atau op-amp agar memenuhi spesifikasi dan memverifikasinya dengan simulasi LTspice. |
| CLO-5 | PLO-10 | A2 | Bekerja sama dalam tim untuk menyelesaikan dan mempresentasikan tugas perancangan. |

### 5C. Elektronika 1 — weekly plan

| Wk | Topic | CLO | Assessment |
|---|---|---|---|
| 1 | Bahan semikonduktor (pita energi, pembawa muatan, doping, drift/difusi) | 1 | Tugas 1 |
| 2 | Sambungan PN dan karakteristik dioda | 1 | Tugas 2 |
| 3 | Aplikasi dioda I: penyearah, clipper, clamper, pelipat tegangan | 1 | Tugas 3 |
| 4 | Aplikasi dioda II: Zener/TVS, LED, fotodioda, logika dioda | 1 | Kuis 1 |
| 5 | BJT: struktur dan daerah kerja | 2 | Tugas 4 |
| 6 | BJT: prategangan DC dan model sinyal kecil | 2 | Tugas 5 |
| 7 | Penguat CE/CB/CC; penentuan nilai komponen penguat BJT | 2, 4 | Kuis 2, Tugas desain 1 (LTspice) |
| 8 | UTS | | UTS |
| 9 | MOSFET: struktur, daerah kerja, prategangan DC | 2 | Tugas 6 |
| 10 | FET: model sinyal kecil, penguat CS/CG/CD | 2 | Tugas 7 |
| 11 | Penguat FET; penentuan nilai komponen penguat MOSFET | 2, 4 | Tugas desain 2 (LTspice) |
| 12 | Penguat bertingkat (cascade, cascode) dan diferensial (single/double-ended) — one week | 2 | Tugas 8 |
| 13 | Tanggapan frekuensi I: kapasitor kopling/bypass, frekuensi sudut rendah, diagram Bode (review RL2) | 3 | Tugas 9 |
| 14 | Tanggapan frekuensi II: model frekuensi tinggi, efek Miller, lebar pita CE/CS | 3 | Kuis 3 |
| 15 | Op-amp ideal: inverting, non-inverting, adder, subtractor; tugas kelompok perancangan op-amp | 3, 4, 5 | Tugas kelompok |
| 16 | UAS | | UAS |

Weights: Kuis 20 / Tugas 25 (individual 15 incl. design tasks + team 10) / UTS 25 / UAS 30. Prerequisites: RL1 and RL2; co-requisite Praktikum Elektronika. References: Sedra et al. 8e (main); Razavi 2e, Neamen 4e, Boylestad 11e, Herdiana (BRIN 2025).

### 5D. Elektronika 2 (ABK3AAB3, 3 SKS, sem 5) — CLOs and weekly outline

| CLO | PLO | Level | CPMK |
|---|---|---|---|
| CLO-1 | PLO-3 | C4 | Menganalisis pengaruh keterbatasan op-amp nyata (offset, arus bias, GBW, slew rate, CMRR) dan memilih op-amp dari datasheet sesuai spesifikasi. |
| CLO-2 | PLO-3 | C4 | Menganalisis penguat umpan balik negatif dan menilai kestabilannya menggunakan loop gain serta margin fasa/penguatan. |
| CLO-3 | PLO-7 | C4 | Menganalisis dan menentukan parameter rangkaian aplikasi op-amp, komparator/Schmitt trigger, osilator, dan filter aktif sesuai spesifikasi, diverifikasi dengan simulasi. |
| CLO-4 | PLO-3 | C4 | Menganalisis regulator linear/switching, tahap daya kelas A/B/AB/D, saklar transistor, serta ADC/DAC, termasuk pertimbangan efisiensi–biaya. |
| CLO-5 | PLO-10 | A2 | Bekerja sama dalam tim untuk merancang filter atau osilator dan mempresentasikannya. |

| Wk | Topic | CLO |
|---|---|---|
| 1 | Review penguat; tanggapan frekuensi penguat bertingkat | 1 |
| 2 | Op-amp nyata I: offset, arus bias, CMRR | 1 |
| 3 | Op-amp nyata II: GBW, slew rate; memilih op-amp dari datasheet | 1 |
| 4 | Umpan balik: topologi dan karakteristik | 2 |
| 5 | Loop gain, kestabilan, kompensasi | 2 |
| 6 | Aplikasi op-amp: integrator, diferensiator, penguat instrumentasi | 3 |
| 7 | Komparator dan Schmitt trigger | 3 |
| 8 | UTS | |
| 9 | Osilator dasar (Barkhausen, Wien, phase-shift) | 3 |
| 10 | Osilator LC/kristal dan relaksasi (555); mulai tugas kelompok | 3, 5 |
| 11 | Filter aktif: analisis | 3 |
| 12 | Filter aktif: perancangan; NIC/GIC; presentasi tugas kelompok | 3, 5 |
| 13 | Regulator linear dan switching | 4 |
| 14 | Penguat daya kelas A, B, AB, D | 4 |
| 15 | Saklar BJT/FET (open-collector, totem-pole); ADC dan DAC | 4 |
| 16 | UAS | |

Weights: Kuis 20 / Tugas 25 (incl. 10 team) / UTS 25 / UAS 30. Prerequisite: Elektronika 1; recommended Sinyal dan Sistem Waktu Kontinu, Sistem Kendali.

### 5E. Praktikum Elektronika (ABK2GAB1, 1 SKS, sem 4) — CLOs and modules

| CLO | PLO | Level | CPMK |
|---|---|---|---|
| CLO-1 | PLO-5 | C4, P2 | Mengkarakterisasi dioda, BJT, MOSFET, dan rangkaian op-amp menggunakan instrumen laboratorium dan LTspice. |
| CLO-2 | PLO-5 | C4 | Membandingkan hasil perhitungan, simulasi, dan pengukuran serta menjelaskan perbedaannya dalam laporan teknis. |
| CLO-3 | PLO-7 | C4, P2 | Merealisasikan penguat bertingkat pada PCB (KiCad) mengikuti rancangan dan spesifikasi. |
| CLO-4 | PLO-10 | A2 | Bekerja sama dalam tim pada proyek akhir serta mempresentasikannya. |
| CLO-5 | PLO-12 | C4 | Memilih komponen proyek akhir dengan target biaya dan menjustifikasi daftar komponen (BOM). |

| Module | Content | Source (adapted, with attribution) |
|---|---|---|
| 0 | Keterampilan instrumen: osiloskop, generator fungsi, DMM, catu daya | Keysight lab guide / own |
| 1 | Karakteristik dioda, penyearah dan filter | Fiore |
| 2 | Clipper dan clamper | Fiore |
| 3 | Karakteristik BJT | Fiore; ADI E-I 15 |
| 4 | BJT sebagai saklar | Fiore |
| 5 | Penguat CE/CB/CC: penguatan, Rin, Rout | Fiore |
| 6 | Karakteristik MOSFET | ADI E-I 14–15 |
| 7 | MOSFET sebagai saklar dan penguat | Fiore |
| 8 | Inverter CMOS (CD4007) | ADI E-II 15 |
| 9 | Op-amp dasar | Fiore (op-amp manual) |
| 10 | Penguat bertingkat dan pasangan diferensial | ADI E-I 24 |
| 11–12 | Proyek akhir: penguat bertingkat, LTspice → PCB KiCad, BOM dengan target biaya, demo | own |

### 5F. Still open (not decisions — follow-ups)
- [ ] RZD: raise prodi items (see 5A Owners).
- [ ] RVD + RZD: adapt Fiore/ADI modules; library check.
- [ ] Old-curriculum fixes still pending for the Elektronika 2 and Praktikum RPS files (section 1A), if those baselines are needed.
- [ ] Write the clean plan (Indonesian) and the new RPS files from section 5. → Elektronika 1 done (17 Dec 2026); Elektronika 2 and Praktikum to follow.
- [ ] **Week-1 material (23 Dec 2026):** new deck `slides/W1-BahanSemikonduktor-v2027.pptx` replaces `old_slides/W1-BahanSemikonduktor v2026.pptx`. It adds nᵢ(T), mass-action law, drift/σ, diffusion, Einstein relation and two worked examples, and fixes old errors (Elektrik definition, glass ρ, W=QV, Eg values, n/p band diagrams, 'holes unchanged', fixed ions). **Decide:** Tugas 1 changes from 'ringkasan tipe-n/tipe-p' (C2) to 4 numerical problems (C3) as in the deck → if accepted, update `kurikulum_elektronika_te.md` §1.6–1.7 and the RPS (Tugas 1 rows).

---

## 3. Benchmark notes (public sources)

- ITB EL2005 Elektronika I (3 SKS): materials, diodes, thyristor, BJT, MOS, frequency response, MOS logic families, CMOS logic design, output stage/power amplifier. CPMK at C3–C6. https://akademik.itb.ac.id/en/program/S1/study-program/132/53262
- ITB EL2205 Praktikum Elektronika I (1 SKS): diodes, BJT I-V + amplifier analysis + design, MOSFET, power amplifier, MOS inverter; CPMK C4–C5 with SPICE + measurement. https://akademik.itb.ac.id/en/program/S1/study-program/132/53263
- ITS EE234406 Rangkaian Analog (3 SKS, sem 4): op-amp amplifiers, comparators (with/without hysteresis), Wien/Hartley/Colpitts oscillators, integrator/differentiator, Butterworth filters. https://www.its.ac.id/telektro/EE234406
- NUS EE2021 Devices and Circuits: semiconductor physics, diodes, BJT, MOSFET, single/multistage amplifiers, CMOS inverters, current sources/sinks; lab EE2031. EE3407 Analog Electronics: filters, feedback amplifiers, oscillators, instrumentation amps, power supplies, power amps. https://www.ece.nus.edu.sg/education/undergraduate/ee/modules.html (stored copy, partly read)
- NTU EE2002 Analog Electronics: diodes, BJT, MOSFET, small-signal, differential + multistage, frequency response, op-amps. (Older Nanyang bulletin; newer code EE2101.)

### 3A. Basic vs. advanced split, with credits and hours

Hours per semester: Indonesia 1 SKS = 45 h/semester (Permendikbudristek 53/2023). NUS = sum of weekly workload (lecture-tutorial-lab-project-prep) × 13 weeks. NTU = contact hours only (lecture + tutorial) × 13 weeks; total workload not published in the source. 13-week teaching semester assumed for NUS/NTU.

| University | Basic course | Credits | Hours/sem | Advanced course | Credits | Hours/sem |
|---|---|---|---|---|---|---|
| **Tel-U (current)** | Elektronika 1 + Praktikum Elektronika | 3 SKS + 1 SKS | 135 + 45 = 180 | Elektronika 2 | 3 SKS (P=0) | 135 |
| ITB | EL2005 Elektronika I + EL2205 Praktikum Elektronika I | 3 SKS + 1 SKS | 135 + 45 = 180 | (not checked) | – | – |
| ITS | EE234306 Rangkaian Elektronika (sem 3) | 3 SKS | 135 | EE234406 Rangkaian Analog (sem 4) | 3 SKS | 135 |
| NUS | EE2021 Devices and Circuits + EE2031 Circuit and Systems Design Lab | 4 MC + 3 MC | ~130 + ~98 = ~228 (contact: 4 h/wk + 1.5 h lab/wk) | EE3407 Analog Electronics | 4 MC | ~130 (contact: 3.5 h/wk incl. 0.5 h lab) |
| NTU | EE2002 Analog Electronics | 3 AU | ~39 contact (2 h lecture + 1 h tutorial/wk) | EE3003 Integrated Electronics | 3 AU | ~39 contact (2 + 1/wk) |

Notes:
- Tel-U Elektronika 1 header says T=4, P=1, but the code suffix says 3 SKS; table uses 3 SKS (open issue in 1A).
- Tel-U basic course + lab = ITB's hours exactly; NUS gives more total hours to the basic level, mostly through a separate design lab.
- NTU data from the 2008/09 bulletin; current course code EE2101 not verified.

Topic split (common pattern across benchmarks):
- Basic: semiconductor/pn junction; diodes + applications; BJT and MOSFET bias, small-signal, single-stage configurations; current sources/mirrors (NUS); single-stage frequency response (ITB, NTU); CMOS inverter (ITB, NUS).
- Advanced: differential/multistage + their frequency response; real op-amp, comparators, Schmitt trigger; feedback, stability, compensation; oscillators; active filters; power stages, regulators, power supplies; data converters, instrumentation amplifiers.
- Varies: differential/multistage (basic at NUS/NTU, advanced at ITS); ideal op-amp (basic at NTU, advanced at ITS); power amplifier/output stage (basic at ITB, advanced at NUS).

---

## 4. Decision log

| Date | Decision | Moved to plan? |
|---|---|---|
| 2026-12-17 | Review started; this file created | — |
| 2026-12-17 | Read Buku Kurikulum 2024: course codes/SKS/semesters, course→PLO mapping and ES-06 minimum material are fixed constraints (section 0) | — |
| 2026-12-17 | Added PEO alignment (2C) and semiconductor-push recommendation (2D); no decision yet | — |
| 2026-12-17 | Consolidated CLO set v2 written (2E), within book levels; awaiting decisions | — |
| 2026-12-17 | **Elektronika 1 RPS revision (fix-only)**: scope = fix document errors, keep current topics/weeks; base = Draft 1 (5 CLOs); BJT before MOSFET; 35% design/implementation moved to Praktikum; CLO-4 at C4; weights Kuis 15 / Tugas 20 (incl. 10% team task) / UTS 30 / UAS 35; semester label 4 / Genap 2026/2027; main text Sedra et al. 8th ed. → file `RPS_ELEKTRONIKA_1_ABK2FAB3_rev2026.xlsx` | RPS file (not yet the clean plan) |
| 2026-12-17 | Elektronika 1 RPS follow-up: rubric levels as score ranges ≤40/41–50/51–65/66–80/81–100; Peta Capaian and Silabus MK sheets filled and unhidden; week 15 trimmed to integrator, differentiator, instrumentation amp (NIC, GIC, ADC, DAC → Elektronika 2) | RPS file |
| 2026-12-17 | **New curriculum decisions** (rounds 1–4 with RZD): see section 5. The rev2026 RPS is the old-curriculum baseline. | not yet (clean plan pending) |
| 2026-12-17 | Elektronika 1 (new curriculum) final: new-RPS start semester Genap 2026/2027; multistage weeks merged (wk 12), frequency response wk 13–14, ideal op-amp + team task wk 15; CLO weights 20/37/20/18/5 → moved to `kurikulum_elektronika_te.md` §1 and `RPS_ELEKTRONIKA_1_ABK2FAB3_baru.xlsx` | yes (§1) |
