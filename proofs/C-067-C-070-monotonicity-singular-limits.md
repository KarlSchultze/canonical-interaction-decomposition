# Proof packet: C-067 through C-070

All matrices are finite-dimensional and real symmetric. Eigenvalues are ordered increasingly.

## C-067 â€” positive-edge spectral monotonicity

Let `L` be the PSD Laplacian of a finite weighted graph on a fixed vertex set. Adding a positive-conductance edge with signed incidence vector `b` on that vertex set gives `L'=L+cbb^T`, `c>0`. Since `cbb^T>=0`, Weyl monotonicity gives `lambda_i(L')>=lambda_i(L)` for every index. Moreover, `x` lies in `ker L'` only if `x^TLx+c(b^Tx)^2=0`; both nonnegative terms must vanish, so `ker L'` is contained in `ker L`. If the input graph is connected, `lambda_2(L')>=lambda_2(L)>0`. Equality is possible.

## C-068 â€” inverse order for shifted PSD operators

For same-size PSD matrices `0<=L_1<=L_2` and `alpha>=0`, both `I+alpha L_j` are positive definite. Antitonicity of inversion on the positive-definite cone yields

`(I+alpha L_2)^{-1}<=(I+alpha L_1)^{-1}`.

At `alpha=0` this is equality. Commutativity is neither assumed nor needed; this is a standard matrix-order fact, not a new relaxation. Negative `alpha` is outside the claim.

## C-069 â€” finite resolvent trace

For `L>=0` on an `n`-dimensional space and `alpha>=0`,

`d_alpha(L)=tr((I+alpha L)^{-1})=sum_i(1+alpha lambda_i)^{-1}`.

Hence `d_0(L)=n`, the function is nonincreasing in `alpha`, and `L<=L'` implies `d_alpha(L')<=d_alpha(L)` by C-068 and positivity of trace. Termwise passage through the finite sum gives `lim_{alpha->infinity}d_alpha(L)=dim ker L`.

## C-070 â€” two iterated limits and the missing paths

For `L_epsilon=epsilon[[1,-1],[-1,1]]`, let `P=(1/2)[[1,1],[1,1]]`. Direct diagonalization gives

`(I+alpha L_epsilon)^{-1}=P+(1+2alpha epsilon)^{-1}(I-P)`.

Therefore

`lim_{epsilon->0+} lim_{alpha->infinity} Q_{alpha,epsilon}=P`, while
`lim_{alpha->infinity} lim_{epsilon->0+} Q_{alpha,epsilon}=I`.

These two iterated limits do not commute. They do not exhaust joint paths: if `alpha epsilon->t` in `(0,infinity)`, the limit is `P+(1+2t)^{-1}(I-P)`. More generally, for a continuous finite-dimensional PSD family `L(t)`, the orthogonal kernel projector is operator-norm discontinuous wherever nullity fails to be locally constant; projectors of different ranks have operator-norm distance at least one.

## Status

All tools are classical. The monograph uses them to expose a structural distinction between an absent comparison, a weak comparison, and a hard comparison. No independent novelty claim is made.
