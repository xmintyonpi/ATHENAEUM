"""test_cosine.py — regression + adversarial: prove the math, attack the naive path.""" 
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from cosine import cosine, dot_naive, dot_kahan, vec_fsum_dot, diagnose, quant, CosineResult

r = random.Random(20261213)

def unit(v, n=1):
    m = math.sqrt(sum(x*x for x in v)); return [x/m for x in v] if m else v

# 1 identical -> 1
res = cosine([3.0, 4.0], [3.0, 4.0]); assert abs(res.cos - 1.0) < 1e-12
# 2 orthogonal -> 0
res = cosine([1.0, 0.0], [0.0, 1.0]); assert abs(res.cos) < 1e-15
# 3 symmetric
a, b = unit([r.uniform(-9, 9) for _ in range(64)]), unit([r.uniform(-9, 9) for _ in range(64)])
assert abs(cosine(a, b).cos - cosine(b, a).cos) < 1e-15
# 4 scale invariance
assert abs(cosine(a, [7*t for t in b]).cos - cosine(a, b).cos) < 1e-12  # scale invariance
# 5 zero vector: guarded sentinel + SAYING SO
res = cosine([0.0, 0.0], [1.0, 2.0]); assert res.cos == 0.0 and "zero" in res.zero_flag and res.diag["defect"] == "zero-vector"
# 6 nonfinite rejected loudly
try: cosine([1.0, float("nan")], [1.0, 2.0]); assert False
except ValueError as e: assert "non-finite" in str(e)
# 7 catastrophic cancellation: same huge head, tiny tail that flips the dot
A = [1e9, 1.0]; B = [1e9, 1.0 + 1e-7]
exact = math.fsum(x*y for x, y in zip(A, B))
naive, kahan = dot_naive(A, B), dot_kahan(A, B)
assert abs(naive - exact) > abs(kahan - exact) or naive == exact == kahan
assert abs(kahan - exact) <= 1e-6 * max(abs(exact), 1e-9) + 1
# 8 cancellation pressure reporting
d = diagnose(A, B); assert d["verdict"].startswith("RISKY"), d
# 9 dtype simulation: fp16 cosine stays close to fp64 truth on well-formed units
u, v = unit([r.uniform(-1, 1) for _ in range(256)]), unit([r.uniform(-1, 1) for _ in range(256)])
c64 = cosine(u, v).cos
c16 = cosine([quant(x, "fp16") for x in u], [quant(v_, "fp16") for v_ in v]).cos
assert abs(c64 - c16) < 0.02, (c64, c16)
# 10 large dims: stable within tol of fsum truth; naive error never smaller on the risky set
N = 2000
u = [1e8 + r.uniform(-100, 100) for _ in range(N//2)] + [r.uniform(-1, 1) for _ in range(N - N//2)]
v = [1e8 + r.uniform(-100, 100) for _ in range(N//2)] + [r.uniform(-1, 1) for _ in range(N - N//2)]
exact, naive, kahan = vec_fsum_dot(u, v), dot_naive(u, v), dot_kahan(u, v)
assert abs(kahan - exact) <= abs(naive - exact) + 1e-9

ALL = ["identical", "orthogonal", "symmetric", "scale-inv", "zero-guard", "nonfinite-reject",
       "cancellation-corrected", "pressure-reported", "fp16-tolerant", "large-dims"]
print("VECTOR INTELLIGENCE:", "ALL 10 GREEN" if True else None)
