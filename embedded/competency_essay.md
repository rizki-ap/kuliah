# Embedded Systems Oral Test Questions (Set 1)

**Embedded Systems course · B.Sc. Electrical Engineering · Telkom University**

**Format:** oral test. Each question should be answered in about **2 minutes**. You may use scratch paper for quick calculations; no calculator is needed. Explain your reasoning out loud: the examiner grades how you think, not only the final answer.

Reference boards:
- **STM32F411 (BlackPill):** Cortex-M4F, 100 MHz, 512 KB flash, 128 KB SRAM.
- **XIAO ESP32-S3 Sense:** dual-core 240 MHz, 512 KB SRAM, 8 MB PSRAM, 8 MB flash.

---

## Part A: Terms and jargon

1. What is an embedded system? Give three characteristics that distinguish it from a laptop.
2. What is the difference between a microcontroller and a microprocessor? Is the ESP32-S3 better described as a microcontroller or an SoC, and why?
3. Explain hard versus soft real-time, with one example of each.
4. What is an ISR, and why must it be kept short?
5. In an RTOS, what are a *task*, the *scheduler*, and the *tick*?
6. What is the difference between a semaphore and a mutex?
7. What is priority inversion, and how does priority inheritance fix it?
8. What does a watchdog timer do, and what is the correct way for firmware to "kick" it?
9. What are PWM and duty cycle? Give one application.
10. In TinyML, what do *int8 quantization* and *tensor arena* mean?

## Part B: Basic concepts

11. Harvard or von Neumann: which architecture does the Cortex-M use, and what is the benefit?
12. Why can the same Arduino sketch run on an Uno, an STM32, and an ESP32? Name one thing that still differs between them.
13. Would you use polling or an interrupt to read a 20 kHz encoder? Why?
14. Why must a variable shared with an ISR be declared `volatile`? Is `volatile` enough on its own?
15. What is switch bounce, and how do you handle it in software?
16. When is a super-loop (`loop()` only) enough, and when do you need an RTOS?
17. For a periodic control loop, should you use `vTaskDelay()` or `vTaskDelayUntil()`? Why?
18. Under Rate Monotonic Scheduling, how do you assign task priorities?
19. I²C or SPI: when would you choose each?
20. What makes CAN bus robust in a noisy environment?
21. Why does a DC motor in open loop slow down under load, and how does closed-loop control fix it?
22. How does a quadrature encoder tell the direction of rotation?
23. What is integrator windup, and what is one anti-windup method?
24. On the ESP32-S3, where would you store the model weights, the tensor arena, and a camera frame? Why?
25. Why do chip designers add hardware accelerators instead of simply raising the clock frequency?

## Part C: Numerical analysis

26. A timer is clocked at 100 MHz with prescaler 0. What ARR value gives a 20 kHz PWM? What CCR value gives 25% duty?
27. A 12-bit ADC has a 3.3 V reference. Roughly how many millivolts is one LSB? What reading do you expect from an LM35 (10 mV/°C) at 25 °C?
28. A UART runs at 115200 baud, 8N1. Roughly how many bytes per second can it carry? Can it send a 100-byte packet 200 times per second?
29. A motor encoder has 11 PPR, a 30:1 gearbox, and ×4 decoding. How many counts per revolution of the output shaft?
30. With the encoder from question 29, the output shaft turns at 300 RPM. How many counts arrive in a 10 ms window?
31. A PI controller has Kp = 0.8 and Ki·Ts = 0.05. The error stays at 20 and the integrator starts at 0 (I[k] = I[k−1] + Ki·Ts·e, u = Kp·e + I). What is u after the first and the third sample?
32. Three periodic tasks each have a utilization of 0.2. The RMS bound for three tasks is about 0.78. Is the set schedulable?
33. A task set has utilization 0.80, which is above the RMS bound of 0.76. Does that mean deadlines will be missed? What would you do next?
34. A control task should run every 10 ms. The measured period ranges from 9.8 to 10.4 ms. What is the jitter? Is a requirement of 10 ± 0.5 ms met?
35. A 64×32 LED matrix uses 1/16 scan and must refresh 100 times per second. How much time is available per row?
36. A CAN bus runs at 500 kbit/s and one frame is about 110 bits. How long does one frame take, and what is the bus load at 1000 frames per second?
37. A model has 250,000 parameters. How large is it in float32 and in int8?
38. Inference takes 300 ms, and capture plus preprocessing takes 50 ms. What frame rate do you get sequentially? And if the two stages run in parallel on two cores?
39. Audio is sampled at 16 kHz with 16-bit samples. How many bytes is a 1-second window? MFCC produces 50 frames of 13 coefficients: how many features is that?
40. A sensor node draws 80 mA for 0.5 s every minute; sleep current is negligible. What is the average current, and roughly how many days does a 1000 mAh battery last?

## Part D: Solution design

41. A motor with an emergency-stop button must stop within 20 ms. Name your RTOS tasks with their priorities, and explain how you would prove the 20 ms requirement.
42. For a battery-powered device that recognises the words "on" and "off", which board would you choose: Arduino Uno, STM32F411, or XIAO ESP32-S3? Justify with two numbers.
43. An LED matrix on the ESP32-S3 flickers whenever Wi-Fi is active. Give two ways to fix it.
44. You log 1 kHz samples of 6 bytes each to an SD card that sometimes blocks for up to 100 ms. How big must your buffer be, and how would you structure it?
45. Describe the states of an automatic plant-watering controller, including at least one safety state.
46. A weather station must run unattended for a year. Name three firmware measures that let it recover by itself.
47. A team moves an Arduino Uno project with a 5 V ultrasonic sensor and a servo to an STM32. Name three things they must check.
48. Edge or cloud for detecting defective products on a conveyor? Give your recommendation and two reasons.
49. A control task misses deadlines. A low-priority logger holds the I²C mutex while a medium-priority Wi-Fi task runs for a long time. What is the cause, and what is one fix?
50. You want to sell your prototype for under IDR 300,000. Roughly what BOM cost should you target, and what are two ways to reduce cost?
