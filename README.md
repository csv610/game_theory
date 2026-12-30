# Game Theory: Strategy, Equilibrium, and Computation

An original undergraduate textbook for mathematics, computer science, economics and engineering. The emphasis is on careful mathematical modeling, proofs, worked calculations, strategic reasoning and experiments in Python.

**[Read the compiled textbook (PDF)](game-theory.pdf)** · **[Curriculum and course alignment](CURRICULUM.md)** · **[Python laboratory](code/README.md)**

Prerequisites: algebra, elementary probability, introductory calculus and basic proof-writing; linear algebra is helpful. No economics prerequisite.

## Table of contents

### Part I — Foundations and equilibrium
1. [What Is a Game?](chapters/01-models.tex)
2. [Dominance and Rationalizability](chapters/02-dominance.tex)
3. [Best Responses and Nash Equilibrium](chapters/03-nash.tex)
4. [Randomization and Mixed Equilibrium](chapters/04-mixed.tex)
5. [Zero-Sum Games and Minimax](chapters/05-zero-sum.tex)
6. [Continuous Strategies and Market Competition](chapters/06-continuous.tex)

### Part II — Time and information
7. [Extensive-Form Games and Backward Induction](chapters/07-extensive.tex)
8. [Imperfect Information and Equilibrium Refinements](chapters/08-imperfect.tex)
9. [Repeated Games, Cooperation, and Reputation](chapters/09-repeated.tex)
10. [Bayesian Games and Private Information](chapters/10-bayesian.tex)
11. [Signaling, Screening, and Asymmetric Information](chapters/11-signaling.tex)
12. [Auctions and Strategic Bidding](chapters/12-auctions.tex)

### Part III — Design, collective decisions, and computation
13. [Mechanism Design and Incentive Compatibility](chapters/13-mechanisms.tex)
14. [Cooperative Games, the Core, and the Shapley Value](chapters/14-cooperative.tex)
15. [Bargaining and Negotiation](chapters/15-bargaining.tex)
16. [Evolutionary Games and Learning](chapters/16-evolution.tex)
17. [Matching Markets and Social Choice](chapters/17-matching.tex)
18. [Computational Game Theory and Research Projects](chapters/18-computation.tex)

### Appendices
- [Mathematical toolkit](appendices/toolkit.tex)
- [Selected exercise solutions](appendices/solutions.tex)
- [Python laboratory guide](appendices/python.tex)
- [Glossary and concept map](appendices/glossary.tex)
- [References](references.tex) and subject index

Every chapter contains definitions or mathematical development, worked examples or proofs, a computational/classroom lab and six exercises (108 exercises in total). Original diagrams are editable TikZ source within the chapters. Selected solutions cover at least four problems per chapter.

## Build

Install a full TeX distribution (TeX Live or MacTeX) with AMS packages, lmodern, PGF/TikZ, microtype, makeindex, listings and latexmk.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The compilation produces main.pdf. The committed reading copy is game-theory.pdf.

## Run the computational companion

Python 3.10+, standard library only.

```sh
python3 -m unittest discover -s code -v
python3 code/demo.py
```

The educational solvers include exact pure and nondegenerate interior 2x2 Nash equilibrium, correlated equilibrium checks, two-row minimax with a dual certificate, backward induction, Bayesian contribution models, VCG, Cournot, auction simulation, bargaining, Shapley value, stability checks, voting, and numerical dynamics.

## Editorial status

First expanded teaching edition, December 2026. This is a complete undergraduate teaching manuscript, not a peer-reviewed publication. Some deeper theorems are stated or sketched rather than proved in full; the code is restricted to the explicitly documented teaching cases. Independent mathematical review, additional diagrams/examples and a complete instructor's solution manual remain desirable. The curriculum was checked against public Stanford, Yale and MIT descriptions; there is no affiliation or endorsement.
