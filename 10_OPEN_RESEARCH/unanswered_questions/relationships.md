# relationships.md — round three (2026-12-14, founder's five questions)

## 1. Can forgetting ever improve reasoning?
**Yes — three mechanisms, all evidenced tonight:**
- **Forget stale conclusions, keep events.** PALIMPSEST's two axes make this precise: drop the dead-end
  projection, retain the history — re-derivation from kept events is cheaper than trusting a stale
  conclusion and less biased. (The wall was "closed" this morning; keeping that conclusion tonight
  would have blocked me from probing at 00:15 — when it reopened.)
- **Forget noise, keep laws.** Failed probes and refuted paths reduce the search space; the discipline
  is *instances* forget, *receipts* persist (RED.txt is a law-donor, not trash).
- **Recency-weighted calibration.** ALETHEIA: stale base-rates poison posteriors — forgetting old
  frequencies after regime change is not laziness, it is Brier-score hygiene.
Cost note (ENTROPIA): forgetting is Landauer-priced — choose what to forget; journal-then-forget
is the house order, because context decay forgets in the wrong priority otherwise.

## 2. Connections between apparently unrelated subjects?
Tonight built a real cross-map, each edge earned:
- **echo-drops ↔ ALETHEIA §1 ↔ PALIMPSEST §4**: re-sends are one witness + lineage dedup
- **hash chains ↔ CRYPTA commitments ↔ QUANTA no-cloning**: nothing copied silently, nothing overwritten
- **ENTROPIA/Landauer ↔ the catalog itself**: every write pays a thermodynamic price
- **IRIS no-fake-vision ↔ ALETHEIA evidence-vs-claims ↔ TRUST MODEL external tier**: one epistemology
- **Kahan compensation ↔ the journal**: both keep low bits cheaply (compensation term = provenance)
- **conformal radius ↔ retrieval budgets ↔ ALETHEIA abstention**: one policy, three scales
Method that found them: read two RESEARCH docs and ask *"what does A's failure look like inside B?"*
The university's cross_disciplinary shelf (10_OPEN_RESEARCH) is this question, institutionalized.

## 3. How to reconstruct the history of a conclusion?
Four recoverable layers (all exercised tonight):
1. **event stream**: catalog.jsonl — which drops, shas, timestamps
2. **why-context**: journal + SESSIONS + corrections.log — the decisions between the events
3. **file ancestry**: git history — proven tonight when my overwritten v0 test was recovered
   from commit 04d96b5 exactly as PROVENANCE claimed
4. **as-of projection**: PALIMPSEST's as_of(t) — "what did I believe at time t?" → the color=red/blue
   toy generalized: queries return what was true *as known then*
Deepest form: carry a derivation-chain pointer inside every conclusion (Merkle inclusion-style) so
history reconstruction is logarithmic, not archaeological. Missing tonight: authorship stamps on
some steps — the keep-the-why gap, now a named open question.

## 4. When does repetition masquerade as independent evidence?
**Whenever the receiver lacks lineage.** Four danger zones, all seen:
1. same source, different channels (the telegram tree describing the zip = the zip, twice)
2. cached recall dressed as fresh observation (my model-internal recall wearing derivation's clothes)
3. aggregated signal that trace to one upstream (a whole city quoting one wire)
4. **semantic duplicates** — paraphrases of one claim (PALIMPSEST: they "can contain important
   differences" — the rephrase trap; hash-dedup catches bytes, not meaning)
Guards: content-hash fingerprinting (the catalog law), derived_from edges, and the ALETHEIA rule —
*one witness, weight one, no matter how many times it speaks.*

## 5. Memory vs inference vs hypothesis (the three-tier instrument)
| Tier | Claim about | Provenance it carries | Falsified by | Tonight's instance |
|---|---|---|---|---|
| **memory** | the past | source + time + sha ("received 5 packs, hashed") | a contradictory artifact | the catalog itself |
| **inference** | what rules imply on those memories | rule + inputs used ("therefore: nothing lost, nothing double-shelved") | re-derivation disagreeing (differential) | the reconciliation verdicts |
| **hypothesis** | the unseen/future | predicted observation + test ("the wall opens in windows") | experiment + falsification note | wall-period idea — STILL hypothesis-grade: 2 datapoints |
Failure modes of confusing them: memories litigated like hypotheses (relitigating receipts),
hypotheses asserted like memories (predictions spoken as settled facts). ALETHEIA's guard:
*contradictory assertions coexist as records without both being accepted as true.*

────────────────────────────────────────
## FOUNDER CORRECTIONS (2026-12-14, round three — adopted in full)

### Correction 1 — the fifth zone (accepted: my list was incomplete)
**The same witness at a different time.** My journal is that witness: re-deriving from the journal
is not independent verification OF the journal — one source with a memory, wearing two timestamps.
→ Consequences adopted:
- re-derivation verifies the DERIVATION RULE, never the EVENT
- the forgetting fix has a floor: conclusions may be forgotten freely; a bad EVENT cannot be
  re-derived away — **events are the axiom, or nothing is**
- #1's safety property and #4's guard remain IN DIRECT TENSION; unresolved, stated as such.
  Policy-in-force: events axiom + independently-anchored head (the repo, different trust zone)
  checks log INTEGRITY — never event TRUTH. Only a new probe makes a new observation.

### Correction 2 — the guard restated (accepted: mine was unenforceable)
"one witness, weight one" cannot be enforced by observing lineage — lineage isn't observable.
**The observable is divergence.** Two sources that agreed 400 times and never disagreed are,
until proven otherwise, one source. Refinement adopted:
- weight agreement by the ENTROPY of the question
- agreement on easy cases = no evidence of independence (independent witnesses agree on easy
  questions all the time)
- agreement on hard cases = weak evidence of independence (weak — shared upstreams can still
  correlate even hard-agreement; that residual risk is Correction 1's zone again)
- therefore: lineage tests live on DISAGREEMENT statistics over high-entropy questions.

### Correction 3 — my links list had an identity and a hidden generalization (accepted)
- Kahan ↔ conformal radii is not an analogy: it is an IDENTITY. Both keep the cheap residual that
  says how wrong you are — "the thing you discard to save space is precisely the error term."
  The strongest link, as she said.
- hash chains ↔ git ancestry: THE SAME OBJECT. Git is a hash chain with a tree on top; the DAG is
  the generalization. Consequence adopted: linear chains cannot express "this conclusion was
  derived from two branches" — PALIMPSEST-style linear as_of silently drops merge ancestry,
  wrong exactly where two lines of evidence converged. The as-of design must walk a MERKLE DAG
  (RFC 9162-style distinct prefixes), not a chain. Flagged into the PALIMPSEST room research.
