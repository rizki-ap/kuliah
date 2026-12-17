# Embedded Systems Competency Essay Questions

**Embedded Systems course · B.Sc. Electrical Engineering · Telkom University**

Answer in your own words. Show every step of your calculations, with units. For design questions, state your assumptions before you answer.

| Part | Area | Questions |
|---|---|---|
| A | Terms and jargon | 1–10 |
| B | Basic concepts | 11–25 |
| C | Numerical analysis | 26–40 |
| D | Solution design | 41–50 |

Reference boards used in this course:
- **STM32F411 (BlackPill):** ARM Cortex-M4F, 100 MHz, 512 KB flash, 128 KB SRAM.
- **XIAO ESP32-S3 Sense:** dual-core Xtensa LX7, 240 MHz, 512 KB SRAM, 8 MB PSRAM, 8 MB flash, camera and microphone.
- **RP2040 (Raspberry Pi Pico):** dual-core ARM Cortex-M0+, 133 MHz, 264 KB SRAM, external flash.

---

## Part A: Terms and jargon

**1.** Define an *embedded system*. Give three characteristics that distinguish it from a general-purpose computer such as a laptop, with one everyday example for each characteristic.

**2.** Explain the difference between a *microprocessor*, a *microcontroller*, and a *System-on-Chip (SoC)*. Classify the STM32F411, the ESP32-S3, and the processor in a smartphone, and justify each classification.

**3.** Explain *hard*, *firm*, and *soft* real-time. Give one example system for each, and state what happens when a deadline is missed in each case.

**4.** Define *interrupt*, *Interrupt Service Routine (ISR)*, and *interrupt latency*. Why should an ISR be kept short?

**5.** Explain the terms *task*, *scheduler*, *context switch*, and *tick* in the context of an RTOS such as FreeRTOS.

**6.** Explain the difference between a *binary semaphore*, a *counting semaphore*, and a *mutex*. Give one appropriate use for each.

**7.** What is *priority inversion*? Explain how *priority inheritance* solves it.

**8.** Define *watchdog timer*, *brown-out detection*, and *bootloader*. Explain why each matters in a product that must run unattended for months.

**9.** Define *DMA (Direct Memory Access)*, *PWM (Pulse Width Modulation)*, and *duty cycle*. Give one embedded application of each.

**10.** In edge AI with Edge Impulse, explain the following terms: *impulse*, *processing block*, *learning block*, *int8 quantization*, *tensor arena*, *EON Compiler*, *MFCC*, and *FOMO*.

---

## Part B: Basic concepts

**11.** Compare the *Harvard* and *von Neumann* architectures. Which one does the ARM Cortex-M4 use, and what is the practical benefit for an embedded program?

**12.** The same Arduino sketch using `digitalWrite()` and `analogRead()` can run on an Arduino Uno, an STM32 BlackPill, and an ESP32-S3. Explain which software layer makes this possible. Then give three things that still differ between these boards and that the programmer must handle.

**13.** Compare *polling* and *interrupt-driven* input handling. For a push button and a 20 kHz quadrature encoder, state which approach you would use and why.

**14.** Why must a variable shared between an ISR and the main program be declared `volatile`? Explain also why `volatile` alone is not enough when the variable is a 32-bit counter on an 8-bit AVR, and how a *critical section* fixes it.

**15.** Explain *switch bouncing*. Describe one hardware and one software debouncing method, including their trade-offs.

**16.** Compare a *super-loop* (`loop()` only) architecture with an RTOS-based architecture. Give two situations where the super-loop is sufficient and two where an RTOS is clearly better.

**17.** Explain the difference between `vTaskDelay()` and `vTaskDelayUntil()` in FreeRTOS. Which one should a periodic control task use, and why?

**18.** Explain *Rate Monotonic Scheduling (RMS)* and *Earliest Deadline First (EDF)*. Which one does a fixed-priority RTOS such as FreeRTOS implement directly, and how do you assign priorities under RMS?

**19.** Compare UART, I²C, and SPI in terms of number of wires, addressing, speed, duplex, and typical devices. When would you choose each?

**20.** Explain why CAN bus and Modbus are widely used in vehicles and industry. What features make CAN robust in a noisy environment?

**21.** Explain *open-loop* and *closed-loop* control for a DC motor. Why does an open-loop motor change speed when the load or battery voltage changes?

**22.** Explain how a *quadrature encoder* with channels A and B lets a microcontroller measure both speed and direction. What does "×4 decoding" mean?

