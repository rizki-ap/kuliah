# Embedded Systems Final Project Guideline

**Embedded Systems course · B.Sc. Electrical Engineering · Telkom University**
*Submission deadline: Monday, 11 January 2027, 08:30 WIB (UTC+7)*

---

## 1. Purpose

This project tests your ability to design and build a real embedded system that:
- solves one clearly defined problem,
- uses an RTOS with several cooperating tasks,
- meets a timing constraint that is **proven by measurement**, not just claimed.

The project assesses CLO-2 (designing and implementing firmware), CLO-3 (teamwork), and CLO-4 (business opportunity).

---

## 2. Teams

- A team has **at most 3 students**.
- One-person teams are allowed only in special cases, with the lecturer's approval (decided case by case). Request this before the proposal deadline.
- Every member must own a clear part of the work and be able to explain the **whole** system, not just their own part.
- Submit the team list and role allocation together with the proposal.

---

## 3. Mandatory specification

| No | Requirement | Definition | Evidence you must show |
|---|---|---|---|
| 1 | **Specific function** | The system solves one real problem, written as a problem statement | Problem statement, 3–5 functional requirements, and **at least 2 measurable performance requirements** (e.g. "response ≤ 50 ms", "accuracy ≥ 80%", "battery ≥ 8 hours") |
| 2 | **Real hardware** | Built on a microcontroller board; a breadboard is fine; no PCB needed | Photo of the circuit and a live demo |
| 3 | **Uses an RTOS** | FreeRTOS is recommended: built into the ESP32 Arduino core, the STM32FreeRTOS library for STM32, or FreeRTOS support in the Arduino-Pico core for RP2040. Other RTOSes (e.g. Zephyr) are allowed | Source code |
| 4 | **At least 3 tasks** | Each task has a distinct, meaningful role (not just an LED-blink or delay task) | **Task diagram**: name, role, priority, period (if periodic), stack size |
| 5 | **Inter-task communication** | At least one mechanism: queue, semaphore, mutex, event group, or task notification | Shown in the task diagram and the code |
| 6 | **At least 1 time-constrained task** | A periodic task with a stated period and deadline (e.g. a control loop every 10 ms), **or** a response to an event within a stated time limit (e.g. emergency button → motor stops within 20 ms) | **Measured results**: minimum, average, and maximum period or response time from at least 30 seconds of measurement (`micros()` log or logic-analyzer capture), compared with the deadline. Also explain what happens if the deadline is missed |
| 7 | **At least 1 sensor** | A component that measures a physical quantity (temperature, distance, light, motion, sound, image, encoder, etc.) | Demo and reading data |
| 8 | **At least 1 actuator** | A component that produces a physical action: motor, servo, relay, buzzer, pump, LED matrix panel, or display. **A single indicator LED and the Serial Monitor do not count** | Demo |

**Allowed boards:** STM32 (e.g. BlackPill), ESP32 (including XIAO ESP32-S3), RP2040 (e.g. Raspberry Pi Pico), or any other microcontroller board that **does not run Linux**. Linux boards such as Raspberry Pi 3/4/5, Orange Pi, or Jetson are **not allowed**, because this course is about firmware on an RTOS, not applications on a general-purpose operating system.

### Example of timing evidence

The code below measures the actual period of a periodic task. Another task prints the result, so the measurement does not disturb the task being measured.

```cpp
// Inside a periodic task (target period 10 ms)
volatile uint32_t periodMin = UINT32_MAX, periodMax = 0, lastUs = 0;

void controlTask(void *) {
  TickType_t lastWake = xTaskGetTickCount();
  for (;;) {
    vTaskDelayUntil(&lastWake, pdMS_TO_TICKS(10));
    uint32_t now = micros();
    if (lastUs != 0) {
      uint32_t p = now - lastUs;
      if (p < periodMin) periodMin = p;
      if (p > periodMax) periodMax = p;
    }
    lastUs = now;
    // ... task work: read sensor, compute, drive actuator ...
  }
}
// Another (low-priority) task prints periodMin and periodMax every few seconds.
```

