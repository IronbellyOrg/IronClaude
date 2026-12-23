# Diff Analysis: requirements spec comparison (issue 1591, bulky evidence)

## Metadata
- Generated: 2026-12-22T18:45:00Z
- Variants compared: 3 (blind ids variant-A, variant-B, variant-C; files in `blind/`)
- Total differences found: 26 debate points (S 3, C 13, X 6, A 4) plus 10 unique contributions
- Categories: structural (3), content (13), contradictions (6), unique (10), shared assumptions (4 promoted, 3 stated)
- Taxonomy tag per point: L1 surface, L2 structural, L3 state-mechanics (auto-tag by signal terms; L3 > L2 > L1)

Agreement points (not debated as differences): all three keep the `.gitignore` re-allow (lines 90-92) unchanged, keep `check-added-large-files` at 1000 KB, remove `-v` from pytest `addopts` (keep `--strict-markers`, `--tb=short`), keep the always-staged `.dev/tasks/` rule word for word, add a CI job over every commit of the PR range (made a required check by an owner setting), reuse the existing evidence repo and `scripts/worktree_cleanup.py` archive, use no history rewrite and no new storage service, and refuse unsafe states closed.

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Tag |
|---|------|-----------|-----------|-----------|----------|-----|
| S-001 | Document presentation order | Decision-summary table first, then architecture, rejected alternatives, then per-point sections | Root-cause table (C1-C8) first, then chosen design, then per-point requirements | Decision paragraph, then requirements, contracts, producer table, guard, operations | Low | L1 |
| S-002 | Requirement granularity and IDs | 20 implementation-level FRs (kernel, guard, producers) plus 8 NFRs and 8 ACs | About 30 FRs grouped by issue point, each FR tied to a named cause; 5 NFRs, 8 ACs | 12 outcome-level FRs plus long contract prose; ACs as 7 bullets without IDs | Medium | L2 |
| S-003 | Evidence marking | Legend: V (read), PS (producer-search, not re-read), UNVERIFIED | "read this session" or UNVERIFIED, file:line everywhere | Absolute paths with line ranges, UNVERIFIED list in open questions | Low | L1 |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Variant C approach | Severity | Tag |
|---|-------|--------------------|--------------------|--------------------|----------|-----|
| C-001 | Summary file format | Plain text: 4-line header (`argv`, `exit code`, `summary:` line, `raw:` pointer) then `@@ raw <a>-<b>` blocks | Plain text: 4-line header (`evidence-summary: v1 kind=`, `argv`, `exit code`, `full:` pointer) then `--- full lines a-b ---` blocks | JSON metadata block (`evidence-summary/1`, about 20 typed fields, `anchors` with `excerpt_sha256`) then Outcome, Findings, Evidence sections | High | L2 |
| C-002 | Kinds and size cap | 5 kinds (pytest, lint, command, diff, prompt); 300 lines and 48 KiB | 7 kinds (test, lint/check, review, retry-extras, prompt, transcript, plus keep-whole files); 400 lines and 64 KiB | 5 kinds (test, lint, review, retry, transcript) with typed counts; 200 lines and 64 KiB, 20 excerpts of at most 2 KiB | Medium | L3 |
| C-003 | Citation form after the change | New `evidence=` cites summary lines; the summary keeps the `.log` file name so ledger grammar and pinned examples stay | New citations cite `./artifacts/<stem>.md:<n>`; file renamed `.md`, examples and 4 pinning tests change | Cite the summary outcome line; an `anchors` row maps to the archive member line; a committed citation map covers in-flight old references | Medium | L2 |
| C-004 | Saved retry prompts | Commit the template text; any slot over 40 lines replaced by one `<<slot elided ... sha256 raw=>>` line; full prompt to the spool | Commit line 1 (start sha), line 2 `slots: elided`, template verbatim, each slot body replaced by `{slot} sha256 lines`; full prompt to the spool | Archive exact prompts whole; commit only a receipt; FINAL fetches the prompt text from the archive to compare with the frozen template | Medium | L3 |
| C-005 | Tool surface and where the code lives | New package `src/superclaude/evidence/` (spool, summarize, policy) with CLI `superclaude evidence run`, `summarize`, `check` | CLI `superclaude evidence capture` with `--from` (move) and run mode; pure rule module `sc-git-protocol/scripts/vcs_evidence.py`; shared secret-pattern module | Helper boundary named only as capture, seal, publish, resolve; executable names left to the plan | Medium | L2 |
| C-006 | Where the guard runs | G1 pre-commit hook; G2 the `/sc:implement` commit step and the `/sc:pr-submit` pre-PR check; G3 CI | `vcs stage-plan` refusal `bulky-evidence` (used by `/sc:implement` and `/sc:git`); pre-commit hook; CI range scan | Pre-commit hook; a pre-push check chained before the launch-level hook's actor test; CI job | High | L2 |
| C-007 | What the guard rules test | Table E1-E4: `.log`/`.txt` over 400 lines or 64 KiB; prompt copies over 600 lines or 64 KiB; any `.dev/` file over 512 KiB; any `.dev/evidence/` path | EV-LOG (`.log` over 64 KiB), EV-PROMPT (prompt copy whose line 2 is not `slots: elided`, any size), EV-SIZE (512 KiB), EV-BIG (1000 KB anywhere) | By kind and content: reject raw `.log`/`.jsonl`/`.diff`/archives/prompts/transcripts and stream-shaped `.md`/`.txt`; schema-check summaries; 256 KiB and 2,000 lines per file; 2 MiB and 10,000 lines per range; hash-pinned fixture allowlist | High | L3 |
| C-008 | Does CI check the archive? | No: CI checks size and path rules only; no network | No: same | Yes: CI reads the archive manifest and members, hashes them, and compares copied outcome lines with member ranges (needs read-only credentials isolated from untrusted code) | High | L3 |
| C-009 | Producer coverage | 14 rows (P1-P14) incl. retry, qa, ledger, workflow template, reflect, troubleshoot, auggie-review, post-release, archive limit | 10 FR rows incl. workflow template, implement refs, reflect, auggie-review, post-release; lists no-change rows with reasons | 28 rows incl. all of A and B plus pr-submit conflict evidence, adversarial, brainstorm, cli-eval, swarm event writer, issue-folder copy, handoff, eval layout | Medium | L2 |
| C-010 | Archive unavailable or unverified | Raw stays on local disk; the summary is committed with the local pointer; archive happens at worktree end and fails closed there | Same as A; FINAL may read the full copy while it exists and does not return `issues` when the summary holds the evidence | A failed or pending backup blocks commit eligibility of the affected evidence; failed runs are still recorded locally; 3 attempts and 120 s, then operator notice | High | L3 |
| C-011 | Who runs the backup | Existing `/sc:worktrees archive` (a person or the coordinator at retire); no new owner named | Same as A | The coordinator publishes after each completed batch and on resume; reader roles and operator duties named | Medium | L2 |
| C-012 | Rollout order and calibration | S0 measure thresholds first, then kernel and guard core, archive safety, `-v`, producers, guard wiring, other producers | `-v` first, then capture and backup, protocol wording, commit guard, CI, other producers | Freeze schema, then capture/publish, adapters and resolver, producers, then enforcement activated together after producers pass | Medium | L2 |
| C-013 | Definition of the "fails before the change" guard test | Red because `superclaude evidence` does not exist yet | Red because `vcs stage-plan` returns `ok` for a staged 200 KiB log before the change | Must be a behavioral red: a 400 KiB log and a full prompt, both under the old threshold, are accepted by the old wiring; "a missing checker import alone is not adequate" | Medium | L3 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Tag |
|---|-------------------|--------------------|--------------------|--------------------|--------|-----|
| X-001 | Where raw evidence lives during a run | Ignored folder `.dev/evidence/<scope>/` inside the worktree | Ignored folder `.dev/evidence/<owner-id>/` inside the worktree | A durable spool outside every project checkout, under a child of the cleanup state root | High | L3 |
| X-002 | Backup before or after the commit | After: the committed summary points to a spool file that is archived only at worktree retire (A cites `worktree_cleanup.py:13-15`) | After: same; FR-006 only blocks the summary when the local spool write fails | Before: no verified receipt and no commit eligibility until a remote read-back of every member matches | High | L3 |
| X-003 | Change to the launch-level pre-push hook | Unchanged: a 789-line governed-only security script that "should not grow"; P5/P6 already refuse a force-added ignored spool path | Unchanged: governed-only and runs after the commit exists (alternative E) | Chain a new actor-independent check before its identity early return (preserve stdin, refuse if either fails) | High | L2 |
| X-004 | Treatment of a suspected secret in raw output | Redact in place: replace each match by `[redacted:<id>]` in both the spool file and the summary; SHA-256 taken over the redacted bytes | Refuse: write no summary and exit non-zero on a match in the summary; the full copy is refused by the archive scan | Refuse: stop publication and summary; leave the unsafe source in place with restricted access; never make another copy | Medium | L3 |
| X-005 | Moves and renames of old large blobs | Exempt a blob whose object id exists in the base tree (a package move to `done/` passes) | Exempt a blob already in the base tree (archive-helper package moves re-add old files) | "Renaming an old raw blob into a new evidence path is not grandfathered"; only unchanged historical blobs are accepted | High | L3 |
| X-006 | How the archive's save limit protects spool files | Edit `split_for_limit` so `.dev/evidence/` units are never droppable; over the limit the save fails closed | Same edit (never-drop; fail closed naming `.dev/evidence/`) | Do not apply cleanup's dropping policy at all: extract shared transport, verification and secret checks into a new publish and resolve path with an immutable manifest layout in the evidence repo | Medium | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | One pure rule-table policy module shared by three guard sites; new kind = one summarizer + one registry row (extension scaffolding) | High |
| U-002 | A | S0 calibration slice: set limits above the 99th percentile of measured non-raw `.dev/` files before enforcing | High |
| U-003 | A | `--keep-first` keeps the existing LC evidence shape (`LC-<n> result`, `argv`, `exit code`) so workflow plan checks still read their lines | Medium |
| U-004 | A | Test that a spool file survives the retry revert and the Q0 snapshot; names the revert and spool interplay as an open risk | Medium |
| U-005 | B | Root-cause table C1-C8 tied to evidence: why the 5.16 MB log passed, mean log 960 lines and mean prompt 280 lines both pass 1000 KB, merge commits keep branch history | High |
| U-006 | B | Rejects "ignore package logs" with a verified reason: `vcs stage-plan` skips an ignored path silently (`vcs_plan.py:1178-1181`), so citations would vanish with no message | High |
| U-007 | B | `vcs stage-plan` as the single choke point of every protocol commit (`/sc:implement`, `/sc:git`), so a refusal happens before any commit exists and no amend or reset is needed | High |
| U-008 | B | `--from` moves an existing output into the spool so the only copy is never deleted; FINAL tolerates a gone full copy when the summary holds the AC's evidence | Medium |
| U-009 | C | Immutable archive reference and manifest contract: commit id, manifest SHA-256, per-member and per-part SHA-256, `capture_complete` flag so an interrupted run cannot prove a pass; typed counts and a result enum with `interrupted` and `not-run`; idempotent publish and crash recovery; same identity with different bytes is a conflict | High |
| U-010 | C | Operations: coordinator publishes after each batch, bounded retries, operator notice, readers get `unavailable` never `pass`, CI read-back credentials isolated, ownership of recovery named; plus stream-shaped content detection and a range budget over every introduced commit | High |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Classification | Impact | Promoted |
|-------|-----------|------------------|----------------|--------|----------|
| A-001 | Producers will route command output through the new capture helper; an agent that redirects output itself (`> ./artifacts/x.log`) is caught only by the guard, so the helper must be installed and invoked wherever a gate runs | All three reduce bulk by capture at the producer | UNSTATED | High | Yes |
| A-002 | A worktree is always reached by the archive before it is lost or removed by hand, or the evidence is reproducible, so evidence in a single local place is acceptable for a while | All three rely on the archive of `/sc:worktrees` or an equivalent publish | UNSTATED | High | Yes |
| A-003 | The `superclaude` CLI (and its Python package) on the machine that runs a worker matches the installed skills text, so a skill that names `superclaude evidence ...` finds the verb (installed primitives and package code ship by different routes) | All three name new CLI behavior or a new helper from installed skills | UNSTATED | High | Yes |
| A-004 | Existing in-flight packages and ledgers cite old full-log files and old `./artifacts/<file>:<line>` forms; none of the old citations or pinned examples break when producers change mid-flight | All three keep old files readable and change new citations only | UNSTATED | Medium | Yes |
| (stated) | pre-commit is not guaranteed installed for workers | A (Q7), B (C6), C (local hooks can be skipped) | STATED | not promoted | No |
| (stated) | CI required-check status is an owner repository setting | All three | STATED | not promoted | No |
| (stated) | Removing `-v` leaves failure ids visible because the default `-r` is `fE` | A, B | STATED | not promoted | No |

## Summary
- Total structural differences: 3
- Total content differences: 13
- Total contradictions: 6
- Total unique contributions: 10
- Total shared assumptions surfaced: 7 (UNSTATED: 4, STATED: 3, CONTRADICTED: 0)
- total_diff_points for convergence: 26 (S 3 + C 13 + X 6 + A 4)
- Highest-severity items: C-001, C-006, C-007, C-008, C-010, X-001, X-002, X-003, X-005, A-001, A-002, A-003
- Taxonomy coverage: L1 = S-001, S-003 (2); L2 = S-002, C-001, C-003, C-005, C-006, C-009, C-011, C-012, X-003, X-006 (10); L3 = C-002, C-004, C-007, C-008, C-010, C-013, X-001, X-002, X-004, X-005, A-001 to A-004 (14)
