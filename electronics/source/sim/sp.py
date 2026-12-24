import subprocess, re, numpy as np, os
def run(net, ctl, show=False):
    src="* sim\n"+net.strip()+"\n.temp 27\n.control\nset numdgt=8\n"+ctl.strip()+"\n.endc\n.end\n"
    open("_t.cir","w").write(src)
    p=subprocess.run(["ngspice","-b","_t.cir"],capture_output=True,text=True); o=p.stdout+p.stderr
    if show: print(o)
    d={}
    for m in re.finditer(r"^\s*([^\s=][^=\n]*?)\s*=\s*([-+0-9.eE]+)\s*$",o,re.M): d[m.group(1)]=float(m.group(2))
    d["_"]=o; return d
def data(net, ctl, exprs):
    if os.path.exists("_o.txt"): os.remove("_o.txt")
    lets="\n".join(f"let zz{i} = {e}" for i,e in enumerate(exprs))
    r=run(net, ctl+"\n"+lets+"\nset wr_singlescale\nwrdata _o.txt "+" ".join(f"zz{i}" for i in range(len(exprs))))
    if not os.path.exists("_o.txt"): print(r["_"][-1500:]); raise SystemExit("no data")
    return np.loadtxt("_o.txt")
