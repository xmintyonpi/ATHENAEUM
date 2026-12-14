# uncertainty-aware-retrieval
The retrieval hook ranked candidates must carry (score, uncertainty) and refuse near-ties honestly (broaden / refine / ask founder). OPEN: does uncertainty-aware refusal beat top-1 in real retrieval quality? Propose wiring into minty memory ranking (AEGIS-audited, founder nod required per INTEGRATION law).

## Founder-proposed additions (PATCH README file_77 — recorded, not implemented)
- embedding-space identity: model ID + revision + preprocessing version + representation + dims + normalization (unstamped embeddings = no retrieval privilege)
- local embedding cache keyed by content-hash + space-ID; invalidate on change
- hybrid retrieval: reciprocal rank fusion `Σ 1/(k+rank)`, k tuned on eval data
- evaluation: labeled query/record pairs, Recall@k, MRR, nDCG — incl. irrelevant/no-answer queries
- stable memory IDs + provenance + access scope: filter access BEFORE ranking; retain originals + contradictions; quarantine untrusted
- AEGIS boundary (founder words): "local retrieval must not send private queries or embeddings externally" — approved public-only search lanes only
- install law (founder): manual, after runtime inspection; backup live code+memory; rollback version retained; recalibrate search/cite thresholds (0.15/0.08) against ranking comparison
