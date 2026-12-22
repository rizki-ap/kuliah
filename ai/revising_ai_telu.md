# Revising Kecerdasan Buatan (ABK3FAB3): working notes

Working file for ideas, open issues and decisions. Anything not yet decided stays here.
Once decided, it moves into `Kurikulum_AI_TE.md` (the clean plan, in Indonesian) and is recorded in the decision log below.

Inputs reviewed: `chatgpt_review_261214.txt`, `qwen_review_261214.txt` (both 14 Dec 2026).

## Open issues

### Needs a decision

| # | Issue | Options / proposal | Source |
|---|---|---|---|
| 1 | **CLO-3 (PLO-10) weight is now only 6%.** After moving the technical rubric dimensions to CLO-1, teamwork carries little weight. | (a) Accept 6%. (b) Raise the teamwork dimension in R1, e.g. 6 → 10 points, taking from implementation or business. (c) Add a separate small teamwork component, e.g. a mid-project team check. | Qwen #2, follow-up |
| 2 | **Individual accountability in the joint project.** | Individual questioning at the demo (gate or score), contribution log (already in R1), short individual reflection on AI design decisions. Decide which ones and how they score. | ChatGPT §4 |
| 3 | **Edge AI toolchain and hardware.** A bare ESP32 DevKit has no microphone or IMU. | Toolchain: TFLite Micro / LiteRT for Microcontrollers, ESP-DL, or Edge Impulse. Hardware: ESP32-S3 board with on-board sensors, or DevKit + I2S mic / IMU modules. Fallback dataset needed. Bench-test end to end before the semester. Coordinate with Sistem Tertanam. | Qwen #5 |
| 4 | **Grading load and kit provisioning.** ~9 classes × 45 students × 9 labs ≈ 3,600 reports. | Auto-check code outputs in Colab (asserts/unit tests); grade only the analysis manually. Decide kit ownership (lab loan vs. student purchase). | Qwen #7 |
| 5 | **Quiz 1 in week 1.** | Make it an ungraded diagnostic and spread its 3% over quizzes 2–4. | Qwen minor |
| 6 | **Expert systems** no longer get their own meeting. | Keep folded into the fuzzy meeting, or swap with RL (pertemuan 12). | Earlier discussion |
| 7 | **Research-based case studies** (acoustic, FPGA acceleration). | Use as advanced examples only, not compulsory content. | ChatGPT §7 |
| 18 | **Pertemuan 1 is now heavy**: what/why AI, benefits (humanity, Indonesia, engineering, EE, three tracks), search vs. optimization vs. learning, AI scorecard, learning-AI-to-learn reflection. | (a) Pre-reading + short video before class, lecture covers only discussion. (b) Move the Indonesia policy part to pertemuan 14 (already covers 2016–2026 timeline). (c) Keep as is. | User request 15 Dec |
| 20 | **Time budget for the seven threads.** Without one, threads crowd out technical content. | Proposal: ~10–15 min of each 150-min meeting in total (metrics + track examples ~5–8, reflection ~3, enrichment ~2–4, optional). | Claude critique #1 |
| 21 | **Power System & Smart Grid as a fourth track.** The 2024 curriculum has four technical elective blocks; T1 and 9.1 cover only kendali, sistem tertanam, elektronika. | Add power (load forecasting, smart meters, grid maintenance) as a fourth example column, or rotate tracks per meeting to keep the load manageable. | Claude critique #6 |
| 22 | **Define "regional" and back T7 with evidence.** 9.1 examples are informed guesses. | Decide Indonesia vs. ASEAN; gather evidence from PT Logicom, alumni, or a short industry survey. | Claude critique #7 |
| 23 | **Owner for yearly updates of Lampiran B and the Indonesia policy content (T5).** | Assign one lecturer; review each semester start. Keep the timeline tied to EE impact, not news. | Claude critique #8 |
| 24 | **Terms: assessment (T4).** Language convention decided 2026-12-17 (see decision log); still open: apply it to Kurikulum_AI_TE.md and the other decks. | Quizzes test choosing the right term/metric for a situation, not definitions. | Claude critique #9 |
| 25 | **Assessment tiers for the threads.** | Core and assessed: T3, T4, T6 (+ "when not to use AI"). Context, lightly assessed (quiz 1, pertemuan 14): T1, T5, T7. Ungraded: T2. Decide how this shows in quiz/UTS blueprints. | Claude critique #10 |
| 26 | **Where does generative AI go in the RPS?** Deck `new_slides/GenAI_Autoencoder_VAE_GAN_Diffusion.pptx` (47 slides, ±150 min) exists but no pertemuan is assigned. | Options: (a) autoencoder for anomaly detection into P9, the rest as opener of P13 (LLM); (b) its own pertemuan, dropping or merging another topic; (c) enrichment only. Also decide maths depth (GAN minimax, VAE KL formulas) and whether a full-English version is needed. | User request 2026-12-22 |
| 19 | **9.1 examples need lecturer review**: each "Contoh sistem TE" cell should become a concrete case (dataset, device, company/sector in Indonesia) the team can actually show. | Assign one lecturer per track (kendali, sistem tertanam, elektronika) to verify/replace examples. | User request 15 Dec |

### Agreed in principle, edit still to do in `Kurikulum_AI_TE.md`

