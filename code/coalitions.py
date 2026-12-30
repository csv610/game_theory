"""Transferable utility coalition games with exact rational values."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial

def subsets(N):
    for k in range(len(N)+1):
        for S in combinations(N,k): yield frozenset(S)

def validate(N,v):
    N=tuple(N)
    if not N or len(set(N))!=len(N): raise ValueError("distinct players required")
    out={frozenset(k):F(x) for k,x in v.items()}
    if set(out)!=set(subsets(N)) or out[frozenset()]!=0:
        raise ValueError("need all subsets and v(empty)=0")
    return N,out

def shapley(N,v):
    N,v=validate(N,v); n=len(N); result={}
    for i in N:
        result[i]=sum(F(factorial(len(S))*factorial(n-len(S)-1),factorial(n))
                      *(v[S|{i}]-v[S]) for S in subsets([j for j in N if j!=i]))
    return result

def core_violations(N,v,x):
    N,v=validate(N,v)
    if set(x)!=set(N): raise ValueError("allocation keys")
    x={i:F(a) for i,a in x.items()}
    blockers={S:v[S]-sum(x[i] for i in S) for S in subsets(N)
              if sum(x[i] for i in S)<v[S]}
    return {"efficiency_gap":sum(x.values())-v[frozenset(N)],"blockers":blockers}
