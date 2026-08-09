# Proof packet: C-071 through C-074

All spaces are finite-dimensional real Euclidean spaces. The component graphs in C-073 and C-074 are fixed while `epsilon` tends to zero; no uniform claim over growing graph families is made.

## C-071 â€” complete classification by the surviving scale

Let `L_epsilon=epsilon[[1,-1],[-1,1]]` for `epsilon>=0`, `alpha>=0`, and let `P=(1/2)[[1,1],[1,1]]`. Then

`Q_{alpha,epsilon}=P+(1+2alpha epsilon)^{-1}(I-P)`.

For a sequence `(alpha_k,epsilon_k)` in the nonnegative quadrant, set `tau_k=alpha_k epsilon_k`. The matrices `Q_k` converge in operator norm if and only if `tau_k` converges in the compactified half-line `[0,infinity]`. The limit is `I` at zero, `P+(1+2t)^{-1}(I-P)` at finite positive `t`, and `P` at infinity. The â€œonly ifâ€ direction follows because the contrast eigenvalue converges and `tau=(q^{-1}-1)/2`, with `q=0` corresponding to infinity.

## C-072 â€” exact rank-one shifted-resolvent identity

Let `L` be an `n by n` PSD matrix, `n>=1`, let `b` be in `R^n`, and let `alpha,epsilon>=0`. With `A=I+alpha L`,

`(I+alpha(L+epsilon bb^T))^{-1}=A^{-1}-[alpha epsilon A^{-1}bb^TA^{-1}]/[1+alpha epsilon b^TA^{-1}b]`.

The denominator is at least one. The correction is negative semidefinite. It has rank one exactly when `alpha epsilon>0` and `b` is nonzero, and otherwise rank zero. Its operator norm is

`alpha epsilon ||A^{-1}b||^2/[1+alpha epsilon b^TA^{-1}b]`.

This is the classical Sherman-Morrison identity; singularity of `L` causes no difficulty because `A>=I`.

## C-073 â€” the weak bridge opens the component contrast

Let `G_1,G_2` be fixed connected weighted graphs on `n_1,n_2>=1` vertices; a singleton with zero Laplacian is allowed. Let `L_0=L_1 direct-sum L_2`. For fixed endpoints in different components and signed incidence `b`, set `L_epsilon=L_0+epsilon bb^T`.

The compression of `bb^T` to the two-dimensional kernel of `L_0`, in the normalized component-constant basis, has eigenvalues zero and `1/n_1+1/n_2`. Hence

`lambda_2(L_epsilon)=epsilon(1/n_1+1/n_2)+R(epsilon)`, with `|R(epsilon)|<=C epsilon^2` for sufficiently small `epsilon>=0`.

Here `C` and the admissible neighborhood depend on the two fixed graphs, bridge endpoints, and positive internal gaps. When both components are singletons, `R` is identically zero. The estimate is not asserted uniformly over graph families.

## C-074 â€” exact error and two asymptotic bridge regimes

For a fixed connected graph on `n>=2` vertices,

`||(I+alpha L)^{-1}-P_ker||_2=(1+alpha lambda_2(L))^{-1}`.

Thus, for `delta` in `(0,1)`, the error is at most `delta` exactly when `alpha lambda_2(L)>=delta^{-1}-1`.

Now use the fixed two-component family of C-073 and allow `alpha=alpha(epsilon)>=0` as `epsilon->0+`. Let `P_global` project onto the global constants and `P_0` onto the two component-constant space.

- Global consensus holds in operator norm if and only if `alpha(epsilon)epsilon->infinity`.
- If `alpha(epsilon)->infinity` while `alpha(epsilon)epsilon->0`, the resolvent converges to `P_0`: internal variation is suppressed while the two components remain decoupled.
- Finite positive limits of `alpha(epsilon)epsilon` retain a soft component contrast.

In the global regime, `alpha epsilon->infinity` already forces `alpha->infinity`; for fixed component graphs, internal-mode suppression is therefore automatic. Growing graph families or collapsing internal gaps require separate uniform hypotheses and are not covered.

## Status

The algebraic ingredients are classical. Their role here is explanatory: the product scale decides which comparisons survive. No independent novelty claim is made.
