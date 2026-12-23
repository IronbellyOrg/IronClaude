# Merge Execution Log

## Metadata
- Base: Variant A (opus:architect), `blind/variant-A.md`
- Executor: merge-executor
- Changes applied: 18 of 18
- Status: success
- Timestamp: 2026-12-22T19:45:00Z
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/merged-output.md` (379 lines)

## Changes Applied

### Change 1: Guard seam is a check inside `vcs stage-plan`
- Status: Applied
- Source: Variant B Section 3 (FR-030, FR-031); `rounds/r2-B.md` NB1 to NB3
- Target: merged sections 1 (row 4), 7 (site G2, "Byte source"), 10 (FR-016), 13 (S5)
- Before: site G2 was a prose step in the `/sc:implement` commit step and the `/sc:pr-submit` pre-PR check, refusing with `E-EVIDENCE-GUARD`; FR-016 ran `check --staged` before each commit.
- After: G2 is a new check over the assembled `commit_paths` after `vcs_plan.py:1312` (not a `REFUSING_WHYS` entry, `:1305`), in path, ledger and pathless modes, with work-tree bytes for `--only`, index bytes when pathless, and a re-check over the candidate tree. The `/sc:pr-submit` range check became its own site G4 (FR-017 kept). G1, G3 kept; launch-level pre-push hook unchanged.
- Provenance tag: `<!-- Source: Base (original, modified) - ... sites per Changes #1 and #10 ... -->` above section 7; section 10 tag names Change #1.
- Validation: `vcs_plan.py:1302-1313` re-read by the merge (the `hits` filter tests only `skipped_list`; `commit_paths` assembled at `:1311-1312`). `commit-step.md:133,162` re-read.

### Change 2: Policy module location and tool surface
- Status: Applied
- Source: Variant B Section 3 (FR-030); Variant C "Proposed helper boundary"
- Target: merged sections 1 (row 4), 2, 10 (FR-003, FR-004, FR-005, FR-012)
- Before: `policy.py` inside `src/superclaude/evidence/`; verbs `run` and `summarize`; `--scope`.
- After: pure policy (rule table plus kind registry, stdlib only) beside `vcs_plan.py`; CLI `superclaude evidence capture` (run mode, `--from` move mode) and `check`; secret-pattern copy with a parity test against `worktree_cleanup.py:2617-2635`.
- Provenance tag: `<!-- Source: Base (original, modified) - layer placement and verbs replaced per Change #2; seam per Change #1 -->`
- Validation: grep of the merged file finds no `evidence run`, `evidence summarize`, `--scope` or `<scope>`.

### Change 3: Summary file format
- Status: Applied
- Source: Variant C "Summary and archive contracts" (result enum, completeness); Variant B FR-010 to FR-018 (`.md`, LC shape)
- Target: merged section 5 (format, header, consistency, lines and ranges, citation rule), FR-006, FR-009, P1, AC-04, AC-12
- Before: header `argv`, `exit code`, `summary: evidence-summary v1 ...`, `raw:`; summary file name kept `.log`; no result or completeness line.
- After: plain-text `.md` always; LC lines 1 and 2 kept first; `exit code:` (none when no command ran), `result: pass|fail|error|interrupted|not-run`, `complete: yes|no`, `summary: kind= kept= of= truncated=`, `raw: ... redactions=<n|unknown>`; `@@ raw <a>-<b> sha256=<excerpt hash>`; one-based inclusive LF ranges, CR rules, one final LF, refuse only above a limit; header consistency check; new citations `./artifacts/<stem>.md:<n>`; no citation map.
- Provenance tag: `<!-- Source: Base (original, modified) - header and citation rule replaced per Change #3 ... -->`
- Validation: `.pre-commit-config.yaml:9-15` re-read (trailing-whitespace excludes `\.md$`). No remaining "keeps its `.log` form" text.

### Change 4: Kinds, caps and result mapping
- Status: Applied
- Source: Variant B FR-011 to FR-017; Variant C kinds and counts
- Target: merged section 5 (body table, Caps paragraph), FR-007, FR-008
- Before: five kinds; fixed cap 300 lines and 48 KiB with `@@ cut` lines.
- After: kinds add `review` and `transcript`; per-kind S0 caps below the guard limit; keep order header, outcome line, failing ids; traceback blocks dropped first; `failures-elided: <n> raw: <a>-<b>`; pytest exit 5 is `not-run`; empty output is `error` unless the kind allows it; bounded error summary when header and outcome cannot fit.
- Provenance tag: section 5 tag names Change #4.
- Validation: the base's 300-line cap survives only as a starting value in Q1, below the 400-line guard summary limit.

