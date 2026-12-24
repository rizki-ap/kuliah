from sp import *
for rs in (0.5,1e-3):
    net=f"""V1 a0 b SIN(0 16.97 50)
RS a0 a {rs}
D1 a p DX
D2 b p DX
D3 0 b DX
D4 0 a DX
C1 p 0 6800u
R1 p 0 30
.model DX D(Is=7.03n N=1.81 Rs=0.034 Cjo=25p)
.option gmin=1e-10
.tran 20u 400m 300m 20u"""
    d=data(net,"run",["v(p)","i(V1)"])
    print(rs,"Vmax %.3f Vmin %.3f ripple %.3f ipk %.2f"%(d[:,1].max(),d[:,1].min(),np.ptp(d[:,1]),abs(d[:,2]).max()))
# doubler W3
net="""V1 i 0 SIN(0 10 1k)
C1 i a 1u
D1 0 a DN
D2 a o DN
C2 o 0 1u
RL o 0 100k
.model DN D(Is=2.52n Rs=.568 N=1.752 Cjo=4p)
.tran 1u 12m 0 1u"""
d=data(net,"run",["v(o)"]); print("doubler",d[-1])
