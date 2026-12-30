"""Exact arithmetic utilities for finite two-player matrix games."""
from fractions import Fraction as F

def matrix(A):
    if not A or not A[0] or any(len(r) != len(A[0]) for r in A):
        raise ValueError("expected nonempty rectangular matrix")
    return [[F(x) for x in r] for r in A]

def pair(A, B):
    A, B = matrix(A), matrix(B)
    if (len(A), len(A[0])) != (len(B), len(B[0])):
        raise ValueError("payoff shapes differ")
    return A, B

def prob(p, n):
    p = list(map(F, p))
    if len(p) != n or min(p) < 0 or sum(p) != 1:
        raise ValueError("not a probability vector")
    return p

def pure_nash(A, B):
    A, B = pair(A,B)
    m,n = len(A),len(A[0])
    maxima = [max(A[i][j] for i in range(m)) for j in range(n)]
    return [(i,j) for i in range(m) for j in range(n)
            if A[i][j] == maxima[j] and B[i][j] == max(B[i])]

def pure_dominance(A, B):
    """Iterated strictly dominated pure strategies, original indices retained."""
    A,B = pair(A,B)
    I,J = list(range(len(A))),list(range(len(A[0])))
    trace = []
    while True:
        row = next(((i,k) for i in I for k in I if i!=k
                    and all(A[k][j]>A[i][j] for j in J)),None)
        if row:
            I.remove(row[0]); trace.append(("row",*row)); continue
        col = next(((j,k) for j in J for k in J if j!=k
                    and all(B[i][k]>B[i][j] for i in I)),None)
        if col:
            J.remove(col[0]); trace.append(("column",*col)); continue
        return I,J,trace

def mixed2x2(A,B):
    """Return (p(row0),q(col0)) for a unique interior equilibrium, or None.
    Raise for an identically zero indifference equation (degenerate case).
    Does not enumerate boundary mixed equilibria or equilibrium continua.
    """
    A,B = pair(A,B)
    if len(A)!=2 or len(A[0])!=2:
        raise ValueError("only 2 by 2 matrices supported")
    a,b = A[0]; c,d = A[1]; e,f = B[0]; g,h = B[1]
    denq, denp = a-b-c+d, e-f-g+h
    if (denq==0 and d==b) or (denp==0 and h==g):
        raise ValueError("degenerate indifference: use full support feasibility")
    if denq==0 or denp==0:
        return None
    p,q = (h-g)/denp,(d-b)/denq
    return (p,q) if 0<p<1 and 0<q<1 else None

def mixed_regret(A,B,p,q):
    A,B = pair(A,B)
    m,n=len(A),len(A[0]); p,q=prob(p,m),prob(q,n)
    row=[sum(A[i][j]*q[j] for j in range(n)) for i in range(m)]
    col=[sum(p[i]*B[i][j] for i in range(m)) for j in range(n)]
    return (max(row)-sum(p[i]*row[i] for i in range(m)),
            max(col)-sum(q[j]*col[j] for j in range(n)))

def correlated_regret(A,B,mu):
    """Largest unconditional gain from a recommendation-specific switch."""
    A,B=pair(A,B); mu=matrix(mu); m,n=len(A),len(A[0])
    if len(mu)!=m or len(mu[0])!=n or min(map(min,mu))<0 or sum(map(sum,mu))!=1:
        raise ValueError("not a joint probability matrix")
    row=max(sum(mu[i][j]*(A[k][j]-A[i][j]) for j in range(n))
            for i in range(m) for k in range(m))
    col=max(sum(mu[i][j]*(B[i][k]-B[i][j]) for i in range(m))
            for j in range(n) for k in range(n))
    return row,col
