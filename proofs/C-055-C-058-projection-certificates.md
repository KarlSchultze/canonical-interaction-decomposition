# Proof packet: C-055 through C-058

## C-055 - pointwise projection blocks

The repeated-observation space is the weighted orthogonal direct sum of occurrence fibers H_x. Compatibility projection is the direct sum of blocks P_x=1 w_x^T/(1^T w_x). Each block is idempotent and self-adjoint in its weighted inner product. For a fiber of size greater than one its spectrum is {1,0}, with multiplicities 1 and m-1. A singleton block is the identity, so its spectrum is {1} and its zero eigenspace has dimension zero. Globally, eigenvalue 1 has multiplicity equal to the number of fibers and eigenvalue 0 has multiplicity N minus that number. The weighted operator norm is one.

## C-056 - associative weighted consensus

Use a rooted grouping tree. At every internal node, the children are nonempty and partition that node's descendant leaves. If each child passes both its exact weighted mean and total weight, taking the weighted mean of child means equals the one-stage weighted mean. The identity follows by expanding the two sums. Discarding group totals makes the statement false for unequal totals. Thus compatible projection may be computed hierarchically without changing its result only when aggregate weights travel with aggregate values.

## C-057 - global quadratic error operator

Let Pi:H->H be compatibility projection, let C=im(Pi) subset H carry the restricted weighted inner product, and let M:C->Z be the typed local inversion operator. Read A=M Pi:H->Z through the corestriction of Pi to C. Hence ||Ae||<=||M||||Pi||||e|| in compatible induced norms, with ||Pi||=1. If H and Z are finite-dimensional weighted Hilbert spaces with positive-definite matrices W_H and W_Z, then A*=W_H^{-1}A^T W_Z and ||A||^2 is the largest generalized eigenvalue of A^T W_Z A v=lambda W_H v. Replacing ||A|| by ||M||||Pi|| is a computable but possibly loose upper bound. No claim of a new spectral theorem is made.

## C-058 - minimal pairwise graph certificates

For each point x, build a simple loop-free graph whose vertices are its occurrences and whose edges compare equality only within that fiber. Equality on every edge forces equality throughout the fiber exactly when the graph is connected. A connected graph on m_x vertices has at least m_x-1 edges, and every tree attains the bound. Summed over fibers, the minimum within this pairwise graph-certificate model is N-|P|. This is narrower than a universal information-theoretic or randomized lower bound.

## Status

All four results are standard finite linear algebra, weighted averaging, and graph connectivity consequences. Executable checks cover idempotence, weighted self-adjointness, spectrum, grouped averaging, the exact quadratic form, and certificate counts. Novelty, empirical validity, and causal interpretation remain unclaimed.
