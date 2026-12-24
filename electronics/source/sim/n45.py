import math, numpy as np
from sp import *
VT=0.0259; q=1.6e-19
print("=== W4")
for RL in (180,280):
    vo=20*RL/(RL+220); on=vo>10; v=min(vo,10); IS=(20-v)/220; IL=v/RL; print("RL",RL,"open %.2f V=%.2f IS=%.2f IL=%.2f IZ=%.2f mA PZ=%.1f mW"%(vo,v,IS*1e3,IL*1e3,(IS-IL)*1e3,(IS-IL)*v*1e3))
print("RLmin",10*220/10)
Rs=(9-5.1)/25e-3; print("Rs max",Rs); Rs=150
print("IZ min %.1f mA"%((9-5.1)/Rs*1e3-20),"IZ max %.1f mA PZ %.0f mW PR %.0f mW"%((12-5.1)/Rs*1e3,(12-5.1)/Rs*5.1e3,(6.9**2)/Rs*1e3))
rz=10; print("line %.1f mV/V load %.2f ohm"%(rz/(Rs+rz)*1e3, rz*Rs/(rz+Rs)))
mod=".model DZ D(Is=1n N=1.5 BV=5.1 IBV=5m NBV=1 RS=8)"
net=f"V1 in 0 12\nRs in o 150\nD1 0 o DZ\nRL o 0 %s\n"+mod
for vin,rl in ((12,"1e9"),(12,"255"),(9,"255"),(9,"1e9"),(12,"100")):
    r=run((net%rl).replace("V1 in 0 12",f"V1 in 0 {vin}"),"op\nprint v(o) @d1[id]"); print("  zreg vin",vin,"RL",rl,"vo=%.3f iz=%.2f mA"%(r["v(o)"],-r["@d1[id]"]*1e3))
print("max/min select ideal 3V/3mA, 1V/4mA; 0.7:",3-.7,(3-.7),1+.7,(5-1.7))
print("LED 5V red",(5-2)/10e-3,(5-2)/330*1e3,"string",(12-9)/20e-3)
print("solar voc",VT*math.log(3/1e-10+1)); IL=3;I0=1e-10; v=np.linspace(0,.63,6000); i=IL-I0*(np.exp(v/VT)-1); k=np.argmax(v*i); print("  MPP v=%.3f i=%.3f P=%.3f FF=%.3f"%(v[k],i[k],v[k]*i[k],v[k]*i[k]/(IL*.6249)))
print("quiz: p=%.3g V0=%.3f I=%.1f"%(2.25e20/5e15,VT*math.log(1e32/2.25e20),11.3)); Vs=9*2**.5; print("  Vp=%.2f Vr=%.3f"%(Vs-1.4,.2/(100*2200e-6)),"zener",12*1000/1220,(12-6.2)/220*1e3,(12-6.2)/220*1e3-6.2,((12-6.2)/220*1e3-6.2)*6.2)
print("=== W5")
def ex(VB,RE,RC,VCC,b):
    VE=VB-.7; IE=VE/RE; IC=IE*b/(b+1); VC=VCC-IC*RC
    s="VB=%g VE=%.2f IE=%.3f IC=%.3f IB=%.4f VC=%.2f VCE=%.2f"%(VB,VE,IE,IC,IE-IC,VC,VC-VE)
    if VC-VE<.3:
        VC=VE+.2; IC=(VCC-VC)/RC; s+=" | SAT VC=%.2f IC=%.3f IB=%.3f bf=%.2f"%(VC,IC,IE-IC,IC/(IE-IC))
    return s
print(ex(4,3.3,4.7,10,100)); print(ex(6,3.3,4.7,10,100)); 
IE=(10-.7)/2; IC=IE*100/101; print("pnp IE=%.3f IC=%.3f IB=%.4f VC=%.2f"%(IE,IC,IE-IC,-10+IC*1))
IB=(5-.7)/100; print("RB: IB=%.3f IC100=%.2f VC=%.2f ; b150 IC=%.2f; sat limit IC=%.2f mA beta_edge=%.0f"%(IB,IB*100,10-IB*200,IB*150,(10-.2)/2,(10-.2)/2/IB))
Q=".model QK NPN(Is=1.83f Bf=100 Br=1 Vaf=100)\n.model QP PNP(Is=1.83f Bf=100 Br=1 Vaf=100)"
for vb in (4,6,0):
    r=run(f"Vc cc 0 10\nVb b 0 {vb}\nRc cc c 4.7k\nRe e 0 3.3k\nQ1 c b e QK\n"+Q,"op\nprint v(c) v(e) @q1[ic] @q1[ib]"); print("  spice VB",vb,{k:round(v,6) for k,v in r.items() if k!="_"})
r=run("Vp p 0 10\nVn n 0 -10\nRe p e 2k\nRc c n 1k\nQ1 c 0 e QP\n"+Q,"op\nprint v(c) v(e) @q1[ic] @q1[ib]"); print("  spice pnp",{k:round(v,6) for k,v in r.items() if k!="_"})
for b in (50,100,150,200):
    r=run("Vc cc 0 10\nVb bb 0 5\nRb bb b 100k\nRc cc c 2k\nQ1 c b 0 QK\n"+Q.replace("Bf=100","Bf=%d"%b),"op\nprint v(c) @q1[ic] @q1[ib]"); print("  RB b",b,{k:round(v,6) for k,v in r.items() if k!="_"})
print("relay: I=%.1f mA IB=%.2f RB=%.0f ; 680-> IB=%.2f bf=%.1f"%(5/70*1e3,5/70*1e3/20,(3.3-.8)/(5/70/20),(3.3-.8)/680*1e3,(5/70)/((3.3-.8)/680)))
r=run("Vc cc 0 5\nVi i 0 0\nRb i b 10k\nRc cc c 1k\nQ1 c b 0 QK\n"+Q,"op\nprint v(c)"); 
d=data("Vc cc 0 5\nVi i 0 0\nRb i b 10k\nRc cc c 1k\nQ1 c b 0 QK\n"+Q,"dc Vi 0 3 0.005",["v(c)"])
import bisect
for vi in (0,.5,.6,.7,.8,.9,1.0,1.1,1.2,1.3,2,3): print("  VTC vi=%.1f vo=%.3f"%(vi,np.interp(vi,d[:,0],d[:,1])))
np.savetxt("vtc.txt",d); g=np.gradient(d[:,1],d[:,0]); print("  max slope",g.min(), "at",d[g.argmin(),0])
