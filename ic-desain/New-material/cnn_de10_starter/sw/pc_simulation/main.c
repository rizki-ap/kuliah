#define CNN_BASE 0x00200000u
#include "cnn_accel.h"
#include "cnn_sw.h"
#include "img.h"
#define SYS (*(volatile uint32_t*)0x00300000)
int main(void){ static int8_t im[3072]; int32_t z[4]; for(int i=0;i<3072;i++) im[i]=(int8_t)(RGB[i]^0x80);
 SYS=1; int m=cnn_sw(im,z); SYS=2; int ok=1; for(int i=0;i<4;i++) ok&=z[i]==GOLD[i];
 SYS=3; int h=cnn_run(RGB); SYS=4; SYS=100+ok; SYS=200+m; SYS=300+h; SYS=0; return 0; }
