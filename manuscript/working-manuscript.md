# Canonical Interaction Decomposition

## Working Manuscript

**Checkpoint:** Sprint-100
**Status:** Research draft; not a release
**Promotion status:** Classical finite set-function results admitted for bounded supporting exposition; project-level synthesis deferred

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

The original abstract model remains illustrative. The finite set-function
extension now supplies one explicit construction, but the manuscript does not
yet settle:

- whether that construction is appropriate beyond the fixed subset-sum model;
- which application semantics justify treating coefficients as interactions;
- how stable the coefficients are under noisy or estimated set-function data;
- when sparse recovery is preferable to exact inversion;
- which stronger approximation estimates hold under additional structure; or
- what independent expert review is required before release.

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

## 9. Finite Set Functions and Möbius Components

Let `N` be finite and let `f : P(N) -> V` be a vector-valued set function.
For every `A contained in N`, define

```text
m_f(A) = sum over B contained in A of (-1)^(|A|-|B|) f(B).
```

This is the classical Boolean-lattice Möbius transform. It supplies a
non-arbitrary coefficient rule once the subset order and empty-set baseline
are fixed. The manuscript makes no novelty claim for this construction.

### 9.1 Reconstruction and uniqueness

For every `S contained in N`, finite binomial cancellation gives

```text
f(S) = sum over A contained in S of m_f(A).
```

The coefficients are unique among families satisfying this subset-sum
reconstruction rule. This is transform-relative uniqueness, not a claim that
all applications must adopt the rule.

### 9.2 Order truncation

At the full set, retain coefficients with `|A| <= k`. The remainder is the
sum of coefficients above order `k`; in a normed codomain its norm is at most
the sum of their norms. This is a finite triangle-inequality bound and does not
provide an asymptotic convergence rate.

### 9.3 Relabeling and finite differences

The coefficient rule commutes with bijective relabeling of the ground set.
Moreover, `m_f(A)` equals the iterated finite difference `Delta_A f(empty)`
under the stated sign convention. Neither fact supplies causal semantics.

### 9.4 Worked example and limitations

The audited example on three labels has a baseline, three singleton terms, one
pair term, and one triple term. It demonstrates recovery and truncation while
keeping interpretation explicitly illustrative. C-005 through C-009 are
Audited and available for bounded supporting exposition. Independent human
review, a validated application contract, stability under noisy data, and any
broader synthesis remain unresolved.

## 10. Working Application Contract

Let `N` be a finite feature set, `x` a fixed target, and `P` a complete
coalition-evaluation protocol. The protocol defines

```text
v_P,x : P(N) -> V,
```

where `v_P,x(S)` is the reported output when coalition `S` is evaluated at
`x`. The protocol must specify how absent features are handled, including any
fixed reference values or reference distribution.

The coefficient

```text
m_P,x(A)
= sum over B contained in A
  (-1)^(|A|-|B|) v_P,x(B)
```

is a protocol-relative algebraic interaction. It is not, without additional
assumptions, a causal effect, an intrinsic model property, a statistical
interaction parameter, or a measure of practical importance.

This contract has Working status. Sprint-051 admitted no theorem and promoted
no application conclusion.

## 11. Finite Stability

If two finite set functions differ by at most `delta` uniformly, their
coefficient on `A` differs by at most

```text
2^|A| delta.
```

The factor follows from the `2^|A|` alternating terms and is sharp for scalar
data. Stability is therefore finite and explicit but deteriorates
exponentially with interaction order.

## 12. Averaging-Operator Foundations

Let `X=product_i X_i` carry a finite product probability measure and let
`H=L^2(X)`. For `A contained in N`, `E_A` retains coordinates in `A`
and averages the complement. The audited operator algebra is

```text
E_A E_B = E_(A intersection B).
```

Each `E_A` is a self-adjoint projection. Product independence is essential;
an explicit perfectly dependent two-coordinate model violates the intersection
composition law.

## 13. Canonical Orthogonal Components

Define

```text
Pi_A = sum over B contained in A
       (-1)^(|A|-|B|) E_B.
```

The `Pi_A` are mutually orthogonal projections summing to the identity.
Every `f in H` therefore has the unique expansion

```text
f = sum over A contained in N of Pi_A f,
```

with Parseval identity and exact order-tail energy decomposition. The
construction is canonical relative to the product measure and its
coordinate-retention operators.

## 14. Operator/Möbius Bridge

For fixed `f`, the Hilbert-valued set function `F_f(A)=E_Af` has Möbius
coefficient

```text
m_F(A)=Pi_Af.
```

Thus the operator and Boolean-lattice formulations are exactly compatible.
Measure-preserving relabelings transport the components naturally.

## 15. Sprint-100 Readiness Decision

C-010 through C-015 are Audited and suitable for bounded canonical
exposition. The synthesis is rigorous, but it substantially organizes
classical conditional-expectation, ANOVA/Hoeffding, orthogonal-projection, and
Möbius-inversion structures. The reserved final title remains deferred pending
independent expert review and a genuinely new unifying consequence.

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
- [Sprint-021](checkpoints/Sprint-021.md) through [Sprint-050](checkpoints/Sprint-050.md)
- [Sprint-051](checkpoints/Sprint-051.md)
- [Sprint-052](checkpoints/Sprint-052.md) through [Sprint-100](checkpoints/Sprint-100.md)
