# Fundamental Artificial Intelligence for Undergraduate Electrical Engineering

## 1. Purpose and course philosophy

A Fundamental Artificial Intelligence (AI) course for undergraduate
Electrical Engineering (EE) students should cover AI as a broad
discipline. It should not treat AI as the same thing as Machine Learning
(ML) or Deep Learning (DL).

The course should help students:

- Understand the major AI paradigms and the ideas behind them.
- Formulate engineering problems in ways that AI methods can address.
- Select suitable techniques for search, reasoning, optimization, and learning.
- Implement basic AI algorithms using programming tools.
- Evaluate AI solutions and recognize their limitations, reliability, and
  ethical implications.
- Connect AI methods to Electrical Engineering applications, including
  deployment on embedded hardware.

The emphasis is on **using AI as an engineering problem-solving tool**,
not on training students to become AI algorithm researchers. Depth is
preferred over breadth: it is better for students to master fewer topics
well than to hear the names of many.

### Prerequisites and coordination

The course assumes basic Python programming, probability and statistics,
and linear algebra. Before finalizing the RPS, check the program's other
courses (e.g., optimization, control systems, machine learning, embedded
systems) to avoid duplication and to adjust the share of ML content if
students already take a dedicated ML course.

## 2. The broader AI landscape

The course introduces several overlapping families of AI:

1. **Symbolic and knowledge-based AI**
   - State-space search and heuristic search
   - Knowledge representation
   - Rule-based reasoning and expert systems
   - Planning and constraint satisfaction
2. **Reasoning under uncertainty**
   - Probability and probabilistic reasoning
   - Bayesian reasoning and Bayesian networks
   - Fuzzy sets and fuzzy inference
3. **Computational intelligence and intelligent optimization**
   - Genetic Algorithms (GA) and evolutionary algorithms
   - Particle Swarm Optimization (PSO)
   - Ant Colony Optimization (ACO)
   - Other metaheuristics, such as Differential Evolution and Simulated Annealing
4. **Machine Learning**
   - Supervised learning
   - Unsupervised learning
   - Reinforcement learning (overview level)
5. **Neural networks and modern AI**
   - Artificial Neural Networks (ANN)
   - Convolutional Neural Networks (CNN)
   - Generative AI and Large Language Models (LLMs), at an *applied* level:
     what they can and cannot do reliably, and how to use them responsibly
     in engineering work
6. **Edge AI / TinyML**
   - Running trained models on microcontrollers and embedded devices
   - Model size, latency, and power constraints

These categories overlap. GA and PSO are often classified as
computational intelligence or metaheuristic optimization rather than AI
in the narrowest sense, but they are established topics in the broader
AI curriculum. Conventional optimization methods such as linear and
quadratic programming are not automatically AI, although they provide
important foundations.

## 3. Relevance to Electrical Engineering

| AI approach | Example EE applications |
|---|---|
| Search algorithms (BFS, DFS, A\*) | Communication network routing, robot path planning, system configuration |
| Expert systems | Transformer fault diagnosis, equipment troubleshooting, protection-system support |
| Bayesian reasoning | Fault diagnosis, reliability analysis, sensor fusion |
| Fuzzy logic | Motor control, fuzzy PID, voltage regulation, energy management |
| Genetic algorithms | Circuit parameter optimization, antenna design, power-system optimization |
| Particle Swarm Optimization | PID tuning, filter design, economic dispatch |
| Ant Colony Optimization | Network routing, distribution-network planning |
| Machine learning | Predictive maintenance, signal classification, anomaly detection |
| Deep learning | Image, audio, and complex signal recognition |
| Reinforcement learning | Adaptive control, energy management |
| Edge AI / TinyML | Embedded monitoring, keyword spotting, on-device vibration analysis |
| Generative AI / LLMs | Code assistance, documentation, design exploration (with human verification) |

Relevant EE domains: power systems, electronics and circuit design,
telecommunications, signal processing, control systems, instrumentation,
embedded systems, and renewable energy systems.

A key engineering point to teach throughout: in safety-critical systems,
simpler and more explainable methods (fuzzy controllers, expert systems,
classical search) are often preferable to black-box learned models.

## 4. Course competencies

A six-competency framework is used for the official course document.
Detailed sub-competencies can be developed for the RPS and rubrics.

- **C1. AI Fundamentals and Intelligent Systems.** Understand fundamental
  AI concepts, paradigms, architectures, and intelligent agents.
- **C2. Intelligent Problem Solving and Search.** Formulate engineering
  problems and apply search, heuristic, planning, and
  constraint-satisfaction algorithms.
- **C3. Knowledge Representation and Reasoning.** Represent knowledge and
  apply rule-based, expert-system, probabilistic, and fuzzy reasoning.
