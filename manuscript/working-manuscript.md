# Canonical Interaction Decomposition

## Working Manuscript

**Checkpoint:** Sprint-020
**Status:** Research draft; not a release
**Promotion status:** Mathematical promotion deferred; model classified Illustrative

This file is the current readable manuscript state. It includes status-labeled working material so progress is visible after each sprint. Inclusion here does not override laboratory audit or promotion decisions.

## 1. Orientation

The project studies representations of a system-level object by indexed component contributions. The present framework is deliberately abstract and finite. Its immediate purpose is to make definitions, assumptions, proof obligations, and limitations explicit before broader construction, uniqueness, approximation, or application claims are attempted.

## 2. Finite Working Baseline

The definitions in this section have **Working** status.

Let `F` be a field, `V` a vector space over `F`, and `N` a finite set of interaction labels. Write `P(N)` for the power set of `N`.

A **system value** is an element `u` of `V`. An **interaction index** is a subset `A` of `N`; its order is `|A|`. A **component family** is a family

```text
(u_A)_(A in P(N))
```

with each `u_A` in `V`.

The component family is an **exact interaction decomposition** of `u` when

```text
u = sum over A in P(N) of u_A.
```

This is only a reconstruction condition. It does not provide a construction rule or imply existence, uniqueness, or canonicity.

For any retained index family `K` contained in `P(N)`, define the truncation and remainder by

```text
t_K = sum over A in K of u_A
r_K = u - t_K.
```

For a nonnegative integer `k`, the order-`k` retained family is

```text
K_k = { A in P(N) : |A| <= k }.
```

## 3. Internally Audited Candidate

### C-001: Finite truncation remainder identity

**Laboratory status:** Audited
**Canonical promotion:** Deferred

Assume `(u_A)_(A in P(N))` is an exact interaction decomposition of `u`. Then every retained index family `K` satisfies

```text
r_K = sum over A in P(N) \setminus K of u_A.
```

#### Proof

Because `N` is finite, `P(N)` is finite. The sets `K` and `P(N) \setminus K` are disjoint and have union `P(N)`. Exact reconstruction therefore gives

```text
u
= sum over A in K of u_A
  + sum over A in P(N) \setminus K of u_A.
```

The first sum is `t_K`. Subtracting `t_K` in the vector space `V` and using `r_K = u - t_K` gives the stated identity.

#### Evidence and limitations

The proof discharged obligations O-001 through O-003. A deterministic counterexample search also passed 834 rational-vector cases, but that computation was not used as deductive proof.

The result assumes an exact decomposition and does not establish that one exists, is unique, is canonical, approximates well, or models any particular domain. The audit was artifact-level rather than independent human peer review.

## 4. Unresolved Foundations

The working manuscript does not yet settle:

- whether the abstract finite model is canonical, illustrative, or temporary;
- how component families should be constructed;
- when a decomposition exists;
- what normalization could yield uniqueness or identifiability;
- which analytic structure supports approximation bounds; or
- which application domains the framework should represent.

## 5. Construction Rules under Investigation

Weighted allocation sets `u_A = alpha_A u` for scalars summing to one. Indexed direct-sum structure yields coordinate components. Baseline allocation places all of `u` in one chosen component. These are working illustrative rules and depend on explicit extra data.

### Candidate C-002

Given scalars `alpha_A` whose finite sum is one, define `u_A = alpha_A u`. Factoring `u` from the finite sum proves exact reconstruction. C-002 is Audited and E-002 passed 16 rational cases. Promotion is deferred because the weights are arbitrary extra data.

## 6. Uniqueness and Identifiability

Exact reconstruction alone is generally non-unique: adding a nonzero vector to one component and subtracting it from another preserves the total. Uniqueness is therefore studied relative to explicit direct-sum admissibility data.

C-003 states that a supplied indexed direct-sum structure gives exactly one admissible exact component family. It is Audited and classified Temporary because it restates the supplied structural assumption.

## 7. Finite Approximation Bound

When `V` is normed, C-004 states

```text
||r_K|| <= sum over A in P(N) \setminus K of ||u_A||.
```

The proof applies the finite triangle inequality to C-001. C-004 is Audited and classified Illustrative; E-004 passed 1022 rational cases.

## 8. Promotion Gate

Sprint-010 deferred promotion pending stable definitions, model-scope confirmation, independent human review, and stable canonical exposition. Until those conditions are met, Sections 2–3 remain visible working material rather than release-ready canonical mathematics.

Sprint-011 obtained external AI review. The reviewer confirmed C-001, found no blocking or major issue, recommended explicit set-difference notation, and classified the finite model as Illustrative. AI review is not human peer review.

Sprint-020 external AI and integrated audit confirmed C-003 and C-004 but found neither suitable for canonical promotion. The central unresolved need is a non-arbitrary, domain-justified construction principle.

## Checkpoint History

- [Sprint-001](checkpoints/Sprint-001.md)
- [Sprint-002](checkpoints/Sprint-002.md)
- [Sprint-003](checkpoints/Sprint-003.md)
- [Sprint-004](checkpoints/Sprint-004.md)
- [Sprint-005](checkpoints/Sprint-005.md)
- [Sprint-006](checkpoints/Sprint-006.md)
- [Sprint-007](checkpoints/Sprint-007.md)
- [Sprint-008](checkpoints/Sprint-008.md)
- [Sprint-009](checkpoints/Sprint-009.md)
- [Sprint-010](checkpoints/Sprint-010.md)
- [Sprint-011](checkpoints/Sprint-011.md)
- [Sprint-012](checkpoints/Sprint-012.md)
- [Sprint-013](checkpoints/Sprint-013.md)
- [Sprint-014](checkpoints/Sprint-014.md)
- [Sprint-015](checkpoints/Sprint-015.md)
- [Sprint-016](checkpoints/Sprint-016.md)
- [Sprint-017](checkpoints/Sprint-017.md)
- [Sprint-018](checkpoints/Sprint-018.md)
- [Sprint-019](checkpoints/Sprint-019.md)
- [Sprint-020](checkpoints/Sprint-020.md)
