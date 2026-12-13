"""Exact overpartition counts by increasing part size, independent of the proof."""
from math import pi, sqrt, exp, log
from sys import argv
from itertools import product

def counts(n, lower, upper, parity, a):
    # low has only lower parts; high already contains an upper part.
    low = [1] + [0]*n
    high = [0]*(n+1)
    for j in range(1,n+1):
        if j%2==parity:
            if lower=='U':
                for s in range(j,n+1):
                    low[s]+=low[s-j]
                for s in range(n,j-1,-1):
                    low[s]+=low[s-j]
            else:
                for s in range(n,j-1,-1):
                    low[s]+=a*low[s-j]
        elif upper=='U':
            # new high = high + 2 sum_{k>=1} x^{kj}(low+high)
            for s in range(n,j-1,-1):
                high[s]+=high[s-j]+2*low[s-j]
            for s in range(j,n+1):
                high[s]+=high[s-j]
        else:
            for s in range(n,j-1,-1):
                high[s]+=a*(low[s-j]+high[s-j])
    return [x+y for x,y in zip(low,high)]

def estimate(n,L,H,p,a):
    if L==H=='D':
        # -Li_2(-2) = pi^2/6 + log(2)^2/2 + Li_2(-1/2)
        A = pi**2/24 if a==1 else (pi**2/6+log(2)**2/2+sum((-0.5)**k/k**2 for k in range(1,80)))/2
        C = 1 if p else 1/sqrt(1+a)
    else:
        A = pi**2/8
        j = p if L=='U' else 1-p
        C = 1/sqrt(2) if j else sqrt(sqrt(A/n)/(2*pi))
    t=sqrt(A/n)
    K=C*exp(2*sqrt(A*n))*t**1.5/(2*sqrt(pi*A))
    if L==H: return K*((sqrt(1+a)-1) if L=='D' else pi/2)/t
    if L=='D': return K*(2*(a if n%2 else 1) if p else 1)
    if a==2: return K*sqrt(pi/(2*t))
    return K*(2+ (0 if p else (-1)**n*2/3))

if __name__=='__main__':
    n=int(argv[1]) if len(argv)>1 else 2000
    print('first three counts n=1,2,3; exact/asymptotic at n=400,401 and n=%d,%d'%(n,n+1))
    for a in [1,2]:
        for L,H,p in product('UD','UD',range(2)):
            c=counts(n+1,L,H,p,a)
            print(a,L,H,'eo'[p],c[1:4],*[round(c[k]/estimate(k,L,H,p,a),6) for k in (400,401,n,n+1)],flush=True)
