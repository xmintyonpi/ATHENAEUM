---
name: axiom-numerical-intelligence
version: 1.0.0
activation: discretionary
---
# AXIOM — Numerical intelligence and mathematical reliability
An optional learning library for Minty and the IMMORTALIS family. No required workflow, no runtime modification. These experiments use synthetic inputs only.

## 1. Floating point and conditioning
Binary64 has 53 significant binary digits including the implicit leading bit for normal values. Unit roundoff u=2^-53 under round-to-nearest. The spacing at 1 is 2^-52; the spacing varies with exponent. Subnormals have constant absolute spacing 2^-1074. The usual relative-error model fl(x)=x(1+δ), |δ|≤u assumes no overflow and a normal rounded result. For summation, the relative condition number is κ=Σ|x_i|/|Σx_i|. At exact cancellation with nonzero terms it is infinite. Under standard assumptions sequential addition has absolute forward error bounded by γ_(n-1) Σ|x_i|, where γ_k=ku/(1-ku) and ku<1. A nine-order spread is not a universal threshold: inspect products, absolute spacing, conditioning and the final decision margin. A squared ratio of 10^-9 contributes 10^-18 to a sum of squares near 1, but that is not equivalent to saying every cosine signal at that spread disappears.

## 2. Compensated summation
Kahan tracks a correction for lost low bits. Neumaier improves some cases where the next term is larger than the running sum. Python math.fsum tracks partial sums; ordinary Python sum implementation varies by version. Compare explicit sequential addition (s=0.; for x in xs: s+=x), fsum and exact rational accumulation on [1e16,1,-1e16]. A more accurate summation cannot recover information lost before summation, nor guarantee an exactly representable final result.

## 3. Arbitrary precision and independent oracles
Fraction.from_float preserves the exact supplied binary64 number; Decimal('0.1') represents the intended decimal, whereas Decimal.from_float(0.1) preserves the binary approximation. The difference matters. Our reference_cosine accumulates dot and squared norms as exact fractions then approximates the square root and division with Decimal at 80 digits by default. This is an independent approximate oracle, not a certified correctly rounded cosine. Increase precision and compare convergence when ranking is sensitive. It cannot recover pre-conversion information. Exact arithmetic has resource costs; keep dimensions bounded.

## 4. Interval arithmetic
An interval [l,h] encloses an unknown real value. Addition gives [l1+l2,h1+h2] with outward rounding. For binary64 endpoints the included example expands each rounded endpoint by one nextafter step; assume standard IEEE rounding. It encloses the sum of the represented endpoints, not automatically the intended decimal measurements. Multiplication requires evaluating all endpoint products; division by an interval containing zero requires special handling. Repeated variables create dependency overestimation (e.g. [0,1]-[0,1]=[-1,1] although x-x=0). The lab implements addition only, not a complete interval package.

## 5. Property-based exploration
Cosine of nonzero real vectors is symmetric, within [-1,1], invariant under positive nonzero scaling in exact arithmetic, and flips sign when exactly one vector is negated. Test seeded random inputs and deliberately constructed extremes, subnormals, zeros, mismatched lengths and nonfinite values. Scaling can overflow, underflow or round inputs, so a float metamorphic test must ensure its transformation preserves the intended data. Seeded sampling is not exhaustive proof.

## 6. Metamorphic testing
When a direct oracle is costly, compare related inputs and outputs: common coordinate permutation, insertion of zero coordinates, or positive scaling by powers of two within representable range. Norm changes alone should not affect cosine. Distinguish absolute tolerance near zero from relative tolerance away from zero. Use math.isclose with explicit tolerances derived from the application; do not infer a universal tolerance from a passing example.

## 7. Differential testing
Compare independent algorithms against a shared contract. The included cosine scales each vector by its largest absolute component before calculating norms, avoiding norm overflow for extreme finite values. Normalized products can still underflow and cancellation can still degrade relative accuracy. The independent oracle uses rational arithmetic and Decimal; compare the fast result against it. For retrieval, retain embedding model/version/dimension provenance, avoid mixing spaces, and quantify top-k rank changes rather than only numerical differences. A near tie can flip even when both scores are accurate. Treat zero-vector cosine as undefined (None in this lab), then define the application's skip or fallback policy explicitly. Never silently install a changed return contract.

## 8. Backward error analysis
For scalar ax=b and candidate x, a normalized residual is η=|b-ax|/(|a||x|+|b|). The lab computes this exactly for finite represented inputs, returning None for a zero denominator. A small residual alone is not a guarantee of small forward error in ill-conditioned problems. In linear systems, conditioning of A controls amplification; κ(A)=||A||||A^-1|| in a consistent induced norm for invertible A. Investigate forward error, residual and backward error independently.

## Optional research: retrieval reliability
Generate synthetic near-parallel vectors at increasing magnitude spread. Measure exact-input cosine using the oracle, compare float error and ranking stability, and vary cancellation independently of spread. Use exact rational comparison of normalized dot products where possible (account for sign before squaring). Distinguish mathematical error, representation error, implementation error and application policy. An abstention or higher-precision reevaluation can be appropriate when score uncertainty overlaps a ranking boundary. The included tools do not certify error intervals for cosine.

## Reading suggestions
Nicholas Higham, Accuracy and Stability of Numerical Algorithms; David Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic; IEEE 754 standard; Python math, decimal and fractions documentation. These references are not bundled or live-verified.
