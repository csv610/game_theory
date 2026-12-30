from fractions import Fraction as F
from normal import pure_nash,mixed2x2,mixed_regret
from zero_sum import solve_two_rows
from dynamic import Decision,Terminal,backward,grim_threshold,rubinstein
from markets import cournot,auction_experiment,bayesian_contribution
from coalitions import shapley,subsets
from collective import deferred_acceptance,borda,condorcet
from learning import replicator,fictitious_play

def main():
    A=[[4,0],[0,2]]; B=[[2,0],[0,4]]
    p,q=mixed2x2(A,B)
    print("Coordination:",pure_nash(A,B),p,q,mixed_regret(A,B,[p,1-p],[q,1-q]))
    print("Minimax:",solve_two_rows([[4,0],[1,3]]))
    entry=Decision(0,{"out":Terminal((0,5)),"enter":Decision(1,
                {"cut":Terminal((-2,1)),"accommodate":Terminal((3,3))})})
    print("Entry:",backward(entry))
    print("Grim threshold:",grim_threshold(5,3,1))
    print("Cournot:",cournot(100,1,10,2))
    print("Bayesian prototype:",bayesian_contribution([2,5],[[F(1,4)]*2]*2,6))
    print("Auctions:",auction_experiment(3))
    N="ABC"; v={S:int(len(S)>=2) for S in subsets(N)}
    print("Majority Shapley:",shapley(N,v))
    print("Rubinstein:",rubinstein(F(9,10),F(4,5)))
    print("Hawk frequency:",replicator(2,6,0.9)[-1])
    rankings=[list("ABC"),list("BCA"),list("CAB")]
    print("Voting:",borda(rankings),condorcet(rankings))
    print("Fictitious play:",fictitious_play([[1,-1],[-1,1]],1000))
if __name__=="__main__": main()
