#define CNN_BASE 0x200000u
#include "cnn_accel.h"
int f(const uint8_t*p){return cnn_run(p);}
