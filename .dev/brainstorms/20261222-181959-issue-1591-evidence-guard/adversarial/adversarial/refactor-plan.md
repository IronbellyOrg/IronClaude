# Refactoring Plan: Merge into Base (Variant A)

## Overview
- Base: variant-A (opus:architect), file `blind/variant-A.md` (identical to `variant-1-opus-architect.md`)
- Incorporating strengths from: variant-B (opus:analyzer, `blind/variant-B.md`) and variant-C (haiku:backend, `blind/variant-C.md`)
- Resolution source: the debate files `rounds/r2-A.md`, `r2-B.md`, `r2-C.md` and `rounds/r3-A.md`, `r3-B.md`, `r3-C.md` (R1 to R23 is the closing list of `r3-C.md`); the invariant table `invariant-probe.md` (INV-001 to INV-024 and its Round 3 disposition)
- Planned changes: 18
- Risk level: Medium overall (many sections of the base change in place; the merge keeps the base's section order and numbering, so references stay valid)
- Output: `merged-requirements.md` in `<output>/adversarial/` (the brainstorm copies it to `<output>/merged-requirements.md`). It is a REQUIREMENTS SPEC, not code. Keep it under about 420 lines and keep every `file:line` citation that the three variants and the debate verified; mark anything not read as UNVERIFIED.

Merge rules for the executor: (1) keep the base's section numbers and headings 1 to 17, adding sub-points rather than renumbering; (2) where the base text and a change below disagree, the change wins; (3) every requirement keeps an id (FR-nnn, NFR-nnn, AC-nn); new ids continue the base's numbering; (4) every changed requirement carries a `Closes:` tag naming the debate id (for example `INV-016`, `X-001`); (5) no model names in the merged spec; (6) do not drop a base strength listed under "Strengths to Preserve" in `base-selection.md`.

## Planned Changes

### Change 1: Guard seam is a check inside `vcs stage-plan` (from Variant B)
- **Source**: Variant B, Section 3 Point 4 (FR-030, FR-031); `rounds/r2-B.md` NB1 to NB3
- **Target**: Base, Sections 7, 10 (FR-013, FR-016), 13 (S5) (replace)
- **Rationale**: Debate points C-006 and X-003 (hybrid, 76%, 85%): all three advocates accept it; the base's own advocate conceded the G2 prose step is the wrong seam (`rounds/r2-A.md` item 1). `vcs stage-plan` is step 1 of every `/sc:implement` and `/sc:git` commit and the commit may not be amended (`commit-step.md:133,162`).
- **Integration point**: Section 7 "Where it runs": site G2 becomes "the check inside `vcs stage-plan`", a NEW check over the assembled `commit_paths` after `vcs_plan.py:1312` (not a new `REFUSING_WHYS` entry, which tests only skipped paths, `vcs_plan.py:1305`), in path, ledger and pathless modes. Byte source per mode: work-tree bytes for `commit --only`, index bytes for the pathless commit; the check runs again over the candidate tree (step 4). Keep G1 pre-commit hook, the `/sc:pr-submit` pre-PR range check (FR-017) and the CI range job G3 (offline, no archive credentials, required-check status is an owner setting). The launch-level pre-push hook stays unchanged (X-003).
- **Risk**: Medium; touches the commit helper shared by two commands, so it needs the behavioural red test of Change 16.

### Change 2: Policy module location and tool surface (from Variant B, with C's names)
- **Source**: Variant B Section 3 (FR-030, FR-007 corrected by `rounds/r1-A.md` claim 7); Variant C ("Proposed helper boundary")
- **Target**: Base, Sections 2, 4, 10 (FR-003, FR-004, FR-005, FR-012) (replace)
- **Rationale**: C-005 hybrid 70%; `vcs_plan.py` and `worktree_cleanup.py` run under `uv run --no-project` and import only the standard library and a sibling (`vcs_plan.py:73-88`, `worktree_cleanup.py:38`), so the pure policy cannot live in `src/superclaude/evidence/`. B's shared-import FR-007 is refuted.
- **Integration point**: the pure policy (rule table plus kind registry, stdlib only) lives beside `vcs_plan.py` in the git skill's scripts; the CLI group `superclaude evidence` has `capture` (run mode and `--from` move mode) and `check`; the base's `run` and `summarize` verbs become `capture`. The secret-pattern table is a copy in the new module with a parity test against `worktree_cleanup.py:2617-2635`.
- **Risk**: Low to Medium; renames verbs in the base text only.

### Change 3: Summary file format (from Variants B and C)
- **Source**: Variant C ("Summary and archive contracts": result enum, completeness); Variant B (FR-010 to FR-018: `.md`, LC shape)
- **Target**: Base, Section 5 (replace the header and citation rule)
- **Rationale**: C-001, C-003 (hybrid 80%, B 74%); INV-014, INV-017; R4, R6, R19. Plain text, no JSON block; `.md` always, so `trailing-whitespace` (which excludes `.md`) does not strip copied text, and the name tells raw from summary.
- **Integration point**: header lines: for an LC evidence file lines 1 and 2 stay `LC-<n> result:` and `argv:` (base `--keep-first` kept); then `exit code:` (never invented when no command ran), `result: pass|fail|error|interrupted|not-run`, `complete: yes|no`, `summary: kind=<kind> kept=<n> of=<n> truncated=<yes|no>`, `raw: <spool path> sha256=<hex> bytes=<n> lines=<n> redactions=<n|unknown>`. Each kept block opens `@@ raw <a>-<b> sha256=<excerpt hash>`; lines are copied byte for byte (CRLF and a lone CR normalized, one final LF). Ranges are one-based, inclusive, split on LF only; a final line without LF counts. Limits refuse only when greater than the limit. New citations cite summary lines (`./artifacts/<stem>.md:<n>`); old files are never rewritten; no citation map. A header consistency check (`complete: no` never pairs with `result: pass`).
- **Risk**: Medium; pinned examples and four tests change in the wording slice.

### Change 4: Kinds, caps and result mapping (from Variants B and C)
- **Source**: Variant B FR-011 to FR-017; Variant C kinds and counts
- **Target**: Base, Section 5 "Body by kind" table (append rows, edit caps)
- **Rationale**: C-002 (hybrid 67%); INV-013, INV-014; R5, R6.
- **Integration point**: kinds `pytest`, `lint`, `command`, `diff`, `prompt` (base) plus `review` and `transcript`; caps are set by S0 per kind and the summary cap sits below the guard limit so a capture-made summary is never refused; when a cap is reached keep, in order, the header, the outcome line, one line per failing id, and drop traceback blocks first (`failures-elided: <n> raw: <a>-<b>`); pytest exit 5 is `not-run`; empty output is `error` unless the kind allows it; if header and outcome cannot fit, emit a bounded error summary, never a shortened success.
- **Risk**: Low.

### Change 5: Saved prompts (from Variants B and C, base elision kept)
- **Source**: Variant B FR-015; Variant C ("Full saved prompts remain exact bytes"); `rounds/r2-B.md` NB4, NB5; `rounds/r3-A.md` INV-012, INV-019
- **Target**: Base, Section 5 (`prompt` row), Section 6 (P4, P5, P6), Section 7 (E2)
- **Rationale**: C-004 (hybrid 79%); the elision line is the base's form; B's line-2 marker is dropped (qa.md:297 compares added non-blank lines); C's exact-prompt need is met by the hash-checked spool copy (`qa.md:372-375`).
- **Integration point**: keep line 1 (start sha) and template text verbatim; each non-empty slot body becomes one `<<slot elided: name= sha256= lines= raw=>>` line; qa.md gains one sentence that an elision line is slot content; the guard refuses a prompt copy longer than the template line count plus one line per slot plus a calibrated margin (no label is trusted); globs: `<pkg>/artifacts/retries/**/prompt-*-*.md`, `.dev/implement/*/retries/**/prompt-*-*.md`, `**/superseded-prompts/T*-prompt-*-*.md`; an unfinished re-review resends the spool copy only when its hash matches, it has `redactions=0` with verified original provenance, otherwise a new template-exact prompt is built as the next unused `j`.
- **Risk**: Medium; the pinned qa.md wording test and plugin mirror change together.

### Change 6: Spool rules (from Variants A, B, C, with the fault-finder's fixes)
- **Source**: Base Section 4; Variant C operations (idempotency, crash recovery); `rounds/r3-A.md`, `r3-C.md` (INV-002, 003, 008, 009, 018)
- **Target**: Base, Section 4 and FR-001, FR-002, FR-004, FR-011 (extend)
- **Rationale**: X-001 (A and B 82%); INV-002, 003, 008, 009, 018; R1 to R3, R17, R18.
- **Integration point**: the spool stays `.dev/evidence/<owner-id>/<stem>-<UTC>-<sha8>.<ext>`, in the worktree and ignored; capture creates `.dev/evidence/.gitignore` containing `*` and runs `git check-ignore` before the first raw byte, refusing `spool-not-ignored`; required `--owner` (package folder name, else producer run folder basename, `issue-<n>`, else `adhoc`); `<owner-id>` and `<stem>` match `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`, no dot components, resolved containment; only regular files, no symlink in source, spool or summary path; `--from` imports by rename into private staging and refuses a cross-filesystem move without deleting the source. Identity = owner, task start, attempt, kind and logical output; same identity and bytes reuse the first completed summary and its raw pointer unchanged; same identity with different bytes is a conflict; a genuinely new execution needs a new identity. The sanitized spool copy is made durable before the summary is published atomically (the summary is the publication marker); a spool without a summary is recovered as an incomplete, interrupted diagnostic with no invented exit code; conflicting orphans stop.
- **Risk**: Medium; new file-handling rules need the tests of Change 16.

### Change 7: Redaction rule (from Variant C, base kept)
- **Source**: Base FR-005; `rounds/r2-A.md` item 4; `rounds/r3-C.md` (e)
- **Target**: Base, FR-005, Section 5 header
- **Rationale**: X-004 (A, 72%): one token-shaped value in any saved file fails the whole archive (`worktree_cleanup.py:4389-4406`), so redaction beats refusal; C and B conceded a labelled sanitized copy.
- **Integration point**: the spool copy and the summary are redacted and labelled `redactions=<n>`; counts are made once over the full spool; unknown prior sanitation is `redactions=unknown`, never zero; a redacted copy is never presented or resent as the exact original input; the hash is over the redacted bytes.
- **Risk**: Low.

### Change 8: Archive handling (from Variants B and C)
- **Source**: Base P14 and FR-019; `rounds/r2-A.md` N1; `rounds/r2-B.md` NB6; `rounds/r2-C.md` new fact 1; `rounds/r3-B.md` INV-011 text
- **Target**: Base, Sections 4 and 10 (FR-019), 13 (S2) (replace)
- **Rationale**: X-006, C-011, C-010 (A and B 78%, 66%, 78%); INV-011; R7, R21.
- **Integration point**: in `archive_worktree`, every status-listed path under `.dev/evidence/<owner-id>/` joins one `SaveUnit` per owner folder with `files=1` in the fixed (never-droppable) list of `split_for_limit` (`worktree_cleanup.py:2976-2979`); ignored spool files travel only inside `ignored.tar.gz` (85 MiB parts, `:75`, `:4546-4553`); an explicit skip or a disposable-name exclusion may not discard a protected member (`:4313-4320`); the comment at `:77-79` and the overflow message `:4321-4324` are reworded (the spool is named); `capture` has no file-count cap (disk growth is a disclosed risk, a full disk is an error, never a successful capture); the archive log reports spool files and bytes per owner. The worker reports local-only backup status and owner in its final handoff; the coordinator records and surfaces a failed or pending archive to the person and clears it only after archive verification; a pending or failed backup blocks retire, never a valid summary commit; no new archive permission is granted.
- **Risk**: Medium; edits a shared script and its test.

### Change 9: Evidence-folder shape rule and limits (from Variant B, with A's rule table)
- **Source**: Variant B FR-030 (EV rules), `rounds/r3-B.md` (INV-022 text and measurements); Base Section 7 (E1 to E4)
- **Target**: Base, Section 7 rule table (replace E1 to E3, keep E4 and X1)
- **Rationale**: C-007 (hybrid 70%); INV-022 (HIGH, resolved), INV-024; R8, R9, R11, R19.
- **Integration point**: every file a commit adds or changes under `<pkg>/artifacts/` (with `retries/` and `superseded-prompts/`) or `.dev/implement/<slug>/retries/`, whatever its extension, must be (1) a capture summary with a valid and consistent header under the summary cap, or (2) a registry kind matched by exact basename (`^review-\d+(-\d+)?\.md$`, `^repair-\d+-\d+\.md$`, `notes.md`, `^T[0-9A-Za-z.-]+_brief-[345]\.md$`, `README.md`, saved prompts, and the workflow kinds `old-plan.md`, `prior-findings.md`, `plan.diff`) under its own S0 limit, or (3) a small unknown file under the generic decision-file limit; `attempt-<k>.diff` and `extras-<k>.log` must be capture summaries. E3 (any `.dev/` file over a calibrated size) and E4 (`.dev/evidence/**` always refused, covering a force-add) remain. S0 measures each kind from verified non-raw examples only (excluding `*.log`, `gate-*`, `t*-lc*` and any file with pytest result lines), stops and reports when a derived limit would refuse a verified legitimate file or would not refuse the raw fixtures, and reports insufficient samples rather than inventing a threshold. Measured anchors (`rounds/r3-B.md`): `old-plan.md` up to 418 lines, `prior-findings.md` up to 688, `regression-gate.md` 70,810 lines (raw), `review-input-T3-A2.md` 5,241 lines (a saved prompt).
- **Risk**: Medium; limits are measured, not guessed, which is the point of S0.

### Change 10: Evidence checks before citations and a repairable refusal (from Variants A, B, C)
- **Source**: `rounds/r3-A.md` (INV-016 option a), `rounds/r3-B.md` (corrected check points), `rounds/r3-C.md` R12 to R15
- **Target**: Base, Sections 6 (P3, P7), 7, 13 (S4), 15 (add a risk row)
- **Rationale**: INV-016 (HIGH, resolved), INV-021; the commit step runs after `complete` is flushed (`commit-step.md:123`), the ledger is append-only (`ledger.md:3,127`), and FINAL needs the cited file (`qa.md:311`), so a repair that moves a cited file would orphan the citation.
- **Integration point**: the executor runs the per-file rules of the same policy over every file the task or its retry attempt wrote, immediately before each write that can cite one: after Q1 before Q2; after Q6 before Q7 (`SKILL.md:145,155,157`); at retry procedure step 2 after `attempt-<k>` and `extras-<k>` are written and before the adviser runs (`retry.md:69`); and before a re-review `complete` line (`qa.md:374`). `attempt-<k>.md` and `extras-<k>.md` are written through capture (writers, adviser instructions, citation checks and resume readers change together; legacy names stay readable). `capture --from` refuses `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or a `<file>:<line>` citation in any brief, saved review, advice or notes of the same owner. At commit, a `bulky-evidence` refusal of an uncited path is repairable: after `capture --from` the reconcile step names `retry` with no product re-review and no same-run loop (the `hook-rewrite-evidence` model, `commit-step.md:152`); a refusal of a cited path is a STOP `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices and is never repaired automatically. The range budget runs only in the `/sc:pr-submit` range check and the CI range job, never in stage-plan or at these check points.
- **Risk**: High: touches `/sc:implement` ordering; mitigated by the single pinned behavioural test (a managed-run fixture with a 5,000-line Q6 log and a 20,000-line retry diff).

### Change 11: `-v` removal travels with its collection callers (from Variants A and B, corrected by the fault-finder)
- **Source**: Variant A Section 8; `invariant-probe.md` INV-020; `rounds/r3-B.md` verification (ii)
- **Target**: Base, Section 8, FR-020, S3 (extend)
- **Rationale**: D11 consensus; INV-020 confirmed: `scripts/ci_selection.py:1139-1140` and `tests/ci_support/test_serial_guard.py:32,54-64` read node ids from `--collect-only -qq` and rely on `-v` from `addopts`.
- **Integration point**: S3 removes `"-v"` from `addopts` and in the same commit changes both callers from `-qq` to `-q` (and the `Makefile:25` comment example); tests pinned: `test_the_real_collection_returns_one_id_per_line` (`test_selection_trials.py:210-217`) and `test_collection_succeeds_without_the_worker_variable_and_lists_every_test` (`test_serial_guard.py:54-64`). CI keeps passing `-v` itself (`test.yml:55,104,183`).
- **Risk**: Medium; tied to an existing tests suite.

### Change 12: Honest coverage statement (from Variant C, INV-023)
- **Source**: `rounds/r3-A.md` INV-023; `rounds/r3-C.md` R22
- **Target**: Base, Sections 7 (end), 15, 17 (add Q)
- **Rationale**: the sufficiency claim needs conditions: pre-commit is not installed anywhere (`.pre-commit-config.yaml:165`, nothing installs it) and the CI job protects the merge only when the owner makes it required.
- **Integration point**: add a coverage table by adapter (stage-plan: every protocol commit; pre-commit hook: commits where it is installed; `/sc:pr-submit` range check: its invocation; CI range job: every PR once required), and state that direct protocol commits (`sc-pr-submit-protocol/SKILL.md:360`, `finish-merge.sh:300`) are covered by the hook and CI only.
- **Risk**: Low.

### Change 13: Producer table grows by inspected rows (from Variant C)
- **Source**: Variant C "Producer coverage" (28 rows) and `enrichment/producer-search.md`
- **Target**: Base, Section 6 (append rows P15 onward)
- **Rationale**: C-009 (C, 72%): the wider list becomes an inspection inventory; a row is a requirement only after bulk and readers are confirmed (A, B and C agree).
- **Integration point**: add rows with status `CONFIRM FIRST` for adversarial, brainstorm, cli-eval, swarm event writer, issue-folder copy (`orca_worktree.py:481-527`), restart handoff (`WORKER-CONTRACT.md:471`), pr-submit conflict evidence (`conflict-intent.md:18-25`), eval layout, plus the debate's own `.dev/brainstorms/*/adversarial/` transcripts; state that the plan step closes each row as changed, already safe or excluded with evidence.
- **Risk**: Low.

### Change 14: Root-cause section and requirement grouping (from Variant B)
- **Source**: Variant B Section 1 (C1 to C8), Section 5 numbered ACs
- **Target**: Base, new Section 1a after Section 1, and Section 10 headings (restructure)
- **Rationale**: S-001, S-002 (B 62%, hybrid 79%): decision table first (base), cause table second (B), FRs grouped by layer with `Cuts: C<n>` tags and numbered ACs, each group opening with one outcome sentence (C).
- **Integration point**: add the C1 to C8 table with its "why per-file 1000 KB cannot fix the volume" paragraph (mean gate log about 960 lines, mean prompt about 280 lines, merge commits keep branch history); keep section numbers 1 to 17; correct B's FR-031 scope (`extra_paths` exist only in ledger mode, `vcs_plan.py:1639-1685`; the commit holds exactly `commit_paths`).
- **Risk**: Low.

### Change 15: Move and rename exemption (from Variant C, narrowed)
- **Source**: Variant C ("renaming an old raw blob... not grandfathered"); `rounds/r3-C.md` X-005
- **Target**: Base, Section 7 (candidate rules)
- **Rationale**: X-005 (hybrid 74%).
- **Integration point**: exempt a whole-package move whose bytes are unchanged (the archive helper's `to-do/` to `done/` move); a copy of an old blob to a new evidence path is checked; the range check counts distinct introduced blobs against a calibrated range budget (per `rounds/r3-C.md` R15), reading every introduced commit including empty ranges and ranges of 500 commits (`fetch-depth: 0`).
- **Risk**: Medium.

### Change 16: Test plan (from Variants A, B, C)
- **Source**: Variant A Section 14; `rounds/r3-C.md` R23; `rounds/r3-B.md` pins
- **Target**: Base, Section 14 (replace the first bullet; extend)
- **Rationale**: C-013 (hybrid 77%): a missing CLI is not a red test.
- **Integration point**: the red test builds a temporary repo, stages a 400 KiB raw task log and a full retry prompt (both below 1000 KB) and runs the real `vcs stage-plan`; on the base commit it returns `ok`; after the change it returns `refused` `bulky-evidence`. Add: an index-versus-work-tree case, add-then-delete in a range, whole-package move, no-final-LF and at-limit boundary cases, a 250-file spool and revert/snapshot survival, repeat-identity and crash-orphan recovery, double sanitation, cross-filesystem and disk-full imports, the parametrized shape-rule test (a `t3-lc1.md` with 2,000 `PASSED` lines and a 5,241-line `review-input-T3-A2.md` are refused; a 418-line `old-plan.md`, a 688-line `prior-findings.md` and a 40-line `commit-refused-1.log` pass), the INV-016 managed-run fixture, and the secret-pattern parity test.
- **Risk**: Low.

### Change 17: Calibration and rollout order (from Variant A, extended)
- **Source**: Base Section 13; `rounds/r2-A.md` N1
- **Target**: Base, Section 13 (edit slices)
- **Rationale**: C-012 (A, 70%).
- **Integration point**: S0 calibrate per kind; S1 kernel (capture, policy beside the git helper) with the red test; S2 archive safety (never-drop, weight 1, skip protection) before producers; S3 `-v` with both collection callers; S4 `/sc:implement` and `/sc:workflow` producers, wording, pins and plugin mirrors; S5 guard wiring (stage-plan, pre-commit, pr-submit range check) then CI required; S6 other producers.
- **Risk**: Low.

### Change 18: Open questions and unverified items (from all variants)
- **Source**: Variants A (Q1 to Q7), B (OQ-1 to OQ-6), C (open questions table)
- **Target**: Base, Section 17 (merge)
- **Rationale**: nothing about live access or settings was verified in the debate.
- **Integration point**: keep as open, each with a recommended answer: is pre-commit installed in worker worktrees (UNVERIFIED); is the CI job a required check; writer and reader access to the evidence repo for the coordinator; retention (recommend: indefinite, no deletion in this change); origin of the hand-made `.tgz` and large `.jsonl` files; whether GitHub push rulesets are available (UNVERIFIED, owner setting); whether per-kind S0 limits are workable. Add the accepted risks: machine loss before archive loses uncited raw lines; unbounded spool growth; private unsanitized staging bytes after a crash until sanitized.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-001 | Spool outside every checkout (variant-C) | Same disk, so no protection from machine loss; the existing archive saves worktree `.dev/` files, not an outside folder; C conceded (`rounds/r2-C.md` item 2) |
| X-002, C-010 | Verified remote receipt before a commit may be made (C) | Adds network and credentials to step 1 of every managed run, whose refusal is an owner stop (`commit-step.md:145`); C conceded (`rounds/r2-C.md` item 1) |
| C-008 | CI reads the archive and hashes members (C) | Needs credentials in a pull-request job; C conceded; may return later as a separate non-required job |
| X-003 | Chain a new check into the launch-level pre-push hook (C) | Governed-only, version-pinned, not installed when `core.hooksPath` is set (`orca_worktree.py:1271-1273`); C conceded |
| C-001 | JSON metadata block with about 20 fields and renderer-computed anchors (C) | Fragile to cite by line; plain text keeps `qa.md:75`; C conceded (`rounds/r2-C.md` item 6) |
| C-003 | Citation map for old references (C) | Old files are never rewritten; the check-before-citation rule removes the case |
| C-007 | Stream-shape heuristic for `.md` and `.txt` (C) | Unmeasured false positives; shape rule plus size limits replace it |
| C-004 | Line-2 `slots: elided` marker (B) | A self-declared label adds a non-blank line that `qa.md:297` compares; B conceded |
| C-005 | Shared secret-pattern package module imported by both scripts (B FR-007) | `--no-project` scripts cannot import the package; parity test instead |
| C-009 | 28-row producer mandate (C) | Rows change only after bulk and readers are confirmed |
| INV-011 | Per-folder file-count cap at capture (A) | B and C: ignored files travel inside the byte-split archive; a capture refusal would fail a test run mid-task |
| INV-016 | Two check points and a ledger-only scan (A) | Retry writes `attempt` and `extras` between those points and briefs cite them (B, `retry.md:69,73`) |
| C-003 | Keep the `.log` file name for summaries (A) | `.md` lets the name tell raw from summary and survives the whitespace hook; A conceded |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Commit helper refuses legitimate commits | Revert the stage-plan check; G1, G3 stay |
| 2 | Low to Medium | Wrong module path blocks import | Move the module beside the helper |
| 3, 4 | Low to Medium | Pinned examples change | Revert wording slice |
| 5 | Medium | FINAL comparison breaks | Revert the elision sentence and test |
| 6 | Medium | Spool lost or mis-ignored | Spool stays on disk; revert the code slice |
| 7 | Low | Altered evidence | Revert redaction only |
| 8 | Medium | Retire blocked | Revert the never-drop class; archive keeps old behaviour |
| 9 | Medium | Legitimate files refused | Raise the per-kind limit; S0 gate stops rollout first |
| 10 | High | Managed runs stall at a check | Disable the pre-citation check; commit guard remains |
| 11 | Medium | Collection tests fail | Restore `-v` and `-qq` together |
| 12 to 18 | Low | Documentation drift | Revert text |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T19:40:00Z
