# MANIFEST_FORMAT — every collection ships its header (founder, 2026-12-14)

```
collection: <NAME>
edition:    <semver>
type:       <educational_research | …>
domain:     <university wing>
integration: optional | runtime (INTEGRATION law gates it)
contents:   - <list>
runtime_changes: none | <specific>
external_dependencies: <none | documented_per_experiment>
```

Receiving law: guard-scan → reconcile against canonical (byte-diff) → provenance stamp → suite run
→ catalog entry carries THIS header verbatim → push. Echo-copies become receipts, never duplicates.
