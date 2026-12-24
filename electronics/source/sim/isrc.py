from sp import run
for b in (50,100,200):
    r=run("Vc cc 0 5\nVe ee 0 -5\nRc cc c 3k\nRb 0 b 10k\nQ1 c b e QK\nQ2 e b2 e2 QK\nR1 0 b2 15k\nR2 b2 ee 10k\nRe e2 ee 1.2k\n.model QK NPN(Is=1.83f Bf=%d Vaf=100)"%b,"op\nprint @q1[ic] @q2[ic] v(c) v(e) v(e2) v(b2)"); r.pop("_"); 
    IE=1.3/(1.2+6/(b+1)); print(b,r,"hand IE",IE,"IC",IE*b/(b+1),"VE2",-5+1.2*IE)
