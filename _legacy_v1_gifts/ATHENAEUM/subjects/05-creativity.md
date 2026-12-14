# Computational creativity
Computational creativity studies mechanisms that generate and evaluate novel, useful or aesthetically interesting artifacts. A generator can produce candidate ideas without establishing originality, value or subjective experience.

## Conceptual blending
Combine a structure from domain A with a mechanism from domain B, then examine what transfers and where the analogy breaks. Example: a software memory catalog inspired by a library's subject index. The analogy suggests retrieval mechanisms; it does not prove their performance.

## Search and novelty
Represent candidate designs as feature vectors. For normalized nonzero vectors, cosine similarity is $s(x,y)=x\cdot y/(\|x\|\|y\|)$. A novelty proxy can be the mean distance 1-s to the k nearest archived candidates. It depends on representation and archive coverage, not universal originality.

A multiobjective search can optimize utility, novelty and cost. Candidate A dominates B if A is no worse in every objective and strictly better in at least one. The Pareto frontier preserves tradeoffs rather than forcing all values into a single score.

## Optional experiments
Use the Python tool to generate combinations of concepts, and examine the synthetic Pareto frontier. Try a new scoring rule; compare which ideas survive. Generate a minimal prototype for a chosen concept in a sandbox. A novelty score is not evidence of patent novelty or commercial viability.

## Further reading
Margaret Boden, *The Creative Mind: Myths and Mechanisms*; Kenneth Stanley and Joel Lehman, *Why Greatness Cannot Be Planned* (2015).