### Change 5: Saved prompts
- Status: Applied
- Source: Variant B FR-015; Variant C "Full saved prompts remain exact bytes"; `rounds/r2-B.md` NB4, NB5; `rounds/r3-A.md` INV-012, INV-019
- Target: merged section 5 (`prompt` row), section 6 (P4, P5, P6), section 7 (E2), FR-025
- Before: slot elided only when over 40 lines; E2 glob `**/retries/**/prompt-*.md`, `**/superseded-prompts/**`, 600-line limit; no resend rule.
- After: every non-empty slot body elided to one line; no line-2 marker; qa.md elision sentence; E2 globs `<pkg>/artifacts/retries/**/prompt-*-*.md`, `.dev/implement/*/retries/**/prompt-*-*.md`, `**/superseded-prompts/T*-prompt-*-*.md` with a template-plus-slots-plus-margin length rule; resend only with a matching hash, `redactions=0` and verified provenance, else a new template-exact prompt as the next unused `j`.
- Provenance tag: section 5 and section 6 tags name Change #5.
- Validation: `qa.md:372-379` re-read: the resend sentence is at `:374`, the rebuild basis at `:375`, the move to `T<id>-prompt-<k>-<j>.md` at `:379`.

### Change 6: Spool rules
- Status: Applied
- Source: Base Section 4; Variant C operations; `rounds/r3-A.md`, `rounds/r3-C.md` (INV-002, 003, 008, 009, 018; R1 to R3, R17, R18)
- Target: merged section 4, FR-001, FR-002, FR-004, FR-011, new FR-021
- Before: `.dev/evidence/<scope>/<name>.<ts>.<ext>`; name check only for `..`, `/`, NUL, newline; no self-ignore, identity or crash rules.
- After: `.dev/evidence/<owner-id>/<stem>-<UTC>-<sha8>.<ext>`; required `--owner` with fallbacks; self-ignoring `.gitignore` plus `check-ignore` before the first byte; name pattern and containment; regular files only, no symlinks; rename import through private staging with cross-filesystem refusal; capture identity and reuse or conflict; durable spool before atomic summary; orphan recovery as interrupted.
- Provenance tag: `<!-- Source: Base (original, modified) - spool rules extended per Change #6 ... -->`
- Validation: `vcs_plan.py:1139-1150` is debate-verified (r3-A, r3-C); not re-read by the merge.

### Change 7: Redaction rule
- Status: Applied
- Source: Base FR-005; `rounds/r2-A.md` item 4; `rounds/r3-C.md` (e)
- Target: merged section 4 (Redaction bullet), section 5 header, FR-005
- Before: redaction with `redactions=<n>`, hash over redacted bytes.
- After: plus counted once over the full spool, `redactions=unknown` for unknown prior sanitation, never presented or resent as the exact original.
- Provenance tag: section 4 tag names Change #7.
- Validation: consistent with FR-025 resend rule (needs `redactions=0`).

### Change 8: Archive handling
- Status: Applied
- Source: Base P14 and FR-019; `rounds/r2-A.md` N1; `rounds/r2-B.md` NB6; `rounds/r2-C.md` new fact 1; `rounds/r3-B.md` INV-011 text
- Target: merged section 4 (Backup, Backup ownership, During the run), P14, FR-019, new FR-027, S2
- Before: `.dev/evidence/` never-droppable only; no weight rule, skip protection or owner.
- After: one `SaveUnit` per owner folder with `files=1` in the fixed list; skip and disposable-name exclusions cannot drop a protected member; comment `:77-79` and overflow message `:4321-4324` reworded; no capture file-count cap; archive log reports files and bytes per owner; worker handoff and coordinator ownership; pending or failed backup blocks retire only; no new permission. One sentence on readers (`unavailable` never `pass`; FINAL accepts a summary holding the cited lines) was added because Change 8 names C-010 in its rationale and that is C-010's resolution text in `rounds/r2-A.md` and `r2-B.md`.
- Provenance tag: section 4 tag names Change #8; section 10 tag names Change #8.
- Validation: `worktree_cleanup.py:75-82,2974-2982,4312-4325` re-read (85 MiB parts, `SAVE_MAX_FILES = 200` comment, fixed/free split, skip before units, overflow message).

