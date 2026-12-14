"""Educational numerical tools; finite binary64 inputs, no external dependencies."""
import math
from fractions import Fraction
from decimal import Decimal, localcontext

def vectors(a,b):
    a,b=list(map(float,a)),list(map(float,b))
    if len(a)!=len(b) or not a: raise ValueError('Equal nonempty dimensions required')
    if not all(map(math.isfinite,a+b)): raise ValueError('Finite inputs required')
    return a,b

def cosine(a,b):
    a,b=vectors(a,b)
    sa,sb=max(map(abs,a)),max(map(abs,b))
    if not sa or not sb: return None
    a=[x/sa for x in a];b=[x/sb for x in b]
    na,nb=math.hypot(*a),math.hypot(*b)
    return max(-1.,min(1.,math.fsum((x/na)*(y/nb) for x,y in zip(a,b))))

def reference_cosine(a,b,precision=80):
    a,b=vectors(a,b)
    with localcontext() as ctx:
        ctx.prec=precision
        # Exact rational accumulation of the supplied binary floats.
        a,b=list(map(Fraction,a)),list(map(Fraction,b))
        aa,bb=sum(x*x for x in a),sum(y*y for y in b)
        if not aa or not bb: return None
        ab=sum(x*y for x,y in zip(a,b))
        def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)
        return dec(ab)/dec(aa*bb).sqrt()

def interval_add(a,b):
    if not all(map(math.isfinite,(*a,*b))) or a[0]>a[1] or b[0]>b[1]: raise ValueError('Finite ordered endpoints required')
    return math.nextafter(a[0]+b[0],-math.inf),math.nextafter(a[1]+b[1],math.inf)

def exact_sum(values): return sum(map(Fraction,values),Fraction(0))

def cancellation(values):
    v=list(map(Fraction,values)); s=abs(sum(v)); n=sum(map(abs,v))
    return n/s if s else (math.inf if n else None)

def backward_error(a,b,x):
    # Scalar normwise residual relative to |a||x|+|b|, evaluated exactly.
    a,b,x=map(Fraction,(a,b,x)); d=abs(a)*abs(x)+abs(b)
    return abs(b-a*x)/d if d else None

if __name__=='__main__':
    v=[1e16,1.,-1e16]
    print('Ordinary sum:',sum(v),'fsum:',math.fsum(v),'exact:',exact_sum(v))
    print('Cancellation condition:',cancellation(v))
    print('Cosine extreme:',cosine([1e308,1e308],[1e308,1e308]))
    print('Interval 0.1+0.2:',interval_add((.1,.1),(.2,.2)))

# ── high-precision independent paths ──
def dot_decimal(a, b):
    return math.fsum(float(Decimal(repr(x)) * Decimal(repr(y))) for x, y in zip(a, b))

def dot_exact(a, b):
    """rational exactness on the DECIMAL intent (companion to exact_sum's binary-value exactness)."""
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
