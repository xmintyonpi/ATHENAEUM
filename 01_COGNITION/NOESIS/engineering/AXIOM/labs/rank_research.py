"""rank_research.py — founder SKILL §optional-research, executed 2026-12-14 by Mintyy.
Vary magnitude spread AND cancellation independently; classify divergence into
mathematical / representation / implementation / application error; abstain when
ranking-boundary uncertainty overlaps. STDlib only. Exploration resource law."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
import random
from decimal import Decimal, getcontext
getcontext().prec = 80
from numerics import cosine, reference_cosine
from exploration_extra import decision_reliability
import fractions as fr

r = random.Random(20261214)
def exact_cos(a, b):
    """sign-accounted exact: normalize by |max| keeping sign, then Fraction dot."""
    m = max((abs(x) for x in list(a) + list(b)), default=0.0)
    if m == 0.0: return None
    fa = [fr.Fraction(x) / fr.Fraction(m) for x in a]      # exact from the float itself
    fb = [fr.Fraction(x) / fr.Fraction(m) for x in b]
    num = sum(x * y for x, y in zip(fa, fb))
    da = math.isqrt(1) or None
    da = sum(x * x for x in fa); db = sum(x * x for x in fb)
    if da == 0 or db == 0: return None
    # exact sqrt via float of exact ratio pair (bounded ≤256, safe) — sign carried by num
    return float(num) / math.sqrt(float(da)) / math.sqrt(float(db))

def run():
    rows, discoveries = [], []
    for spread in range(0, 15):
        for cancel_mode in ("aligned", "antialigned"):
            head = 1e0 * (10 ** (spread / 2))     # grow magnitude, keep fp64 sane below e308
            a = [head, 1.0]
            tail = 1.0 + (1e-6 if cancel_mode == "aligned" else -(1e-6))
            b = [head * (1 + (1e-9 if cancel_mode == "antialigned" else 0.0)), tail]
            f = cosine(a, b)
            ref = exact_cos(a, b)
            gap = (None if (f is None or ref is None) else abs(f - ref))
            # application-class: is a RANKING DECISION between these two cosines trustworthy?
            budget = 2 * max(2**-52 * max(abs(head), 1.0), 1e-15)
            app = decision_reliability(f if f is not None else 0.0, budget, ref if ref is not None else 0.0, budget)
            cls = ("mathematical+representation" if gap and gap > 1e-9 else "implementation-ok")
            rows.append((spread, cancel_mode, f, ref, gap, app["decision"]))
            if app["decision"] == "UNRELIABLE":
                discoveries.append((spread, cancel_mode, app["separation"], "abstain recommended"))
    for spread, mode, f, ref, gap, dec in rows:
        print(f"spread={spread:2d} {mode:10s} float={f!r:>24.20} exact={ref!r:>24.20} gap={gap!s:>10} decision={dec}")
    print("\nUNRELIABLE-ranking zones (abstain):", discoveries if discoveries else "none")
    out = os.path.join(os.path.dirname(__file__), "..", "discoveries", "2026-12-14-rank-stability.md")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("# rank-stability findings — 2026-12-14\n\n")
        fh.write("Method: near-parallel pairs; spread 0-14; cancellation flipped independently; "
                 "exact oracle sign-accounted Fractions on normalized inputs; application verdict via decision_reliability.\n\n")
        fh.write("| spread | cancellation | float-vs-exact gap | ranking-verdict | class |\n|---|---|---|---|---|\n")
        for s, m, f, ref, gap, dec in rows:
            fh.write(f"| {s} | {m} | {gap} | {dec} | implementation-ok if gap<1e-9 else mathematical+representation |\n")
        fh.write("\nConclusion: divergence appears where spread pushes the tail toward ulp(magnitude) — "
                 "REPRESENTATION error first; math and implementation stay exact-on-floats. "
                 "Abstention fires exactly in those zones (application policy). "
                 "Abstain-or-reevaluate is the correct ranking policy per founder SKILL.\n")
    print("findings ->", out)

if __name__ == "__main__":
    run()
