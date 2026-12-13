"""Double-check source conventions with direct enumeration, then test both ordinary-partition ratios."""
from collections import Counter
from math import pi,sqrt
from itertools import product
from check import counts

def partitions(n,k=1):
    if n==0:
        yield ()
    else:
        for first in range(k,n+1):
            for rest in partitions(n-first,first):
                yield (first,)+rest

def direct(parts,L,H,p,a):
    low = Counter(j for j in parts if j%2==p)
    high = Counter(j for j in parts if j%2!=p)
    if low and high and max(low)>min(high):
        return 0
    weight = 1
    for rule, cls in [(L,low),(H,high)]:
        if rule=='D' and any(c>1 for c in cls.values()):
            return 0
        weight *= (a if rule=='D' else 2)**len(cls)
    return weight

def ordinary(n,L,H,p,nonunitary=False):
    # Three states, sorted sizes. Restrict transitions from empty to upper-only.
    low=[1]+[0]*n
    high=[0]*(n+1)
    for j in range(2 if nonunitary else 1,n+1):
        if j%2==p:
            for k in (range(n,j-1,-1) if L=='D' else range(j,n+1)):
                low[k]+=low[k-j]
        else:
            for k in (range(n,j-1,-1) if H=='D' else range(j,n+1)):
                high[k]+=high[k-j]+(low[k-j] if k>j or (L=='U' and p==0) else 0)
    return [i+j for i,j in zip(low,high)]

if __name__=='__main__':
    for args in product('UD','UD',[0,1],[1,2]):
        c=counts(16,*args)
        for n in range(17):
            assert c[n]==sum(direct(parts,*args) for parts in partitions(n))
    print('Exact comparison with direct enumeration passed for all 16 families for 0 <= n <= 16')
    print('BCC example standard and modified counts for od below eu at n=3:',counts(3,'D','U',1,2)[3],counts(3,'D','U',1,1)[3])
    n=2401
    p1=ordinary(n,'U','D',1)
    p2=ordinary(n,'D','U',0)
    q1=ordinary(n,'U','D',0,True)
    q2=ordinary(n,'D','U',1,True)
    print('AKMS Remark 10.6 at n=400:', p1[400]/p2[400], q1[400]/q2[400])
    print('AKMS exact ratios divided by their asymptotic equivalents:')
    for m in [400,401,2400,2401]:
        fp=sqrt(2)*3**.75*m**.75/pi
        fq=3**.75*m**.75/(2*sqrt(2)*pi) if m%2 else 3**1.25*m**1.25/(4*sqrt(2)*pi*pi)
        print(m,p1[m]/p2[m]/fp,q1[m]/q2[m]/fq)