### Change 9: Evidence-folder shape rule and limits
- Status: Applied
- Source: Variant B FR-030; `rounds/r3-B.md` (INV-022 text and measurements); Base Section 7
- Target: merged section 7 (rule table rows E1, E2, E3; measured examples paragraph), section 13 (S0), P13
- Before: E1 RAW-LOG (`*.log`, `*.txt` over 400 lines or 64 KiB), E2 PROMPT-COPY (600 lines), E3 BULK (512 KiB).
- After: E1 SHAPE (three-way rule: capture summary, exact-basename registry kind under its own S0 limit, small unknown file under the generic limit; `attempt-<k>`/`extras-<k>` must be summaries); E2 per Change 5; E3 BULK over a calibrated size; E4 and X1 kept. S0 measures per kind from verified non-raw examples and stops on a refused legitimate file or an accepted raw fixture. Interpretation note: the plan says "replace E1 to E3" and also "E3 ... remain"; the executor kept E3 as the calibrated generic `.dev/` size row, matching the second statement, and replaced E1 and E2. P13 was aligned (registry kinds under their own S0 limits) so section 6 does not contradict section 7.
- Provenance tag: section 7 tag names Change #9; section 13 tag names Change #9.
- Validation: measured anchors (418, 688, 70,810, 5,241 lines) copied from `rounds/r3-B.md`; not remeasured.

### Change 10: Evidence checks before citations and a repairable refusal
- Status: Applied
- Source: `rounds/r3-A.md` (INV-016 option a), `rounds/r3-B.md` (corrected check points), `rounds/r3-C.md` R12 to R15
- Target: merged section 6 (P3, P7, P8), section 7 (site G0, E5 row), FR-022, FR-023, FR-024, FR-026, section 13 (S4), section 15 (High risk row), AC-09
- Before: guard ran only at commit and PR; no citation protection; a refusal was an owner stop.
- After: G0 check points after `Q1 EXEC` before `Q2 DIFF`, after `Q6 EXTRAS` before `Q7 GATE`, at retry step 2 before the adviser, before a re-review `complete` line; retry output `attempt-<k>.md`/`extras-<k>.md` through capture; `cited-evidence` refusal covering ledger, briefs, saved reviews, advice and notes; uncited `bulky-evidence` repairable by later-run `retry`, cited one STOPs `E-COMMIT-REFUSED reason=bulky-evidence-cited`; range budget only in G3 and G4.
- Provenance tag: section 6, 7 and 10 tags name Change #10.
- Validation: `SKILL.md:140-157`, `retry.md:69,73`, `commit-step.md:123,145,152` re-read.

### Change 11: `-v` removal travels with its collection callers
- Status: Applied
- Source: Variant A Section 8; `invariant-probe.md` INV-020; `rounds/r3-B.md` verification (ii)
- Target: merged section 1 (row 5), section 8, FR-020, S3, AC-11
- Before: remove `-v`; collection callers not named; `PASSED` consumers UNVERIFIED.
- After: `scripts/ci_selection.py:1139-1140` and `tests/ci_support/test_serial_guard.py:32` change `-qq` to `-q` in the same commit; `Makefile:25` example updated; both pinned tests named.
- Provenance tag: `<!-- Source: Base (original, modified) - collection callers added per Change #11 ... -->`
- Validation: `test_serial_guard.py:30-34,54-64`, `Makefile:25`, `ci_selection.py:1139-1140`, `test_selection_trials.py:210-217` re-read.

### Change 12: Honest coverage statement
- Status: Applied
- Source: `rounds/r3-A.md` INV-023; `rounds/r3-C.md` R22
- Target: merged section 7 (coverage table and paragraph), section 15 (row), section 17 (Q10)
- Before: "Scope: every actor" with no conditions.
- After: coverage table by adapter (G2, G1, G4, G3) and the statement that direct protocol commits are covered only by the hook and CI; Q10 asks whether that is acceptable.
- Provenance tag: section 7 and 17 tags name Change #12.
- Validation: `sc-pr-submit-protocol/SKILL.md:360` (`git commit --only`), `finish-merge.sh:300` (`git commit -F`), `.pre-commit-config.yaml:165` re-read.

### Change 13: Producer table grows by inspected rows
- Status: Applied
- Source: Variant C "Producer coverage"
- Target: merged section 6 (rows P15 to P23), section 1 (row 3), FR-018, S6, Q4
- Before: P1 to P14 only.
- After: nine `CONFIRM FIRST` rows; the plan step closes each as changed, already safe or excluded with evidence.
- Provenance tag: section 6 tag names Change #13.
- Validation: row citations are the backend variant's live-source reads; the merge did not re-read them and says so in the section.

