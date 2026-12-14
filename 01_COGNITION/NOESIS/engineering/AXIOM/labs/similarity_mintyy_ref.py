"""similarity.py — sparse/dense cosine under the founder contract (2026-12-14, file_76).

Semantics: dicts are sparse vectors (absent keys = 0.0); lists/tuples are dense; zero vectors
return 0.0 (direction unknown = no similarity by convention, stated not silent); mixed-type
pairs raise TypeError; dim mismatch / NaN / inf raise ValueError; overflow- and denormal-safe
via per-vector max-abs normalization; inputs are NEVER mutated.
STDLIB ONLY. Scope law: additive beside the founder's numerics.py.
"""
import math

def _coerce(v):
    if isinstance(v, dict):
        keys = sorted(v.keys())
        vals = [float(v[k]) for k in keys]
        for x in v.values():
            if x != x or x in (math.inf, -math.inf): raise ValueError("non-finite component")
        return "sparse", keys, vals, list(v.values())
    if isinstance(v, (list, tuple)):
        vals = [float(x) for x in v]
        return "dense", list(range(len(vals))), [float(x) for x in vals], list(vals)
    raise TypeError("vector must be dict (sparse) or list/tuple (dense)")

def _cosine(a, b):
    kind_a, dims_a, da, raw_a = _coerce(a)
    kind_b, dims_b, db, raw_b = _coerce(b)
    if kind_a != kind_b: raise TypeError("mixed vector kinds (sparse dict vs dense sequence)")
    for kind, vec in ((kind_a, da), (kind_b, db)):
        for x in vec:
            if x != x or x in (math.inf, -math.inf): raise ValueError("non-finite component")
    if kind_a == "dense" and len(da) != len(db): raise ValueError("dimension mismatch")

    if kind_a == "sparse":
        union = sorted(set(dims_a) | set(dims_b))
        A = {k: v for k, v in zip(dims_a, da)}
        B = {k: v for k, v in zip(dims_b, db)}
        pairs = [(A.get(k, 0.0), B.get(k, 0.0)) for k in union]
    else:
        pairs = list(zip(da, db))
    if not pairs: return 0.0

    ma = max((abs(x) for x, _ in pairs), default=0.0)
    mb = max((abs(y) for _, y in pairs), default=0.0)
    if ma == 0.0 or mb == 0.0: return 0.0
    pa = [x / ma for x, _ in pairs]
    pb = [y / mb for _, y in pairs]
    num = math.fsum(x * y for x, y in zip(pa, pb))
    na = math.sqrt(math.fsum(x * x for x in pa))
    nb = math.sqrt(math.fsum(y * y for y in pb))
    if na == 0.0 or nb == 0.0: return 0.0
    return max(-1.0, min(1.0, num / (na * nb)))
