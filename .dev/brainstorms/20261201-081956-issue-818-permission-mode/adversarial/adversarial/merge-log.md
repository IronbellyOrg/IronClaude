# Merge log: issue 818 merged requirements spec

## Metadata

- Base: `/home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/brainstorms/20261201-081956-issue-818-permission-mode/adversarial/adversarial/variant-1-opus-architect.md`
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/brainstorms/20261201-081956-issue-818-permission-mode/adversarial/adversarial/refactor-plan.md`, RP-01 to RP-16, auto-approved
- Other inputs read: `variant-2-sonnet-refactorer.md`, `variant-3-haiku-qa.md`, `invariant-probe.md`, `round2-advocate-2.md` (same folder)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/brainstorms/20261201-081956-issue-818-permission-mode/adversarial/merged-output.md`
- Merge date: 2026-12-01
- Repository read for verification (read-only): `/home/coder/workspaces/worktrees/IronClaude/issue-818` at 6cc2e8291. No file was edited except the two outputs; no git, gh, test run or other agent was used.
- Status: COMPLETE

## Changes Applied

Base requirement numbers were renumbered once (the plan deleted R-4, merged R-6/R-9 and split others). Mapping: base R-1 to merged R-1 and R-2; base R-2 to merged R-2; base R-3 to merged R-3; base R-4 deleted; base R-5 to R-7; base R-6 and the R-9 trace to R-8; base R-7 to R-9; base R-9 to R-10; base R-8 to R-14; base R-10 to R-15; base R-11 withdrawn, replaced by the pointer R-12; base R-12 to R-16. New: R-4, R-5, R-6, R-11, R-13.

| RP | Status | Where in merged output | Provenance tag | Before / after summary |
|---|---|---|---|---|
| RP-01 | applied | Summary; E19, E28; section 3 item 7; R-5; R-7 | `Variant/probe INV-001, merged per RP-01` | Before: mode unread for both kinds. After: worker `bypass (at launch)` from `issue-pipeline-fu1.md:151` (2026-11-17); claim `unobserved` |
| RP-02 | applied | Section 3 item 3; R-8; R-10; AC-4 | `merged per RP-02` | Before: FU-6 kept the Orca trace. After: trace moves to FU-1 (`setup.md:669`), line 628 points at FU-1 |
| RP-03 | applied | R-2; I-3, I-4, E-1, E-8, E-11; AC-6 | `merged per RP-03` | Before: base verdict with four outcomes incl. `unknown`, settings could prove bypass. After: five verdicts `default`, `bypass (at launch)`, `other: <mode>`, `conflict`, `unobserved`; exact-token match; never-from list |
| RP-04 | applied | R-1, R-3; E17, E18; AC-7, AC-17; S-1; A-4 | `Variant 3 R-2 fields and Base R-1, merged per RP-04` | Before: five-field M1-M5 block, owner commits the record (base D-4 open). After: one row per session kind and observation with V3 metadata; agent writes, owner gives go in chat; `:266` and `:619` rewritten. Base D-4 resolved and removed |
| RP-05 | applied | R-4; E25; A-7; E-9; T-15 | `merged per RP-05` | Added: hand row answers only the hand launch; `poll` row stays `unobserved` until the first real cycle |
| RP-06 | applied | R-6; E6, E20; AC-5; Risks | `merged per RP-06` | Before: M3 environment read and R-4 caution. After: M3 and R-4 deleted; no environment reads; `fu1.md:83` aligned or the difference explained |
| RP-07 | applied | Section 4; R-9; R-10; Risks | `merged per RP-07` | Before: FU-6 keyed "after #722 resolved". After: "After #722 gives agents their own login", with an explicit note that #722 alone does not build actor checks; FU-9 noted as already fired (not changed) |
| RP-08 | applied | R-7; AC-1, AC-2, AC-9 | `merged per RP-08` | Before: replacement text named three routes only. After: also states T10 pins argv not mode, worker observed with bypass, claim unread; "keeps a human" removed |
| RP-09 | applied | R-14; E15, E27; AC-13 | `merged per RP-09` | Before: R19 "accepted until #722". After: proposed, awaits the owner; id "R19 (this runbook)" or next free; heading `:633` and `:635` fixed |
| RP-10 | applied | R-15; AC-14 | `merged per RP-10` | Added: R13 and R18 must not equate `default` with a human before every write (allow-listed tools, `--allowedTools=Grep`) |
| RP-11 | applied | R-13; E16; AC-12 | `merged per RP-11` | New: plural wording at `setup.md:585`, `issue-watcher.md:33`, T10 row `issue-watcher.md:673` |
| RP-12 | applied | R-11; E26; AC-10; D-4 | `merged per RP-12` | New: one acceptance home `issue-pipeline-fu1.md`; `:626` repointed; 2026-11-14 acceptance covers the first test claim only |
| RP-13 | applied | Summary; R-12; E21 to E23; AC-11; Risks; Out of scope; D-3 | `merged per RP-13` | Before: base R-11 gate as a requirement. After: documentation-only pointer sentence, automatic-path gap stated, 2026-11-18 owner decision cited, left as open decision D-3 |
| RP-14 | applied | Section 6.2 | `Variant 3 test matrix T-12 to T-15, merged per RP-14` | Added T-12 to T-15 as manual live-test checks; V3 T-1 to T-11 not carried |
| RP-15 | applied | Section 13 D-1 | `merged per RP-15` | Before: base D-3 binary choice. After: three answers, default one coherent docs-only edit under #818; V2 split kept as an option |
| RP-16 | applied | Section 2 (E1 to E29) | `Base section 2 F-rows merged with Variant 3 E-rows, merged per RP-16` | Merged F-rows and E-rows; added `retry_argv` 14 elements (`launch.py:169-182`), `GOVERNED_LEVELS_ALLOWED` at `launch.py:49`, record file never existed, warning twin at `first_run.py:242-245` |

