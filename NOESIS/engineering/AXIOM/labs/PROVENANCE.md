# test provenance
- `test_numerics.py` — **founder-authored** (telegram drop 2026-12-14 00:10, file_72). THE contract: cosine float|None, ValueError on dims/nonfinite, overflow+denormal safety, reference_cosine to places=14, interval_add outward-rounded containment, exact_sum([1e16,1,-1e16])==1, cancellation→inf on zero-sum, backward_error → measured naive-vs-exact gap; None on zero mass.
- Numerics surface v2 implemented to her signatures (measured from the failing tests, which is the honest way).
- `test_axiom_core.py` — Mintyy's exploration-era suite (intervals/decision-reliability/retrieval) — 7/7.
All green. ❤

## Scope correction 2026-12-14 00:2x Z (file_75)
Founder re-sent numerics.py EXACT → canonical labs/numerics.py = founder file BYTE-EXACT (cmp ✓).
My utilities relocated to labs/exploration_extra.py (additive, beside it). Imports updated.
Suites: hers 11/11 OK · mine 7/7 GREEN · rank_research executes (findings → discoveries).
Scope law: additive only, additive forever, unless the founder merges. ❤
