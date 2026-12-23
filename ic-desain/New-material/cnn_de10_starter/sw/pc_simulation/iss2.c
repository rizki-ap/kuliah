#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static uint8_t m[1<<20];uint32_t x[32],pc;uint64_t n,t0;uint32_t img[1024];int busy;static uint32_t gold[1024];
static uint32_t ld(uint32_t a,int f){ if(a>=0x200000){a-=0x200000;if(a==0){if(busy>0){busy--;return 1;}return 2;}if(a==4){return memcmp(img,gold,4096)?9:2;}return 0;}
 uint32_t v;memcpy(&v,m+a,4);switch(f){case 0:return (int8_t)v;case 1:return (int16_t)v;case 4:return v&255;case 5:return v&65535;}return v;}
static void st(uint32_t a,uint32_t v,int f){ if(a>=0x300000){ if(v==1||v==3)t0=n;else if(v==2)printf("software CNN: %llu instructions\n",(unsigned long long)(n-t0));else if(v==4)printf("driver: %llu instructions\n",(unsigned long long)(n-t0));else if(v)printf("code %u\n",v);else exit(0);return;}
 if(a>=0x200000){a-=0x200000;if(a>=0x1000)img[(a-0x1000)/4]=v;else if(a==0&&v==1)busy=5;return;} memcpy(m+a,&v,1<<f);}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fread(m,1,sizeof m,f);f=fopen(v[2],"rb");fread(gold,4,1024,f);
 for(;;n++){uint32_t i;memcpy(&i,m+pc,4);uint32_t op=i&127,rd=i>>7&31,f3=i>>12&7,a=x[i>>15&31],b=x[i>>20&31],np=pc+4,r=0;int w=1;int32_t I=(int32_t)i>>20;
 switch(op){case 0x37:r=i&~4095u;break;case 0x17:r=pc+(i&~4095u);break;
 case 0x6f:r=np;np=pc+(((int32_t)i>>31<<20)|(i&0xff000)|(i>>9&0x800)|(i>>20&0x7fe));break;case 0x67:r=np;np=(a+I)&~1u;break;
 case 0x63:{w=0;int t=f3<2?a==b:f3<6?(int32_t)a<(int32_t)b:a<b;if(f3&1)t=!t;if(t)np=pc+(((int32_t)i>>31<<12)|(i<<4&0x800)|(i>>20&0x7e0)|(i>>7&0x1e));break;}
 case 3:r=ld(a+I,f3);break;case 0x23:w=0;st(a+(((int32_t)i>>25<<5)|rd),b,f3);break;
 case 0x13:b=I;case 0x33:{int alt=i>>30&1;if(op==0x33&&(i>>25&1)){if(f3){puts("DIV");return 1;}r=a*b;break;}int s=b&31;switch(f3){case 0:r=(op==0x33&&alt)?a-b:a+b;break;case 1:r=a<<s;break;case 2:r=(int32_t)a<(int32_t)b;break;case 3:r=a<b;break;case 4:r=a^b;break;case 5:r=alt?(uint32_t)((int32_t)a>>s):a>>s;break;case 6:r=a|b;break;case 7:r=a&b;}break;}
 default:printf("bad op %x at %x\n",i,pc);return 1;} if(w&&rd)x[rd]=r;pc=np;}}
