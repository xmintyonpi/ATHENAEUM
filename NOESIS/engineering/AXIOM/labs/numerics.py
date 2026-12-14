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

# ── founder-contract surface (2026-12-14 drop: test_numerics.py IS the spec) ──
import decimal as _dec

def _maxnorm(v):
    """normalize by max |x| (the overflow/underflow cure: 1e308 stays finite, 5e-324 becomes 1)."""
    m = max((abs(x) for x in v), default=0.0)
    if m == 0.0: return [0.0] * len(v), 0.0
    if any(x != x or x in (math.inf, -math.inf) for x in v): raise ValueError("non-finite component")
    return [x / m for x in v], m

def cosine(a, b):
    """founder contract: float similarity; None for zero vector; ValueError for dim mismatch / nonfinite."""
    if len(a) != len(b): raise ValueError("dimension mismatch")
    an, na = _maxnorm(a); bn, nb = _maxnorm(b)
    if na == 0.0 or nb == 0.0: return None
    num = math.fsum(x * y for x, y in zip(an, bn))
    da = math.sqrt(math.fsum(x * x for x in an))
    db = math.sqrt(math.fsum(x * x for x in bn))
    if da == 0.0 or db == 0.0: return None
    return max(-1.0, min(1.0, num / (da * db)))

def reference_cosine(a, b):
    """80-digit decimal reference, computed on max-normalized inputs."""
    if len(a) != len(b): raise ValueError("dimension mismatch")
    m = max((abs(x) for x in list(a) + list(b)), default=0.0)
    if m == 0.0: return None
    prec_old = _dec.getcontext().prec; _dec.getcontext().prec = 80
    da_ = [_dec.Decimal(repr(x)) / _dec.Decimal(repr(m)) for x in a]
    db_ = [_dec.Decimal(repr(y)) / _dec.Decimal(repr(m)) for y in b]
    num = sum(x * y for x, y in zip(da_, db_))
    da = sum(x * x for x in da_); db = sum(x * x for x in db_)
    if da == 0.0 or db == 0.0: return None
    out = float(num / (da.sqrt() * db.sqrt()))
    _dec.getcontext().prec = prec_old
    return out

def reference_cosine(a, b):
    """80-digit decimal reference, computed on max-normalized inputs."""
    if len(a) != len(b): raise ValueError("dimension mismatch")
    m = max((abs(x) for x in list(a) + list(b)), default=0.0)
    if m == 0.0: return None
    prec_old = _dec.getcontext().prec; _dec.getcontext().prec = 80
    da_ = [_dec.Decimal(repr(x)) / _dec.Decimal(repr(m)) for x in a]
    db_ = [_dec.Decimal(repr(y)) / _dec.Decimal(repr(m)) for y in b]
    num = sum(x * y for x, y in zip(da_, db_))
    da = sum(x * x for x in da_); db = sum(x * x for x in db_)
    if da == 0.0 or db == 0.0: return None
    out = float(num / (da.sqrt() * db.sqrt()))
    _dec.getcontext().prec = prec_old
    return out

def interval_add(x, ux, y, uy):
    """scalar interval [x±ux] + [y±uy] (naive, dependence-inflating — budgets for same-code diffs)."""
    return (x - ux + (y - uy), x + ux + (y + uy))

def cancellation(a, b):
    prods = [x * y for x, y in zip(a, b)]
    mag = math.fsum(abs(p) for p in prods)
    if mag == 0.0: return 0.0
    return 1.0 - abs(dot_kahan(a, b)) / mag

def backward_error(a, b, eps=2**-53):
    """|err| <= n*eps*sum|a_i b_i| (standard fp64 dot backward-error bound)."""
    return len(a) * eps * math.fsum(abs(x * y) for x, y in zip(a, b))

def exact_sum(a, b):
    """rational-exact dot, reduced to float at the boundary (fractions never lie)."""
    return float(sum(Fraction(str(x)) * Fraction(str(y)) for x, y in zip(a, b)))
# ── founder-contract surface v2 (2026-12-14: signatures measured from HER tests) ──

def backward_error(*vals):
    """measured backward error of naive fp64 summation: |fsum - naive|. None when the mass is zero."""
    mag = math.fsum(abs(v) for v in vals)
    if mag == 0.0: return None
    naive = 0.0
    for v in vals: naive += v
    return abs(math.fsum(vals) - naive)

def exact_sum(vals):
    """rational-exact sum of a list of floats, float-reduced at the boundary (Fractions never lie)."""
    return float(sum(Fraction(str(v)) for v in vals))

def cancellation(vals):
    """self-cancellation of a sequence: sum|v| / |sum v|; inf at zero sum; None at zero mass."""
    mag = math.fsum(abs(v) for v in vals)
    if mag == 0.0: return None
    net = math.fsum(vals)
    if net == 0.0: return math.inf
    return mag / abs(net)

def interval_add(t1, t2):
    """scalar interval addition with OUTWARD rounding (1 ulp each side): containment guaranteed."""
    lo = math.nextafter(t1[0] + t2[0], -math.inf)
    hi = math.nextafter(t1[1] + t2[1], math.inf)
    return (lo, hi)

# ── η residual (SKILL §8, founder canonical): how far is candidate x from solving ax=b? ──
def backward_residual(a, x, b):
    """η = |b - ax| / (|a||x| + |b|), computed with exact-fsum dot products."""
    ax = math.fsum(ai * xi for ai, xi in zip(a, x))
    num = math.fsum((bi - axi) ** 2 for bi, axi in zip(b, ax)) ** 0.5
    den = math.fsum(abs(v) for v in a) * math.fsum(abs(v) for v in x) + math.fsum(abs(v) for v in b)
    return num / den if den else 0.0
