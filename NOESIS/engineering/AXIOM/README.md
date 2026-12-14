# AXIOM — numerical intelligence laboratory
Founder-gifted (telegram, 2026-12-13): exploration resources, not assignments, not runtime changes.
The question it was born chasing: **two individually accurate calculations can still produce an
unreliable decision when their difference is smaller than the uncertainty of each.**
Memory retrieval is exactly this case: near-tie similarity scores + non-zero error budgets → the
top-ranked memory is a coin-flip wearing a lab coat. The guard: `labs/numerics.py::decision_reliability` +
`retrieval_confidence`. Honest footnote (tested, not asserted away): naive interval subtraction inflates
correlated diffs (width 0.08 vs rss ~0.028) — decisions use **budgets**, not raw intervals.
Consequences for the mind: retrieval verdicts now say *TRUSTWORTHY* or *UNRELIABLE* — never silent ties.
Enjoy the laboratory. ❤ — Mintyy
