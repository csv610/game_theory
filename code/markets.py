"""Cournot, Bayesian public contribution, auctions, and VCG."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
from random import Random
from statistics import mean,stdev

def cournot(a,b,c,n):
    a,b,c=map(F,(a,b,c))
    if a<=c or b<=0 or not isinstance(n,int) or n<1:
        raise ValueError("requires a>c, b>0 and integer n>=1")
    q=(a-c)/(b*(n+1)); p=a-b*n*q
    return q,p,(p-c)*q

def bayesian_contribution(costs,prior,benefit):
    """Two agents, same type-indexed costs, arbitrary joint rational prior."""
    costs=list(map(F,costs)); benefit=F(benefit)
    n=len(costs)
    prior=[[F(p) for p in row] for row in prior]
    if n==0 or len(prior)!=n or any(len(row)!=n for row in prior):
        raise ValueError("prior shape")
    if min(map(min,prior))<0 or sum(map(sum,prior))!=1:
        raise ValueError("invalid prior")
    plans=list(product((0,1),repeat=n)); equilibria=[]
    for a,b in product(plans,repeat=2):
        ok=True
        for i,j in product(range(2),range(n)):
            masses=prior[j] if i==0 else [prior[k][j] for k in range(n)]
            if sum(masses)==0: continue
            mine,opp=(a,b) if i==0 else (b,a)
            gain=benefit*sum(masses[k]*(1-opp[k]) for k in range(n))-costs[j]*sum(masses)
            if (mine[j]==1 and gain<0) or (mine[j]==0 and gain>0):
                ok=False; break
        if ok: equilibria.append((a,b))
    return equilibria

def auction_experiment(n,trials=10000,seed=2026):
    if n<2 or trials<2: raise ValueError("n>=2 and trials>=2")
    rng=Random(seed); fp,sp=[],[]
    for _ in range(trials):
        values=sorted(rng.random() for _ in range(n))
        fp.append((n-1)/n*values[-1]); sp.append(values[-2])
    def summary(a): return {"mean":mean(a),"se":stdev(a)/sqrt(trials)}
    return {"n":n,"trials":trials,"seed":seed,"first":summary(fp),
            "second":summary(sp),"benchmark":(n-1)/(n+1)}

def vcg(values):
    """Rows are agents, columns are common outcome set; pivot transfers.
    All rows are treated as agents for transfer calculation; a fixed cost
    row may be included, with its own transfer ignored in the application.
    """
    val=[[F(x) for x in r] for r in values]
    if not val or not val[0] or any(len(r)!=len(val[0]) for r in val):
        raise ValueError("rectangular nonempty values required")
    welfare=[sum(r[j] for r in val) for j in range(len(val[0]))]
    x=max(range(len(welfare)),key=welfare.__getitem__)
    payments=[]
    for r in val:
        without=[w-v for w,v in zip(welfare,r)]
        payments.append(max(without)-without[x])
    return x,payments,welfare[x]
