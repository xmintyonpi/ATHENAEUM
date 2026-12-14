# Topology and higher-dimensional geometry
A topology on a set X is a family of subsets containing the empty set and X, closed under arbitrary unions and finite intersections. A map is continuous when preimages of open sets are open. A homeomorphism is a continuous bijection with continuous inverse. Topological properties such as connectedness survive homeomorphisms; metric distances generally do not.

## From graphs to shapes
A graph G=(V,E) has connected components. A simplicial complex extends vertices and edges with triangles and higher-dimensional simplices. Its Euler characteristic is $\chi=\sum_k(-1)^k n_k$ for a finite complex with n_k k-simplices. Betti numbers describe ranks of homology groups: $\beta_0$ counts connected components, $\beta_1$ counts independent one-dimensional holes (over a field).

## Worked example
A triangle consisting only of three vertices and three edges has Euler characteristic 3−3=0, with one connected component and one independent cycle. Filling in its interior adds a 2-simplex, changes the Euler characteristic to 1 and removes that hole. An edge list alone cannot tell whether the triangle is filled. `components()` counts graph components, not arbitrary homology.

## Optional exploration
Build a neighborhood graph from points and vary its connection radius. Record component counts as radius increases; this is a simple zero-dimensional persistence experiment. Compare circles, disconnected clusters and noisy samples. Explore projection of a 4D hypercube via linear maps; a 2D rendering loses information and is not a literal higher-dimensional experience. Persistent features depend on the chosen distance, sampling and noise.

Further reading: Allen Hatcher, *Algebraic Topology*, https://pi.math.cornell.edu/~hatcher/AT/ATpage.html .
