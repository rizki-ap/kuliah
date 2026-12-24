import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
import matplotlib; matplotlib.rcParams["font.family"]="DejaVu Sans"
INK="#1B2A41"; E="#1F6FB2"; H="#D9480F"; G="#2E8B57"; MU="#9AA5B1"
def D(unit=2.2):
    d=schemdraw.Drawing(show=False); d.config(fontsize=15,unit=unit,color=INK,lw=2); return d
def save(d,n): d.save("img/"+n,dpi=220)
def outlabel(d,top,bot,lab="$v_O$"):
    d+=elm.Gap().endpoints(top,bot).label(("+",lab,"−"),color=E)
# half-wave
d=D()
src=d.add(elm.SourceSin().up().label("$v_S$",loc="left"))
d+=elm.Diode().right().at(src.end).label("D",loc="top")
d+=elm.Line().right(0.8); n=d.here
d+=elm.Resistor().down().label("R",loc="bottom")
d+=elm.Line().left().tox(src.start)
d+=elm.Line().at(n).right(1.0); t=d.here
d+=elm.Line().at((n[0],src.start[1])).right(1.0); b=d.here
outlabel(d,t,b)
save(d,"c_hw.png")
# center tap
d=D(2.2)
d+=elm.SourceSin().endpoints((0,0),(0,2.6)); d+=elm.Label().at((-1.0,1.3)).label("$v_S$")
d+=elm.SourceSin().endpoints((0,-2.6),(0,0)); d+=elm.Label().at((-1.0,-1.3)).label("$v_S$")
d+=elm.Line().endpoints((0,0),(0.9,0)); d+=elm.Dot().at((0,0)); d+=elm.Ground().at((0.9,0))
d+=elm.Label().at((0.15,0.4)).label("tap tengah",fontsize=12,color="#6B7B8C",halign="left")
d+=elm.Diode().endpoints((0,2.6),(3.2,2.6)).label("$D_1$",loc="top")
d+=elm.Diode().endpoints((0,-2.6),(3.2,-2.6)).label("$D_2$",loc="bottom")
d+=elm.Line().endpoints((3.2,2.6),(3.2,-2.6)); d+=elm.Dot().at((3.2,0))
d+=elm.Line().endpoints((3.2,0),(4.8,0)); d+=elm.Dot().at((4.8,0))
d+=elm.Resistor().endpoints((4.8,0),(4.8,-2.4)).label("R",loc="bottom"); d+=elm.Ground().at((4.8,-2.4))
d+=elm.Line().endpoints((4.8,0),(5.8,0)); d+=elm.Dot(open=True).at((5.8,0)).label("$v_O$",loc="right")
save(d,"c_ct.png")
# bridge ladder, highlight
def bridge(name,phase,cap=False):
    d=D(2.0)
    xA,xB,xL=0.0,4.0,6.0
    on={1:("D1","D3"),2:("D2","D4"),0:()}[phase]
    def col(lbl): return G if lbl in on else (MU if phase else INK)
    d+=elm.Diode().endpoints((xA,0),(xA,2)).label("$D_1$",loc="bottom",color=col("D1")).color(col("D1"))
    d+=elm.Diode().endpoints((xA,-2),(xA,0)).label("$D_4$",loc="bottom",color=col("D4")).color(col("D4"))
    d+=elm.Diode().endpoints((xB,0),(xB,2)).label("$D_2$",loc="top",color=col("D2")).color(col("D2"))
    d+=elm.Diode().endpoints((xB,-2),(xB,0)).label("$D_3$",loc="top",color=col("D3")).color(col("D3"))
    d+=elm.Dot().at((xA,0)); d+=elm.Dot().at((xB,0))
    d+=elm.SourceSin().endpoints((xA,0),(xB,0)).label("$v_S$",loc="top")
    d+=elm.Line().endpoints((xA,2),(xL,2)); d+=elm.Line().endpoints((xA,-2),(xL,-2))
    if cap:
        d+=elm.Capacitor().endpoints((xL,2),(xL,-2)).label("C",loc="bottom") 
        d+=elm.Dot().at((xL,2)); d+=elm.Dot().at((xL,-2))
        d+=elm.Line().endpoints((xL,2),(xL+1.8,2)); d+=elm.Line().endpoints((xL,-2),(xL+1.8,-2))
        d+=elm.Resistor().endpoints((xL+1.8,2),(xL+1.8,-2)).label("R",loc="bottom")
        xo=xL+1.8
    else:
        d+=elm.Resistor().endpoints((xL,2),(xL,-2)).label("R",loc="bottom"); xo=xL
    d+=elm.Line().endpoints((xo,2),(xo+1,2)); d+=elm.Line().endpoints((xo,-2),(xo+1,-2))
    outlabel(d,(xo+1,2),(xo+1,-2))
    if phase==1: d+=elm.Label().at((2.0,0.55)).label("+",fontsize=18,color=H).at((xA+0.5,0.45))
    if phase==1: d+=elm.Label().at((xB-0.5,0.45)).label("−",fontsize=18,color=H)
    if phase==2: d+=elm.Label().at((xA+0.5,0.45)).label("−",fontsize=18,color=H)
    if phase==2: d+=elm.Label().at((xB-0.5,0.45)).label("+",fontsize=18,color=H)
    save(d,name)
