import unittest
from fractions import Fraction as F
from normal import *
from zero_sum import *
from dynamic import *
from markets import *
from coalitions import *
from collective import *
from learning import *

class TestNormal(unittest.TestCase):
    def test_coordination(self):
        A=[[4,0],[0,2]]; B=[[2,0],[0,4]]
        self.assertEqual(pure_nash(A,B),[(0,0),(1,1)])
        self.assertEqual(mixed2x2(A,B),(F(2,3),F(1,3)))
        self.assertEqual(mixed_regret(A,B,[F(2,3),F(1,3)],[F(1,3),F(2,3)]),(0,0))
        self.assertEqual(mixed_regret(A,B,[F(1,2)]*2,[F(1,2)]*2),(F(1,2),F(1,2)))
    def test_dominance(self):
        self.assertEqual(pure_dominance([[3,0],[4,1]],[[3,4],[0,1]])[:2],([1],[1]))
    def test_degenerate(self):
        with self.assertRaises(ValueError): mixed2x2([[0,0],[0,0]],[[0,0],[0,0]])
        self.assertEqual(len(pure_nash([[0,0],[0,0]],[[0,0],[0,0]])),4)
    def test_correlated(self):
        self.assertEqual(correlated_regret([[4,0],[0,2]],[[2,0],[0,4]],[[F(1,2),0],[0,F(1,2)]]),(0,0))
    def test_shapes(self):
        with self.assertRaises(ValueError): pure_nash([[1],[2,3]],[[0]])

class TestZeroSum(unittest.TestCase):
    def test_inspection(self):
        p,q,v=solve_two_rows([[4,0],[1,3]])
        self.assertEqual((p,q,v),([F(1,3),F(2,3)],[F(1,2)]*2,2))
    def test_boundary_and_wide(self):
        for A in ([[2,4],[1,3]],[[0,2,5],[4,2,0]],[[1],[5]],[[0,0],[0,0]]):
            p,q,v=solve_two_rows(A)
            self.assertEqual(bounds(A,p,q),(v,v))

class TestDynamic(unittest.TestCase):
    def test_entry(self):
        t=Decision(0,{"out":Terminal((0,5)),"in":Decision(1,{"cut":Terminal((-2,1)),
                                                           "accommodate":Terminal((3,3))})})
        self.assertEqual(backward(t),((3,3),{("in",):"accommodate",():"in"}))
    def test_chance(self):
        self.assertEqual(backward(Chance({"a":(F(1,3),Terminal((3,))),
                                          "b":(F(2,3),Terminal((0,)))}))[0],(1,))
    def test_threshold(self):
        self.assertEqual(grim_threshold(5,3,1),F(1,2))
        self.assertEqual(tournament(grim,always_d,3)[0],(2,7))
    def test_bargaining(self):
        self.assertEqual(rubinstein(F(9,10),F(4,5)),(F(5,7),F(2,7)))

class TestMarkets(unittest.TestCase):
    def test_cournot(self):
        self.assertEqual(cournot(100,1,10,2),(30,40,900))
    def test_bayes(self):
        self.assertIn(((1,0),(1,0)),bayesian_contribution([2,5],[[F(1,4)]*2]*2,6))
        self.assertNotIn(((1,0),(1,0)),bayesian_contribution([2,5],[[F(2,5),F(1,10)],[F(1,10),F(2,5)]],6))
    def test_auction(self):
        d=auction_experiment(3,20000,17)
        for a in ("first","second"):
            self.assertLess(abs(d[a]["mean"]-d["benchmark"]),4*d[a]["se"])
        self.assertEqual(d,auction_experiment(3,20000,17))
    def test_vcg(self):
        true=[[0,9],[0,6],[0,1],[0,-10]]
        x,p,w=vcg(true);self.assertEqual((x,p[:3],w),(1,[3,0,0],6))
        for r in range(-3,15):
            y,q,_=vcg([[0,r]]+true[1:])
            self.assertGreaterEqual(true[0][x]-p[0],true[0][y]-q[0])

class TestCollective(unittest.TestCase):
    def test_shapley(self):
        N="ABC";v={s:int(len(s)>=2) for s in subsets(N)}
        x=shapley(N,v);self.assertEqual(x,{i:F(1,3) for i in N})
        self.assertEqual(sum(x.values()),1)
        self.assertTrue(core_violations(N,v,x)["blockers"])
    def test_shapley_asymmetric(self):
        v={frozenset(s):x for s,x in zip(["","A","B","C","AB","AC","BC","ABC"],[0,2,1,0,6,4,2,9])}
        x=shapley("ABC",v);self.assertEqual(x,{"A":F(9,2),"B":3,"C":F(3,2)})
        self.assertEqual(core_violations("ABC",v,x),{"efficiency_gap":0,"blockers":{}})
    def test_match(self):
        A={"a1":["b1","b2","b3"],"a2":["b1","b3","b2"],"a3":["b2","b1","b3"]}
        B={"b1":["a2","a1","a3"],"b2":["a1","a3","a2"],"b3":["a3","a2","a1"]}
        m,n=deferred_acceptance(A,B)
        self.assertEqual(m,{"a1":"b2","a2":"b1","a3":"b3"})
        self.assertEqual(blocking_pairs(A,B,m),[])
        self.assertLessEqual(n,9)
    def test_voting(self):
        r=[list("ABC"),list("BCA"),list("CAB")]
        self.assertEqual(borda(r),{"A":3,"B":3,"C":3})
        self.assertEqual(condorcet(r),[])

class TestLearning(unittest.TestCase):
    def test_replicator(self):
        for x in (0.1,0.9):
            self.assertLess(abs(replicator(2,6,x,3000)[-1]-1/3),1e-6)
    def test_fictitious(self):
        p,q,(lo,hi)=fictitious_play([[1,-1],[-1,1]],2000)
        self.assertEqual(sum(p),1);self.assertEqual(sum(q),1)
        self.assertTrue(lo<=0<=hi);self.assertLess(hi-lo,F(1,10))

if __name__=="__main__": unittest.main()
