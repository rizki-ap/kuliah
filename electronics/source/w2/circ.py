import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
import matplotlib; matplotlib.rcParams["font.family"]="DejaVu Sans"
INK="#1B2A41"; E="#1F6FB2"; H="#D9480F"
def D(): 
    d=schemdraw.Drawing(show=False); d.config(fontsize=15,unit=2.2,color=INK,lw=2); return d
def save(d,n): d.save("img/"+n,dpi=220,transparent=False)
# basic circuit
d=D()
d+=elm.Vdd().label("$V_{DD}$ = 5 V")
d+=elm.Resistor().down().label("R = 1 kΩ")
d+=elm.Diode().down().label(("+","$V_D$","−"),loc="bottom",color=E).label("1N4148",loc="top",fontsize=12,color="#6B7B8C")
d+=elm.Ground()
d+=elm.CurrentLabelInline(direction="in").at((0,-2.2*1.0)) if False else elm.Line().length(0).at((0,0))
save(d,"c_basic.png")
# +10 V a/b
d=D()
for k,(rev,lab) in enumerate([(False,"(a)"),(True,"(b)")]):
    x=k*4.5
    d+=elm.Vdd().at((x,0)).label("+10 V")
    d+=elm.Resistor().down().label("1 kΩ")
    dd=elm.Diode().down().label(("+","V","−"),loc="bottom",color=E)
    if rev: dd=dd.reverse()
    d+=dd
    d+=elm.Ground()
    d+=elm.Label().at((x,-5.4)).label(lab,fontsize=15)
save(d,"c_ex10.png")
# ±3 V four circuits
d=D()
specs=[("a","RD",False),("b","RD",True),("c","DR",False),("d","DR",True)]
for k,(lab,order,rev) in enumerate(specs):
    x=k*4.6
    d+=elm.Vdd().at((x,0)).label("+3 V")
    def dio():
        e=elm.Diode().down()
        return e.reverse() if rev else e
    if order=="RD":
        d+=elm.Resistor().down().label("10 kΩ")
        n=d.here
        d+=dio()
    else:
        d+=dio()
        n=d.here
        d+=elm.Resistor().down().label("10 kΩ")
    d+=elm.Vss().label("−3 V",loc="bottom")
    d+=elm.Line().at(n).right(1.0); d+=elm.Dot(open=True).label("V",loc="right",color=E)
    d+=elm.Dot().at(n)
    d+=elm.Label().at((x+0.3,-6.0)).label(f"({lab})",fontsize=15)
save(d,"c_pm3.png")
# 9 V Thevenin circuit (a)
d=D()
d+=elm.Vdd().label("+9 V")
d+=elm.Resistor().down().label("10 kΩ")
n1=d.here; d+=elm.Dot()
d+=elm.Resistor().down().label("20 kΩ"); d+=elm.Ground()
d+=elm.Diode().at(n1).right(3.0).label("I →",loc="top",color=E)
n2=d.here; d+=elm.Dot()
d+=elm.Resistor().down().label("20 kΩ",loc="bottom"); d+=elm.Ground()
d+=elm.Line().at(n2).right(1.2); d+=elm.Dot(open=True).label("V",loc="right",color=E)
save(d,"c_9v.png")
# Thevenin equivalent
d=D()
d+=elm.SourceV().up().label("$V_{th}$ = 6 V",loc="bottom")
d+=elm.Resistor().right().label("$R_{th}$ = 6,67 kΩ")
d+=elm.Diode().right()
n2=d.here; d+=elm.Dot()
d+=elm.Resistor().down().label("20 kΩ"); 
d+=elm.Line().left().tox(0); d+=elm.Line().up().length(0)
d+=elm.Ground().at((0,0))
d+=elm.Line().at(n2).right(1.0); d+=elm.Dot(open=True).label("V",loc="right",color=E)
save(d,"c_9v_th.png")
# equivalent circuits of models
def eq(name,parts):
    d=D(); d.config(unit=1.8)
    d+=elm.Dot(open=True).label("A",loc="left")
    for p in parts: d+=p
    d+=elm.Dot(open=True).label("K",loc="right")
    save(d,name)
eq("e_ideal_on.png",[elm.Line().right()])
eq("e_ideal_off.png",[elm.Line().right(0.7),elm.Gap().right(0.6),elm.Line().right(0.7)])
eq("e_cvd.png",[elm.Diode().right().label("ideal",fontsize=12),elm.SourceV().right().reverse().label("$V_{D0}$",fontsize=14)])
eq("e_pwl.png",[elm.Diode().right().label("ideal",fontsize=12),elm.SourceV().right().reverse().label("$V_{D0}$",fontsize=14),elm.Resistor().right().label("$r_D$",fontsize=14)])
eq("e_rd.png",[elm.Resistor().right().label("$r_d$",fontsize=15)])