- **C4. Intelligent Optimization.** Apply evolutionary and swarm-based
  algorithms to engineering optimization problems.
- **C5. Learning-Based Intelligence.** Prepare data and implement
  fundamental machine learning, neural networks, and introductory deep
  learning, including deployment on embedded hardware.
- **C6. AI Engineering Application and Evaluation.** Select, implement,
  and evaluate appropriate AI techniques for EE problems, considering
  performance, reliability, limitations, and ethical implications.

**Five-competency alternative** (if a shorter list is required): merge C2
and C3 into *Intelligent Reasoning and Problem Solving*, giving: AI
Fundamentals; Intelligent Reasoning and Problem Solving; Intelligent
Optimization; Learning-Based Intelligence; AI Engineering Application.

## 5. Benchmarking against leading universities

Introductory AI offerings at MIT, Stanford, and UC Berkeley commonly
emphasize problem solving and search, knowledge representation and
reasoning, decision-making under uncertainty, and learning.

Coverage differs by course and year. MIT's historical 6.034 syllabus
included Genetic Algorithms, while Stanford CS221 and Berkeley CS188
emphasize search, reasoning, decision-making, and learning. Fuzzy logic
and PSO are not necessarily core topics in these general computer
science AI courses.

The main lesson is to organize the course around **capabilities of
intelligent systems**, not a list of popular algorithms. For an EE
program, the course adds explicit engineering context (fuzzy control,
fault-diagnosis expert systems, optimization for network and power
design, ML for signals and instrumentation, and embedded AI), which
makes it an EE-oriented AI foundation rather than a copy of a CS course.

## 6. Proposed 14-week syllabus for a 3-credit course

Assumption: a 16-week semester with 14 teaching meetings, plus a midterm
exam week (after Week 7) and a final exam week used for final project
presentations. Adjust contact hours and independent study to local
credit-hour rules in the RPS.

| Week | Main topic | Key contents | Practical / lab activity |
|---|---|---|---|
| 1 | Introduction to AI | AI history and definitions, AI paradigms, intelligent agents, AI vs. ML vs. DL, AI in EE | Identify and classify AI applications in EE |
| 2 | Problem Formulation and Uninformed Search | State-space representation, search trees, BFS, DFS, uniform-cost search | Implement BFS/DFS in Python |
| 3 | Heuristic Search and Constraint Satisfaction | Heuristics, Greedy Best-First, A\*, admissibility, CSP basics | A\* for network routing or path planning |
| 4 | Knowledge Representation and Expert Systems | Knowledge bases, IF–THEN rules, inference engines, forward and backward chaining | Simple electrical fault-diagnosis expert system |
| 5 | Probabilistic Reasoning | Probability review, Bayes' rule, Bayesian networks, inference | Bayesian network for equipment fault diagnosis |
| 6 | Fuzzy Logic and Fuzzy Control | Fuzzy sets, membership functions, fuzzy rules, Mamdani inference, defuzzification | Fuzzy temperature or motor controller |
| 7 | Intelligent Optimization and Genetic Algorithms | Objective/fitness functions, constraints, local vs. global optima; GA representation, selection, crossover, mutation | Circuit parameter optimization using GA |
| — | **Midterm exam week** | Covers Weeks 1–7 | — |
| 8 | Swarm Intelligence | PSO velocity/position updates, personal/global best; ACO principles | PID tuning using PSO |
| 9 | Machine Learning Fundamentals | ML paradigms, data preparation, features, train/validation/test split, overfitting, evaluation metrics | Data preprocessing in Python; **project proposal** |
| 10 | Supervised Learning | Linear and logistic regression, KNN, decision trees | Electrical load prediction or fault classification |
| 11 | Unsupervised Learning | Clustering, K-Means, PCA, anomaly detection | Cluster/detect anomalies in sensor measurements |
| 12 | Artificial Neural Networks | Neurons, activation functions, forward propagation, backpropagation, training | Basic ANN in TensorFlow or PyTorch; **project progress check** |
| 13 | CNNs and Edge AI | Convolution, CNN architecture; model compression and deployment on microcontrollers (TinyML) | Deploy a small classifier (e.g., keyword spotting or vibration) to an MCU |
| 14 | Generative AI and Modern AI | How LLMs work at a conceptual level, strengths and failure modes (hallucination), verifying AI-generated code; reinforcement learning overview | Use an LLM to assist a coding task and critically verify its output |
| — | **Final exam week** | Final project presentations and demonstrations | — |

### Weekly mapping to competencies

| Week | Primary competency |
|---|---|
| 1 | C1 |
| 2–3 | C2 |
| 4–6 | C3 |
| 7–8 | C4 |
| 9–13 | C5 |
| 14 | C1, C5, C6 |
| Final project | C6 |

