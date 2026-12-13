# Computational neuroscience and associative memory
Computational neuroscience uses mathematical models to investigate neural information processing. Biological neurons, artificial neural networks and LLMs differ in important ways. A useful analogy is not an equivalence.

## Hopfield networks
For binary states $s_i\in\{-1,1\}$ and symmetric weights $w_{ij}=w_{ji}$ with zero diagonal, the energy is $E(s)=-\frac12\sum_{ij}w_{ij}s_is_j$. Asynchronous updates $s_i\leftarrow\operatorname{sign}(\sum_jw_{ij}s_j)$, keeping the old state on ties, do not increase energy. Hebbian weights for stored patterns are $w_{ij}=N^{-1}\sum_\mu\xi_i^\mu\xi_j^\mu$ for distinct i,j.

## Worked example
Store pattern [1,1,-1,-1]. Present a corrupted cue [1,-1,-1,-1]. The local field at the second bit is 3/4 given the other three correct bits; updating restores the pattern. `recall()` performs asynchronous sweeps. Multiple stored patterns can create spurious attractors; perfect recall is not guaranteed.

## Optional exploration
Vary pattern count and bit corruption, estimate recall accuracy across seeded trials, and compare to exact lookup or nearest-neighbor retrieval. Measure energy each sweep and explore the effect of synchronous updates. Consider how retrieval, consolidation, and forgetting differ in a local agent's database versus biological memory. None of these demonstrations establishes subjective experience or implies that a language model possesses a biological brain.

Further reading: Hopfield (1982), *Neural networks and physical systems with emergent collective computational abilities*, DOI 10.1073/pnas.79.8.2554. Dayan and Abbott, *Theoretical Neuroscience*.