bridge("c_bridge.png",0); bridge("c_bridge_pos.png",1); bridge("c_bridge_neg.png",2); bridge("c_bridge_c.png",0,cap=True)
# clippers
def clipper(name,kind):
    d=D(2.0)
    d+=elm.Dot(open=True).label("$v_I$",loc="left")
    d+=elm.Resistor().right().label("R",loc="top"); n=d.here; d+=elm.Dot()
    if kind=="a":
        d+=elm.Diode().down().label("D",loc="bottom")
        g=d.here
    elif kind=="b":
        d+=elm.Diode().down().label("D",loc="bottom")
        d+=elm.SourceV().down().reverse().label("$V_B$",loc="bottom"); g=d.here
    else:
        d+=elm.Diode().down().label("$D_1$",loc="bottom"); d+=elm.SourceV().down().reverse().label("$V_{B1}$",loc="bottom"); a=d.here
        d+=elm.Line().at(n).right(2.4); m=d.here; d+=elm.Dot()
        b=(m[0],m[1]-2*2.0); d+=elm.SourceV().endpoints((m[0],m[1]-2.0),b).label("$V_{B2}$",loc="bottom"); d+=elm.Diode().endpoints((m[0],m[1]-2.0),m).label("$D_2$",loc="bottom");
        d+=elm.Line().endpoints(a,b); g=((a[0]+b[0])/2,a[1]); n=m
    d+=elm.Ground().at(g)
    d+=elm.Line().at(n).right(2.2 if kind=="c" else 1.6); d+=elm.Dot(open=True).label("$v_O$",loc="right")
    save(d,name)
clipper("c_clip_a.png","a"); clipper("c_clip_b.png","b"); clipper("c_clip_c.png","c")
# clamper
d=D(2.2)
d+=elm.Dot(open=True).label("$v_I$",loc="left")
d+=elm.Capacitor().right().label(("+","$v_C$","−"),loc="top").label("C",loc="bottom"); n=d.here; d+=elm.Dot()
d+=elm.Diode().down().reverse().label("D",loc="bottom"); d+=elm.Ground()
d+=elm.Line().at(n).right(1.6); m=d.here; d+=elm.Dot()
d+=elm.Resistor().down().label("R",loc="bottom"); d+=elm.Ground()
d+=elm.Line().at(m).right(1.0); d+=elm.Dot(open=True).label("$v_O$",loc="right")
save(d,"c_clamp.png")
# doubler
d=D(2.2)
d+=elm.SourceSin().up().label("$v_I$",loc="left"); s=d.here
d+=elm.Capacitor().right().label("$C_1$",loc="top"); n=d.here; d+=elm.Dot().label("A",loc="top")
d+=elm.Diode().down().reverse().label("$D_1$",loc="bottom"); g1=d.here
d+=elm.Diode().at(n).right().label("$D_2$",loc="top"); o=d.here; d+=elm.Dot()
d+=elm.Capacitor().down().label("$C_2$",loc="bottom"); g2=d.here
d+=elm.Line().endpoints(g2,(0,g2[1]))
d+=elm.Ground().at(g1)
d+=elm.Line().at(o).right(1.0); d+=elm.Dot(open=True).label("$v_O$",loc="right")
save(d,"c_doubler.png")
# MCU protection
d=D(2.2)
d+=elm.Dot(open=True).label("sinyal luar",loc="left")
d+=elm.Resistor().right().label("$R_S$",loc="top"); n=d.here; d+=elm.Dot()
d+=elm.Diode().at(n).up().label("$D_A$",loc="bottom"); d+=elm.Vdd().label("$V_{DD}$")
d+=elm.Diode().at(n).down().reverse().label("$D_B$",loc="bottom"); d+=elm.Ground()
d+=elm.Line().at(n).right(2.0); p=d.here
x0,y0=p[0],p[1]
for a_,b_ in [((x0,y0-1.4),(x0+3.0,y0-1.4)),((x0+3.0,y0-1.4),(x0+3.0,y0+1.4)),((x0+3.0,y0+1.4),(x0,y0+1.4)),((x0,y0+1.4),(x0,y0-1.4))]:
    d+=elm.Line().endpoints(a_,b_).color("#6B7B8C")
d+=elm.Label().at((x0+1.5,y0-0.55)).label("mikrokontroler",fontsize=13,color="#6B7B8C")
d+=elm.Label().at((x0+0.4,y0+0.35)).label("pin",fontsize=13,halign="left")
save(d,"c_mcu.png")
print("ok")
