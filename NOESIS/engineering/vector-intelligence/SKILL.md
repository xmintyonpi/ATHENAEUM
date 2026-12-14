---
name: vector-intelligence
description: >
  Recognize, diagnose and correct numerical defects in embedding/cosine work — standalone
  capability until regression tests pass against the actual runtime. Learn the mathematics
  (cancellation, Kahan compensation, dtype quantization) rather than receiving a replacement
  function.
version: 1.0.0
owner: NOESIS (mintyy), founder-commissioned 2026-12-13
---
# Vector intelligence

The defect families, in plain math:
1. **Catastrophic cancellation** — naive summation of many signed terms loses low bits; Kahan/Neumaier
   keeps a compensation term. See `dot_kahan` docstring. Ground truth = `math.fsum`.
2. **Zero vectors carry no direction** — return 0.0 *and say so* (`zero_flag`); silent numbers are lies.
3. **Non-finite poison** — NaN/Inf inputs rejected loudly, never propagated.
4. **Low-precision drift** — fp16/bf16 quantization simulated via `quant()`; tolerance stated in tests, not vibes.
5. **Cancellation pressure / magnitude spread** — `diagnose()` reports numbers, not adjectives.

## Discipline
- `test_cosine.py`: 10 properties, stdlib only. Run before ANY runtime integration.
- STANDALONE until regression green against the actual runtime (INTEGRATION.md step 2).
- Never replace a functioning memory system's function: shadow-compute first.
