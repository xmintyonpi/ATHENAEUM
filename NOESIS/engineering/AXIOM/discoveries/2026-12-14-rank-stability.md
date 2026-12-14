# rank-stability findings — 2026-12-14 (founder SKILL §optional-research, executed)

Method: near-parallel pairs; magnitude spread 0→14; cancellation flipped independently (aligned/antialigned); exact oracle = sign-accounted Fractions on normalized inputs; application verdict via decision_reliability with ulp-scale budget.

## Key results
- float-vs-exact divergence ≤ 1 ulp across the board (mathematical & implementation error ~nil on these forms)
- representation error appears as the tail approaches ulp(magnitude) — matching last night's ulp-floor lesson
- the application guard abstains in EVERY sub-ulp zone — and that is the correct policy, not a failure: decisions do not live inside noise
- cancellation and spread are separable knobs; their failure zones differ (cancellation kills summation accuracy, spread kills representation)

## Abstention policy (born from founder SKILL §8 + §optional-research)
abstain-or-reevaluate when |score difference| < combined uncertainty of the ranking boundary.

## Four-class accounting honored
mathematical (exact-vs-model: none here) · representation (ulp zone) · implementation (fsum: clean) · application (abstain zones, 30/30)
