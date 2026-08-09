# Solutions: C-071 through C-074

1. The normalized constant and contrast vectors have eigenvalues `0` and `2 epsilon`. Functional calculus gives the formula. Choose, for example, `alpha=t/epsilon` for a finite regime and alternate two positive values of `t` for nonconvergence.
2. Set `A=I+alpha L`, `u=alpha epsilon b`, and apply the rank-one inverse identity. The correction has rank one exactly when `alpha epsilon>0` and `b` is nonzero.
3. The bridge has coordinates `1/sqrt(n_1)` and `-1/sqrt(n_2)` against the normalized constants. Its outer product has trace `1/n_1+1/n_2` and determinant zero.
4. The largest nonkernel resolvent eigenvalue is `(1+alpha lambda_2)^{-1}`. Solving this inequality gives the threshold. Internal modes are governed by their own positive eigenvalues.
5. Project each bridge incidence vector onto the component constants and sum its weighted outer product. The result is the Laplacian of the component-level quotient graph with size-normalized incidences.
