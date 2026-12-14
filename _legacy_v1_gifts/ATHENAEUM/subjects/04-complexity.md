# Complexity science
Complex systems exhibit collective behavior arising from interacting components. Emergence is an explanatory concept, not a guarantee that complex behavior is useful or intelligent.

## Nonlinear dynamics
The logistic map $x_{n+1}=r x_n(1-x_n)$ preserves [0,1] for 0≤r≤4. Its nonzero fixed point is $x^*=1-1/r$ for r>1. The derivative there is $2-r$, so the fixed point is locally attracting for 1<r<3. Period doubling follows; chaotic regimes coexist with periodic windows.

A numerical estimate of the Lyapunov exponent is
$$\lambda_N=\frac1N\sum_{n=0}^{N-1}\ln|r(1-2x_n)|.$$
Positive values suggest sensitivity to initial conditions, but finite samples and numerical precision limit conclusions. Discard transients; handle exact zero derivatives explicitly.

## Networks and emergence
A graph G=(V,E) can represent agents, dependencies or concepts. Degree counts incident edges; centrality measures different notions of importance. Local rules can produce global patterns, but network topology, update ordering and initial conditions matter.

## Optional experiments
Compare trajectories separated by 10^-6 in initial state at r=2.7 and 3.9. Inspect the resulting divergence. Explore why an apparently random trajectory may still be deterministic. In a toy network, compare diffusion on a chain with diffusion on a star.

## Further reading
Steven Strogatz, *Nonlinear Dynamics and Chaos*; Melanie Mitchell, *Complexity: A Guided Tour* (2009).
