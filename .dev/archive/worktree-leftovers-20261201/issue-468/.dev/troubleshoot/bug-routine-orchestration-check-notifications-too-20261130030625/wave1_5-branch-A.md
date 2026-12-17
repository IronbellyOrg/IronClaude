# Wave 1.5 branch A (release docs), persisted by the parent from the returned data

hit: true
doc_path: CHANGELOG.md:177 (release 6.0.0, 2026-11-18, section "sweep: read-only supervision snapshot")
quoted_text: "WC-16, the coordinator-loop rule in `WORKER-CONTRACT.md`: the coordinator keeps watching its Run and runs `/sc:sweep` beside the existing liveness sweep, at most once every 5 minutes."
relevance: partial. No release entry introduces the `check --wait --types <9 types>` rule (WORKER-CONTRACT.md:104), heartbeat coalescing or a decision ledger.

Other evidence the branch returned (not release notes):
- WORKER-CONTRACT.md:104 lists all 9 types incl. heartbeat; :106 `--types` only decides when a waiter wakes; :214-215 UNVERIFIED notes.
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:586, :868.
Searched: .dev/releases (archive hits were unrelated TUI heartbeat), docs, CHANGELOG.md, WORKER-CONTRACT.md.
