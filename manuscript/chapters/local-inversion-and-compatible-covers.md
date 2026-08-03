# Local inversion and compatible covers

Global inversion is not always the right first picture. When cumulative data arrive on lower ideals, the order itself tells us which pieces can be inverted without importing missing ancestors.

## Restriction

For a finite poset P and lower ideal D, Mobius inversion commutes with restriction to D. The reason is small and decisive: every interval ending inside D is already contained in D. This is C-047.

In symbols, x in D and y<=x imply y in D. Thus the cumulative sum at x uses no primitive value outside D, and the interval recursion gives the same Mobius coefficient locally and globally. A linear extension listing D first shows the same fact as a triangular matrix block identity.

## Gluing

A finite cover by lower ideals supports exact reconstruction when local cumulative values agree on overlaps. The values glue uniquely; local inversion then agrees on overlaps and reconstructs the global primitive field. This is C-048. It combines ordinary function gluing with C-047.

The proof is pointwise. Choose any chart containing x and use its value. Pairwise agreement makes the choice irrelevant. This remains true for disconnected covers and requires no geometric connectivity hypothesis.

## Noisy overlaps

When repeated observations disagree, exact gluing is impossible. In Euclidean coordinates we first project the repeated observation vector onto the compatibility subspace. Orthogonal projection cannot increase distance to any compatible truth. Local Mobius matrices then propagate the corrected error through explicit operator norms. C-049 is this qualified bound, not a claim of optimality across norms.

The Euclidean norm is the standard l2 norm on the direct sum of chart occurrences, and local matrix norms are the induced l2 operator norms. The error is measured after projection. No smallest-bound claim is made.

## Products

Products of lower ideals remain lower ideals. On full product charts, zeta and Mobius operators factor as Kronecker products, so multiplicative norm budgets factor as well. This is C-050. Algebraic product structure must not be read as statistical independence.

The order is coordinatewise. A non-rectangular down-set inside a product is outside the factorization claim and must be inverted directly.

The executable packet includes the smallest failure outside a lower ideal. That counterexample matters as much as the positive statements: locality is licensed by downward closure, not merely by taking an induced subposet.