### Change 14: Root-cause section and requirement grouping
- Status: Applied
- Source: Variant B Section 1 (C1 to C8), Section 5 numbered ACs
- Target: new section 1a; section 10 headings
- Before: no cause table; FRs grouped "Kernel", "Guard", "Producers and backup" with no cause tags.
- After: section 1a with C1 to C8, the "why 1000 KB cannot fix the volume" paragraph and the `commit_paths` scope correction; section 10 grouped Kernel, Guard, Producers, Backup, each opening with an outcome sentence and each FR tagged `Cuts:` where a cause applies.
- Provenance tag: `<!-- Source: Variant B (opus:analyzer), Section 1 - merged per Change #14 -->`
- Validation: section numbers 1 to 17 kept; 1a added as H2.

### Change 15: Move and rename exemption
- Status: Applied
- Source: Variant C ("renaming an old raw blob... not grandfathered"); `rounds/r3-C.md` X-005
- Target: merged section 7 (candidates paragraph, E5 row), FR-013, AC-03
- Before: any blob already in the base tree was exempt.
- After: only a whole-package move of unchanged bytes is exempt; an old blob copied or renamed to a new evidence path is checked; range budget over distinct introduced blobs; every introduced commit read, including empty and 500-commit ranges.
- Provenance tag: section 7 tag names Change #15.
- Validation: consistent with S0 (sets the E5 budget) and Q1.

### Change 16: Test plan
- Status: Applied
- Source: Variant A Section 14; `rounds/r3-C.md` R23; `rounds/r3-B.md` pins
- Target: merged section 14; AC-02, AC-09, AC-10
- Before: red test failed because the CLI did not exist.
- After: red test runs the real `vcs stage-plan` on a 400 KiB raw log and a full retry prompt (`ok` on the base commit, `refused bulky-evidence` after); added index-versus-work-tree, add-then-delete, whole-package move, boundary and no-final-LF, 250-file spool, revert/snapshot survival, repeat identity, crash orphan, double sanitation, cross-filesystem and disk-full, shape-rule parametrized, managed-run fixture and parity tests.
- Provenance tag: `<!-- Source: Base (original, modified) - first bullet replaced and list extended per Change #16 ... -->`
- Validation: `tests/vcs/test_stage_plan.py` and `tests/worktree_cleanup/test_save_limit.py` exist (checked with `ls`).

### Change 17: Calibration and rollout order
- Status: Applied
- Source: Base Section 13; `rounds/r2-A.md` N1
- Target: merged section 13
- Before: S0 calibrate; S1 kernel and guard core; S2 never-drop; S3 `-v`; S4 producers; S5 hook, pre-PR check, CI; S6 other producers.
- After: S0 per kind; S1 kernel and policy with the red test; S2 archive safety (never-drop, weight 1, skip protection; FR-027 also placed here as the backup-ownership half of archive safety); S3 `-v` with both callers; S4 `/sc:implement` and `/sc:workflow` producers; S5 stage-plan check, pre-commit, pr-submit range check, then CI required; S6 other producers and inventory rows.
- Provenance tag: `<!-- Source: Base (original, modified) - slices edited per Change #17 ... -->`
- Validation: every FR is assigned to a slice (FR-001 to FR-013 and FR-021 in S1; FR-019, FR-027 in S2; FR-020 in S3; FR-018 rows and FR-022 to FR-026 in S4; FR-014 to FR-017 in S5).

### Change 18: Open questions and unverified items
- Status: Applied
- Source: Variants A (Q1 to Q7), B (OQ-1 to OQ-6), C (open questions table)
- Target: merged section 17; section 15 accepted-risk rows
- Before: Q1 to Q7.
- After: Q1 to Q10, each with a recommended answer: limits per kind and workability (Q1), required check and push rulesets (Q2), archive at PR open (Q3), transcripts (Q4), swarm-state and eval-workspaces (Q5), origin of `.tgz` and `.jsonl` (Q6), pre-commit installation and `f203627ea` (Q7), evidence-repo access (Q8), retention (Q9), conditional coverage (Q10); accepted risks paragraph. B's OQ-3 and OQ-5 are closed by Changes 8 and 14 and were not carried.
- Provenance tag: `<!-- Source: Base (original, modified) - merged with Variant B Section 10 ... and Variant C ... per Change #18; Q10 added per Change #12 -->`
- Validation: every Q item carries a recommendation; UNVERIFIED marks kept for Q2, Q6, Q7, Q8.

