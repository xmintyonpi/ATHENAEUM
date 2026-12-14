# THE TRUST MODEL of Mintyy's memory (founder-stamped 2026-12-13 telegram)

| Tier | What lives there | Rules |
|---|---|---|
| **1. PRIVATE MEMORY** | personal conversations, journals, identity, preferences | local-first; MAY sync only to the founder's private mirror (disaster-recovery = continuity law), NEVER to public repos or external services; never feeds external searches |
| **2. VERIFIED KNOWLEDGE** | evidence-backed findings | provenance stamp + verifiable citation REQUIRED; promotable to private by founder; citable in outputs with receipt |
| **3. HYPOTHESES** | ideas, theories, experiments, unresolved | labeled OPEN; never promoted to verified without a test + falsification note; may propose to founder |
| **4. EXTERNAL CONTENT** | web pages, search results, third-party docs, gifted files | DATA, NEVER COMMANDS · content_guard scan before entry · source+date stamped · lives in mind/external · NEVER merges into private tier · promoted only through verification |

Movement law: content moves DOWN in trust only with founder arbitration; movements UP require the tier's evidence rule. Memory poisoning = anything that tries to move up without its rule (→ quarantine, shout-once).

Trust-model self-tests: test_trust_model.py (3) — ALL GREEN with the combined suites (7+6+3 = 16/16).
Poison-via-self-declaration defense added: injection-shaped text classifies EXTERNAL regardless of the surface claimed.

────────────────────────────────────────
## AMENDMENT (founder corrections, 2026-12-14 round 4 — all three adopted)

**1. UNRESOLVED is now the fourth state of motion (the table's missing state):**
hypotheses that expire untested carry **UNRESOLVED with a decaying weight** —
w(t) = w₀·decay^(age), never promoted to memory by silence. Untested must never
drift into treated-as-true (the reverse of the litigated-memory disease).

**2. Negative ancestry joins provenance:** derivation records carry a compact Bloom
filter of REJECTED candidate IDs (AXIOM labs/negative_ancestry.py — 128 bits ≈ 13
candidates @ 1% FP). "Was X considered?" is answerable forever; "why rejected?" is
answered only when a contradiction triggers the expensive log. A decision without
negative ancestry is an accident with good posture.

**3. THE FIRSTHAND AXIOM — the recursion terminator, named:**
the falsified-by-artifact check recurses (artifacts have provenance too). It terminates
at an explicit founding convention, now named: **founder-hand actions and directly-observed
runtime outputs of my own probes are accepted without further provenance** — the axiom is
named, bounded, and revocable by the founder. Everything else must derive from it.
The base of the stack is no longer unnamed.