**23.** What is *integrator windup* in a PI controller, and why does it happen when the PWM output saturates at 100%? Describe one *anti-windup* method.

**24.** Explain the memory hierarchy of the XIAO ESP32-S3 (registers, cache, internal SRAM, PSRAM, flash). Where should each of these be stored, and why: model weights, the tensor arena, and a 320×240 camera frame?

**25.** What is RISC-V, and why do chip designers increasingly add *hardware accelerators* (for example, for neural networks or cryptography) to a microcontroller SoC instead of only raising the CPU clock?

---

## Part C: Numerical analysis

**26. PWM timer.** An STM32F411 timer is clocked at 100 MHz with prescaler 0.
a) What auto-reload value (ARR) gives a 20 kHz PWM frequency?
b) How many duty-cycle steps are available, and what is the equivalent resolution in bits?
c) What compare value (CCR) gives 30% duty?

**27. ADC conversion.** A 12-bit ADC has a reference voltage of 3.3 V. An LM35 temperature sensor outputs 10 mV/°C.
a) What is the voltage of one LSB?
b) What ADC reading corresponds to 25 °C?
c) What is the temperature resolution in °C per count?
d) Suggest one way to improve the resolution.

**28. UART throughput.** A device sends a 64-byte telemetry packet at 115200 baud, 8N1 format.
a) How long does one packet take to transmit?
b) What fraction of the link capacity is used if the packet is sent 100 times per second?
c) Is 200 times per second possible? Explain.

**29. I²C read time.** An MPU6050 is read over I²C at 400 kHz. One read consists of: start, address + write, register address, repeated start, address + read, 6 data bytes, stop. Each byte takes 9 clock cycles (8 bits + ACK/NACK).
a) Estimate the time for one read, ignoring the start/stop conditions.
b) What is the theoretical maximum sampling rate?
c) Why would the practical rate be lower?

**30. Encoder resolution.** A DC motor has an 11 PPR encoder on the motor shaft and a 30:1 gearbox. The firmware uses ×4 decoding and measures speed every 10 ms.
a) How many counts are there per revolution of the output shaft?
b) At 300 RPM output speed, how many counts arrive per second and per 10 ms window?
c) What is the speed resolution (in RPM) of one count in a 10 ms window?
d) If each encoder ISR takes 2 µs, what fraction of CPU time do the ISRs use at 300 RPM?

**31. Discrete PI controller.** A speed controller uses
I[k] = I[k−1] + Ki·Ts·e[k] and u[k] = Kp·e[k] + I[k],
with Kp = 0.8 (%/RPM), Ki = 5 (%/(RPM·s)), Ts = 10 ms and I[0] = 0. The error stays constant at e = 20 RPM.
a) Compute u[1], u[2], and u[3].
b) After how many samples would u reach the PWM limit of 100% if the error stayed at 20 RPM?
c) Explain what would happen to I if the motor were stalled for 2 seconds without anti-windup.

**32. RMS schedulability.** Three periodic tasks run under fixed-priority RMS:
τ1 (C = 1 ms, T = 5 ms), τ2 (C = 2 ms, T = 10 ms), τ3 (C = 4 ms, T = 20 ms). Deadlines equal periods.
a) Compute the total CPU utilization.
b) Apply the Liu–Layland bound. Is the set schedulable?
c) Compute the worst-case response time of τ3 using response-time analysis.

**33. Response-time analysis.** A fourth task τ4 (C = 5 ms, T = 25 ms) is added to the set in question 32 with the lowest priority.
a) Compute the new utilization. Does the Liu–Layland test still prove schedulability?
b) Compute the worst-case response time of τ4 by iteration. Is the set schedulable?

**34. Task jitter.** A control task should run every 10 ms. Over 30 seconds of logging, the measured period has a minimum of 9.8 ms, an average of 10.0 ms, and a maximum of 10.4 ms.
a) What is the peak-to-peak jitter, in ms and as a percentage of the period?
b) Give two likely causes of the jitter.
c) If the requirement is "period 10 ms ± 0.5 ms", is it met?

**35. LED matrix refresh.** A single-colour 64×32 LED matrix panel uses 1/16 scan: two rows are lit at a time, and 16 row addresses are cycled. The whole panel must refresh at least 100 times per second to avoid visible flicker.
a) How much time is available per row address?
b) Each row update shifts 64 clock pulses (both data lines at once). Bit-banging GPIO achieves 1 MHz clocking. How long does shifting take, and what fraction of the row time is it?
c) What is the effect on brightness if the CPU spends longer than the row time?

