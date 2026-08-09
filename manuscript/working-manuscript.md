# Canonical Interaction Decomposition

## Working manuscript after Sprint-302

Karl Schultze

Research draft

---

## Preface

This manuscript began with a simple question.

When a system is built from many possible coalitions, can its total response be
separated into the part carried by each coalition?

The first answer is algebraic. A table indexed by subsets can be inverted. The
second answer is geometric. Under the right projection law, the recovered
pieces are orthogonal. The third answer is more cautious. Once the law is only
approximate, or once the table is interpreted causally, the conclusions change.

The distinction matters.

This is a research draft, not a declaration of a new grand theorem. Its purpose
is to place the exact results, their limits, and the unresolved questions in
one readable line of thought. The strongest claims are proved here or reduced
to explicit assumptions. Claims of novelty remain open until the literature
record is complete.

The presentation is modest on purpose. We begin with the finite Boolean case,
where every step can be seen. Then we move to finite meet-semilattices,
dependent information, stability, computation, and approximation.

---

## 1. The question before the notation

Let \(I\) be a finite set of labels. For every coalition \(A\subseteq I\), we
observe a value \(F(A)\).

The value \(F(A)\) may be a number, a vector, a function, or an operator. At
first, its meaning does not matter. What matters is the order supplied by
containment: every smaller coalition sits below every larger one.

We seek components \(D(A)\) satisfying

\[
F(A)=\sum_{B\subseteq A}D(B).
\]

This says that the value at \(A\) contains exactly the contributions indexed by
its subcoalitions. The question is whether those contributions are determined,
and what additional structure they inherit.

---

## 2. Boolean inversion

The answer to the first question is Möbius inversion:

\[
D(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}F(B).
\]

### Theorem 2.1 — exact reconstruction and uniqueness

For every function \(F:2^I\to V\) into an abelian group \(V\), the displayed
formula defines the unique family \(D\) for which

\[
F(A)=\sum_{B\subseteq A}D(B)
\]

holds for every \(A\subseteq I\).

### Proof

Substitute the formula for \(D\):

\[
\sum_{B\subseteq A}D(B)
=
\sum_{B\subseteq A}\sum_{C\subseteq B}
(-1)^{|B|-|C|}F(C).
\]

For fixed \(C\subseteq A\), its coefficient is

\[
\sum_{C\subseteq B\subseteq A}(-1)^{|B|-|C|}
=(1-1)^{|A|-|C|}.
\]

This is \(1\) when \(C=A\) and \(0\) otherwise. Reconstruction follows.
Uniqueness follows by induction over \(|A|\), or by applying the same inverse
to any second reconstruction.

Nothing probabilistic has been used. Nothing causal has been used. This is an
identity on a finite partially ordered set.

---

## 3. What the algebra does not say

The formula always produces a unique component table. It does not, by itself,
make the components orthogonal. It does not make them statistical interaction
parameters. It does not identify causal effects.

Those conclusions require more structure.

This separation is easy to lose because the same alternating sum appears in
several subjects. Similar notation does not make the interpretations
interchangeable.

---

## 4. Product spaces and conditional expectation

Let

\[
(\Omega,\mathcal F,\mathbb P)
=
\prod_{i\in I}(\Omega_i,\mathcal F_i,\mathbb P_i)
\]

be a finite product probability space, and let \(f\in L^2(\Omega)\). For
\(A\subseteq I\), define

\[
E_Af=\mathbb E[f\mid \sigma(X_i:i\in A)].
\]

Independence gives the projection law

\[
E_AE_B=E_{A\cap B}.
\]

Now define

\[
Q_A=\sum_{B\subseteq A}(-1)^{|A|-|B|}E_B.
\]

Then

\[
f_A=Q_Af
\]

is the usual Hoeffding, or functional-ANOVA, component.

The Boolean inversion from Section 2 has become an operator decomposition.
Because the conditional expectations are commuting orthogonal projections,

\[
Q_AQ_B=0\quad(A\ne B),\qquad
Q_A^2=Q_A,\qquad
\sum_{A\subseteq I}Q_A=I.
\]

Therefore

\[
f=\sum_{A\subseteq I}f_A
\]

orthogonally in \(L^2\), and

\[
\|f\|_2^2=\sum_{A\subseteq I}\|f_A\|_2^2.
\]

The variance identity omits the constant term:

\[
\operatorname{Var}(f)
=
\sum_{\varnothing\ne A\subseteq I}\|f_A\|_2^2.
\]

That small distinction is worth stating. Parseval measures the full energy.
Variance measures the energy after the mean is removed.

---

## 5. The finite semilattice theorem

The Boolean lattice is not the only ordered domain on which the construction
works.

Let \(L\) be a finite meet-semilattice with top element \(1\). Let
\(\{E_x:x\in L\}\) be bounded operators on a Hilbert space \(H\) such that

\[
E_x^*=E_x,\qquad E_1=I,\qquad E_xE_y=E_{x\wedge y}.
\]

Write \(\mu\) for the Möbius function of \(L\), and define

\[
Q_x=\sum_{y\le x}\mu(y,x)E_y.
\]

