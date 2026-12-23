"""Integer-only reference model: the contract for the Verilog."""
import numpy as np
q=np.load("q.npz")
def conv(x,w,b):
    n,h,wd,c=x.shape;p=np.pad(x,((0,0),(1,1),(1,1),(0,0))).astype(np.int32);o=np.zeros((n,h,wd,w.shape[3]),np.int32)+b
    for a in range(3):
        for d in range(3): o+=p[:,a:a+h,d:d+wd]@w[a,d].astype(np.int32)
    return o
def infer(x):
    x=np.asarray(x,np.int32);mx=0
    for i in range(3):
        a=conv(x,q[f"w{i}"],q[f"b{i}"]);mx=max(mx,np.abs(a).max());s=int(q["SH"][i])
        y=np.clip((a+(1<<(s-1)))>>s,0,127);n,h,w,c=y.shape;x=y.reshape(n,h//2,2,w//2,2,c).max((2,4))
    z=x.reshape(len(x),-1)@q["w3"].astype(np.int32)+q["b3"];return z,max(mx,np.abs(z).max())
