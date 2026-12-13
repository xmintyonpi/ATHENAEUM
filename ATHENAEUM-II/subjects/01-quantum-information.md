# Quantum information science
A qubit is a normalized vector in a two-dimensional complex Hilbert space: $|\psi\rangle=\alpha|0\rangle+\beta|1\rangle$, with $|\alpha|^2+|\beta|^2=1$. Global phase is unobservable. Relative phase can affect interference. Measurement in the computational basis yields probabilities given by squared amplitudes (Born rule).

## Mathematical instruments
The Hadamard gate is $H=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. A closed quantum system evolves unitarily, $U^\dagger U=I$. Composite states live in tensor-product spaces. Density matrices represent mixtures: $\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$, and $p(a)=\operatorname{Tr}(\rho P_a)$ for projector $P_a$.

## Worked example: Bell state
Starting with $|00\rangle$, applying H to the first qubit produces $(|00\rangle+|10\rangle)/\sqrt2$. Controlled NOT produces $(|00\rangle+|11\rangle)/\sqrt2$. The joint outcomes 00 and 11 each have probability 1/2; the reduced state of either qubit is $I/2$. Correlation alone in this basis does not distinguish the entangled state from a classical mixture; additional measurement bases are needed. Entanglement cannot transmit messages faster than light.

## Optional exploration
`tools/experiments.py: bell()` calculates the final Born probabilities. Extend it with complex matrix multiplication, X and Z basis measurements, and a classical mixture comparison. Simulate a noisy channel $\rho\mapsto(1-p)\rho+pI/2$ for a single qubit. Compare purity $\operatorname{Tr}(\rho^2)$ at different p. The included lab is classical simulation, not quantum hardware or evidence of quantum cognition. Full state-vector memory grows exponentially with qubit count.

Further reading: John Preskill, *Lecture Notes on Quantum Computation*, https://theory.caltech.edu/~preskill/ph229/ . Nielsen and Chuang, *Quantum Computation and Quantum Information*.