---

## 4. Extra features (bonus, up to +10)

These features are **optional**. They earn a bonus only if they are integrated with the RTOS and do not disturb the time-constrained task.

| Feature | Condition for the bonus | Bonus |
|---|---|---|
| **On-device AI** | A model (e.g. from Edge Impulse) runs on the board as its own task; inference time is measured and reported | up to +5 |
| **IoT capability** | Network communication (Wi-Fi, BLE, MQTT, HTTP, etc.) runs in its own task and **does not block** the time-constrained task; show the evidence | up to +5 |

The main focus remains the embedded system and the RTOS. A polished extra feature that makes the main task miss its deadline will lower your grade.

---

## 5. Safety

- **Do not** connect any circuit to 220 V mains without the lecturer's permission and supervision.
- Li-ion/Li-Po batteries must use a proper charger and protection module; never leave them charging unattended.
- Motors and actuators must use a power supply separate from USB, with a common ground.

---

## 6. Milestones and deadlines

| Stage | Deadline | What to submit | Feedback |
|---|---|---|---|
| **1. Proposal** | **Thursday, 24 December 2026, 23:59** | One-page proposal (format in section 10) in `doc/`, plus your team's row in the Google Sheets table | Approved or revision requested by Monday, 28 December 2026 |
| **2. Progress check** | **Saturday, 2 January 2027**, online via Zoom (each team's slot confirmed in the class WhatsApp group) | Short Zoom demo: at least 2 tasks running on the hardware, plus the latest task diagram | Brief feedback from the lecturer |
| **3. Final submission** | **Monday, 11 January 2027, 08:30 WIB** | All deliverables in section 7 | — |
| **4. Demo, presentation, and Q&A** | **11–16 January 2027** (schedule per team to be announced) | Presentation + live demo of about 10 minutes, then Q&A | Final grade |

Ordering parts online can take several days, and there are Christmas and New Year holidays. **Order your components as soon as your proposal is approved.** The lecturer's motor and LED-panel kits are limited (2–3 sets) and are lent in turns.

**Late submission:** each late stage loses **5 points per day** from the project grade (out of 100). Submission time is taken from the last commit in the repository.

---

## 7. Deliverables

Submit all deliverables in **your team's GitHub repository**, following the example at <https://github.com/rizki-ap/embedded/>:

1. Create one GitHub repository for the team (public, or private with the lecturer invited).
2. Copy the content and folder structure of the example repository:
   - `README.md`: title, team name, members (name and student ID), YouTube video link, Wokwi link (optional, if you have a simulation).
   - `code/`: main program code and required libraries, with a `readme.md` explaining the contents.
   - `doc/`: report (.docx) and presentation slides.
   - `datasheet/`: datasheets of the board, sensors, and actuators used.
3. Fill in your project data in the Google Sheets table linked in the example repository's README, including your team repository link.

### 7.1 Presentation (PPT or PDF, about 10–12 slides)

Use the template `doc/Presentation_ProjectName.pptx` from the example repository and rename the file.

Must include:
1. Problem, target users, and requirements (functional and performance)
2. Hardware block diagram and component list
3. RTOS task diagram and inter-task communication
4. Time-constrained task: period or deadline and **its measured results**
5. Test results compared with the performance requirements
6. **Bill of materials (BOM) and cost**, plus a short business case: who would buy it, estimated price per unit
7. Division of work, problems faced, and future work

### 7.2 YouTube video (3–5 minutes, may be unlisted)

Must include:
- a short explanation of the problem and solution,
- **a live demo of every function** on the real hardware,
- timing evidence (log capture or logic analyzer),
- **every team member appearing** and explaining their part.

Do not use copyrighted music, because YouTube may block the video. Put the video link in `README.md` and on the first slide of the presentation.

### 7.3 Report (`doc/` folder)

Use the template `doc/Report_ProjectName.docx` from the example repository and rename the file, e.g. `Report_AutoWatering.docx`. The report (about 8–12 pages) covers: background and requirements, hardware design (block diagram, pin list), RTOS design (task diagram, reasons for priorities and periods), test results and timing measurements, BOM, division of work, and a list of sources (libraries, tutorials, AI tools).

### 7.4 Source code (`code/` folder)

- `code/readme.md` lists: the main program, libraries and their versions, the board and Arduino core used, how to upload, and how to repeat the timing measurement.
- The code must compile as submitted.

### 7.5 Peer assessment

Each student privately fills in a form rating the contribution of their teammates (the lecturer will share the form).

---

## 8. Grading rubric

| Component | Weight | Good | Fair | Poor |
|---|---|---|---|---|
| Function and requirements | 20 | Clear problem, all functional requirements met, performance requirements measurable and tested | Some requirements met, or performance not measured | Unclear function or not working |
| RTOS design | 20 | ≥ 3 meaningful tasks, appropriate inter-task communication, justified priorities, complete diagram | Tasks exist but roles are weak or communication minimal | < 3 meaningful tasks or no RTOS |
| Timing evidence | 15 | Deadline stated, measured (min/avg/max), analysed, and met | Measured but not analysed, or deadline unclear | Only claimed, no measurement |
| Hardware integration | 15 | Sensors and actuators work reliably in the live demo | Works but unstable | Does not meet the sensor/actuator requirement |
| Documentation (PPT, video, report, repository) | 15 | Complete per section 7, tidy, and reproducible by others | Some parts missing | Much missing |
| BOM and business case | 5 | Unit cost calculated, target users and reasons to buy clear | Component list only | None |
| Q&A and teamwork | 10 | Every member answers correctly about any part | Some members unsure | Cannot explain the system |
| **AI / IoT bonus** | **+10** | Per the conditions in section 4 | | |

**Individual grades** may differ from the team grade, based on peer assessment and Q&A.

---

## 9. Academic integrity

- You may use libraries, example code, tutorials, and AI tools (e.g. coding assistants), **as long as the sources are cited** in the report and in `code/readme.md`.
- You must be able to explain every part of the code you submit. Any part you cannot explain during Q&A is treated as not your team's work.
- Copying another team's project or an online project wholesale without meaningful development means failing the project component.

---

## 10. Proposal format (1 page)

1. **Project name and team members** (name, student ID, role)
2. **Problem and target users** (2–3 sentences)
3. **Functional requirements** (3–5 items) and **measurable performance requirements** (≥ 2 items)
4. **Planned task list**: name, role, periodic or event-driven, which one is time-constrained and what its deadline is
5. **Hardware**: board, sensors, actuators, and whether you need to borrow a lecturer kit
6. **Team GitHub repository link** (may still be empty; a README with title and members is enough)
7. **Planned extra features** (AI/IoT), if any
8. **Biggest risk** and your fallback plan

---

## 11. Example project ideas

| Idea | Sensor | Actuator | Time-constrained task |
|---|---|---|---|
| Motor speed/position control (see `panduan_studi_kasus_kendali_motor.md`) | Encoder | DC motor + driver | PI control loop every 10 ms |
| Automatic plant watering | Soil moisture | Pump (via relay) | Pump off within 100 ms of the moisture limit or emergency button |
| Scoreboard / scrolling message board | Buttons, distance sensor | LED matrix panel | Panel refresh every 1–2 ms without flicker |
| Sound/object detection alarm | Microphone or camera | Buzzer, servo | Inference + alarm response within 500 ms |
| Mini conveyor item counter | IR/ultrasonic sensor | Sorting servo | Servo moves within 50 ms of item detection |

Your own ideas are strongly encouraged, as long as they meet the mandatory specification.
