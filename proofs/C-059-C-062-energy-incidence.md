# Proof packet: C-059 through C-062

## C-059 - compatible residual Pythagoras

Let `H` be a finite-dimensional real space with SPD weighted inner product `W`, let `C` be a linear subspace, and let `Pi` be the `W`-orthogonal projection onto `C`. For every observation `y in H` and every `e in C`, the two errors are orthogonal:

`||y-e||_W^2 = ||y-Pi y||_W^2 + ||Pi y-e||_W^2`.

This is the projection theorem in declared coordinates. It makes disagreement energy and compatible displacement energy separate exactly. It also proves that `Pi y` is the unique nearest compatible observation.

## C-060 - hierarchical weighted variance decomposition

Fix one real inner-product space for all leaf vectors and use its squared norm at every node. At every node of a finite nonempty grouping tree, retain total weight, weighted mean, and within-node residual energy; leaves have energy zero. For a parent, total energy about its mean equals the sum of child within-energies plus the weighted energy of child means about the parent mean. Induction gives an exact multilevel decomposition. It fails if totals are discarded or if children do not partition the descendant leaves.

## C-061 - sharp weighted amplification

For `A:H->Z` between finite-dimensional weighted Hilbert spaces with positive-definite matrices `W_H,W_Z`, the sharp squared amplification is

`||A||^2 = lambda_max(W_H^{-1/2} A^T W_Z A W_H^{-1/2})`.

Equivalently it is the largest generalized eigenvalue of `A^T W_Z A v=lambda W_H v`. The maximizers are exactly the weighted-unit vectors in the top generalized eigenspace; uniqueness up to scale holds only when the largest eigenvalue is simple. This is the sharp quantity; product bounds remain upper bounds.

## C-062 - incidence rank and certificate kernel

Orient a finite simple within-fiber certificate graph over the reals and let `B` be its signed edge-vertex incidence matrix. The result is independent of orientation; isolated vertices count as singleton components, and an empty edge set gives the zero map. The kernel of `B` consists of vectors constant on connected components, so `dim ker B` equals the number of components and `rank B=m-c`. Connectivity is the special case `c=1`. For a forest, deleting any `k<=|E|` edges raises the component count by exactly `k`; no such universal increment is claimed for cyclic graphs.

## Status

All four results are standard projection, ANOVA, generalized singular-value, and incidence-matrix facts. Their role is architectural: they provide compatible energy accounting and exact certificate diagnostics. Standalone novelty, causality, and external validity remain unclaimed.
