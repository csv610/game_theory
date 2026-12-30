"""Transparent numerical teaching implementations."""
from normal import matrix
from zero_sum import bounds
from fractions import Fraction as F

def replicator(V,C,x,steps=1000,dt=0.01):
    """Euler integration of hawk-dove ODE; reject invalid steps, no clipping."""
    if not 0<=x<=1 or not 0<V<C or steps<0 or dt<=0:
        raise ValueError("invalid parameters")
    history=[float(x)]
    for _ in range(steps):
        x=x+dt*x*(1-x)*(V-C*x)/2
        if not 0<=x<=1: raise ArithmeticError("reduce integration step")
        history.append(x)
    return history

def fictitious_play(A,rounds=1000):
    """Simultaneous best replies to past empirical frequencies; initial
    beliefs are uniform, ties resolved by lowest index."""
    A=matrix(A); m,n=len(A),len(A[0])
    if rounds<1: raise ValueError("positive rounds required")
    counts_r=[0]*m; counts_c=[0]*n
    for t in range(rounds):
        p=[F(v,t) for v in counts_r] if t else [F(1,m)]*m
        q=[F(v,t) for v in counts_c] if t else [F(1,n)]*n
        i=max(range(m),key=lambda i:sum(A[i][j]*q[j] for j in range(n)))
        j=min(range(n),key=lambda j:sum(p[i]*A[i][j] for i in range(m)))
        counts_r[i]+=1; counts_c[j]+=1
    p=[F(v,rounds) for v in counts_r]; q=[F(v,rounds) for v in counts_c]
    return p,q,bounds(A,p,q)
