"""Exact maximin and a dual certificate for two-row zero-sum games."""
from fractions import Fraction as F
from itertools import combinations
from normal import matrix, prob

def bounds(A,p,q):
    A=matrix(A); m,n=len(A),len(A[0])
    p,q=prob(p,m),prob(q,n)
    return (min(sum(p[i]*A[i][j] for i in range(m)) for j in range(n)),
            max(sum(A[i][j]*q[j] for j in range(n)) for i in range(m)))

def solve_two_rows(A):
    """Optimize the lower envelope and recover a column mix on <=2 columns."""
    A=matrix(A)
    if len(A)!=2: raise ValueError("expected two rows")
    n=len(A[0])
    b=A[1]; slopes=[A[0][j]-b[j] for j in range(n)]
    candidates={F(0),F(1)}
    for j,k in combinations(range(n),2):
        if slopes[j]!=slopes[k]:
            p=(b[k]-b[j])/(slopes[j]-slopes[k])
            if 0<=p<=1: candidates.add(p)
    def value(p): return min(b[j]+p*slopes[j] for j in range(n))
    p=max(sorted(candidates),key=value); v=value(p)
    # Search single-column and two-column dual supports.
    qs=[]
    for j in range(n):
        q=[F(0)]*n; q[j]=F(1); qs.append(q)
    for j,k in combinations(range(n),2):
        if slopes[j]!=slopes[k]:
            t=-slopes[k]/(slopes[j]-slopes[k])
            if 0<=t<=1:
                q=[F(0)]*n; q[j],q[k]=t,1-t; qs.append(q)
    for q in qs:
        if bounds(A,[p,1-p],q)==(v,v):
            return [p,1-p],q,v
    raise ArithmeticError("no dual certificate found")
