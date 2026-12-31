// Week 3: LED and button with direct register access (BlackPill F411, STM32duino)
// LED  = PC13 (active LOW), button KEY = PA0 (to GND, active LOW)

#define DEBUG_PIN_MASK (1u << 1)           // PA1: pin toggle for the logic analyzer
                                           // (not PC14/PC15: they hold the 32.768 kHz crystal)

#define ASSERT(cond) do { if (!(cond)) { Serial.print("ASSERT gagal, baris "); \
                          Serial.println(__LINE__); while (1) { } } } while (0)

void setup() {
  Serial.begin(115200);
  uint32_t t0 = millis();
  while (!Serial && millis() - t0 < 3000) { }

  // 1) Turn on the clock to GPIOA and GPIOC (RCC_AHB1ENR, offset 0x30)
  RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN | RCC_AHB1ENR_GPIOCEN;
  (void)RCC->AHB1ENR;                      // read back: give the clock time to start

  // 2) PC13 (LED) and PA1 (debug pin) as outputs: MODER = 01
  GPIOC->MODER = (GPIOC->MODER & ~(3u << (13 * 2))) | (1u << (13 * 2));
  GPIOA->MODER = (GPIOA->MODER & ~(3u << (1 * 2)))  | (1u << (1 * 2));

  // 3) PA0 as input with pull-up: MODER = 00, PUPDR = 01
  GPIOA->MODER &= ~(3u << (0 * 2));
  GPIOA->PUPDR  = (GPIOA->PUPDR & ~(3u << (0 * 2))) | (1u << (0 * 2));

  ASSERT(((GPIOC->MODER >> (13 * 2)) & 3u) == 1u);   // check our own setting

  // 4) How long does one write take? DWT cycle counter
  CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
  DWT->CYCCNT = 0;
  DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
  uint32_t a = DWT->CYCCNT; digitalWrite(PC13, HIGH);       uint32_t b = DWT->CYCCNT;
  uint32_t c = DWT->CYCCNT; GPIOC->BSRR = (1u << 13);        uint32_t e = DWT->CYCCNT;
  Serial.print("digitalWrite cycles = "); Serial.println(b - a);
  Serial.print("BSRR write cycles   = "); Serial.println(e - c);
}

void loop() {
  static uint32_t tKedip = 0;
  static uint32_t periode = 500;
  uint32_t now = millis();

  GPIOA->BSRR = DEBUG_PIN_MASK;            // debug pin HIGH: loop starts

  bool ditekan = (GPIOA->IDR & (1u << 0)) == 0;     // active LOW
  periode = ditekan ? 100 : 500;

  if (now - tKedip >= periode) {
    tKedip = now;
    if (GPIOC->ODR & (1u << 13)) GPIOC->BSRR = (1u << (13 + 16));   // reset bit: LED on
    else                         GPIOC->BSRR = (1u << 13);          // set bit: LED off
  }

  GPIOA->BSRR = DEBUG_PIN_MASK << 16;      // debug pin LOW: loop ends
}
