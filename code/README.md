# Computational laboratory

Requires Python 3.10+. No external dependencies. From repository root:

```sh
python3 -m unittest discover -s code -v
python3 code/demo.py
```

Use `PYTHONPATH=code` for interactive imports. Row and column labels use zero-based indices. Matrix payoffs are row-major for both players. Pass integers or Fraction objects for exact rational inputs; floats are converted to their exact binary rational values, not approximate decimal rationals.

| Module | Functions and scope |
|---|---|
| normal.py | pure_nash, pure_dominance, mixed2x2, mixed_regret, correlated_regret |
| zero_sum.py | solve_two_rows (arbitrary number of columns), bounds |
| dynamic.py | Decision/Chance/Terminal, backward, tournament, grim_threshold, rubinstein |
| markets.py | cournot, bayesian_contribution, auction_experiment, vcg |
| coalitions.py | subsets, shapley, core_violations |
| collective.py | deferred_acceptance, blocking_pairs, borda, condorcet |
| learning.py | two-type hawk-dove Euler integration; finite-run zero-sum fictitious play |
| demo.py | reproducible worked examples |
| test_game_theory.py | tests of exact results, invariants, and numerical benchmarks |

Limitations: pure dominance does not test dominance by mixtures. Mixed2x2 handles unique interior solutions only, raises on a degenerate indifference equation, and does not enumerate boundary mixed continua. The minimax routine supports two rows only. Backward induction supports perfect-information trees (not information sets). Bayesian contribution and Shapley enumeration grow exponentially. Matching assumes equal-sized complete strict lists. VCG assumes an outcome set common to all agents; removing an agent must be meaningful on that set. Replicator integration can require smaller time steps. Fictitious play returns empirical mixtures and their certified bounds, not an exact equilibrium guarantee. Auction simulation uses the specific independent uniform private-values equilibrium bids derived in Chapter 12.

All 21 tests pass in the verified Python environment. See the textbook for proofs, assumptions and further exercises.
