#include <stdio.h>
#include <math.h>
static double Is=2.52e-9,N=1.752,Rs=0.568,VT=0.025865;
double idio(double v){ // solve i = Is(exp((v - i Rs)/(N VT))-1)
  if(v<=0) return Is*(exp(v/(N*VT))-1);
  double lo=0,hi=v/Rs+1e-12; for(int k=0;k<70;k++){double m=.5*(lo+hi); double g=Is*(exp((v-m*Rs)/(N*VT))-1)-m; if(g>0)lo=m; else hi=m;} return .5*(lo+hi);}
int main(){
  double C1=1e-6,C2=1e-6,RL=100e3,f=1000,Vp=10,dt=2e-8; double vc1=0,vo=0; FILE*fo=fopen("dbl.txt","w");
  for(double t=0;t<0.012;t+=dt){
    double vi=Vp*sin(2*M_PI*f*t);
    double vA=vi+vc1; // node A (C1 polarity: vc1 = vA - vi)
    // D1: anode gnd, cathode A -> i1 = idio(0 - vA) into A
    double i1=idio(-vA); double i2=idio(vA-vo);
    // C1 current from source side into A: iC1 = C1 d(vA - vi)/dt ; KCL at A: iC1 + i1 - i2 = 0 -> d vc1/dt = (i2 - i1)/C1 ... sign: current into A from capacitor = -C1 dvc1/dt? define vc1=vA-vi; current flowing from source through C1 into A = C1 d(vi - vA)/dt = -C1 dvc1/dt
    // KCL into A: -C1 dvc1/dt + i1 - i2 = 0 -> dvc1/dt = (i1 - i2)/C1
    vc1+=dt*(i1-i2)/C1; vo+=dt*(i2-vo/RL)/C2;
    if(((long)(t/dt))%250==0) fprintf(fo,"%g %g %g %g\n",t,vi,vA,vo);
  }
  fclose(fo); printf("final vo=%.3f vc1=%.3f\n",vo,vc1);
}
