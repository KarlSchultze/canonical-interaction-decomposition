# Proof packet: C-063 through C-066

## C-063 - certificate Laplacian energy

For a finite simple graph with signed edge-vertex incidence matrix `B` and strictly positive diagonal conductance matrix `C`, set `L=B^T C B`. Then `L` is symmetric positive semidefinite and

`x^T L x = sum_e c_e (x_tail(e)-x_head(e))^2`.

Its kernel is the vectors constant on connected components, independently of orientation. Isolated vertices contribute free kernel directions.

## C-064 - resolvent hard-constraint limit

For any finite-dimensional real symmetric PSD `L` and `alpha>=0`, the resolvent `Q_alpha=(I+alpha L)^{-1}` converges as `alpha` tends to infinity to the orthogonal projector `P_ker` onto `ker L`. On the orthogonal complement, the exact global Euclidean spectral-norm error, which vanishes on the kernel, is `1/(1+alpha lambda_min^+)`, where `lambda_min^+` is the least positive eigenvalue. Disconnected graphs converge to componentwise consensus, not global consensus.

## C-065 - fiberwise penalty decomposition

For finitely many fibers with the standard orthogonal Euclidean direct-sum norm, if every edge is confined to one occurrence fiber, their Laplacian is a direct sum `L=directsum L_x`. Therefore the resolvent and its hard-constraint limit decompose blockwise. When every fiber graph is connected, the limit is exactly the compatibility projector. The global convergence error is the maximum of the block errors; singleton blocks are already identities.

## C-066 - tree resistance certificate

Give a finite connected tree edge `e` conductance `c_e>0` and resistance `rho_e=1/c_e`. For `u=v` the resistance and empty path sum are zero. The effective resistance between two vertices is the sum of edge resistances along their unique path. This follows because the unit flow is forced along that path. Cyclic graphs generally have parallel routes and do not obey path additivity. A bridge exposes a unique finite route between its separated sides.

## Status

These are standard spectral graph, quadratic penalty, block-diagonal, and electrical-network facts. Their synthesis explains how soft equality penalties approach exact compatibility and how graph geometry controls the rate. No standalone novelty or causal claim is made.

A unit four-cycle shows the cyclic failure: opposite vertices have two length-two unit-resistance routes in parallel, giving effective resistance 1 rather than either path sum 2.