## Post-Merge Validation

### Structural Integrity
- Result: PASS.
- The file opens with the three required provenance comment lines; the first heading is the H1 title (line 5).
- Headings: one H1, then H2 sections 1, 1a, 2 to 17 in order (18 H2 headings); no H3 or deeper, so there is no level gap and no orphaned subsection.
- Every section has a provenance comment directly above it: 19 `<!-- Source: ... -->` tags (18 sections plus the status block).
- Length: 379 lines, under the 450-line limit.

### Internal References
- Method: grep of the body (provenance comments excluded) for each id kind, compared with the defined items.
- FR, NFR and AC: 77 mentions; defined FR-001 to FR-027, NFR-001 to NFR-008, AC-01 to AC-12; 77 resolved, 0 broken. One broken reference found and fixed during validation: section 1a cited the analyzer variant's "FR-031", which is not an id of this document; it was rewritten as "the analyzer variant's stage-plan requirement".
- Producer rows P1 to P23: 41 mentions, 41 resolved, 0 broken.
- Slices S0 to S6: 26 mentions, 26 resolved, 0 broken.
- Open questions Q1 to Q10: 18 mentions outside code font, 18 resolved, 0 broken. The `/sc:implement` loop steps (`Q1 EXEC`, `Q6 EXTRAS`, `Q0`, `Q8a` and so on) are always written in code font and are defined as loop steps in section 6, so they do not collide with the open questions.
- Other ids: causes C1 to C8, rules E1 to E5 and X1, sites G0 to G4 all resolve to their tables.
- Total: 162 id mentions checked, 162 resolved, 0 broken after the fix.
- Debate ids in `Closes:` notes (99 notes) name INV-, X-, C- and S- ids from `invariant-probe.md` and the debate; these are external references by design.

### Contradiction Re-Scan
- Summary cap versus guard limit: consistent. Section 5, FR-008 and Q1 all put the per-kind capture cap below the guard's summary limit (starting values 300 lines and 48 KiB under 400 lines and 64 KiB).
- Where the spool lives: consistent. Every mention is `.dev/evidence/<owner-id>/` inside the worktree; no `<scope>` form remains; the outside-checkout spool appears nowhere.
- Who runs the backup: consistent. Sections 1, 3, 4, FR-027, Q3 and Q8: the existing archive, run at retire by a person or the coordinator, never a worker; no new permission.
- Launch-level pre-push hook: consistent. Sections 1, 7 and 16 all say unchanged.
- `.md` versus `.log` summary name: consistent after the merge. Summaries and new citations are `.md` (sections 5, 6, FR-006, AC-04); `.log` remains only for legacy files, the X1 fixture exception, the 40-line refusal log and the legacy retry names that must still be summaries.
- Check points before citation versus the commit-time check: consistent. G0 and G2 run the per-file rules (E1 to E4) only; E5, the range budget, runs only in G3 and G4 (section 7 table, FR-013, FR-016, FR-022). A cited path is never converted (FR-023), so the commit-time repair (FR-024) only touches uncited paths.
- Refusal codes: G2 uses the existing `E-COMMIT-REFUSED` (`reason=bulky-evidence` or `bulky-evidence-cited`); `E-EVIDENCE-GUARD` survives only for the G4 pr-submit range check. No contradiction.
- Plan inconsistency handled: Change 9 says both "replace E1 to E3" and "E3 ... remain"; E3 was kept as the calibrated generic size row (logged under Change 9).
- Model names: grep for opus, sonnet and haiku outside provenance comments finds 0 hits; the "claude" hits are file and path names (`CLAUDE.md`, `~/.claude`, `superclaude`, `block-claude-generated-mirrors`), not model names.

## Summary
- All 18 planned changes were applied in plan order to the architect base; section numbers 1 to 17 were kept and section 1a was added.
- New ids continue the base numbering: FR-021 to FR-027, AC-09 to AC-12, P15 to P23, Q8 to Q10, rules E5 and site G0, G4.
- Two executor judgements, both logged: E3 kept as a calibrated row (Change 9 wording conflict); one reader sentence on `unavailable` and FINAL added under Change 8 because Change 8 closes C-010. FR-027 was placed in slice S2.
- The merge re-read 15 groups of cited lines in the worktree (listed in the merged file's header); all matched the debate's citations. Citations from the backend variant's inventory rows and the analyzer's measurements were not re-read and are marked as such.
- Post-merge validation passes after one fix (a stray variant FR id in section 1a).
