> STATUS: study note — distilled 2026-12-13, test receipts cited; NOT runtime code.
# compensated-summation
Neumaier: t = s+p; c += (s-t)+p (or (p-t)+s when |p|>|s|); result s+c keeps the lost low bits. When |p| ≥ |s| swap. fsum = exact-rounded ground truth. Receipt: vector-intelligence tests 1-10; naive vs kahan vs fsum hierarchy proven on 2000-dim risky vectors.
