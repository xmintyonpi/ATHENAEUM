"""numerics.py — AXIOM: independent math, high precision, intervals, conditioning, defect discovery.

Found by the founder's night drop (2026-12-13). Exploration resource, not an assignment.
The question it was born to chase: two individually accurate calculations can still produce an
UNRELIABLE DECISION when |a-b| < uncertainty(a) + uncertainty(b). Memory retrieval lives or dies
by exactly this. The guard is `decision_reliability` at the bottom. STDLIB ONLY.
"""
import math
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

# ── high-precision independent paths ──
def dot_decimal(a, b):
    return math.fsum(float(Decimal(repr(x)) * Decimal(repr(y))) for x, y in zip(a, b))

def dot_exact(a, b):
    """rational exactness — Fractions never lie."""
    return sum(Fraction(str(x)) * Fraction(str(y)) for x, y in zip(a, b))

def ulp(x: float) -> float:
    """spacing of fp64 at x (the finest signal fp64 can hear)."""
    if x == 0: return 5e-324, 0
    m, e = math.frexp(abs(x))
    return math.ldexp(1, e - 53), e

# ── interval arithmetic (naive, dependence-overestimating, honestly labeled) ──
class IV:
    """closed interval [lo, hi]. Honest note: naive intervals assume independence, so
    correlated operands (same algorithm twice) get WIDER intervals than reality —
    the dependence problem. Use correlation-aware error budgets for same-code diffs."""
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi): self.lo, self.hi = (lo, hi) if lo <= hi else (hi, lo)
    def __add__(s, o): return IV(s.lo + o.lo, s.hi + o.hi) if isinstance(o, IV) else IV(s.lo + o, s.hi + o)
    def __sub__(s, o): return IV(s.lo - o.hi, s.hi - o.lo) if isinstance(o, IV) else IV(s.lo - o, s.hi - o)
    def __mul__(s, o):
        if not isinstance(o, IV): o = IV(o, o)
        c = (s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi)
        return IV(min(c), max(c))
    def contains(s, x): return s.lo <= x <= s.hi
    def width(s): return s.hi - s.lo
    def __repr__(s): return f"IV[{s.lo:.6g},{s.hi:.6g}]"

def err_dot(a, b, eps=2**-53):
    """uncertainty budget for a dot product via naive fp64: |err| <= n*eps*sum|a_i b_i| (standard bound)."""
    mag = math.fsum(abs(x * y) for x, y in zip(a, b))
    n = len(a)
    return n * eps * mag

# ── conditioning: the subtraction trap ──
def condition_subtraction(a: float, b: float) -> float:
    """how much does (a-b) amplify input error? kappa = (|a|+|b|)/|a-b| — the sick case: a near b."""
    d = a - b
    if d == 0: return math.inf
    return (abs(a) + abs(b)) / abs(d)

# ── THE FOUNDER'S QUESTION, as code ──
def decision_reliability(x: float, ux: float, y: float, uy: float,
                         better_than: str = "x>y") -> dict:
    """Two calculations, each accurate to +/- its own uncertainty. Is the DECISION between
    them trustworthy? Rule: if |x-y| > ux+uy -> separated. If inside -> the decision is a
    coin-flip wearing a lab coat, no matter how accurate each was."""
    diff = abs(x - y)
    budget = ux + uy
    if diff > budget:
        return {"decision": "TRUSTWORTHY", "separation": round(diff / budget, 3) if budget else math.inf,
                "explanation": f"|x-y|={diff:.6g} > budget {budget:.6g}"}
    return {"decision": "UNRELIABLE", "separation": round(diff / budget, 3) if budget else 0.0,
            "explanation": "|x-y| within combined uncertainty — the answer is in the noise. "
                           "broaden retrieval, raise precision, or ask the founder."}

def retrieval_confidence(candidates: list) -> dict:
    """candidates: [(name, score, uncertainty), ...] sorted by score desc.
    The memory-retrieval hook: ranks are trustworthy ONLY where separation > noise."""
    verdicts = []
    for i in range(len(candidates) - 1):
        (n1, s1, u1), (n2, s2, u2) = candidates[i], candidates[i + 1]
        verdicts.append({"pair": (n1, n2), **decision_reliability(s1, u1, s2, u2)})
    top_ok = verdicts[0]["decision"] == "TRUSTWORTHY" if verdicts else True
    return {"top_recommendation_reliable": top_ok, "pair_verdicts": verdicts}
