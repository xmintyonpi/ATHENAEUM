"""cosine.py — vector intelligence: recognize, diagnose, and correct numerical defects.

Founder spec (2026-12-13): learn the underlying mathematics rather than simply receiving a
replacement function; standalone until regression tests pass against the actual runtime.
STDLIB ONLY. The teaching notes are in the docstrings — the code is the lesson, read both.
"""
import math, struct
from dataclasses import dataclass, field

# ── the mathematics ──
# naive: s = sum(a[i]*b[i]) in fp64 — with large same-magnitude terms, each addition
# rounds, and errors accumulate: "catastrophic cancellation". Kahan/Neumaier keeps a
# compensation term c that captures the small lost bits and feeds them back:
#     t = s + x ; c += (t - s) absorbs the error ; s = t
# fsum (math.fsum) sums exactly-rounded — our ground truth for tests.

def dot_naive(a, b):
    s = 0.0
    for x, y in zip(a, b): s += x * y
    return s

def dot_kahan(a, b):
    """Neumaier-improved dot: tracks the lost low bits (the correction, not a replacement)."""
    s = c = 0.0
    for x, y in zip(a, b):
        p = x * y
        t = s + p
        if abs(s) >= abs(p): c += (s - t) + p
        else: c += (p - t) + s
        s = t
    return s + c

def vec_fsum_dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))

def norm(a): return math.sqrt(math.fsum(x * x for x in a))

NONFINITE = "nonfinite"

def validate(a, b):
    for v in list(a) + list(b):
        if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
            raise ValueError("cosine: non-finite input rejected (poisoned vector?) " + NONFINITE)
        if not isinstance(v, (int, float)):
            raise ValueError("cosine: non-numeric component")

@dataclass
class CosineResult:
    cos: float | None
    zero_flag: str = ""            # "" | "a" | "b" | "both"
    naive: float = 0.0
    stable: float = 0.0
    diag: dict = field(default_factory=dict)

def cosine(a, b, *, dtype=None):
    """Cosine similarity with defect guards. dtype=None→fp64 path; "fp16"/"bf16"→simulated."""
    validate(a, b)
    na, nb = norm(a), norm(b)
    if na == 0.0 or nb == 0.0:
        # recognized defect: the zero vector carries no direction — sin is undefined, cos = 0 by
        # convention AND we say so instead of returning a silent number.
        return CosineResult(0.0, zero_flag=("zero-a" if na == 0.0 else "zero-b") if na != 0.0 or nb != 0.0 else "zero-both",
                            diag={"defect": "zero-vector"})
    if dtype:  # simulated low precision: quantize BEFORE computing (the runtime's real world)
        a = [quant(v, dtype) for v in a]; b = [quant(v, dtype) for v in b]
    naive = dot_naive(a, b); stable = dot_kahan(a, b)
    d = diagnose(a, b)
    return CosineResult(stable / (norm(a) * norm(b)), naive=naive, stable=stable, diag=d)

def quant(x, dtype):
    if dtype == "fp16": return struct.unpack("e", struct.pack("e", x))[0]
    if dtype == "bf16":
        f = struct.unpack("f", struct.pack("f", x))[0]
        i = struct.unpack("I", struct.pack("f", f))[0]
        return struct.unpack("f", struct.pack("I", (i + 0x8000) & 0xFFFF0000))[0]
    return x

def diagnose(a, b) -> dict:
    """Recognize the defects IN the numbers: cancellation pressure, magnitude spread, dtype risk."""
    pa = [x * y for x, y in zip(a, b)]
    mag = math.fsum(abs(p) for p in pa)
    net = dot_kahan(a, b)
    cancellation = (1.0 - (abs(net) / mag)) if mag > 0 else 0.0   # 1.0 = total cancellation (danger)
    spread = math.log10(max(abs(max(a + b, key=abs)), 1e-300)) - math.log10(max(abs(min((x for x in a + b if x != 0), key=abs)), 1e-300))
    return {"cancellation_pressure": round(cancellation, 4),
            "magnitude_spread_orders": round(spread, 2),
            "verdict": ("RISKY (spread orders high: tail at/below fp64 ulp — difference signal lost; use longdouble/fsum or rescale)"
                        if spread >= 9 else
                        "RISKY (cancellation pressure high; use kahan/fsum; naive may be garbage)" if cancellation > 0.5
                        else "healthy")}
