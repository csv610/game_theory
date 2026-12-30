"""One-to-one matching and ranked voting with complete strict preferences."""
from collections import deque

def validate(A,B):
    if not A or len(A)!=len(B): raise ValueError("equal nonempty sides required")
    if any(len(r)!=len(B) or set(r)!=set(B) for r in A.values()):
        raise ValueError("invalid proposer ranking")
    if any(len(r)!=len(A) or set(r)!=set(A) for r in B.values()):
        raise ValueError("invalid receiver ranking")

def deferred_acceptance(A,B):
    validate(A,B); free=deque(A); nextidx={a:0 for a in A}
    rank={b:{a:i for i,a in enumerate(r)} for b,r in B.items()}
    held={}; proposals=0
    while free:
        a=free.popleft()
        b=A[a][nextidx[a]]; nextidx[a]+=1; proposals+=1
        if b not in held: held[b]=a
        elif rank[b][a]<rank[b][held[b]]:
            free.append(held[b]); held[b]=a
        else: free.append(a)
    return {a:b for b,a in held.items()},proposals

def blocking_pairs(A,B,match):
    validate(A,B)
    if set(match)!=set(A) or set(match.values())!=set(B):
        raise ValueError("not a bijection")
    inverse={b:a for a,b in match.items()}
    return [(a,b) for a in A for b in B if b!=match[a]
            and A[a].index(b)<A[a].index(match[a])
            and B[b].index(a)<B[b].index(inverse[b])]

def ballots(rankings):
    if not rankings or not rankings[0]: raise ValueError("need voters and alternatives")
    alts=list(rankings[0])
    if any(len(r)!=len(alts) or len(set(r))!=len(alts)
           or set(r)!=set(alts) for r in rankings):
        raise ValueError("complete strict rankings required")
    return alts

def borda(rankings):
    alts=ballots(rankings)
    return {a:sum(len(alts)-1-r.index(a) for r in rankings) for a in alts}

def condorcet(rankings):
    alts=ballots(rankings)
    return [a for a in alts if all(a==b or 2*sum(r.index(a)<r.index(b)
            for r in rankings)>len(rankings) for b in alts)]
