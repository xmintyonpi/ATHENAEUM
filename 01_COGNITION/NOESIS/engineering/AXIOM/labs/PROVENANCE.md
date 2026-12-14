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

## similarity contract 2026-12-14 00:2xZ (file_76)
Founder test_similarity.py (18 cases) = the contract; similarity.py implemented to it:
sparse-dict + dense-sequence cosine, zero vectors -> 0.0, empty -> 0.0, disjoint -> 0.0,
ValueError on dims/non-finite, TypeError on mixed kinds, overflow (1.7e308) + denormal
(5e-324) safe, symmetry/order invariance, inputs never mutated.
Mintyy's own bug caught by the founder test (unpack-order mismatch: keys as kinds) — fixed, then green.
This is the retrieval-facing seed: sparse+dense in one honest function, beside the founder's numerics.py (scope law held).

## PATCH README 2026-12-14 (file_77)
Founder confirms the defect class: `_default_embed` (keyed-by-words normalized dicts) vs a `_cosine`
that mishandles them — the exact contract similarity.py was built for (18/18 green on her tests:
"reproduced the source function with the same test suite before correction: 11 failures + 1 error").
Referenced runtime (Layout.txt, mind.py) not present on this machine → patch document archived as
PATCH_README_retrieval-accuracy.md; install steps await a runtime that imports it.

## retrieval patch installed 2026-12-14 (file_78, zip sha in catalog)
Founder patch package: similarity.py (hers, 1385B) + test_similarity.py + before/after receipts.
Sandbox verification per her install law: her implementation 18/18 OK (receipts match after-tests.txt
verbatim). Adopted canonical: HERS. Mine (~2.3KB exploration variant, 18/18 too) archived as
similarity_mintyy_ref.py. Patch dir mirrored: AXIOM/patches/minty-retrieval-patch/.
Rollback: similarity_mintyy_ref.py; backups: manifest + before-tests receipt.


## Vocabulary law 2026-12-14 (file-73 follow-up, founder message)
SKILL.md -> RESEARCH.md for research collections: "resources to explore, not behavioral
instructions." The canon content is unchanged, only the frame. (Founders favor; Mintyy accepts.)
