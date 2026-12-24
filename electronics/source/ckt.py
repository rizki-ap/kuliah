import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
import matplotlib; matplotlib.rcParams["font.family"]="DejaVu Sans"; matplotlib.rcParams["mathtext.fontset"]="dejavusans"
INK="#1B2A41"; E="#1F6FB2"; H="#D9480F"; G="#2E8B57"; MU="#9AA5B1"; MD="#6B7B8C"
class K:
    """endpoint-based drawing. vertical parts are always drawn top->bottom: side 'R' = label right, 'L' = label left"""
    def __init__(s,fs=15,lw=2): s.d=schemdraw.Drawing(show=False); s.d.config(fontsize=fs,unit=2,color=INK,lw=lw); s.fs=fs
    def _two(s,el,p,q,lab,side,c,fs):
        e=el.endpoints(p,q)
        if c: e=e.color(c)
        if lab:
            loc={"R":"bottom","L":"top","T":"top","B":"bottom"}[side or ("R" if abs(p[0]-q[0])<1e-6 else "T")]
            kw={"loc":loc,"fontsize":fs or s.fs}
            if c: kw["color"]=c
            e=e.label(lab,**kw)
        s.d+=e; return s
    def R(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.Resistor(),p,q,lab,side,c,fs)
    def C(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.Capacitor(),p,q,lab,side,c,fs)
    def D(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.Diode(),p,q,lab,side,c,fs)
    def Dsh(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.Schottky(),p,q,lab,side,c,fs)
    def Z(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.Zener(),p,q,lab,side,c,fs)   # p=anoda q=katoda
    def LED(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.LED(),p,q,lab,side,c,fs)
    def PD(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.Photodiode(),p,q,lab,side,c,fs)
    def V(s,plus,minus,lab=None,side=None,c=None,fs=None):  # polarity explicit
        return s._two(elm.SourceV(),minus,plus,lab,side,c,fs)
    def AC(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.SourceSin(),p,q,lab,side,c,fs)
    def I(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.SourceI(),p,q,lab,side,c,fs)     # arrow p->q
    def GI(s,p,q,lab=None,side=None,c=None,fs=None): return s._two(elm.SourceControlledI(),p,q,lab,side,c,fs)
    def GV(s,plus,minus,lab=None,side=None,c=None,fs=None): return s._two(elm.SourceControlledV(),minus,plus,lab,side,c,fs)
    def L(s,*pts,c=None,ls=None):
        for a,b in zip(pts,pts[1:]):
            e=elm.Line().endpoints(a,b)
            if c: e=e.color(c)
            if ls: e=e.linestyle(ls)
            s.d+=e
        return s
    def dot(s,*pts,c=None):
        for p in pts:
            e=elm.Dot().at(p); s.d+= e.color(c) if c else e
        return s
    def term(s,p,lab=None,loc="right",c=None,fs=None):
        e=elm.Dot(open=True).at(p)
        if lab: e=e.label(lab,loc=loc,color=c or INK,fontsize=fs or s.fs)
        s.d+=e; return s
    def gnd(s,*pts):
        for p in pts: s.d+=elm.Ground().at(p)
        return s
    def vdd(s,p,lab): s.d+=elm.Vdd().at(p).label(lab); return s
    def vss(s,p,lab): s.d+=elm.Vss().at(p).label(lab,loc="bottom") ; return s
    def txt(s,p,t,c=None,fs=None,ha="center"): s.d+=elm.Label().at(p).theta(0).label(t,color=c or INK,fontsize=fs or s.fs,halign=ha); return s
    def arr(s,p,q,lab=None,c=None,fs=None,off=(0,0.3),ha="center"):
        s.d+=elm.Arrow(headwidth=.22,headlength=.3).endpoints(p,q).color(c or E)
        if lab: s.txt(((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1]),lab,c or E,fs,ha)
        return s
    def pm(s,top,bot,lab,c=None,fs=None):
        m=((top[0]+bot[0])/2,(top[1]+bot[1])/2); s.txt((top[0],top[1]-0.35),"+",c or E,fs); s.txt((m[0],m[1]-0.1),lab,c or E,fs); s.txt((bot[0],bot[1]+0.15),"−",c or E,fs); return s
    def Q(s,base,kind="npn",c=None):
        el=(elm.BjtNpn if kind=="npn" else elm.BjtPnp)(circle=True).right().anchor("base").at(base)
        if c: el=el.color(c)
        q=s.d.add(el); return tuple(q.absanchors["collector"]), tuple(q.absanchors["emitter"])
    def save(s,path,dpi=220): s.d.save(path,dpi=dpi)
