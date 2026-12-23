#include <stdint.h>
#include "weights.h"
static int8_t bufs[2][16 * 16 * 8];
static inline void layer(const int8_t *in, int8_t *out, int w, int ci, int co, const int8_t *wt, const int32_t *b, int sh) {
  for (int py = 0; py < w; py += 2) for (int px = 0; px < w; px += 2) for (int o = 0; o < co; o++) {
    int best = 0;
    for (int s = 0; s < 4; s++) { int32_t a = b[o]; int y = py + (s >> 1), x = px + (s & 1);
      for (int ky = 0; ky < 3; ky++) { int ay = y + ky - 1; if (ay < 0 || ay >= w) continue;
        for (int kx = 0; kx < 3; kx++) { int ax = x + kx - 1; if (ax < 0 || ax >= w) continue;
          const int8_t *p = in + (ay * w + ax) * ci, *k = wt + ((ky * 3 + kx) * ci) * co + o;
          for (int c = 0; c < ci; c++, k += co) a += p[c] * *k; } }
      a = (a + (1 << (sh - 1))) >> sh; if (a > 127) a = 127; if (a > best) best = a; }
    *out++ = best; } }
static int cnn_sw(const int8_t *img, int32_t *z) {
  layer(img, bufs[0], 32, 3, 8, W0, B0, SH0); layer(bufs[0], bufs[1], 16, 8, 16, W1, B1, SH1); layer(bufs[1], bufs[0], 8, 16, 32, W2, B2, SH2);
  int m = 0; for (int o = 0; o < 4; o++) { z[o] = B3[o]; for (int i = 0; i < 512; i++) z[o] += bufs[0][i] * W3[i * 4 + o]; if (z[o] > z[m]) m = o; } return m; }
