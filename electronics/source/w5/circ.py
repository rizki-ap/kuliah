import sys; sys.path.insert(0,'..')
from ckt import *
S=lambda k,n:k.save("img/"+n)
# symbols with currents
for kind,n in (("npn","c_npn.png"),("pnp","c_pnp.png")):
    k=K(); c,e=k.Q((0,0),kind); up,dn=(c,e) if kind=="npn" else (e,c); x=c[0]
    k.L((-1.3,0),(0,0)); k.L(up,(x,2.0)); k.L(dn,(x,-2.0)); k.term((-1.3,0),"B","left"); k.term((x,2.0),"C" if kind=="npn" else "E","top"); k.term((x,-2.0),"E" if kind=="npn" else "C","bottom")
    if kind=="npn": k.arr((-1.2,.28),(-.45,.28),c=E); k.txt((-.85,.45),"$I_B$",E); k.arr((x+.35,1.85),(x+.35,1.05),c=H); k.txt((x+.8,1.3),"$I_C$",H); k.arr((x+.35,-1.0),(x+.35,-1.8),c=G); k.txt((x+.8,-1.55),"$I_E$",G)
    else: k.arr((-.45,.28),(-1.2,.28),c=E); k.txt((-.85,.45),"$I_B$",E); k.arr((x+.35,1.85),(x+.35,1.05),c=G); k.txt((x+.8,1.3),"$I_E$",G); k.arr((x+.35,-1.0),(x+.35,-1.8),c=H); k.txt((x+.8,-1.55),"$I_C$",H)
    S(k,n)
# two diodes (misconception)
k=K(); k.term((0,0),"B","left"); k.L((0,0),(1.2,0)); k.dot((1.2,0)); k.D((1.2,0),(1.2,2.0)); k.D((1.2,0),(1.2,-2.0)); k.term((1.2,2.0),"C","top"); k.term((1.2,-2.0),"E","bottom"); S(k,"c_twod.png")
# examples: VB / RC / RE
def ex(nm,vb,lab=True):
    k=K(); c,e=k.Q((0,0)); x=c[0]
    k.vdd((x,3.2),"+10 V"); k.R((x,3.2),(x,1.4),"4,7 kΩ"); k.L((x,1.4),c); k.dot((x,1.15)); k.L((x,1.15),(x+1.0,1.15)); k.term((x+1.0,1.15),"$V_C$",c=E); k.L(e,(x,-1.4)); k.dot((x,-1.15)); k.L((x,-1.15),(x+1.0,-1.15)); k.term((x+1.0,-1.15),"$V_E$",c=E); k.R((x,-1.4),(x,-3.2),"3,3 kΩ"); k.gnd((x,-3.2))
    k.L((-.9,0),(0,0))
    if vb==0: k.gnd((-.9,0))
    else: k.term((-.9,0),f"+{vb} V","left")
    S(k,nm)
ex("c_exa.png",4); ex("c_exb.png",6); ex("c_exc.png",0)
k=K(); c,e=k.Q((0,0),"pnp"); x=c[0]; k.vdd((x,3.0),"+10 V"); k.R((x,3.0),(x,1.2),"2 kΩ"); k.L((x,1.2),e); k.dot((x,1.0)); k.L((x,1.0),(x+1.0,1.0)); k.term((x+1.0,1.0),"$V_E$",c=E); k.L(c,(x,-1.2)); k.dot((x,-1.0)); k.L((x,-1.0),(x+1.0,-1.0)); k.term((x+1.0,-1.0),"$V_C$",c=E); k.R((x,-1.2),(x,-3.0),"1 kΩ"); k.vss((x,-3.0),"−10 V"); k.L((-.9,0),(0,0)); k.gnd((-.9,0)); S(k,"c_expnp.png")
k=K(); c,e=k.Q((0,0)); x=c[0]; k.vdd((x,3.0),"+10 V"); k.R((x,3.0),(x,1.2),"2 kΩ"); k.L((x,1.2),c); k.dot((x,1.0)); k.L((x,1.0),(x+1.0,1.0)); k.term((x+1.0,1.0),"$V_C$",c=E); k.L(e,(x,-1.2)); k.gnd((x,-1.2)); k.R((-2.4,0),(0,0),"100 kΩ"); k.term((-2.4,0),"+5 V","left"); S(k,"c_exrb.png")
# switch VTC
k=K(); c,e=k.Q((0,0)); x=c[0]; k.vdd((x,3.0),"+5 V"); k.R((x,3.0),(x,1.2),"1 kΩ"); k.L((x,1.2),c); k.dot((x,1.0)); k.L((x,1.0),(x+1.0,1.0)); k.term((x+1.0,1.0),"$v_O$",c=E); k.L(e,(x,-1.2)); k.gnd((x,-1.2)); k.R((-2.4,0),(0,0),"10 kΩ"); k.term((-2.4,0),"$v_I$","left"); S(k,"c_sw.png")
# relay
k=K(); c,e=k.Q((0,0)); x=c[0]; k.vdd((x,3.8),"+5 V"); k.L((x,3.8),(x,3.4)); k.d+=elm.Inductor2(loops=4).endpoints((x,3.4),(x,1.4)); k.L((x,1.4),c); k.dot((x,3.4),(x,1.4)); k.L((x,3.4),(x+1.5,3.4)); k.L((x,1.4),(x+1.5,1.4)); k.D((x+1.5,1.4),(x+1.5,3.4),"1N4148","R",c=H,fs=13); k.txt((x-1.35,2.3),"kumparan\nrelay 70 Ω",None,13); k.L(e,(x,-1.2)); k.gnd((x,-1.2)); k.R((-2.6,0),(0,0),"$R_B$"); k.term((-2.6,0),"GPIO\n3,3 V","left",fs=13); k.txt((x+1.35,-.15),"PN2222A",MD,13); S(k,"c_relay.png")