### Theorem 5.1 — finite semilattice splitting (C-016)

The operators \(Q_x\) are pairwise orthogonal projections and

\[
E_x=\sum_{y\le x}Q_y,\qquad
\sum_{x\in L}Q_x=I.
\]

### Proof

First, \(E_x^2=E_x\), and the product law makes the entire family commute.
Thus the \(E_x\) are commuting orthogonal projections.

On every joint eigenspace, each \(E_x\) acts by either \(0\) or \(1\). For a
nonzero vector \(v\) in such a space, let

\[
S(v)=\{x\in L:E_xv=v\}.
\]

The set is nonempty because \(E_1=I\), and it is closed under meets. Since
\(L\) is finite, \(S(v)\) has a least element \(x_0(v)\). The product law then
shows

\[
E_xv=v\quad\Longleftrightarrow\quad x_0(v)\le x.
\]

Möbius inversion on this principal up-set gives

\[
Q_xv=
\begin{cases}
v,&x=x_0(v),\\
0,&x\ne x_0(v).
\end{cases}
\]

So each joint eigenspace belongs to exactly one \(Q_x\). Orthogonality,
idempotence, reconstruction, and completeness follow.

### A non-distributive example

Consider the diamond \(M_3=\{0,a,b,c,1\}\), where the three distinct atoms have
pairwise meet \(0\). Choose an orthogonal grading

\[
H=H_0\oplus H_a\oplus H_b\oplus H_c\oplus H_1
\]

and let \(E_x\) project onto the sum of \(H_y\) with \(y\le x\).

Here

\[
\mu(0,1)=2,
\]

and

\[
Q_1=E_1-E_a-E_b-E_c+2E_0.
\]

The coefficient \(2\) cannot occur in the Boolean formula. It is a visible
reminder that the abstract theorem is not merely subset notation in disguise.

---

## 6. Exactness and stability

An exact theorem should not be mistaken for an automatic approximation
theorem.

Suppose \(\{P_x\}\) is an exact system from Section 5 and \(\{E_x\}\) is a
nearby family satisfying

\[
\|E_y-P_y\|\le\varepsilon_y.
\]

Let

\[
Q_x(E)=\sum_{y\le x}\mu(y,x)E_y,\qquad
Q_x(P)=\sum_{y\le x}\mu(y,x)P_y,
\]

and put

\[
\eta_x=\sum_{y\le x}|\mu(y,x)|\varepsilon_y.
\]

Then

\[
\|Q_x(E)-Q_x(P)\|\le\eta_x.
\]

If every \(\varepsilon_y\le\varepsilon\), this becomes

\[
\|Q_x(E)-Q_x(P)\|\le M_x\varepsilon,
\qquad
M_x=\sum_{y\le x}|\mu(y,x)|.
\]

The quantity \(M_x\) is part of the result, not a harmless constant. It may
grow quickly with the interval \([0,x]\). No rank-only or dimension-free bound
is assumed here. In the \(M_3\) example, \(M_1=6\).

For a target component error \(\delta\), the uniform estimate is informative
only in a regime such as

\[
\varepsilon\le \frac{\delta}{M_x}.
\]

On Boolean intervals this requires \(\varepsilon\le\delta 2^{-r}\). The
theorem is reference-relative, not dimension-free.

### Theorem 6.1 — reference-relative defect bounds (C-017)

With \(\Delta_x=Q_x(E)-Q_x(P)\), one has

\[
\|Q_x(E)^2-Q_x(E)\|\le 3\eta_x+\eta_x^2,
\]

\[
\|Q_x(E)^*-Q_x(E)\|\le 2\eta_x,
\]

and, for \(x\ne z\),

\[
\|Q_x(E)Q_z(E)\|
\le
\eta_x+\eta_z+\eta_x\eta_z.
\]

### Proof

Since \(Q_x(P)\) is a projection,

\[
Q_x(E)^2-Q_x(E)
=
Q_x(P)\Delta_x+\Delta_xQ_x(P)+\Delta_x^2-\Delta_x.
\]

Taking norms gives the first bound. The identity

\[
Q_x(E)^*-Q_x(E)=\Delta_x^*-\Delta_x
\]

gives the second. For \(x\ne z\), exact orthogonality yields

\[
Q_x(E)Q_z(E)
=
Q_x(P)\Delta_z+\Delta_xQ_z(P)+\Delta_x\Delta_z,
\]

which gives the third.

These estimates do not claim sharp constants. They describe what is inherited
from a chosen exact reference system. Without such a reference, small local
defects do not automatically produce a nearby global decomposition.

---

## 7. Dependent information

Independence is one way to obtain the meet law. It is not the only way.

Work on a finite probability space
\((\Omega,\mathcal F,\mathbb P)\). Let \(L\) be a finite meet-semilattice, and
associate to every \(x\in L\) a sub-\(\sigma\)-algebra \(\mathcal G_x\), with
\(\mathcal G_1=\mathcal F\). Define

\[
E_xf=\mathbb E[f\mid\mathcal G_x].
\]

### Admissibility condition

The family is meet-admissible when

