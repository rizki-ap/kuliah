import numpy as np
from golden import infer,q
hx=lambda v,n:format(int(v)&((1<<(4*n))-1),f"0{n}x")
L=[]
for i in range(3):
    w=q[f"w{i}"];o=w.shape[3]
    for g in range(o//8): L+= ["".join(hx(x,2) for x in w[a,b,c,g*8:g*8+8][::-1]) for a in range(3) for b in range(3) for c in range(w.shape[2])]
L+=["".join(hx(x,2) for x in list(r[::-1])).rjust(16,"0") for r in q["w3"]]
open("weights.hex","w").write("\n".join(L));print("weight words",len(L))
B=[]
for i in range(4):
    b=list(q[f"b{i}"]);b+=[0]*(-len(b)%8);B+=["".join(hx(x,8) for x in b[g:g+8][::-1]) for g in range(0,len(b),8)]
open("bias.hex","w").write("\n".join(B))
D=np.load("d.npz");Xt,Yt=D["c"].astype(int)-128,D["d"];r=np.random.default_rng(3)
real=np.concatenate([r.choice(np.where(Yt==k)[0],4,False) for k in range(4)])
T=[Xt[real],np.zeros((1,32,32,3),int),np.full((1,32,32,3),-128),np.full((1,32,32,3),127)]
T.append(r.integers(-128,128,(4,32,32,3)));ck=np.where((np.indices((32,32)).sum(0)%2)[...,None],127,-128)*np.ones((1,1,3),int);T.append(ck[None])
T=np.concatenate(T);z,m=infer(T);print("tests",len(T),"max |acc|",m,"classes",np.bincount(z.argmax(1)))
open("tv/img.hex","w").write("\n".join(hx((int(p[2])&255)<<16|(int(p[1])&255)<<8|(int(p[0])&255),8) for t in T for p in t.reshape(-1,3)))
open("tv/logit.hex","w").write("\n".join(hx(v,8) for v in z.ravel()));open("tv/class.hex","w").write("\n".join(hx(v,8) for v in z.argmax(1)))
print("defs",*[f"-DSH{i}={int(s)}" for i,s in enumerate(q["SH"])])
