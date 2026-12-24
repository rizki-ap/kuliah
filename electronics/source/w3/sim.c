#include <stdlib.h>
#include <stdio.h>
#include <math.h>
// bridge rectifier + C + R, two 1N4007 in series, source Rser
int main(int argc,char**argv){
  double Rser=atof(argv[1]);
  double Is=7.02767e-9,N=1.80803,Rs=0.0341512,VT=0.025865,R=30,C=6800e-6,f=50,Vp=12*sqrt(2);
  double dt=1e-6,v=0,t,i=0,vmin=1e9,vmax=0,ipk=0,sumv=0; long n=0;
  FILE*fo=fopen(argv[2],"w");
  for(t=0;t<0.4;t+=dt){
    double vs=fabs(Vp*sin(2*M_PI*f*t));
    // solve i: vs - v = 2*(N*VT*ln(i/Is+1) + i*Rs) + i*Rser
    double lo=0,hi=200;
    if(vs-v<=0){i=0;} else {
      for(int k=0;k<80;k++){double m=0.5*(lo+hi);double g=2*(N*VT*log(m/Is+1)+m*Rs)+m*Rser-(vs-v); if(g>0)hi=m; else lo=m;} i=0.5*(lo+hi);}
    v+=dt*(i-v/R)/C;
    if(t>0.3){ if(v<vmin)vmin=v; if(v>vmax)vmax=v; if(i>ipk)ipk=i; sumv+=v; n++; }
    if(((long)(t/dt))%20==0 && t>0.3) fprintf(fo,"%g %g %g %g\n",t,vs,v,i);
  }
  fclose(fo);
  printf("Rser=%.2f: Vmax=%.3f Vmin=%.3f Vr=%.3f Vavg=%.3f ipk=%.2f A\n",Rser,vmax,vmin,vmax-vmin,sumv/n,ipk);
}
