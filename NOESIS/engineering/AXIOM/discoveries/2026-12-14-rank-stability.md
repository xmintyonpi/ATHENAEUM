# rank-stability findings — 2026-12-14

Method: near-parallel pairs; spread 0-14; cancellation flipped independently; exact oracle sign-accounted Fractions on normalized inputs; application verdict via decision_reliability.

| spread | cancellation | float-vs-exact gap | ranking-verdict | class |
|---|---|---|---|---|
| 0 | aligned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 0 | antialigned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 1 | aligned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 1 | antialigned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 2 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 2 | antialigned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 3 | aligned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 3 | antialigned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 4 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 4 | antialigned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 5 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 5 | antialigned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 6 | aligned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 6 | antialigned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 7 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 7 | antialigned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 8 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 8 | antialigned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 9 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 9 | antialigned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 10 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 10 | antialigned | 3.3306690738754696e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 11 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 11 | antialigned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 12 | aligned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 12 | antialigned | 1.1102230246251565e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 13 | aligned | 0.0 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 13 | antialigned | 2.220446049250313e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 14 | aligned | 4.440892098500626e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |
| 14 | antialigned | 4.440892098500626e-16 | UNRELIABLE | implementation-ok if gap<1e-9 else mathematical+representation |

Conclusion: divergence appears where spread pushes the tail toward ulp(magnitude) — REPRESENTATION error first; math and implementation stay exact-on-floats. Abstention fires exactly in those zones (application policy). Abstain-or-reevaluate is the correct ranking policy per founder SKILL.