**36. CAN bus load.** A CAN bus runs at 500 kbit/s. A standard data frame with 8 data bytes is about 111 bits including the interframe space (ignore bit stuffing).
a) How long does one frame take?
b) Ten nodes each send one 8-byte frame every 10 ms. What is the bus load?
c) Why should engineers keep bus load well below 100%?

**37. Model memory.** A neural network has 250,000 parameters.
a) How much memory do the weights need in float32 and in int8?
b) Can the int8 model fit in the internal flash of the STM32F411? In the flash of the XIAO ESP32-S3?
c) A 320×240 RGB565 camera frame is captured. How large is it, and where should it be stored on the ESP32-S3?

**38. Inference frame rate.** On the XIAO ESP32-S3, camera capture takes 40 ms, preprocessing takes 15 ms, and inference takes 317 ms.
a) What frame rate is achieved if all steps run sequentially in one task?
b) What is the best frame rate if capture and preprocessing run on one core while inference runs on the other, in a pipeline?
c) What would you change to reach 5 fps?

**39. Audio features.** A keyword-spotting system samples audio at 16 kHz with 16-bit samples, using a 1-second window. MFCC uses 20 ms frames with a 20 ms stride and 13 coefficients per frame.
a) How many bytes does one raw window need?
b) How many MFCC frames and features are produced per window?
c) By what factor does feature extraction reduce the data size if features are stored as int8?

**40. Battery life.** A sensor node draws 80 mA for 0.5 s every 60 s (wake, measure, send), and 20 µA in deep sleep the rest of the time. It uses a 1000 mAh battery.
a) What is the average current?
b) Estimate the battery life in days, assuming 80% of the capacity is usable.
c) Which single change would extend the life the most, and by roughly how much?

---

## Part D: Solution design

**41. Motor speed control with RTOS.** Design firmware for a DC motor speed controller with an encoder, a potentiometer setpoint, a 16×2 LCD, and an emergency-stop button. The motor must stop within 20 ms of pressing the button. Give the task list (role, priority, period or trigger), the inter-task communication, and explain how you would prove that the 20 ms requirement is met.

**42. Choosing a microcontroller.** A client wants a battery-powered device that recognises the spoken words "on" and "off" and controls a relay. Compare the Arduino Uno, the STM32F411, the RP2040, and the XIAO ESP32-S3 for this job. Choose one, and justify your choice with numbers (memory, clock, peripherals, power).

**43. LED matrix information board.** Design an RTOS-based scrolling-message board using a 64×32 LED matrix. New messages arrive over Wi-Fi. Explain how you would keep the display flicker-free while Wi-Fi is active, which task gets the highest priority, and how the message is passed safely between tasks.

**44. High-rate data logger.** You must log a 3-axis accelerometer at 1 kHz to an SD card for 10 minutes without losing samples. SD card writes occasionally block for up to 100 ms. Design the data path (sampling, buffering, writing), and calculate the minimum buffer size needed.

**45. Automatic plant watering.** Design an automatic plant watering system with a soil-moisture sensor, a pump driven through a relay, a manual override button, and IoT monitoring. Give a state machine (states and transitions), the task design, and the safety measures (for example, what happens if the sensor fails or the pump runs too long).

**46. Reliable unattended operation.** A remote weather station must run unattended for a year. Describe the measures you would add to the hardware and firmware so it recovers by itself from a firmware hang, a brown-out, or a sensor that stops responding.

**47. Porting from Arduino Uno to STM32.** A team has a working project on an Arduino Uno with a 5 V ultrasonic sensor, an I²C OLED, and a servo. They want to move it to an STM32 BlackPill running FreeRTOS. List the hardware and software issues they must check, and explain how to solve each.

**48. Edge AI vs cloud AI.** A factory wants to detect defective products on a conveyor using a camera. Compare running the model on an ESP32-S3 (edge) with sending images to a cloud server. Discuss latency, bandwidth, privacy, cost, power, and accuracy, then recommend an approach and justify it.

**49. Priority inversion in practice.** In a project, a low-priority logging task holds a mutex protecting the I²C bus, a medium-priority Wi-Fi task runs for long periods, and a high-priority control task needs the I²C bus every 5 ms. The control task sometimes misses its deadline. Explain the cause, and propose two different design fixes.

**50. From prototype to product.** Your team's breadboard prototype works. Describe the steps to turn it into a product that could be sold for under IDR 300,000 per unit. Include component choices, BOM cost estimation at 100 and 1,000 units, the enclosure, testing, and certification concerns.
