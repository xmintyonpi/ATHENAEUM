# PALIMPSEST as-of correction (founder 2026-12-14)
Linear chains cannot express "this conclusion was derived from two branches." A linear as_of
silently drops merge ancestry — wrong exactly where two lines of evidence converged.
Design requirement: as-of projection walks a MERKLE DAG (RFC 9162-style distinct prefixes),
with the founder's divergence-statistic for lineage: observed DISAGREEMENT on high-entropy
questions is the lineage test; agreement on easy cases is worthless.
(Appended here because PALIMPSEST's canonical lab copy moved to the trilogy tree;
the note follows the research, not the directory.)
