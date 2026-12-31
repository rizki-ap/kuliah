// Week 2: look inside your STM32F411 (BlackPill, STM32duino)
const uint32_t tabel[4] = {1, 2, 3, 4};   // const -> stays in flash
uint32_t global = 42;                     // initialised global -> .data in SRAM
uint32_t kosong;                          // zero global -> .bss in SRAM

void hex(const char *nama, uint32_t v) {
  Serial.print(nama); Serial.print("0x"); Serial.println(v, HEX);
}

uint32_t ukur(void) {                     // cycles for a fixed piece of work
  volatile uint32_t acc = 0;
  uint32_t t0 = DWT->CYCCNT;
  for (uint32_t i = 0; i < 10000; i++) acc += i * 3;
  return DWT->CYCCNT - t0;
}

void setup() {
  Serial.begin(115200);
  uint32_t t0 = millis();
  while (!Serial && millis() - t0 < 3000) { }

  // 1) Core and clocks
  hex("CPUID         = ", SCB->CPUID);
  Serial.print("SYSCLK = "); Serial.print(SystemCoreClock / 1000000);
  Serial.print(" MHz, APB1 = "); Serial.print(HAL_RCC_GetPCLK1Freq() / 1000000);
  Serial.print(" MHz, APB2 = "); Serial.print(HAL_RCC_GetPCLK2Freq() / 1000000); Serial.println(" MHz");
  Serial.print("Flash wait states = "); Serial.println(FLASH->ACR & FLASH_ACR_LATENCY);

  // 2) Vector table: the first two words in flash
  hex("Initial SP    = ", *(uint32_t *)0x08000000);
  hex("Reset vector  = ", *(uint32_t *)0x08000004);

  // 3) Where things live
  uint32_t lokal = 7;
  hex("const tabel   @ ", (uint32_t)&tabel);
  hex("global        @ ", (uint32_t)&global);
  hex("kosong (.bss) @ ", (uint32_t)&kosong);
  hex("lokal (stack) @ ", (uint32_t)&lokal);
  hex("setup()       @ ", (uint32_t)&setup);
  hex("GPIOC->ODR    @ ", (uint32_t)&GPIOC->ODR);

  // 4) Same work, ART accelerator on and off
  CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
  DWT->CYCCNT = 0;
  DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
  uint32_t on = ukur();
  FLASH->ACR &= ~(FLASH_ACR_ICEN | FLASH_ACR_DCEN | FLASH_ACR_PRFTEN);   // ART off
  uint32_t off = ukur();
  FLASH->ACR |= FLASH_ACR_ICRST | FLASH_ACR_DCRST;                       // reset caches
  FLASH->ACR &= ~(FLASH_ACR_ICRST | FLASH_ACR_DCRST);
  FLASH->ACR |= FLASH_ACR_ICEN | FLASH_ACR_DCEN | FLASH_ACR_PRFTEN;      // ART on again
  Serial.print("Cycles, ART on  = "); Serial.println(on);
  Serial.print("Cycles, ART off = "); Serial.println(off);
}

void loop() { }
