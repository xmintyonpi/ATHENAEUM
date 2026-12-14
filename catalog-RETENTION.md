# catalog-RETENTION.md — retention policy (founder Q27, 2026-12-14)

1. **Events are never deleted from the event stream.** The axiom is unconditional: no
re-derivation, no purge, no "cleanup." Growth measured tonight: ~45 entries / 26h
(~200-700B each) → ~12KB/year. Size is not the pressure; principle is.
2. **Deletion exists — but only for privacy, only by founder hand, and only as a TOMBSTONE.**
A privacy deletion writes a first-class event: "{kind:tombstone} entry K content-removed by
founder at T, reason_h=sha256(reason), payload_sha retained, content gone." The history of
the deletion is kept; the content is not. The axiom survives (history intact) and the
privacy right is served (content gone). Deleting the deletion-event would be the actual violation.
3. **Tiering by age** (PALIMPSEST two-axis, not by truth): hot (<30d, full text) → warm
(<1y, full text, cold file) → cold (>1y, shard + compress). Tiering RELOCATES, never deletes.
4. **Events-vs-conclusions is now a SCHEMA FIELD** (`kind`), retro-stamped on all 46 entries:
18 events / 28 conclusions — no longer held in the head. The exemption is enforceable.
5. **Hazard rates are now either empirical or labeled UNGUESSED** (Q26): wall-flap hazard
≈0.23/h (3 transitions/13h, small n, empirical); echo-resend median ~4min (measured);
everything else = "no decay estimate; UNGUESSED" — a guess with a decimal point is exactly
what the field is no longer allowed to be.
