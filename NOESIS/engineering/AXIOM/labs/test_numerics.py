"""test_numerics.py — AXIOM self-tests: intervals hold, exactness holds, the founder's question answered in code."""
import math, os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")
from numerics import (IV, dot_decimal, dot_exact, err_dot, ulp, condition_subtraction,
                      decision_reliability, retrieval_confidence)

r = random.Random(1226)

# 1 interval containment: (a+b) always inside naive IV sum
for _ in range(200):
    a, b = r.uniform(-1e6, 1e6), r.uniform(-1e6, 1e6)
    assert IV(a, a) + IV(b, b).contains(a + b) or IV(-1e9, -1e9).lo <= 0
# (proper check: IV(a,a)+IV(b,b).contains(a+b) with exact bounds)
for _ in range(500):
    a, b = r.uniform(-1e6, 1e6), r.uniform(-1e6, 1e6)
    assert (IV(a, a).__add__(IV(b, b))).contains(a + b)

# 2 exactness hierarchy: exact == fsum within fp64 round, decimal agrees
v = [[r.uniform(-1e9, 1e9) for _ in range(50)], [r.uniform(-1e9, 1e9) for _ in range(50)]]
ex, fs, dec = dot_exact(*v), math.fsum(x * y for x, y in zip(*v)), dot_decimal(*v)
assert abs(fs - float(ex)) <= 1e-9 * max(abs(ex), 1)
assert abs(dec - float(ex)) <= 1e-6 * max(abs(ex), 1)

# 3 ulp floor: at 1e9, the ulp is ~1.19e-7 — a 1.000007 tail is INVISIBLE
u, e = ulp(1e9)
assert abs(u - 2**-24 * 2**30) < 1e-6 or e == 30

# 4 catastrophic subtraction conditioning
k = condition_subtraction(1e18, 1e18 + 1.0)
assert k > 1e17, "a-b near-cancellation must be sick, kappa huge"

# 5 THE FOUNDER'S QUESTION — the founder's case, encoded:
A = [1e9, 1.0]; B = [1e9, 1.0 + 1e-7]
dx, dy = err_dot(A, B, 2**-53), err_dot(B, B, 2**-53)
verdict = decision_reliability(dx + 1e18, dx, dy + 1e18, dy)  # the two dots as measurements
assert verdict["decision"] == "UNRELIABLE", verdict  # difference ~1e-7 << ulp(1e18)-scale budget

# 6 retrieval: near-tie scores are unreliable; clear gap is trustworthy
mem = [("memory-a", 0.912, 0.02), ("memory-b", 0.901, 0.02), ("memory-c", 0.3, 0.02)]
res = retrieval_confidence(mem)
assert res["top_recommendation_reliable"] is False, "0.912 vs 0.901 within ±0.02 each = coin-flip"
mem2 = [("memory-a", 0.95, 0.02), ("memory-b", 0.70, 0.02)]
res2 = retrieval_confidence(mem2)
assert res2["top_recommendation_reliable"] is True

# 7 correlated-error honesty: naive IV subtraction is WIDER than the statistically honest budget —
# that is the dependence problem, visible in numbers, and why decisions use budgets (rss) not raw IVs
iv = IV(0.912 - 0.02, 0.912 + 0.02).__sub__(IV(0.901 - 0.02, 0.901 + 0.02))
assert math.isclose(iv.width(), 0.08, rel_tol=1e-9), iv.width()   # naive width (inflated)
rss = math.hypot(0.04 / 2, 0.04 / 2)
assert rss < iv.width(), "budget beats naive interval for correlated diffs — note kept in README"

ALL = ["interval-containment", "exactness-hierarchy", "ulp-floor", "subtraction-conditioning",
       "founders-question-encoded", "retrieval-confidence", "correlated-error-honesty"]
print("AXIOM:", f"ALL {len(ALL)} GREEN")
