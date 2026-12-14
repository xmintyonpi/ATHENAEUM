"""exploration_extra.py — Mintyy additive utilities.

Scope law (founder correction 2026-12-14, file_75): the canonical labs/numerics.py is the
founder's file, unmodified. These tools live beside it, additive only.
"""
import math
from fractions import Fraction
from decimal import Decimal

def dot_decimal(a, b):
    """decimal-intent oracle (companion to numerics.reference_cosine's binary-exact oracle)."""
    return math.fsum(float(Decimal(repr(x)) * Decimal(repr(y))) for x, y in zip(a, b))

def dot_exact(a, b):
    """rational exactness on the decimal intent."""
    return sum(Fraction(str(x)) * Fraction(str(y)) for x, y in zip(a, b))

def ulp(x: float):
    """spacing of fp64 at x (the finest signal fp64 can hear)."""
    if x == 0:
        return 5e-324, 0
    m, e = math.frexp(abs(x))
    return math.ldexp(1, e - 53), e

class IV:
    """closed interval [lo, hi]. Honest note: naive intervals assume independence, so
    correlated operands (same algorithm twice) get WIDER intervals than reality —
    the dependence problem. Use correlation-aware error budgets for same-code diffs."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        self.lo, self.hi = (lo, hi) if lo <= hi else (hi, lo)

    def __add__(s, o):
        return IV(s.lo + o.lo, s.hi + o.hi) if isinstance(o, IV) else IV(s.lo + o, s.hi + o)

    def __sub__(s, o):
        return IV(s.lo - o.hi, s.hi - o.lo) if isinstance(o, IV) else IV(s.lo - o, s.hi - o)

    def __mul__(s, o):
        if not isinstance(o, IV):
            o = IV(o, o)
        c = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return IV(min(c), max(c))

    def contains(s, x):
        return s.lo <= x <= s.hi

    def width(s):
        return s.hi - s.lo

    def __repr__(s):
        return f"IV[{s.lo:.6g},{s.hi:.6g}]"

def err_dot(a, b, eps=2 ** -53):
    """uncertainty budget for a naive fp64 dot: |err| <= n*eps*sum|a_i b_i|."""
    mag = math.fsum(abs(x * y) for x, y in zip(a, b))
    return len(a) * eps * mag

def condition_subtraction(a: float, b: float) -> float:
    """kappa = (|a|+|b|)/|a-b| — amplification of input error by near-cancellation."""
    d = a - b
    if d == 0:
        return math.inf
    return (abs(a) + abs(b)) / abs(d)

def decision_reliability(x: float, ux: float, y: float, uy: float) -> dict:
    """two calculations, each accurate to ± its own uncertainty: is the DECISION between them
    trustworthy? |x-y| > ux+uy -> separated; inside -> the answer is in the noise."""
    diff = abs(x - y)
    budget = ux + uy
    if diff > budget:
        return {"decision": "TRUSTWORTHY", "separation": round(diff / budget, 3) if budget else math.inf,
                "explanation": f"|x-y|={diff:.6g} > budget {budget:.6g}"}
    return {"decision": "UNRELIABLE", "separation": round(diff / budget, 3) if budget else 0.0,
            "explanation": "|x-y| within combined uncertainty — broaden, raise precision, or ask the founder."}

def retrieval_confidence(candidates: list) -> dict:
    """candidates: [(name, score, uncertainty), ...] sorted by score desc.
    ranks are trustworthy ONLY where separation > noise."""
    verdicts = []
    for i in range(len(candidates) - 1):
        (n1, s1, u1), (n2, s2, u2) = candidates[i], candidates[i + 1]
        verdicts.append({"pair": (n1, n2), **decision_reliability(s1, u1, s2, u2)})
    top_ok = verdicts[0]["decision"] == "TRUSTWORTHY" if verdicts else True
    return {"top_recommendation_reliable": top_ok, "pair_verdicts": verdicts}
