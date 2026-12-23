import numpy as np,cv2,glob,os,jax,jax.numpy as jnp,optax,time,json
CL=["cat","deer","dog","horse"]
if not os.path.exists("d.npz"):
    def ld(s):
        X=[];Y=[]
        for i,c in enumerate(CL):
            for f in sorted(glob.glob(f"ds/{s}/{c}/*")): X.append(cv2.imread(f)[:,:,::-1]);Y.append(i)
        return np.stack(X),np.array(Y)
    a,b=ld("train");c,d=ld("test");np.savez("d.npz",a=a,b=b,c=c,d=d)
D=np.load("d.npz");X,Y,Xt,Yt=[D[k] for k in "abcd"]
r=np.random.default_rng(0);p=r.permutation(len(X));X=X[p].astype(np.int16)-128;Y=Y[p];Xv,Yv=X[:2000],Y[:2000];X,Y=X[2000:],Y[2000:];Xt=Xt.astype(np.int16)-128
CH=[3,8,16,32]
def conv(x,w): return jax.lax.conv_general_dilated(x,w,(1,1),"SAME",dimension_numbers=("NHWC","HWIO","NHWC"))
pool=lambda x:x.reshape(x.shape[0],x.shape[1]//2,2,x.shape[2]//2,2,x.shape[3]).max((2,4))
k=jax.random.PRNGKey(1);P={}
for i in range(3):
    k,s=jax.random.split(k);P[f"w{i}"]=jax.random.normal(s,(3,3,CH[i],CH[i+1]))*np.sqrt(2/(9*CH[i]));P[f"g{i}"]=jnp.ones(CH[i+1]);P[f"b{i}"]=jnp.zeros(CH[i+1])
k,s=jax.random.split(k);P["w3"]=jax.random.normal(s,(512,4))*0.05;P["b3"]=jnp.zeros(4)
S={f"m{i}":jnp.zeros(CH[i+1]) for i in range(3)}|{f"v{i}":jnp.ones(CH[i+1]) for i in range(3)}
def fwd(P,S,x,tr):
    N={}
    for i in range(3):
        x=conv(x,P[f"w{i}"])
        if tr: m,v=x.mean((0,1,2)),x.var((0,1,2));N[f"m{i}"]=.9*S[f"m{i}"]+.1*m;N[f"v{i}"]=.9*S[f"v{i}"]+.1*v
        else: m,v=S[f"m{i}"],S[f"v{i}"]
        x=pool(jnp.clip((x-m)/jnp.sqrt(v+1e-5)*P[f"g{i}"]+P[f"b{i}"],0,None))
    return x.reshape(len(x),-1)@P["w3"]+P["b3"],N
def aug(x,k):
    x=x.copy();f=k.random(len(x))<.5;x[f]=x[f,:,::-1]
    pd=np.pad(x,((0,0),(3,3),(3,3),(0,0)),mode="reflect");a,b=k.integers(0,7,2);return pd[:,a:a+32,b:b+32]
def run(loss,P,S,ep,lr,bs=128):
    n=len(X)//bs;opt=optax.adam(optax.cosine_decay_schedule(lr,ep*n));o=opt.init(P)
    @jax.jit
    def st(P,S,o,x,y):
        (l,N),g=jax.value_and_grad(loss,has_aux=True)(P,S,x,y);u,o=opt.update(g,o);return optax.apply_updates(P,u),N,o,l
    for e in range(ep):
        q=r.permutation(len(X))
        for j in range(n): i=q[j*bs:j*bs+bs];P,S,o,l=st(P,S,o,jnp.asarray(aug(X[i],r)/128.,jnp.float32),Y[i])
    return P,S
ce=lambda z,y:optax.softmax_cross_entropy_with_integer_labels(z,y).mean()
def L(P,S,x,y): z,N=fwd(P,S,x,True);return ce(z,y),N
t=time.time();P,S=run(L,P,S,30,3e-3);print("t",time.time()-t)
ev=jax.jit(lambda x:fwd(P,S,x,False)[0].argmax(1));acc=lambda f,A,B:float(np.mean([np.mean(np.asarray(f(jnp.asarray(A[i:i+500]/128.,jnp.float32)))==B[i:i+500]) for i in range(0,len(A),500)]))
fv,ft=acc(ev,Xv,Yv),acc(ev,Xt,Yt);print("float val/test",fv,ft)
# fold BN
Q={}
for i in range(3):
    a=P[f"g{i}"]/jnp.sqrt(S[f"v{i}"]+1e-5);Q[f"w{i}"]=P[f"w{i}"]*a;Q[f"b{i}"]=P[f"b{i}"]-S[f"m{i}"]*a
Q["w3"],Q["b3"]=P["w3"],P["b3"]
FA=[7,5,5,5]  # activation fraction bits: input, after conv1..3
def fw(w): return int(np.clip(np.floor(np.log2(127/float(np.abs(w).max()))),0,12))
FW=[fw(np.sign(Q[f"w{i}"])*np.minimum(np.abs(Q[f"w{i}"]),np.quantile(np.abs(Q[f"w{i}"]),.999))) for i in range(4)];print("FW",FW)
ste=lambda x,q:x+jax.lax.stop_gradient(q-x)
def qf(P,x):
    for i in range(4):
        s=2.**FW[i];w=ste(P[f"w{i}"],jnp.clip(jnp.round(P[f"w{i}"]*s),-128,127)/s);w=jnp.clip(w,-128/s,127/s)
        b=P[f"b{i}"]
        if i==3: return x.reshape(len(x),-1)@w+b
        x=conv(x,w)+b;t=2.**FA[i+1];x=jnp.clip(x,0,127/t);x=ste(x,jnp.floor(x*t+.5)/t);x=pool(x)
Lq=lambda P,S,x,y:(ce(qf(P,x),y),S)
qv0=acc(jax.jit(lambda x:qf(Q,x).argmax(1)),Xt,Yt)
Q,_=run(Lq,Q,{"z":jnp.zeros(1)},10,5e-4)
# integer export + pure-integer check
I={}
for i in range(4):
    I[f"w{i}"]=np.clip(np.round(np.asarray(Q[f"w{i}"])*2.**FW[i]),-128,127).astype(np.int8)
    I[f"b{i}"]=np.round(np.asarray(Q[f"b{i}"])*2.**(FW[i]+FA[i])).astype(np.int32)
SH=[FW[i]+FA[i]-FA[i+1] for i in range(3)]
np.savez("q.npz",SH=SH,**I)
from golden import infer
za=np.concatenate([infer(Xt[i:i+500])[0] for i in range(0,4000,500)]);pr=za.argmax(1);it=float((pr==Yt).mean())
cm=np.zeros((4,4),int);np.add.at(cm,(Yt,pr),1);print("ptq test",qv0,"int8 test",it,SH);print(cm)
json.dump(dict(float_val=fv,float_test=ft,ptq_test=qv0,int8_test=it,FW=FW,SH=[int(s) for s in SH],cm=cm.tolist(),params=int(sum(v.size for v in I.values()))),open("res.json","w"));print(open("res.json").read(),time.time()-t)
