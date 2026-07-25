# Working Manuscript after Sprint-006

## Status

Historical working draft. Definitions were at Working status and were not promotion-approved.

## Finite Baseline

Let `F` be a field, `V` a vector space over `F`, and `N` a finite set of interaction labels. Let `P(N)` denote the power set of `N`.

A system value is an element `u` of `V`. A component family is a family `(u_A)_(A in P(N))` with each `u_A` in `V`.

The family is an exact interaction decomposition of `u` when

```text
u = sum over A in P(N) of u_A.
```

For a retained family `K` contained in `P(N)`, define

```text
t_K = sum over A in K of u_A
r_K = u - t_K.
```

## Limitations

These definitions asserted no existence, uniqueness, canonical construction, convergence, approximation quality, or domain-specific interpretation.

## Next Manuscript Need

Admit a bounded candidate statement against this baseline.
