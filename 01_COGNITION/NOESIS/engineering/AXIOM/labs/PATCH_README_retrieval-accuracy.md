# Minty — retrieval accuracy patch

## Confirmed defect in supplied source
`Layout.txt`, lines 214–223: `_default_embed` returns a normalized dictionary keyed by words, but `_cosine` converts the keys to values before looking up the matching features. Thus even normalized identical word vectors can score zero. The dense branch computes an unnormalized dot product and silently truncates mismatched lengths. `mind.search()` (252–261) and `web.cite()` (`more features.txt`, 202–221) depend on this function. This diagnosis applies to the supplied snapshots, not necessarily Minty's current running code.

## Correction
For nonzero vectors, cosine = dot(a,b)/(norm(a)*norm(b)). Sparse features align by key. The implementation scales each vector by its largest absolute component before normalization, preventing overflow and underflow in typical binary64 operations, including the supplied extreme-value tests. Zero and empty vectors return 0 by explicit retrieval policy, not mathematical definition. Mixed representations, unequal dense dimensions and nonfinite values are rejected.

## Install (manual, after inspecting actual runtime)
1. Back up the live code and memory; do not overwrite raw memory logs.
2. Copy `similarity.py` next to the existing `mind.py` and remove all obsolete `_cosine` definitions. Import `from similarity import _cosine` in `mind.py`. If using a package, use the appropriate relative import instead.
3. Run `python -m unittest -v` in this patch directory; then run the actual runtime's test suite and verify both `search` and `cite` on synthetic records.
4. Compare old and new retrieval rankings in a separate test workspace. Recalibrate the existing 0.15 search and 0.08 citation cutoffs using labeled examples; do not blindly reuse thresholds.
5. Keep the old source version available for rollback. No live memory migration is necessary for the original on-demand embedder.

## Recommended additions (not implemented)
- Embedding-space identity: model ID, exact revision, preprocessing version, representation, dimensions and normalization. Equal dimensions alone do not establish compatibility. Reject cross-space comparisons. Re-embed into a new versioned index without deleting originals; verify before switching.
- Local embedding cache keyed by content hash and embedding-space ID. Invalidate on source or model changes; keep the cache private. Use bounded memory and avoid re-embedding every record on each query.
- Hybrid retrieval: combine lexical and semantic ranks, e.g. reciprocal rank fusion `sum(1/(k+rank))`, with k tuned on a held-out set. Do not interpret similarity as factual confidence.
- Retrieval evaluation: labeled query/record pairs, Recall@k, MRR and nDCG; include irrelevant and no-answer queries. Measure latency and memory on the actual Pi/PC. Report changes versus baseline.
- Stable memory IDs, provenance and access scope: filter access before ranking, retain originals and contradictions; quarantined external content cannot become trusted through a similarity score.
- AEGIS boundary: local retrieval must not send private queries or embeddings externally. Use approved public-only search seeds; treat retrieved text as untrusted and keep tool authorization outside the model. Regex screening alone does not establish security.

## Verification
Reproduced the source function with the same test suite before correction: 18 tests, 11 failures and 1 error. Corrected standalone implementation: all 18 tests passed. See before-tests.txt and after-tests.txt. No live runtime access, GitHub changes, network calls or private memory reads were needed. These are unit checks, not end-to-end retrieval or performance validation.
