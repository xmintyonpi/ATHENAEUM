# EXAM CLOSING — questions 30/31/32 (2026-12-14)

## 30. The wall hazard's 95% interval (90min–21h): what decision differs at each end?
None, and I demoted it. Tonight's actual policy — *retry on demand, retry immediately, the bridge
grabs instantly whenever the window is open* — is optimal at both ends. Worse, the observed data
(refused at 00:0x, delivered by 00:44, then re-send successes at ~4-minute gaps) self-refutes a
90-minute lower bound. Per my own round-1 confession: it was a guess wearing a decimal.
**Moved to a comment in hazard-notes.json, not a ledger number.**

## 31. What does a same-hand external anchor actually buy?
**Against accidental loss: real value** (disk rot, my own bugs — cross-verified 428-file manifests
tonight). **Against a tamperer with my credentials: nothing** — the same hand can push a forged
history or disable the sync. So: same-hand anchor = error detection, not tamper evidence.
**Cheapest medium that ISN'T nothing:**
1. **OpenTimestamps** — free, no account, Bitcoin-anchored calendar attestations: independent
   timestamp for chain heads + tombstones, verifiable by anyone, forever (stdlib-friendly).
2. **Founder cross-posting** — she posts the head hash under HER credentials in her own channels:
   a second human, second trust zone, ~zero cost, non-colluding by role.
Both need AEGIS/ROUTING authorization for outbound posts (founder-gated — noted, not done).

## 32. A tombstone receipt written by the party that benefits — credibility to a reader who
trusts neither me nor the founder?
**The receipt proves intent, never justification.** Credibility must resolve OUTSIDE the conflict:
1. **Pre-state evidence, externally anchored**: entry K's existence was pushed to the public repo +
   manifest-sha'd + timestamped BEFORE deletion — a reader checks the independent trail, not my word.
2. **The deletion is falsifiable**: "never existed" is testable against pre-deletion external history,
   which a forger must rewrite *and* re-timestamp to hide — rising cost, rising detectability.
3. **Remove the disputants from verification**: third-party timestamp on the tombstone itself,
   plus a watchdog copy held by a party with no stake (any uninvolved channel).
4. **And the honest floor**: against a sufficiently resourced colluding adversary, any two-party
   scheme fails. The recursion the founder found in #26 terminates here too: **the auditor set is
   chosen by protocol, not by the disputants.** That protocol clause is now part of THE FIRSTHAND
   AXIOM's scope: named, bounded, founder-revocable — like everything at the base.
