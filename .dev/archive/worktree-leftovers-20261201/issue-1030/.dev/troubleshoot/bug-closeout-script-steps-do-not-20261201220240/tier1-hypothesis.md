# Hypothesis: settle.sh never checks that the target pull request merged, so all five steps print a result and write on an open or closed-unmerged PR

**Agent**: root-cause-analyst (troubleshoot-analyst worker, lens only)
**Tier**: 1
**Timestamp**: 2026-12-01T22:08:00Z
**Cause class**: Logic regression (missing guard). Nearest checklist row; the code never had the check, so "regression" is loose.
**Claim class**: `mixed` (the absence of a guard is `static_defect`; the printed and written output on an open PR is `runtime_behavior`)
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts (docs/designs/sc-closeout.md D3 says the skill writes only after MERGED, and `SKILL.md:63` says "the rule lives in the script". Only the `differs` case is in the script; the merge check itself is in `SKILL.md:62`.)
runs-in=not required (execution-locus SAME-ENV: yes)

## Claim

`settle.sh` takes the merge decision from no input. The only gate in the script is `--match differs`, which is checked first in every step. That gate is the skill's second-hand copy of the `match=` field of `branch-landed.sh`. The "only MERGED goes on" rule exists only as a model instruction (`SKILL.md:62`). A hand-run on an open or closed-unmerged PR therefore passes straight to the reads and writes and prints `settled`, `clear`, `ok` or `completed`. The PR read in `load_pr` fetches `mergedAt` but never tests it. The fix is one shared merge gate in the script.

## Evidence

- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:763-765`: `load_pr` requests `mergedAt` and then checks only `jq -e 'type == "object"'`. A non-merged PR passes. `cmd_issue` calls it at :801 and `cmd_audit` at :875, and neither tests `mergedAt`.
- `settle.sh:792-795, 869-872, 940-943, 1103-1106, 1183-1185`: the `differs` gate is the only precondition in each of the five steps.
- `settle.sh:956`: `cmd_evidence` reads `mergedAt` into `tpr` and never refuses. `mktemp -d` at :947 already writes a directory before that read.
- `settle.sh:1084-1137`: `cmd_entry` has no PR argument and no `resolve_repo`, so it cannot check a PR. `:1247`: `cmd_task` parses `PR` (:1160) and uses it only in the `--result` text.
- Unguarded producers: P1 (:813), P2 (:823), P3 (:832), P4 (:883), P5 (:890), P6 (:891), P7 (:1076), P8 (:1108), P9 (:1116-1130), P10 (:1245), P11 (:1247-1252). Each runs with no merged test on its path.
- `SKILL.md:62` is the only merge precondition. `cmd_check` (:127-158) builds the allowed `why` set from table rows in `refs/settle.md` matching `^\| (issue|entry|task|all three|any) \| ...`.
- The plugin twin `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` has the `merge_differs` gates at :775, :870, :1033 and :1113, against :794, :871, :941, :1104 and :1184 in src. It is already behind src. `tests/commands/test_closeout_command.py:135` guards byte parity.
- behaviour-definition: row 1 (gh pr view --json mergedAt is null for an open or closed-unmerged PR; bound by the parent, see behaviour-definitions.md)

## Proposed Fix

Add one function, `require_merged <pr-json-or-empty>`, to `settle.sh` next to `load_pr` (:759). All five steps use it after the `--match differs` check and before any output or write. Given JSON, it tests `(.mergedAt // "") != ""`; given nothing, it reads `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt` itself. A failed read or non-object answer keeps the step's existing lookup token (`issue_lookup_failed` for issue and audit, `gh_failed` for evidence via `ev_fail`, `task_lookup_failed` for task, `entry_command_failed` for entry). A successful read with an empty `mergedAt` prints the new closed token `why=not_merged` through the step's own printer and exits 1 with no write; it does not read the issue, take a marker, open `mktemp`, or call orca or the report command.

Per-step placement:
- issue and audit: `require_merged "$PRJ"` right after `load_pr` (:801, :875), before `find_issue`; set `ISSUE_N=$OPT_ISSUE` first as the `differs` path does.
- evidence: after `resolve_repo` (:944), before `mktemp` (:947).
- task: after `resolve_repo` (:1186), before the `not_reached` branch (:1194).
- entry: add `--pr N` (required, `setfail usage`) and `resolve_repo`; call the gate after the `differs` check (:1103) and before the `--issue-open` branch (:1107).

New `why` token: `not_merged`. Fixed sentence: "The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges." It goes in `refs/settle.md` as a new `| any | not_merged | ... |` row after :61 so `check` picks it up; the `why` set (:32) and the evidence note (:25) also gain the token.

Files that change:
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (function, five call sites, `entry --pr`, header comment near :21-22)
- `.../refs/settle.md` (:25, :28, :32, :36, new :61 row, entry shape)
- `.../refs/result.md:27`
- `.../SKILL.md` (:63, :64, entry command at :66 gains `--pr <PR>`, audit reasons at :67)
- `.../templates/result.md:12`
- `docs/designs/sc-closeout.md` (:187, :285, :412, :334)
- `tests/skills/test_closeout_protocol.py` (entry calls at :2905 gain `--pr`; `AUDIT_WHY_TOKENS` at :4026-4033 gains `not_merged`)
- `plugins/superclaude/skills/sc-closeout-protocol/**` byte copy of src
- `branch-landed.sh` unchanged.

Test that proves it: new cases in `tests/skills/test_closeout_protocol.py` in the style of :1654-1658. For each of issue, audit, evidence, entry, task run an open target PR and a closed-without-merge target PR; assert `escalated why=not_merged`, exit 1, gh calls hold only the PR read, no orca calls, no report log, no evidence dir. Also: a failed PR read keeps the step's own lookup token; `--match differs` on an open PR still prints `merge_differs` with zero gh calls; all existing merged-path tests pass apart from the added `--pr`; `check` accepts `why=not_merged`; plugin parity test passes.

## Confidence

Self-reported: 0.8.
- Evidence grounding: 1.0. Every step's code path was read in full.
- Runtime check: 0.5 (capped at 0.65 per the filling rule). No executed reproducer.
- Symptom coverage: 1.0.
- Reproducibility fit: 0.5. No run was observed.
- Fix directness: 1.0.
- Domain coherence: 1.0.

## Risks

- A required `entry --pr` breaks any caller or test without it (:2905 and `SKILL.md:66`).
- A merged PR whose API answer has an empty `mergedAt` would now be refused.
- One more `gh` call in evidence, entry and task.
- src and plugin already differ; sync with `make sync-dev` and the plugin build, never by staging `.claude/` or hand-copying.

## If I'm wrong, it's probably because...

`branch-landed.sh` is meant to be the only merge decision and the gate belongs in the skill's calling contract; `SKILL.md:63` ("the rule lives in the script") contradicts that.

## Falsification standard

A recorded run of `settle.sh issue <open-PR>` that prints `escalated` for a non-`differs` reason before any gh write refutes this; so does a path between :801 and :832 that tests `mergedAt` and was not read (`find_issue` / `read_issue` at :250 onward were not read by the worker; the parent read them and found none).

## Evidence classification

- **Claim class**: `mixed`.
- **Evidence class**: `source_static`.
- **Runtime check performed?**: no. The parent can run the five steps against an open PR in the scratch harness.
- **If REFUTE verdict, coverage statement**: Not applicable (verdict is AFFIRM).

## Alternatives considered

- Gate only in `load_pr`: rejected; evidence reads its own PR copy and entry and task never call it.
- Rely on `SKILL.md:62`: rejected; a model instruction, not a script check, and the symptom is a hand-run.
- Reuse `merge_differs`: rejected; its sentence says the merge changed different files.

## Grounding gaps

- No runtime capture of a hand-run on an open PR; printed lines inferred from source.
- Scratch harness and fake-gh fixtures in the test file were not read by the worker.
- `refs/settle.md:28` and `refs/result.md:27` are long lines; anchors confirmed, full text not read by the worker.
- The "empty mergedAt means not merged" claim is an external-primitive claim bound by behaviour-definition row 1.
