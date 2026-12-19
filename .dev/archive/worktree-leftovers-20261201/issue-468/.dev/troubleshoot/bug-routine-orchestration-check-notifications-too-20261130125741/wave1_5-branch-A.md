# Wave 1.5 branch A (release docs), run 2, persisted by the parent from the returned data

hit: true
doc_path: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (Flow B, section 4.1.2, lines 559-587, and line 640)
release: not identified. The v1 liveness rules (WORKER-CONTRACT.md:100) carry no release tag. The only CHANGELOG hit is WC-16 (CHANGELOG.md:177): a sweep rule, not the wait rule.
quoted_text:
- technical reference line 586: "coordinator: check --wait --types <9 types> --timeout-ms 300000 ; handle batch ; run-notes ; --ack  [TEXT]"
- WORKER-CONTRACT.md:100: "These are the v1 liveness rules. Every time and cap below is a starting value, not a measured one"
- WORKER-CONTRACT.md:106: "`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`"
relevance: the technical reference documents the nine-type wait with heartbeat among the nine and the whole-batch replay. No release-level document mentions coalescing heartbeat-only deliveries, pointer or notification noise, or an outstanding-decision ledger. A user memory rule (orchestration decision ledger only, 2026-11) says automated checks should show only outstanding decisions; no release doc implements it.
Searched: .dev/releases/ (20 files matched, all archive or backlog v3.x / v5.0.0 readiness, none about the wait rule), docs/, CHANGELOG.md, src/superclaude/core/WORKER-CONTRACT.md.
