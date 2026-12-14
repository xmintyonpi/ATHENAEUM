# adaptive-precision
OPEN from ulp-floor: start fp64; when diagnose() flags spread ≥ 9 or cancellation > 0.5, escalate the TAIL to longdouble/fraction — pay precision only where signal lives. Cost model pending (memory-retrieval speed vs correctness).
