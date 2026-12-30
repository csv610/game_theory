"""Finite perfect-information trees, repetition, and bargaining."""
from fractions import Fraction as F
from dataclasses import dataclass

@dataclass(frozen=True)
class Terminal:
    payoffs: tuple

@dataclass(frozen=True)
class Decision:
    player: int
    actions: dict

@dataclass(frozen=True)
class Chance:
    branches: dict  # action -> (probability, subtree)

def backward(node):
    """Return exact vector and complete chosen decision plan keyed by histories.
    Unique paths are tuples of action labels. Ties use insertion order.
    """
    policy={}
    def visit(x,path):
        if isinstance(x,Terminal):
            if not x.payoffs: raise ValueError("empty payoff vector")
            return tuple(map(F,x.payoffs))
        if isinstance(x,Decision):
            if not x.actions: raise ValueError("no actions")
            results={a:visit(child,path+(a,)) for a,child in x.actions.items()}
            lengths={len(v) for v in results.values()}
            if len(lengths)!=1 or not 0<=x.player<next(iter(lengths)):
                raise ValueError("inconsistent payoff vector or player")
            a=max(results,key=lambda a:results[a][x.player])
            policy[path]=a
            return results[a]
        if isinstance(x,Chance):
            if not x.branches: raise ValueError("empty chance node")
            weights={a:F(p) for a,(p,_) in x.branches.items()}
            if min(weights.values())<0 or sum(weights.values())!=1:
                raise ValueError("invalid chance probabilities")
            vals={a:visit(c,path+(a,)) for a,(_,c) in x.branches.items()}
            lengths={len(v) for v in vals.values()}
            if len(lengths)!=1: raise ValueError("inconsistent payoff vector")
            return tuple(sum(weights[a]*v[i] for a,v in vals.items())
                         for i in range(next(iter(lengths))))
        raise TypeError("unknown node")
    return visit(node,()),policy

def grim_threshold(T,R,P):
    T,R,P=map(F,(T,R,P))
    if not T>R>P: raise ValueError("requires T>R>P")
    return (T-R)/(T-P)

def tournament(s1,s2,rounds=10,T=5,R=3,P=1,S=0):
    """Policies are functions of own and opponent histories (tuples)."""
    if rounds<1 or not T>R>P>S: raise ValueError("invalid dilemma")
    h1,h2=[],[]
    score=[0,0]
    pay={("C","C"):(R,R),("D","C"):(T,S),("C","D"):(S,T),("D","D"):(P,P)}
    for _ in range(rounds):
        a=s1(tuple(h1),tuple(h2)); b=s2(tuple(h2),tuple(h1))
        x,y=pay[a,b]; score[0]+=x; score[1]+=y
        h1.append(a); h2.append(b)
    return tuple(score),(tuple(h1),tuple(h2))

def always_c(own,opp): return "C"
def always_d(own,opp): return "D"
def grim(own,opp): return "D" if "D" in own or "D" in opp else "C"

def rubinstein(d1,d2):
    d1,d2=F(d1),F(d2)
    if not 0<d1<1 or not 0<d2<1: raise ValueError("discounts in (0,1)")
    x=(1-d2)/(1-d1*d2)
    return x,1-x