| # | Edit | Source |
|---|---|---|
| 8 | Add an Understand / Implement / Apply depth table per topic (search, Bayes, RL, LLM = understand; fuzzy, PSO/GA, classical ML, ANN = implement; sensor ML, anomaly detection, Edge AI = apply). | ChatGPT Issue 1 |
| 9 | Restructure pertemuan 6: learning problem first (data → model → loss → optimization), task types, classification vs. regression, training vs. inference; then gradient descent. Add a leakage/evaluation criterion to R2 for ML labs. (Bias–variance, leakage and metrics already placed, see log.) | ChatGPT Issue 2 |
| 10 | Scale RL to a demonstration (Q-learning on a simple simulation); lower the Sub-CLO-12 indicator. | ChatGPT Issue 3 |
| 11 | Teach search vs. optimization vs. learning in pertemuan 1 and revisit at each family. | ChatGPT Issue 4 |
| 12 | Break down the 135 hours per week (tatap muka, terstruktur, mandiri). | Qwen #7 |
| 13 | Remove ACO from the competency map box (5.4); add rule-based reasoning to the Sub-CLO-3 indicator. | ChatGPT Issue 4, Qwen minor |

### Repository housekeeping

| # | Task | Source |
|---|---|---|
| 14 | Mark `fundamental_ai_ee_course_ideas.md` as superseded (it uses C1–C6 for competencies; the plan uses C1–C6 for Bloom). | Qwen #6 |
| 15 | Write a real `readme.md`: purpose of each file, which is current, status. | Both |
| 16 | Remove full commercial textbooks from `books/` (one is a libgen copy); replace with `books/readme.md` listing references and legal access (Tel-U library, publisher, author sites). | ChatGPT §6 (Qwen's "add Géron PDF" rejected) |
| 17 | Materials checklist. Existing `old_slides/` cover search, fuzzy, GA/PSO, ANN, CNN, RL, KNN, Naive Bayes, logistic regression, decision trees (most from 2017–2023, need refresh). Missing: ML workflow, time series and anomaly detection, Edge AI, LLM as engineering tool, responsible AI, plus all Colab notebooks and datasets. | Qwen (count corrected) |

## Decision log

| Date | Decision |
|---|---|
| 2026-12-15 | Treat Kurikulum 2024 and RPS v0 as the old curriculum being revised. Keep: prodi PLOs, Telkom RPS template, SN-Dikti, semester 5 / 3 SKS. |
| 2026-12-15 | Semester 5 (ganjil) confirmed. |
| 2026-12-15 | Official PLO mapping kept: PLO-03, 07, 10, 12, one CLO each. PLO-05 and C3–C5 level go to Bagian 15 (beyond-2024 proposals). |
| 2026-12-15 | Final project = semester-5 joint project (tugas besar gabungan) with Sistem Tertanam, Sistem IoT, Praktikum SDOI; includes business opportunity (PLO-12). |
| 2026-12-15 | ANN taught as the basic ML model, before the UTS (optimization → gradient descent → backpropagation). |
| 2026-12-15 | ML/DL: this course teaches the hands-on workflow; algorithm depth stays in electives ABK4ABB3 / ABK4BBB3. |
| 2026-12-15 | Modernized outline adopted (classical AI compressed to one meeting each; added time series/anomaly, Edge AI on ESP32, RL basics, LLM as tool, responsible AI). |
| 2026-12-15 | Review fixes applied: Sub-CLO weights now derived from assessments (with breakdown table in 10.3); R1 technical dimensions mapped to CLO-1, new "Data dan model" dimension, implementation raised to 7 points; R4 peer score feeds the R1 teamwork dimension instead of multiplying the project score. New CLO weights 49 / 37 / 6 / 8 (CLO-3 weight still open, issue 1). |
| 2026-12-15 | Evaluation concepts placed: bias–variance (intuitive) + MAE/RMSE/R² in pertemuan 6; confusion matrix, accuracy, precision, recall, F1 in pertemuan 7 (before UTS); macro-F1, baseline, class imbalance in 8; precision–recall threshold and false alarms in 9. Formal bias–variance decomposition stays in the ML elective. |
| 2026-12-15 | Seven course threads adopted (Bagian 5.9): T1 what/why AI (humanity, Indonesia, engineering, EE, tracks kendali/tertanam/elektronika); T2 learning AI to sharpen our own thinking; T3 AI scorecard (general + domain metrics); T4 key terms and when to use them (Lampiran A, incl. three meanings of "bias"); T5 AI 2016–2026 and EE products (Lampiran B, pertemuan 14); T6 metrics + EE examples per meeting (Bagian 9.1); T7 focus on current regional implementation, future AI as unassessed enrichment. |
| 2026-12-15 | Critique of the seven threads accepted. Applied now: "good AI" defined as fit for purpose (meets system requirements, beats a simple baseline); scorecard starts with "do we need AI?" and is required in the project report (R1); R1 formulation now requires showing a non-AI solution or baseline is not enough; T1 shows costs and risks next to benefits; T2 reframed as ungraded metacognition, explicitly a metaphor. Remaining critique points are open issues 20–25. |
| 2026-12-17 | Term language (issue 24, from student feedback): AI terms stay in English (decision tree, node, leaf, feature, class, threshold, residual, majority vote, …); explanations in Indonesian. Applied first to P08 deck (now `P08_Decision_Tree_Random_Forest.pptx`, with a basic-terms slide). |
