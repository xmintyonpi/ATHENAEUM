> STATUS: study note — distilled 2026-12-13, test receipts cited; NOT runtime code.
# floating-point arithmetic
fp64: 53-bit significand ⇒ ulp(x) = ldexp(1, e-53). The tail of [1e9,1]·[1e9,1+1e-7] is ~1.0 against magnitude 1e18 — 9 spread orders ⇒ below one ulp: not imprecise, INAUDIBLE. Lesson: precision limits are representational, not computational. Receipt: vector-intelligence diagnose() ulp-floor verdict.
