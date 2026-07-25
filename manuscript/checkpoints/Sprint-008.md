# Working Manuscript after Sprint-008

## Status

Historical working draft. C-001 was marked Proof complete but had not yet been audited.

## Candidate C-001

Under the finite baseline and exact reconstruction assumption,

```text
r_K = sum over A in P(N) \ K of u_A.
```

## Proof Draft

The finite sets `K` and `P(N) \ K` form a disjoint partition of `P(N)`. Exact reconstruction therefore splits as

```text
u
= sum over A in K of u_A
  + sum over A in P(N) \ K of u_A.
```

Subtracting the retained sum `t_K` and applying the definition `r_K = u - t_K` gives the candidate identity.

## Computational Check

E-001 found no counterexample in 834 deterministic rational-vector cases. This supported adversarial review but was not used as proof.

## Next Manuscript Need

Audit the statement, dependencies, proof, boundary cases, and evidence record.
