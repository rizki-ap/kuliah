import math
q=1.602e-19; ni=1.5e10; VT=0.0259; es=11.7*8.854e-14
NA,ND=1e17,1e16
V0=VT*math.log(NA*ND/ni**2)
def W(V): return math.sqrt(2*es/q*(1/NA+1/ND)*V)
print("V0=%.3f V"%V0)
for VR in [0,5]:
    w=W(V0+VR); xn=w*NA/(NA+ND); xp=w*ND/(NA+ND)
    print("VR=%g: W=%.3f um xn=%.3f xp=%.4f"%(VR,w*1e4,xn*1e4,xp*1e4))
print("W ratio",W(V0+5)/W(V0))
# Is from 1 mA at 0.7 V, n=1
Is=1e-3/math.exp(0.7/VT); print("Is=%.2e"%Is)
print("2.3VT=%.4f"%(2.3*VT), "ln10*VT=%.4f"%(math.log(10)*VT))
# iteration VDD=5 R=1k
VDD,R=5,1e3; V=0.7
for k in range(4):
    I=(VDD-V)/R; print("it%d V=%.4f I=%.4f mA"%(k+1,V,I*1e3)); V=0.7+VT*math.log(I/1e-3)
# exact
V=0.7
for _ in range(50): I=(VDD-V)/R; V=VT*math.log(I/Is+1)
print("exact V=%.4f I=%.4f"%(V,(VDD-V)/R*1e3))
print("PWL I=%.4f mA V=%.4f"%((5-0.65)/1020*1e3,0.65+20*(5-0.65)/1020))
# 1N4148 LTspice standard model: Is=2.52n Rs=.568 N=1.752 ; T=27C
VTl=1.380649e-23*300.15/1.602176634e-19; Isl=2.52e-9;N=1.752;Rs=0.568
f=lambda I: VDD-I*R-I*Rs-N*VTl*math.log(I/Isl+1)
lo,hi=1e-9,5e-3
for _ in range(200):
    m=(lo+hi)/2
    if f(m)>0: lo=m
    else: hi=m
I=m; print("1N4148 I=%.4f mA Vd=%.4f"%(I*1e3,VDD-I*R))
# 1N4148 at 1mA
I=1e-3; print("1N4148 Vd@1mA=%.3f"%(N*VTl*math.log(I/Isl+1)+I*Rs))
# Thevenin 9V example
Vth=9*20/30;Rth=10*20/30*1e3
print("9V ideal I=%.4f mA V=%.3f"%(Vth/(Rth+20e3)*1e3,Vth/(Rth+20e3)*20e3))
print("9V cvd I=%.4f mA V=%.3f"%((Vth-.7)/(Rth+20e3)*1e3,(Vth-.7)/(Rth+20e3)*20e3))
print("pm3 cvd I=%.3f"%(5.3/10))
# small signal
print("rd@1mA=%.1f ohm"%(VT/1e-3))
# decade table
for i in [1e-6,1e-5,1e-4,1e-3,1e-2]: print("I=%g V=%.3f"%(i,VT*math.log(i/Is)))
# 1N4148 at 1 mA vs 10 mA