\[
E_xE_y=E_yE_x=E_{x\wedge y}
\]

for every \(x,y\in L\).

Under this condition, Theorem 5.1 applies without change. This is C-018.

The condition is an assumption to verify, not a consequence of arbitrary
dependence. When \(y\le x\), the tower property already gives
\(E_xE_y=E_yE_x=E_y\). The real verification burden lies with incomparable
pairs. A two-extension diamond supplies a small example. The three-branch
construction in Section 13 is a finite star system, not a classification of
arbitrary dependent information.

The decomposition is geometric. It is not automatically causal, and it is not
automatically a standard statistical interaction parameter.

---

## 8. Splitting and functoriality

There are two equivalent ways to describe an exact system.

One begins with projections \(\{E_x\}\) satisfying the meet law and recovers
\(\{Q_x\}\) by Möbius inversion. The other begins with an orthogonal
\(L\)-grading \(\{Q_x\}\) and defines

\[
E_x=\sum_{y\le x}Q_y.
\]

These constructions undo one another. This is the content of C-019.
Compatible isometries carry each graded piece to the corresponding graded
piece, and tensor products preserve the construction under the natural product
indexing.

Restriction deserves care. Let \(L'\subseteq L\) be a meet-subsemilattice
containing the original top element \(1\). Passing to \(L'\) can merge
components. It need not preserve their original labels one by one. No
approximate or noise-robust merging theorem is claimed.

This categorical language organizes the theorem. It does not add a novelty
claim by itself.

---

## 9. Computation

For a Boolean lattice with \(d=|I|\), a direct evaluation of every alternating
sum visits \(3^d\) pairs \((B,A)\) with \(B\subseteq A\).

The fast subset transform computes the full Möbius inversion in

\[
O(d2^d)
\]

arithmetic operations and \(O(2^d)\) storage. This is C-020.

For an unrestricted table presented by an oracle, exact recovery of every
component still requires reading all \(2^d\) input values in the worst case.
The fast transform removes avoidable repeated work; it does not remove the
exponential size of the full table.

---

## 10. Approximation by interaction order

In the Boolean product setting, define

\[
f_{\le r}=\sum_{|A|\le r}Q_Af.
\]

Orthogonality gives

\[
\|f-f_{\le r}\|_2^2
=
\sum_{|A|>r}\|Q_Af\|_2^2.
\]

If

\[
\|Q_Af\|_2^2\le C\rho^{|A|}
\qquad(0<\rho<1),
\]

then

\[
\|f-f_{\le r}\|_2^2
\le
C\sum_{j=r+1}^{d}\binom dj\rho^j.
\]

This is C-021. It is explicitly a Boolean-lattice corollary. No arbitrary
semilattice version is asserted.

An anisotropic premise

\[
\|Q_Af\|_2^2\le C\prod_{i\in A}\rho_i
\]

gives the corresponding tail sum by substituting this premise term by term in
the Parseval tail. No stronger closed form is asserted.

The decay premise is essential. A parity function may place all nonconstant
energy at the highest order, so low-order truncation can fail completely.

---

## 11. Applications and their contract

A worked application is not validated merely because the code runs.

Every application should state:

1. the ordered domain and its meet operation;
2. the meaning of each observation operator;
3. the exact or approximate law being tested;
4. the norm and tolerance used;
5. a reconstruction check;
6. an orthogonality or defect check;
7. a negative control or counterexample;
8. an interpretation boundary;
9. an independent data or model source when the claim is empirical.

The current repository contains deterministic and synthetic checks. Those
support implementation correctness. They do not yet provide independent
empirical validation.

---

## 12. What has been established

The project now has a coherent mathematical core:

- exact Möbius reconstruction on finite Boolean lattices;
- orthogonal Hoeffding decomposition on product spaces;
- exact splitting for finite meet-semilattice projection systems;
- reference-relative stability bounds with visible Möbius amplification;
- a conditional-expectation realization under an explicit commuting-square
  law;
- an equivalent grading formulation;
- a fast Boolean transform; and
- a conditional Boolean tail estimate with a sharp warning about its premise.

Two independent AI reviewers examined the Sprint-200 packet during Sprint-201.
Neither found a false theorem in C-016–C-021. Their agreement is useful
evidence, but it is not a substitute for a literature audit or expert review.

The remaining questions are also clear:

- How large can the relevant Möbius row norms become in useful domains?
- Which dependent information systems satisfy the meet law beyond the smallest
  examples?
- Which parts of the semilattice stability package are already in the
  literature?
- Can a real application survive the full validation contract?
- Is there a synthesis result strong and distinctive enough to justify the
  reserved final title?

The last question remains open.

---

## 13. What the second cycle taught us

The next question was not how much more notation we could add.

It was whether the theory would remain clear when we pressed on its weakest
places.

Sprints 203–300 did that. Three results survived the pressure.

First, the amplification factor in the stability theorem can now be read from
the domain. If

\[
M_x=\sum_{y\le x}|\mu(y,x)|,
\]

then a nonminimal point of a chain has \(M_x=2\), a Boolean interval of rank
\(r\) has \(M_x=2^r\), and a rank-\(r\) interval in the lattice of subspaces
over \(\mathbf F_q\) has

\[
M_x=\prod_{i=0}^{r-1}(1+q^i).
\]

This does not improve the general bound. It tells us when the general bound is
likely to be useful.

Second, restriction has a precise meaning. When an exact \(L\)-grading is
observed only through a meet-subsemilattice \(L'\), old components merge
exactly when they have the same retained up-set:

\[
\{x\in L':y\le x\}=\{x\in L':z\le x\}.
\]

The new primitive component is the orthogonal sum over that equivalence class.

Third, the dependent-information example now has three branches. Let
\(Z,U,V,W\) be mutually independent finite random variables. Conditional
expectations onto

\[
\sigma(Z,U),\qquad \sigma(Z,V),\qquad \sigma(Z,W)
\]

have pairwise product equal to conditional expectation onto \(\sigma(Z)\).
The proof is a direct calculation on product functions. A separate finite
distribution produces noncommuting conditional expectations, so the exact law
is not being smuggled in as a universal property of dependence.

For that control, take the uniform five-point space and the partitions

\[
\{\{0,1\},\{2,3,4\}\},
\qquad
\{\{0,1,2\},\{3,4\}\}.
\]

Their two block-averaging matrices do not commute.

### A computational vignette

The UCI Wine dataset supplies a small public implementation test outside the
synthetic fixtures. It does not validate Theorem 5.1. The protocol uses a deterministic
holdout, nearest-centroid and diagonal-Gaussian classifiers, all \(64\)
coalitions, and a shuffled-label control.

Both model families reconstruct their coalition tables exactly under Boolean
Möbius inversion. The full-coalition holdout accuracies in this one protocol
were \(0.888889\) and \(0.861111\). A shuffled-label nearest-centroid control
fell to \(0.583333\).

These numbers are implementation evidence. They do not identify causal
interactions, and they do not make the components invariant under a change of
model, split, metric, or feature set.

### What remains

The mathematical core remains coherent after the new proofs, counterexamples,
and deterministic checks.

That is meaningful progress. It is not the same as a novelty result.

The source audit still does not justify a strong novelty claim for the package
as a whole. The reserved final title remains deferred.

---

## 14. What the third cycle added

The third cycle asks a small question.

What remains when we keep only some cumulative observations?

Let \(L\) be finite, let \(V\) be a real or complex vector space, and let
\(R\subseteq L\) contain the top. The retained zeta map
\(Z_R:V^L\to V^R\) is linear. For each primitive label \(y\), record its binary
column

\[
s_R(y)=(\mathbf 1_{y\leq x})_{x\in R}.
\]

This is the retained zeta matrix, read one column at a time. Equal columns
cannot be separated by the observations. Their primitive components appear
only through their sum. No automorphism hypothesis is needed.

But equal columns are not always the whole story. Distinct retained columns can
also satisfy a linear dependence. The general ambiguity is the kernel of the
retained zeta map \(Z_R\). The observable object is its image, and the
identifiable primitive object is the quotient

\[
V^L/\ker Z_R\cong\operatorname{im} Z_R.
\]

Signature classes describe the most immediate merging. The kernel describes
all of it. A four-column example makes the difference visible. In the rank-two
Boolean lattice, retain the rows \(\{1\}\), \(\{2\}\), and the top. The four
columns are distinct, but

\[
c_{\varnothing}-c_{\{1\}}-c_{\{2\}}+c_{\{1,2\}}=0.
\]

There is ambiguity without any repeated signature.

This is not Möbius inversion on the induced subposet \(R\). Its Möbius function
need not be the restriction of the one on \(L\). The full grading remains on
\(L\); only the observation rows are retained.

Two error statements must remain separate. If \(Q_y(E)\) and \(Q_y(P)\) are
already formed primitive operators in a normed operator space and

\[
\|Q_y(E)-Q_y(P)\|\leq\eta_y,
\]

then a signature class \(A\) obeys

\[
\left\|\sum_{y\in A}Q_y(E)-\sum_{y\in A}Q_y(P)\right\|
\leq\sum_{y\in A}\eta_y.
\]

That is the triangle inequality. If the errors are attached to cumulative
observations before inversion, the correct budget contains Möbius weights:

\[
\sum_{y\leq x}|\mu(y,x)|\varepsilon_y\leq\delta.
\]

Write \(M_x=\sum_{y\leq x}|\mu(y,x)|\). A uniform sufficient premise is
\(\varepsilon\leq\delta/M_x\). In a Boolean interval of rank \(k\),
\(M_x=2^k\). In the subspace lattice over \(\mathbb F_q\), an element of rank
\(k\) has

\[
M_x=\prod_{i=0}^{k-1}(1+q^i).
\]

The earlier rank-\(r\) expression was the top case \(k=r\). None of these
sufficient constants is claimed sharp.

There is also a finite independent-branch lemma. For mutually independent
finite \(Z,U_1,\ldots,U_m\), conditional expectations onto
\(\sigma(Z,U_i)\) multiply pairwise to conditional expectation onto
\(\sigma(Z)\). This does not classify general DAGs, non-star trees, dependent
branches, or infinite families.

Computational cost depends on the input. With \(N\) elements, a topological
order, and the full order relation supplied, direct inversion uses \(O(N^2)\)
operator additions. With a Hasse DAG containing \(E\) cover edges, reachability
can first be built by a search from each vertex in \(O(N(N+E))\) time. Implicit
posets require their own input-sensitive account.

Controlled-noise tests now check both error regimes. The Wine vignette remains
a sanity check on one small dataset under exact reconstruction. It is not
evidence for novelty, scalability, or broad empirical validity.

---

## 15. What the fourth cycle corrected

The fourth cycle did not begin by asking for a larger theorem.

It asked whether the previous statement was exact.

That check exposed the difference between repeated columns and the full kernel
of an observation map. It also replaced ambient-rank formulas with interval-rank
formulas, and it separated three computational inputs: a full order relation, a
Hasse diagram, and an implicit order oracle.

The resulting claims are narrower.

They are also better.

For Boolean intervals, the absolute Möbius sum is \(2^k\). For a rank-\(k\)
subspace interval over \(\mathbb F_q\), a codimension-\(j\) lower subspace has
Möbius magnitude \(q^{\binom{j}{2}}\). The weighted Gaussian-binomial identity
therefore gives

\[
\sum_{j=0}^{k}{k\brack j}_q q^{\binom{j}{2}}
=\prod_{i=0}^{k-1}(1+q^i).
\]

This product is not the unweighted number of subspaces. The deterministic
checks enumerate retained-row systems on small Boolean
lattices and verify these rank-dependent products for several finite fields.
They are falsification tools, not novelty evidence.

The literature obligation has expanded accordingly. Incidence algebra is only
the beginning. Lattice-valued cooperative games, interaction indices, and
feature attribution on non-Boolean domains must be compared directly before a
novelty claim can be entertained.

---

## 16. What the fifth cycle added

Once an observation map has a kernel, a natural question appears.

Which transformations respect what can be observed?

Fix one scalar field. Let \(A:V^L\to V^R\) and \(B:V^M\to V^S\) be linear
retained-observation maps, and let \(T:V^L\to V^M\) be linear. The rule

\[
[q]\longmapsto[Tq]
\]

descends to the observation quotients exactly when

\[
T(\ker A)\subseteq\ker B.
\]

This condition is necessary and sufficient for the displayed rule to be
well-defined and linear. It says nothing by itself about injectivity or
surjectivity. A representative may change by an invisible vector. Its image
must change by something invisible as well.

Full Cartesian product posets with coordinatewise order give a second exact
identity. Their zeta and Möbius matrices are Kronecker products. Define
\(M_x=\sum_{y\leq x}|\mu(y,x)|\). Then the absolute row budget factors:

\[
M_{(x_1,x_2)}=M_{x_1}M_{x_2}.
\]

This is algebraic factorization. It does not assert statistical independence,
and it need not survive after elements are deleted from the product.

The baseline computational accounting can also be stated when the input is
sharper.
If a topological order and all \(C\) strict comparable pairs are supplied, the
direct recurrence performs one operator subtraction for each predecessor pair.
The transform stage therefore uses \(C\) such operations, with
\(O(N+C)\) scalar bookkeeping. This counts the displayed recurrence; it is not
an optimality theorem. Constructing the comparable-pair list is separate, and
special posets may permit faster transforms.

The executable check experiments/check_cycle_503_600.py compares direct and
Kronecker transforms and tests quotient descent on finite matrices. The broader
experiment directory verifies reconstruction. These checks support the
implementation.
They do not settle novelty, floating-point optimality, dependent-system
classification, or external utility.

---

## 17. Composition, many-factor products, and algorithmic boundaries

The observation quotient behaves coherently under maps that preserve what is invisible. Its objects are vector spaces equipped with designated observation kernels. Its morphisms are linear maps that preserve those kernels exactly. If (T:A\to B) and (U:B\to C) are such morphisms, then (U\circ T) satisfies the composite inclusion. The induced maps obey

\[
[U\circ T]=[U]\circ[T],
\]

and the identity induces the identity. This is C-035. It is a statement about well-defined quotient maps. It does not supply injectivity or surjectivity.

The full-product law also iterates. For finite posets (P_1,\ldots,P_n), with the full Cartesian product ordered coordinatewise,

\[
Z_{P_1\times\cdots\times P_n}=Z_{P_1}\otimes\cdots\otimes Z_{P_n},
\qquad
\mu_{P_1\times\cdots\times P_n}=\mu_{P_1}\otimes\cdots\otimes\mu_{P_n}.
\]

Induction from the two-factor identity proves C-036. The absolute row budget is therefore the product of the factor budgets. Deleting even one element can destroy this conclusion. Remove the Boolean element (e_01=(0,1)). The inherited subposet is ((0,0)<(1,0)<(1,1)), a three-chain whose recomputed long-interval Möbius value is zero; the corresponding full-square value is one. This explicit obstruction is C-037.

Algorithm counts require equally careful names. On the rank-(r) Boolean lattice, the direct displayed recurrence visits exactly (3^r-2^r) strict subset pairs, including zero at rank zero. Under a unit-cost model for each supplied predecessor-pair update, this is also its operator-update count. The standard in-place fast zeta transform, and likewise its inverse, performs (r2^{r-1}) additions or subtractions for positive rank, and zero at rank zero. C-038 compares these named algorithms. It makes no universal optimality claim.

The executable check `experiments/check_cycle_603_700.py` verifies C-035 through C-038, including finite matrix examples, products through five factors, the deletion obstruction, and Boolean ranks through eight. The remaining experiments test reconstruction, stability, dependent special cases, and descriptive applications. Together they pass the internal evidence gate. They do not settle novelty or broad external validity.

---

## 18. When exact structure is perturbed

Exact descent has a sharp boundary. Fix norms and suppose a representative changes by (k in ker A). If the restricted discrepancy satisfies (||BTk|| <= epsilon||k||), then the observed image changes by at most that amount. A positive upper bound alone proves no failure; it may be non-tight. Descent fails exactly when (BT) is nonzero on (ker A). C-039 records the sensitivity that remains when this exact obstruction occurs.

Products have a different kind of control. The difference between two finite Kronecker products expands as a telescoping sum, changing one factor at a time. For a named Kronecker-multiplicative norm, such as the spectral norm, each term is bounded by the norms of the unchanged factors times the changed-factor discrepancy. This is C-040. It is useful accounting, not a claim that noisy factors remain exact products.

Deletion demands recomputation. A finite subset with the induced order has a zeta matrix equal to the corresponding principal submatrix of the original zeta matrix. Its inverse, however, need not equal the corresponding principal submatrix of the original inverse. C-041 turns the deleted Boolean square from an example into a general computational rule: restrict the order, rebuild zeta, then invert.

Sparsity can still be structural. If (D) is a down-set of a Boolean cube, removing a present coordinate keeps every mask inside (D). The standard coordinatewise zeta loop therefore closes on (D), and reversing additions to subtractions gives its inverse. C-042 counts exactly the internal cover pairs, equivalently (sum_{x in D} popcount(x)). The quantity (r|D|) is only a coarse upper bound. Arbitrary subsets do not inherit this guarantee.

The executable check `experiments/check_cycle_703_800.py` tests the representative obstruction, the tensor perturbation bound, inherited-subposet recomputation, and restricted down-set transforms. These checks support the finite claims. They do not establish novelty or external utility.

---

## 19. Zero criteria and structured truncations

The sensitivity bound has an exact endpoint. In finite normed spaces, the observed map (BT) factors through (V/ker A) if and only if (BT|_{ker A}=0), equivalently (||BT|_{ker A}||=0). This norm belongs to the restricted operator, not to the induced quotient operator. This is C-043. A positive externally supplied upper bound is inconclusive; only the restriction itself decides descent.

Finite products admit a relative form. For dimension-compatible factor pairs in a Kronecker-multiplicative norm, factorwise bounds (||A_i-B_i|| <= delta_i||B_i||) imply a total relative factor (product_i(1+delta_i)-1). This is C-044. It assumes nonzero reference factors. The absolute telescoping bound remains the correct statement when a reference norm vanishes.

Boolean down-sets are stable under union and intersection. The proof is immediate from downward closure, but the consequence is useful: admissible sparse domains themselves form a distributive lattice. C-045 concerns domains, not automatic consistency of values on overlaps.

Rank truncation makes the update count explicit. For the masks of size at most (d) in rank (r), the domain has size (sum_{k=0}^d binom(r,k)). Its internal cover count is

\[
\sum_{k=1}^d k\binom{r}{k}=r\sum_{j=0}^{d-1}\binom{r-1}{j}.
\]

This is C-046 and is the exact restricted-transform update count. It replaces the coarse bound when the down-set is rank truncated.

The executable check `experiments/check_cycle_803_900.py` verifies C-043 through C-046 through Boolean rank ten and finite matrix examples. The results remain standard finite structure, not a novelty claim.

---

## 20. Editorial status

Sprint-201 archived the Gemini and Claude reviews separately and recorded a
single disposition for every shared concern.

Sprint-202 then rebuilt this manuscript around one path: observation, exact
algebra, geometry, abstraction, approximation, application, and limits. The
voice reference was only the unified current manuscript of *Order Before
Meaning*. Earlier drafts, translations, PDFs, public copy, and repository
documentation were excluded.

Sprint-301 repeated the external-review gate with the Sprint-300 packet.
Sprint-302 applied the resulting corrections and repeated the sole-authority
voice pass using only the unified current *Order Before Meaning* manuscript.

Sprints 303–400 added exact coarsening, finite branch-star, useful-stability,
and explicit-input computational results. Sprints 401–402 then applied separate
external reviews and the sole-authority voice refinement. Sprints 403–500
replaced signature-only identifiability with the retained-zeta quotient,
derived interval-rank amplification products, and completed a new evidence
gate. Sprints 501–502 added the independent review, explicit kernel example,
weighted-sum clarification, and sole-authority voice pass. Sprints 503–600
added quotient descent, tensor factorization, comparable-pair accounting, and
the Sprint-600 evidence gate. Sprints 601–602 applied independent review and a
sole-authority voice refinement. Sprints 603–700 added quotient functoriality,
finite many-factor products, a deletion counterexample, named Boolean algorithm
counts, numerical and dependent-system boundary checks, and a consolidated
evidence gate. Sprints 701–702 then applied independent reviews, clarified exact
kernel morphisms, componentwise order, deletion notation, and operation costs,
and repeated the sole-authority voice pass. This manuscript is the current
canonical reading copy after Sprint-702. Sprints 703–800 then separated
representative sensitivity from quotient descent, bounded perturbed finite
products, formalized inherited-subposet recomputation, and restricted Boolean
transforms to down-sets. This is the current canonical reading copy after
Sprint-800. Sprints 801–802 then corrected the exact descent obstruction,
named the tensor norm, sharpened the down-set count, and repeated the
sole-authority voice pass. Sprints 803–900 then sharpened descent to a zero
criterion, derived relative tensor perturbation, proved down-set closure, and
counted rank-truncated updates exactly. This is the current reading copy after
Sprint-900.

The Sprint-803-900 delivery record was then condensed without changing these results. Sprints 803-812 now contain ten complete milestone packages. Sprints 813-900 contain compact deliverable, verification, and boundary records organized into eight evidence arcs.

Sprints 901-902 then applied independent reviews, made the restricted-norm notation explicit, sharpened tensor and subposet hypotheses, displayed the exact down-set update count, and repeated the sole-authority voice pass. This is the current reading copy after Sprint-902.

---

## References

- W. Hoeffding, “A Class of Statistics with Asymptotically Normal
  Distribution,” *Annals of Mathematical Statistics* 19 (1948), 293–325.
- B. Efron and C. Stein, “The Jackknife Estimate of Variance,” *Annals of
  Statistics* 9 (1981), 586–596. DOI: 10.1214/aos/1176345462.
- G.-C. Rota, “On the Foundations of Combinatorial Theory I. Theory of Möbius
  Functions,” *Zeitschrift für Wahrscheinlichkeitstheorie* 2 (1964), 340–368.
- S. L. Lauritzen, *Graphical Models*, Oxford University Press, 1996. Used as
  background for conditional-independence and decomposable-model language;
  it is not cited as a source of Theorem 5.1.

The source audit for finite semilattice primitive idempotents, commuting-square
systems, and the quantitative bounds in C-017 remains incomplete. The
bibliography therefore records confirmed anchors without pretending to settle
the novelty question.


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


# Covers as a computational architecture

Local inversion becomes more useful when the bookkeeping is made explicit.

First comes coverage. Here F(S) means all real-valued functions on S. If every point belongs to at least one chart, a global function is determined by its restrictions exactly when the local values agree wherever charts overlap. Choose any chart containing x and use its value; pairwise agreement makes the choice independent. This is C-051. It is ordinary pointwise gluing written as a length-two equalizer sequence, with no higher-cohomology claim.

Noise changes the question. Repeated observations may disagree, so there is no exact global value to glue. With strictly positive weights, the nearest compatible repeated-observation vector is obtained by a weighted mean at each point. Projection is nonexpansive: it cannot increase weighted distance to a compatible truth, but no uniform strict contraction is claimed. Local Mobius matrices then carry that corrected error into primitive coordinates. This is the qualified content of C-052.

A refined cover does not change the global object. When every refined lower ideal V_j sits inside a chosen coarse U_r(j) and both covers reach the same poset, restriction satisfies (f|U_r(j))|V_j=f|V_j. C-047 gives the same identity after local inversion. This is C-053. Missing coverage is the obstruction.

The same representation gives a transparent certificate cost. Choose one representative occurrence for each point and join every other occurrence to it, forming one comparison star per point. If N chart occurrences describe |P| points, the stars contain exactly N-|P| equality checks. This is C-054 within that declared certificate scheme. It is not a universal lower bound.

The pattern is consistent: state what is observed, state what is repeated, and only then interpret the computation. Order licenses local inversion. Coverage licenses reconstruction. Positive geometry licenses correction. None of these statements licenses causality or novelty.


# Projection, hierarchy, and certificates

Repeated observations separate point by point. That simple fact turns the compatibility projection into independent weighted blocks. Each block keeps the common direction and removes disagreement. This is C-055.

The same weighted mean can be computed in stages. At every level the groups must be nonempty partitions. A group may send its mean upward, but it must also send and use its exact total weight. With both quantities, hierarchical consensus equals direct consensus. Without the totals, unequal groups distort the answer. This is C-056.

Correction and inversion can then be read as one operator. Write Pi:H->H and C=im(Pi). Compatibility projection, corestricted to C, comes first. The typed map M:C->Z comes second. Their composition gives the corrected primitive error, its induced norm bound, and its exact Euclidean quadratic energy. This is C-057.

Compatibility also has a minimal certificate inside the pairwise graph model. For each point, comparisons are simple loop-free edges confined to the occurrence fiber, and they must form a connected graph. A tree is enough, and fewer than m-1 edges cannot connect m occurrences. Summed across points, the minimum is N-|P|. This is C-058.

These statements organize known finite facts. They do not yet create a novelty claim. They tell us what information must remain when a computation is distributed: common values, total weights, typed operators, and connected certificates.


# Energy before interpretation

Repeated observations can disagree. Before asking what that disagreement means, we can measure where it lives.

Compatibility projection gives the first split. One part is the distance from the observation to its nearest compatible version. The other is the distance from that compatible version to any target in the declared linear compatibility subspace. Weighted orthogonality makes the two squared distances add exactly. This is C-059.

The same accounting survives a hierarchy. All vectors use one fixed real inner product. Every group sends three quantities upward: its exact total weight, its mean, and its squared-norm residual energy. The parent then separates energy within children from energy between child means. Repeating the rule over a tree loses nothing. This is C-060.

An operator can enlarge what remains. The sharp enlargement is not guessed from a product of bounds. In weighted coordinates, it is the top eigenvalue of one symmetric conjugated matrix. Its top generalized eigenspace contains every maximizing direction; a unique direction up to scale exists only when the top eigenvalue is simple. This is C-061.

Certificates have a parallel diagnostic. The incidence matrix does more than say whether a graph is connected. Its orientation-independent kernel counts the components, including isolated vertices, that remain free to move independently. Its rank records how many independent equality directions have actually been fixed. This is C-062.

These are standard facts. Their usefulness comes from the order in which they are assembled. First separate disagreement. Then preserve energy through hierarchy. Then measure amplification. Finally count what the certificate has left unconstrained.


# Soft constraints, hard compatibility

Equality can be imposed at once. It can also be approached.

Start with a graph of comparisons. Each edge measures one difference. Positive conductances decide how strongly those differences matter. The resulting Laplacian energy is zero exactly when every connected component has settled on a common value. This is C-063.

Now turn the strength upward. For alpha at least zero, the Euclidean resolvent keeps every kernel direction unchanged and shrinks every positive-eigenvalue direction. In the limit, only the kernel remains. The smallest positive eigenvalue controls the slowest disagreement direction. This is C-064.

Occurrence fibers make the process local. No edge crosses fibers, and the finite fiber spaces use the orthogonal Euclidean direct sum. Their graphs do not mix, so their penalties, resolvents, and limits do not mix either. Connected fibers converge to the same compatibility projection already used in the hard formulation. The slowest fiber controls the global rate. This is C-065.

A tree makes the geometry visible. Between two vertices there is one path, so a unit flow has nowhere else to go. Effective resistance is then the sum of the edge resistances on that path. Add a cycle and the flow gains alternatives. On a unit four-cycle, opposite vertices have effective resistance 1, not the single-path sum 2. This is C-066.

The distinction matters. A certificate says which equalities are enough. A penalty says how rapidly disagreement is suppressed. Connectivity answers the first question. Spectrum and resistance begin to answer the second.


# Weak is not absent

Adding a positive comparison cannot weaken a graph penalty. The Laplacian gains a positive rank-one term. Its eigenvalues can rise, and its kernel can only lose directions. This is C-067.

The resolvent moves in the opposite order. A stronger penalty produces a smaller response in every quadratic direction. No shared eigenbasis is required. This is C-068.

The trace turns that order into one number. It counts softened degrees of freedom. As the penalty grows, the count falls toward the exact number of unconstrained component directions. This is C-069.

Then a boundary appears. Make one bridge extremely weak. As long as its conductance is positive, the hard limit still treats the endpoints as connected. Remove the bridge first, and the hard limit sees two independent components. The two orders of limiting operations disagree. This is C-070.

The lesson is structural. Small and zero are close as numbers. They need not be close after a constraint has been made absolute.


# The scale that survives

A comparison can weaken while the penalty attached to it grows. If we watch only one parameter, the result looks contradictory. If we watch their product, the contradiction disappears.

For two sites, the constant direction is untouched. The contrast direction is multiplied by

`1/(1+2 alpha epsilon)`.

That one number tells the whole story. When `alpha epsilon` tends to zero, the comparison disappears. When it approaches a finite positive value, a soft comparison remains. When it tends to infinity, only consensus remains. These are not three unrelated limits. They are one ordered scale.

The same distinction survives inside a larger graph. One new bridge changes the shifted inverse by one exact rank-one term. Between two fixed connected components, a bridge of weight `epsilon` opens the old zero contrast at first order:

`lambda_2=epsilon(1/n_1+1/n_2)+O(epsilon^2)`.

The remainder belongs to the fixed graphs. It is not uniform if component sizes grow or their internal gaps collapse.

For a connected graph, the distance from the soft resolvent to hard consensus is exactly

`1/(1+alpha lambda_2)`.

Now let the bridge weaken and let the penalty vary with it. If `alpha epsilon` diverges, global consensus survives. If `alpha` diverges but `alpha epsilon` vanishes, each component reaches its own consensus while the two components remain separate. A finite positive product leaves a soft contrast between them.

Before interpreting a constraint as absent, soft, or hard, we therefore ask a prior question: which scale survives?