Base content kept without a plan change: section 3 items 1, 2, 4 to 6; section 4 table; section 8 (S-1 reworded to the new fields as a consequence of RP-04); A-1 to A-3, A-5; I-1, I-2; E-2, E-6, E-7; Out of scope; risk rows on drift and #823. Base D-1 (confirm DROP) is not one of the plan's four decisions; it is kept as a one-line note at the head of section 13 so that DROP is not presented as approved.

Changes NOT Being Made (plan table) were respected: no `multiple_approvers_before_fu6` warning and no `test_cli.py` change; no runbook gate on `enabled: true` as a requirement (R-12 is a pointer only); no `/proc/<pid>/environ` read; process argv never proves `default`; the in-session indicator is not the sole evidence (argv bypass token suffices); the V2 split route appears only as an owner option.

## Post-Merge Validation

### Heading hierarchy

PASS. Front matter first, then one H1 (line 11), H2 sections 1 to 13 in order, H3 only under sections 5 (5.1 to 5.4) and 6 (6.1, 6.2). No skipped level. One fix during validation: the front matter originally followed the header comment, where its closing `---` would have rendered the preceding line as a setext H2 above the H1; the front matter was moved to the top of the file.

### Internal references

PASS. Every `R-1` to `R-16`, `E1` to `E29`, `AC-1` to `AC-17`, `T-12` to `T-15` and `D-1` to `D-4` cited in the text is defined in the document (grep of the output). No base `M1` to `M5` reference remains. Edge-case ids `E-1` to `E-11` (with hyphen) are distinct from evidence ids `E1` to `E29`. Cross-section references (section 3 items 2 and 5, section 4) resolve.

### Contradictions with the plan

PASS for the plan. Re-scan found no requirement that contradicts an RP or the "Changes NOT Being Made" table.

One residual inconsistency is outside the plan and is escalated, not fixed: `docs/designs/issue-watcher.md:33` also says "The owner commits that record as `docs/designs/issue-watcher-live-test.md`". RP-04 lists only `setup.md:266` and `:619`, so the spec does not require changing line 33's second sentence; R-13 edits the same line for the singular wording only. After the docs edit, line 33 would still tell the owner to commit the record, which contradicts R-3. Recommendation for the orchestrator: extend RP-04 to `issue-watcher.md:33`, or record why it stays.

### Cited file:line re-read (2026-12-01)

All cited lines were re-read with Read or Grep in this run. Results:

| Citation | Result |
|---|---|
| `launch.py:28`, `:49`, `:145-166`, `:169-182` | match |
| `test_launch.py:141-158`, `:168-175` | match |
| `test_security_invariants.py:978-1008`, `:331`, `:516`, `:1030` | match; base cited `:986-1008` for the function only, the parametrize decorator starts at `:978` (V3 range used) |
| `test_cli_e2e.py:367` | match |
| `ccsession:123-132`, `:143-149`, `:151`, `:159-165` | match |
| `ccsession-orca:7-12`, `:54`, `:186-263` | match (`exec` lines at 186, 189, 261, 263) |
| `freshness-user-prompt.sh:21`, `:24`, `:117-118` | match |
| `cli.py:200-224`, `:220-224` | match |
| `first_run.py:16-17`, `:22`, `:195-196`, `:242-245` | match |
| `first_run.py:158-166` (plan) | drifted: `_enable` spans `:157-174` (def at 157, the `enabled: True` write at 165-167); spec cites `:157-174` |
| `cycle.py:323-330` | match (base `:323-329`; docstring "at least one id" ends at 330) |
| `defaults.py:28`, `generate.py:233-247` | match |
| `issue-watcher-setup.md:266`, `:582`, `:585`, `:619`, `:621-629`, `:633`, `:635`, `:639`, `:642`, `:647`, `:669`, `:674`, `:677`, `:707`, `:710`, `:716` | match |
| `issue-watcher.md:33`, `:673`, `:865`, `:868` | match |
| `issue-pipeline-fu1.md:10`, `:18`, `:83`, `:149`, `:151`, `:162` | match |
| `requirements.md:44`, `:45`, `:106-107` | match |
| `issue-watcher-status-pipelines.md:68`, `:70` | match (plan `:68-70`; 69 is blank) |
| `.dev/issues/818/claim-comment.md:8` | match; it is the claim summary of the issue, so the spec calls it "the issue summary" |
| `.dev/issues/818/accuracy-check.md:17` | match (that file's own `launch.py:144` and `:48` citations have drifted to 145 and 49; not edited) |
| `docs/designs/issue-watcher-live-test.md` absent; `tests/` grep for the 14.2 phrases empty; `.claude/settings.json` has no `defaultMode` | confirmed |

Baseline for the acceptance greps: each phrase that AC-1, AC-2, AC-3, AC-7, AC-10, AC-12 and AC-13 expect to disappear is present today at the cited line, and `/proc/` and "interactive" appear nowhere else in `issue-watcher-setup.md`, so those greps test only the intended edits.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 16 | 16 | 0 | 0 |

Escalations: 1 (`issue-watcher.md:33` "The owner commits that record", outside RP-04). Line corrections: 3 (`first_run.py` `_enable` range, `test_security_invariants.py` start line, `cycle.py` end line).
