# Proof packet: C-047 through C-050

## Outcome

The cycle establishes four finite locality results, numbered C-047 through C-050. They are useful organizing results, but this packet makes no novelty claim. The terminology remains ordinary incidence-algebra, lower-ideal, equalizer, projection, and Kronecker-product language.

## C-047 - lower-ideal restriction naturality

Let P be a finite poset, D a lower ideal, Z_P its zeta operator, and M_P its Mobius inverse. For primitive data a and cumulative data f=Z_P a,

    M_D(f restricted to D) = a restricted to D.

For x in D, every y <= x also lies in D. Thus the interval [y,x] and its Mobius coefficient are unchanged by restriction. An arbitrary induced subposet does not suffice: on the chain 0<1<2, restriction to {1,2} loses the contribution at 0.

Precisely, D is a down-set: x in D and y <= x imply y in D. For f(x)=sum_{y<=x}a(y), every summand used at x in D lies in D. Moreover [u,v]_D=[u,v]_P for u,v in D. The defining recursion for the Mobius function on this identical interval gives mu_D(u,v)=mu_P(u,v). Hence

    (M_D(f|D))(x) = sum_{y<=x} mu_P(y,x)f(y) = a(x).

Under a linear extension listing D first, Z_P has block form [[Z_D,0],[B,C]], so its inverse has upper-left block M_D. On the positive chain example D={0,1}, restriction succeeds. On D={1,2}, which is not a down-set, it fails unless a(0)=0.

## C-048 - compatible finite gluing

Let lower ideals D_i cover P. If functions f_i on D_i agree on every overlap, there is a unique global f on P with f|D_i=f_i. C-047 implies the local primitives M_Di f_i agree on overlaps and glue to M_P f. This is finite function gluing plus restriction naturality; it is not presented as a new sheaf theorem.

Here cover means union_i D_i=P. Define f(x)=f_i(x) for any i with x in D_i. Such an i exists; if two choices exist, pairwise overlap agreement makes their values equal. This proves existence and uniqueness pointwise. Each intersection D_i intersect D_j is again a down-set. Applying C-047 first in D_i and then on the intersection shows the local primitives agree there. No connectedness, nonempty-overlap, or higher cocycle hypothesis is required for scalar-valued functions.

## C-049 - projected overlap correction

Represent repeated chart observations in a finite Euclidean space H and let E be the linear subspace of overlap-compatible observations. Orthogonal projection Pi_E is nonexpansive:

    ||Pi_E y - e||_2 <= ||y-e||_2 for every e in E.

After correction, each local primitive error is bounded by ||M_Di|| times its corrected cumulative error. Summing squared chart bounds gives a valid cover-level estimate. This is a sufficient bound under the stated Euclidean projection and chosen aggregation; no optimality or norm-independent claim is made.

Explicitly, H is the direct sum of one Euclidean coordinate space per chart occurrence, with the standard l2 inner product. E consists of vectors whose repeated coordinates for the same poset element are equal; it is a closed linear subspace. For compatible truth e in E, corrected data c=Pi_E y satisfy ||c-e||_2<=||y-e||_2. With r_i=(c-e)|D_i and the induced l2 operator norm,

    ||M_Di r_i||_2 <= ||M_Di||_(2->2) ||r_i||_2.

The sum of the squared right sides is a sufficient chart-aggregated bound. It is not asserted to be the smallest possible global bound.

## C-050 - product locality

Products of lower ideals are lower ideals in product posets. On a full product chart, zeta and Mobius matrices factor as Kronecker products. Consequently any multiplicative matrix norm factors the corresponding local amplification budget. Deleted-product domains require direct inversion and are not covered by the factorization statement.

The product order is coordinatewise. A non-rectangular product domain is a proper down-set of P1 x P2 that cannot be written D1 x D2 for down-sets Di. Its zeta matrix need not be a Kronecker product, so C-050 makes no factorization claim there.

## Algorithms and evidence

Local inversion costs one recurrence update per comparable pair internal to each chart. Compatibility checking costs one equality comparison per repeated chart occurrence after the first. These are baseline counts, not lower bounds. The executable check verifies Boolean lower ideals, the minimal non-lower-ideal counterexample, exact gluing, Euclidean projection contraction, and product factorization.

## Prior-art and interpretation boundary

The source audit classifies C-047--C-050 as standard finite consequences unless a direct literature comparison later isolates a genuinely new residual. The application packet is descriptive: locality can reduce work when inputs arrive on compatible lower ideals, but it implies neither statistical independence nor causality.