Weekly topics can contribute to more than one competency; the table
shows the primary emphasis. C6 (evaluation, limitations, and ethics) is
also built into every lab report and the final project rubric rather
than taught as a single lecture.

## 7. Assessment strategy

| Assessment | Weight | Main purpose |
|---|---|---|
| Quizzes | 15% | Check understanding of concepts and algorithms |
| Programming labs and assignments | 30% | Implement and evaluate search, expert systems, Bayesian/fuzzy reasoning, GA, PSO, ML, and ANN |
| Midterm examination | 20% | Classical AI, reasoning, and optimization (Weeks 1–7) |
| Final engineering project | 35% | Apply AI to an EE problem end to end |
| **Total** | **100%** | |

Labs and assignments are combined into one component to avoid
duplicated work and grading.

**Three-level learning model** (labelled L1–L3 to avoid confusion with
competencies C1–C6):

- **L1 — Understand:** Explain concepts and principles.
- **L2 — Implement:** Implement algorithms using Python or suitable tools.
- **L3 — Apply:** Select and apply appropriate AI techniques to an EE problem.

### Final project rubric (suggested)

| Criterion | Weight |
|---|---|
| Problem formulation and justification of the chosen AI approach (including why a simpler method is or is not sufficient) | 20% |
| Data or problem representation | 15% |
| Working implementation | 25% |
| Evaluation of results with appropriate metrics | 20% |
| Limitations, failure modes, and ethical/safety considerations | 10% |
| Presentation and documentation | 10% |

Project milestones: proposal (Week 9), progress check (Week 12), final
presentation (final exam week).

## 8. Suggested final project areas

Students work on an application connected to their EE discipline.

**Power engineering**
- Electrical load forecasting using ML
- Electrical fault diagnosis using expert systems or Bayesian networks
- Economic dispatch using GA or PSO

**Electronics**
- Electronic component fault classification
- Circuit parameter optimization using GA
- Fuzzy temperature controller

**Telecommunications and signal processing**
- Digital modulation classification
- Audio signal classification
- Network routing using A\* or ACO

**Control and embedded systems**
- PID tuning using PSO
- Intelligent motor control
- On-device sensor anomaly detection (Edge AI)
- Keyword spotting or vibration classification on a microcontroller (TinyML)

## 9. Teaching emphasis

| Area | Weeks | Approximate share |
|---|---|---|
| Foundations, search, and reasoning (incl. Bayesian and fuzzy) | 6 | 43% |
| Intelligent optimization (GA, PSO, ACO) | 2 | 14% |
| Machine learning, neural networks, and Edge AI | 5 | 36% |
| Generative AI and modern AI | 1 | 7% |
| **Total** | **14** | **100%** |

Engineering application and evaluation are not given separate weeks;
they are integrated into every lab and carried by the final project.
This is a planning allocation, not a mandated standard.

Curriculum priorities:

1. **Retain classical AI.** Search, expert systems, Bayesian reasoning,
   and fuzzy logic each get dedicated teaching time.
2. **Keep optimization practical.** GA and PSO labs are tied to real EE
   optimization problems.
3. **Keep ML practical and deployable.** Every student should finish able
   to build, evaluate, and deploy at least one working learning-based
   model, ideally on embedded hardware.
4. **Teach generative AI critically.** Students should be able to use
   LLMs productively while verifying their outputs.

## 10. Textbooks and references

1. Stuart Russell and Peter Norvig, *Artificial Intelligence: A Modern
   Approach*. Main reference for search, reasoning, and learning.
2. Andries P. Engelbrecht, *Computational Intelligence: An Introduction*.
   Reference for genetic algorithms, swarm intelligence, and neural networks.
3. Timothy J. Ross, *Fuzzy Logic with Engineering Applications*.
   Reference for fuzzy sets and fuzzy control.
4. Aurélien Géron, *Hands-On Machine Learning*. Practical reference for
   Python-based ML and neural networks.
5. Christopher M. Bishop, *Pattern Recognition and Machine Learning*.
   Supplementary reference for ML theory.
6. Pete Warden and Daniel Situnayake, *TinyML*. Reference for deploying
   ML on microcontrollers.

## 11. Overall course learning outcome

> An Electrical Engineering graduate who can understand the fundamental
> paradigms of Artificial Intelligence, select appropriate intelligent
> techniques, implement and deploy basic AI algorithms, critically
> evaluate their results and limitations, and apply them to solve
> engineering problems.

The central design principle:

**Do not let Fundamental Artificial Intelligence become synonymous with
Machine Learning.** Students should understand the breadth of AI and be
able to choose an appropriate approach (search-based, knowledge-based,
probabilistic, fuzzy, evolutionary, swarm-based, or learning-based) for a
given Electrical Engineering problem, and to justify that choice.
