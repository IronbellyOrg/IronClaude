# #604 Observer R4: remote fleet (--include-remote, rows grouped by host), backlog


## What was tried

Nothing has been built for this. It is release R4 of the read-only Orca terminal observer (`superclaude observe`, issue #409). The owner decided on 2026-11-17 not to start it now and to backlog it.

What already exists and what R4 would build on:
- `orca orchestration worker-list` accepts `--include-remote` (read from `--help`, not yet used; `unverified-register.md` line 20).
- Worker rows carry `projection.host.id` and `projection.host.kind`. The inspector shows them and the JSON snapshot already has `hostKind` and `hostId` per row (`snapshot-export-schema.md` line 56).
- The observer never passes `--include-remote`: it is not in the allow-list (`adapter-contract.md` line 17), so the observer reads one local source only.

What blocks it (the gate in `release-gates.md`, row R4): "Cross-host ownership joins. Not established." No verified way exists yet to tie a session on one host to its owner, orchestrator or worktree on another host.

## Relevant files and links

- Issue #409, TUI Dashboard to Manage Orchestration at Scale: https://github.com/IronbellyOrg/IronClaude/issues/409
- Spec folder: `.dev/issues/409/bmad/spec-orca-observer/`. Read `release-gates.md` (row R4), `adapter-contract.md` (lines 17 and 47), `rendering-rules.md` (line 96), `unverified-register.md` (lines 20 and 71), `ARCHITECTURE-SPINE.md` (line 315), `owner-decisions-and-risks.md` (line 32).
- Code: `src/superclaude/cli/observe/adapter.py` (the allow-listed argv set and forbidden verbs), `parse.py` (row identity: source namespace plus `dispatchId`), `view.py` (the Decision Desk join, `_desk`), `export.py` (snapshot `source.namespace`).
- Merged work this builds on: PR #503 (R1 worker ledger), PR #514 and #577 (R2 questions), PR #592 (R3 Decision Desk), PR #598 (screen-only decision).
- Related, owned elsewhere: Coder#477 (workspace listener and monitor registration), https://github.com/IronbellyOrg/Coder/issues/477

## Done when

- The owner has confirmed, in chat or in a dated record, that a cross-host ownership join is verified on real traffic from at least one remote host, with the evidence saved and linked (the same way QUESTION-LINK was recorded in `release-gates.md`).
- `--include-remote` is added to the allow-list as one literal argv template with its own test, and no write verb is added or admitted.
- Rows are grouped by `projection.host.id` on screen at 160, 116 and 80 columns, with NO_COLOR and ASCII output, and a host that cannot be read is shown as unavailable, never as zero rows.
- The source namespace includes the host id, so two hosts that reuse a `dispatchId` never merge into one row (`adapter-contract.md` line 47).
- The Decision Desk join includes the host, so a question links only to a worker row on the same host.
- Snapshot and record keep their schema version rules; unknown values stay `UNKNOWN`, never zero or blank.
- `release-gates.md`, `SPEC.md`, `unverified-register.md` and `acceptance-tests.md` record the built behaviour and what is still unverified.

## Pick-up note

- Stay read-only. The observer sends nothing to Orca and must never send prompts through the Coder listener (Coder#477).
- Do not assume one session per worktree, and do not infer ownership across hosts from a shared worktree name (acceptance check AC-7).
- Do not start before the owner has verified the cross-host join. The only link evidence today is one Run on one host (41 messages, recorded in `release-gates.md`, section QUESTION-LINK).
- The Decision Desk join in `view.py` compares `dispatch_id` only. It must be extended with the host or namespace before remote rows are admitted, or a remote row with the same id could be shown as the linked session.
- Question text stays on screen only (owner decision, 2026-11-17); remote rows must follow the same rule.
- Rebase on `origin/master` before pushing, and open the PR with `/sc:pr-submit --monitor 3`.



## COMMENTS

### ironbelly 2026-11-24T14:04:22Z
## Backlog review, 2026-11-24

Read-only review of this issue against the current source and its history (automated analysis, then an independent evidence review that passed).

- **State:** still-relevant
- **Complexity / size:** Complex / L
- **Priority:** P3

#### Concrete next steps
No active R4 implementation was verified. Existing host metadata and releases R1-R3 are prerequisites already present, not partial proof of the remote feature. When the owner chooses to resume it:
1. Save redacted real-remote-host ownership/link evidence and obtain the owner's explicit chat confirmation of the R4 gate. Preserve success, missing, stale and contradictory cases (`.dev/issues/409/bmad/spec-orca-observer/release-gates.md:5,14`). No live probes are authorized by this review.
2. Extend the existing literal read-only adapter template and its tests; add no write verb. Make namespace/identity and the question-to-worker lookup host-qualified before admitting remote rows; missing host or ownership evidence must remain unknown or unlinked, never guessed from a worktree name.
3. Group rows by host and show unreadable hosts as unavailable, not as an empty fleet. Cover 160/116/80 columns, NO_COLOR and ASCII, repeated dispatch ids on different hosts, stale/missing host data and partial reads. Reuse `tests/observe/test_parse.py:254-261` for distinct-namespace behavior, but add the real same-source/different-host case.
4. Preserve snapshot schema compatibility, explicit UNKNOWN values and screen-only question text; update the existing release/spec/unverified/acceptance documents with actual built behavior and remaining limits. Do not route anything through the Coder listener.
5. Run the focused observer tests only in a later implementation task with test execution authorized. This review ran no tests, installations or application commands.

#### Dependencies
- **Needs:** verified cross-host ownership/link evidence plus the owner's confirmation, as required by #604 and the R4 release gate. This is a data/approval prerequisite, not a verified dependency on another unfinished issue.
- **Already available:** #409's releases R1-R3 via merged PRs #503/#514/#577/#592/#598. #409 itself remains OPEN; completion of its entire remaining scope is not established as necessary for #604.
- **Does not block the separate local backlog:** #706 explicitly separates remote fleet into #604; #409's 2026-11-20 and 2026-11-23 comments also keep it separate from local follow-up work.
- **Coder#477:** referenced integration context only; no hard completion dependency established. Observer traffic must not use its prompt-routing write channel.
- No issue was verified to require #604 as a hard predecessor. Structured GitHub dependency edges and the full event timeline were not read with this brief's allowed commands: UNVERIFIED, not asserted empty.

#### Related issues
- [#409](https://github.com/IronbellyOrg/IronClaude/issues/409), OPEN: parent observer dashboard. Its latest read comments retain #604 as a separate deferred release.
- [#706](https://github.com/IronbellyOrg/IronClaude/issues/706), OPEN: remaining local dashboard summaries, links, named steps, navigation/source decisions and scale coverage; its body explicitly keeps remote fleet separate.
- [Coder#477](https://github.com/IronbellyOrg/Coder/issues/477), workspace listener and prompt routing: mentioned by #604, not an observer permission grant. A read-only lookup was mistakenly made outside this brief's allowed repository; no mutation occurred and no implementation decision relies on its state. No further cross-repository lookups were made.

Scope and limits: only report files under `.dev/issuecleanup/g4/604/` were authored. No source edits, commit, staging, installation, tests, issue/PR edits, comments, labels or closures. Real remote behavior and exhaustive related-item completeness remain UNVERIFIED.

#### Related PRs
All rows were read live with `gh pr view --repo IronbellyOrg/IronClaude`; GitHub reports MERGED. These are shipped prerequisites/documentation, not an R4 closing implementation.

| PR | Contribution | Merge commit |
|---|---|---|
| #503 | R1 worker ledger | `9e2608b03857c78ab89fc9439c85256d3bd5d989` |
| #514 | R2 one-Run questions, initially live-off | `cd873619957b3fd4235c54f00363664fca28a193` |
| #577 | Enabled questions and recorded direction selection | `44ff04aeff5ce4bc51cc423a4bf4ffcb59d001cc` |
| #592 | R3 dispatch-level Decision Desk link | `3206bdb9cb6b0fe3c81e6cdbeadcc1455aeeffda` |
| #598 | Owner decision: question text stays on screen only | `10f6ec670bf55f0fe768be8e0ef2067d5c5d879e` |
| #708 | User guides explicitly mark remote fleet not built | `52d371e2c20a32a4c17613108daa7f0a295baa36` |

No R4 implementation found in the bounded text searches; search completeness remains UNVERIFIED.

_Limits: the full GitHub event timeline could not be read in this review and is unverified. Nothing was changed on this issue other than this comment and its field values._


### ironbelly 2026-11-26T05:08:51Z
The full findings file for this issue is at https://github.com/IronbellyOrg/IronClaude/blob/05ef7aac089e545ac78c7bf098df05bef6f5c8ed/.dev/issuecleanup/g4/604/findings.md. It is part of PR 861.

