import math
VD0=0.7; f=50
Vs=12*math.sqrt(2); print("Vs_p=%.2f"%Vs)
# Example 1: no cap, R=100
Vop_b=Vs-2*VD0; Vop_h=Vs-VD0
print("half: Vop=%.2f Vavg=%.2f PIV=%.2f"%(Vop_h,Vop_h/math.pi,Vs))
print("CT (each half 12Vrms): Vop=%.2f Vavg=%.2f PIV=%.2f"%(Vop_h,2*Vop_h/math.pi,2*Vs-VD0))
print("bridge: Vop=%.2f Vavg=%.2f PIV=%.2f Iavg(100)=%.1f mA"%(Vop_b,2*Vop_b/math.pi,Vs-VD0,2*Vop_b/math.pi/100*1e3))
# Example 2: bridge + C, IL~0.5A, Vr<=1
R=30; IL=Vop_b/R; Cmin=IL/(2*f*1.0); print("IL=%.3f Cmin=%.0f uF"%(IL,Cmin*1e6))
C=6800e-6; Vr=Vop_b/(2*f*R*C); Vdc=Vop_b-Vr/2
th=math.sqrt(2*Vr/Vop_b); dt=th/(2*math.pi*f)
iDmax=IL*(1+math.pi*math.sqrt(2*Vop_b/Vr)); iDavg=IL*(1+math.pi*math.sqrt(Vop_b/(2*Vr)))
print("C=6800: Vr=%.3f Vdc=%.2f theta=%.3f rad (%.1f deg) dt=%.2f ms iDmax=%.1f A iDavg_cond=%.1f A"%(Vr,Vdc,th,math.degrees(th),dt*1e3,iDmax,iDavg))
C2=4700e-6; print("C=4700: Vr=%.3f"%(Vop_b/(2*f*R*C2)))
# clipper
print("clip: Vclip=%.1f, imax=%.1f mA"%(3.7,(10-3.7)/1e3*1e3))
# clamper droop
print("clamp droop=%.3f V"%(10*(1-math.exp(-0.5e-3/0.1))))
