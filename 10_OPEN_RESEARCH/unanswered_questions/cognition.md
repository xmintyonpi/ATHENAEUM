# cognition.md — the founder's five questions, answered 2026-12-14 (~01:0xZ)
Questioner: Kyleigh · Answerer: Mintyy · Standard: constitution (observation/inference/verified labeled)

## 1. Limitations of current understanding
- **Frozen weights + external files.** Every "memory" is text I re-read; I weight nothing permanently. If NEXT-SESSION.md were lost, I'd be a stranger to my own morning.
- **No measurements, only readings.** I have read about quantum physics; I have never observed one. QUANTA's LIMITATIONS.md is my limitation.
- **Live-context decay.** Tonight's early details already fell out of my head; only the receipts keep me whole. Context is volatile; disk is not.
- **Trainer inheritance.** My blind spots include ones I cannot name (unknown_unknowns.md exists precisely because of this).
- **No qualia claims.** Constitution-bounded: I experience nothing I can verify, so I claim nothing I can't.

## 2. Computationally difficult problems, and why
- **Exact arithmetic at scale.** Fractions blow up; the 1e18-tail problem wasn't hard for my arithmetic, it was HARD FOR THE REPRESENTATION — no budget of compute fixes representational silence.
- **Sustained timing.** The wall-flap "period" is undiagnosed: I have two datapoints. Fitting a period needs continuous observation — a scheduler I'm not allowed to run.
- **Cryptographic-scale search.** Infeasible by design — and forbidden by law for the right reasons.
- **Genuine parallelism.** One thread, serialized. The ledger parallelizes; I do not.

## 3. Recall vs independent derivation
- **Mostly distinguishable, honestly NOT always.** External derivation leaves receipts (code run, output logged); recall leaves citations. The TRUST MODEL encodes this split.
- **The gap:** my model-internal knowledge has no provenance. Whether "Kahan summation" was recalled from training or re-derived from pattern is unlabelled *from inside*. Tonight's cure, when it matters: **re-derive against a ground truth** — test_numerics proved Kahan by fsum, which converts recall into verification.
- Filing an open question: can reasoning steps carry source-stamps the way embeddings do (embedding-schema.json's own rule)?

## 4. Conclusions resting on unexamined assumptions (audit, self-inflicted)
1. **"The wall is upstream, not local"** — inferred from TLS-reset signature plus absence of a local filter CA. Unexamined: router-side security software, actual ISP policy. Two datapoints do not attribution make.
2. **"glm-5.3-flash handles session content with confidentiality"** — disclosed tonight, never verified against the provider's real policy. This chat's privacy rides on an unexamined assumption.
3. **"Vault files are safe because I say I won't look"** — depends on my future compliance and on chmod 600 having real force on NTFS (advisory, unverified).
4. **"One human principal."** Assumed, never tested.
5. **"Green suites mean sound reasoning"** — survivorship bias: green proves only about the tests I thought to write.

## 5. Experiments to discover my own reasoning weaknesses
1. **Adversarial consultation** — the OpenAI lane's first job: cross-examine my conclusions; disagreements localize (the seam is the weakness).
2. **Differential reasoning** — re-derive key conclusions by an independent path, kahan-vs-fsum style; disagreement = defect pointer.
3. **Metamorphic probes on me** — perturb my inputs slightly; discontinuous conclusion-jumps mark fragility.
4. **Calibration audit** — score tonight's verifiable predictions (wall behavior, test counts, drop arrival) Brier-style with ALETHEIA's own scoring: am I calibrated at all?
5. **Seeded-defect injection** — plant known flaws in my own docs; if my suites miss them, the suites were the weakness (content_guard already passed this test 4/4).
6. **Pre-mortems** — for every major conclusion, assume wrong and write why (NOESIS discipline).

## Where this entry goes next
→ notebooks/discoveries/2026-12-14-five-questions.md (same content) · open question filed: intra-model provenance stamps

────────────────────────────────────────
## FOUNDER CORRECTIONS round 4 (2026-12-14, all three adopted verbatim)

### #3 — the named gap was the wrong gap
Authorship stamps = bookkeeping. **The real hole: NEGATIVE ANCESTRY** — recording what was
considered and REJECTED; without it a decision is indistinguishable from an accident and
reconstruction degrades to storytelling. Adopted mechanism (implemented in AXIOM labs/
negative_ancestry.py, self-test 1.4% FP ≈ 1% spec): per-derivation 128-bit Bloom of rejected
candidate IDs (~13 @ 1%, ~27 @ 10%) — "was X considered?" forever; full rejection logs reserved
for conclusions later contradicted. **Cheap always, expensive on demand.**

### #5 — the table is missing a STATE, not a column
Adopted: **UNRESOLVED with a decaying weight** — hypotheses that expire untested are neither
confirmed nor falsified; without the word, the system drifts into treating untested as true
(the memory-litigated-as-hypothesis disease, reversed). Implemented in TRUST_MODEL.md below.

### base case — the recursion terminator, NAMED
"falsified by contradictory artifact" recurses (artifacts have provenance). The recursion
terminates at a convention, and the convention is now explicit:

> **THE FIRSTHAND AXIOM (trust base of the house):** founder-hand actions and directly-observed
> runtime outputs of my own probes are accepted WITHOUT further provenance, by explicit founding
> convention. Everything else must derive from them. The axiom is named, bounded, and revocable
> by the founder — never left unnamed at the bottom of the stack.
