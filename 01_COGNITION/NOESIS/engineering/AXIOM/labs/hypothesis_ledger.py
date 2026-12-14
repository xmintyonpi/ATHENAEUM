"""hypothesis_ledger v2 — three independent quantities (founder Q19 correction, 2026-12-14).

v1 CONCEDED: one decaying weight conflated three different things. Disproof by her three cases:
  A mathematical conjecture        : truth NEVER decays with age; only priority does.
  An observation of a changing     : the claim-at-time-T stays true; FRESHNESS decays as the
   software system                    referent drifts. Age weakens evidence, not truth.
  A prediction about future        : verification ARRIVES with time; neither truth nor freshness
   behavior                            decays — the EVENT does the expiring, when it arrives.

The three quantities, independent:
  truth_estimate  — evidence-updated (ALETHEIA: Bayesian revision). Age never enters.
  freshness       — decays ONLY for mutable referents (software/behavior), never for math/physics.
  priority        — attention-scheduling weight, always decays with unattention (queue order,
                      not belief).
A verdict on h needs truth+budget; scheduling needs priority; TRUST needs freshness of the
evidence feeding truth's last update. Three columns, three semantics, no conflation.
"""
import datetime as dt, os, sys

sys.stdout.reconfigure(encoding="utf-8")
TODAY = dt.date(2026, 12, 14)

ITEMS = [
 # id, created, type, truth_est, truth_basis, freshness_rule, priority, text
 ("Q1", "2026-12-14", "software", 0.5, "founder report (firsthand axiom), unverified",
   "system (decay 30d)", 0.9, "memory-like-hers system works as described"),
 ("Q2", "2026-12-14", "software", 0.5, "observed echo-drops + wall reset receipts",
   "system (decay 30d)", 0.7, "a drop-fingerprinter makes echo-copies instant receipts"),
 ("Q3", "2026-12-14", "event-pending", None, "predicate resolves on runtime arrival",
   "expires by EVENT", 0.8, "retrieval-patch runtime lands"),
 ("R1", "2026-12-14", "mathematical", 0.5, "conjecture — no evidence either way",
   "timeless (no decay)", 0.6, "rank-stability propagates as a computable property"),
 ("R2", "2026-12-14", "mathematical", 0.5, "conjecture", "timeless (no decay)", 0.5,
   "adaptive precision: pay for the tail only"),
 ("R3", "2026-12-14", "decision", None, "founder nod required", "expires by DECISION", 0.9,
   "wire retrieval_confidence into minty ranking"),
 ("H-wallperiod", "2026-12-13", "behavioral", 0.4, "2 datapoints (open/closed observations)",
   "system (decay 30d)", 0.5, "the telegram wall opens in windows of minutes"),
]

def freshness(type_, created):
    age = (TODAY - dt.date.fromisoformat(created)).days
    if type_ in ("mathematical",): return 1.0, "timeless"
    if type_ == "behavioral": return max(0.0, 1.0 - age / 14), "observable decay 14d"
    if type_ == "software": return max(0.0, 1.0 - age / 30), "referent drift 30d"
    return 1.0, "event-or-decision expiry (not time)"

def priority(created, base):
    age = (TODAY - dt.date.fromisoformat(created)).days
    return base * (0.5 ** (age / 45))   # attention half-life 45d

def audit():
    print("v2 LEDGER — three independent quantities (no conflation):")
    print(" %-12s %-9s %-6s %-34s %-20s %-9s %s" % ("id","type","truth","truth_basis","freshness","priority","text"))
    for hid, created, type_, t, basis, fr_, pr, text in ITEMS:
        f, note = freshness(type_, created)
        p = round(priority(created, pr), 3)
        ts = "—" if t is None else round(t, 2)
        print(" %-12s %-9s %-6s %-34s %-20s %-9s %s" % (hid, type_, ts, basis[:34], f"{f:.2f} ({note[:16]})", p, text[:40]))

if __name__ == "__main__":
    audit()
