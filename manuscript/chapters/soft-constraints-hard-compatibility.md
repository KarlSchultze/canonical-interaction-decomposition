# Soft constraints, hard compatibility

Equality can be imposed at once. It can also be approached.

Start with a graph of comparisons. Each edge measures one difference. Positive conductances decide how strongly those differences matter. The resulting Laplacian energy is zero exactly when every connected component has settled on a common value. This is C-063.

Now turn the strength upward. For alpha at least zero, the Euclidean resolvent keeps every kernel direction unchanged and shrinks every positive-eigenvalue direction. In the limit, only the kernel remains. The smallest positive eigenvalue controls the slowest disagreement direction. This is C-064.

Occurrence fibers make the process local. No edge crosses fibers, and the finite fiber spaces use the orthogonal Euclidean direct sum. Their graphs do not mix, so their penalties, resolvents, and limits do not mix either. Connected fibers converge to the same compatibility projection already used in the hard formulation. The slowest fiber controls the global rate. This is C-065.

A tree makes the geometry visible. Between two vertices there is one path, so a unit flow has nowhere else to go. Effective resistance is then the sum of the edge resistances on that path. Add a cycle and the flow gains alternatives. On a unit four-cycle, opposite vertices have effective resistance 1, not the single-path sum 2. This is C-066.

The distinction matters. A certificate says which equalities are enough. A penalty says how rapidly disagreement is suppressed. Connectivity answers the first question. Spectrum and resistance begin to answer the second.
