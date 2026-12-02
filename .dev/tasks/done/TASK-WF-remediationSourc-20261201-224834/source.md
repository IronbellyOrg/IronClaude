# Remediation source: closeout steps must refuse a pull request that has not merged (issue 1030)

Source diagnosis: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/REPORT.md` (status success, Tier 2, adversarial debate run). Merged fix proposal: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/merged-output.md`. Issue summary: `.dev/issues/1030/issue-summary.md`. Do the work in this worktree; make no commit and stage only what the plan says.

## Summary

`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` never tests whether the pull request it was given has merged. The only merge-related check is the caller-supplied `--match differs` flag, and the rule that only a merged PR goes on is a model instruction in `SKILL.md:62`. A hand-run of issue, audit, evidence, entry or task on an open or closed-unmerged PR reaches its printers and, for issue, entry, task and evidence (a directory), its writes. Add one merge test per step, a new closed `why` token `not_merged`, and the tests and docs that go with it.

## Root cause (verified in source)

- `settle.sh:763-765` `load_pr` requests `mergedAt` and tests only that the answer is a JSON object; `cmd_issue` (:801) and `cmd_audit` (:875) call it and test nothing after.
- `settle.sh:947`, `:956` `cmd_evidence` creates its directory, reads `mergedAt` and never refuses.
- `settle.sh:1084-1137` `cmd_entry` has no PR argument (flags: `--key`, `--issue-open`, `--match`).
- `settle.sh:1158-1253` `cmd_task` parses the PR number and uses it only in the text sent to Orca.
- The `--match differs` checks (`:792`, `:869`, `:940`, `:1103`, `:1183`) are the only merge-related gate.

## Requirements and design (follow the merged proposal exactly)

1. One predicate in every step: the PR answer's `mergedAt` is non-empty, in jq `(.mergedAt // "") != ""`. An empty or missing `mergedAt` means not merged. A failed or unreadable PR read keeps the step's own lookup token (`issue_lookup_failed` for issue and audit, `EVIDENCE fail why=gh_failed` through `ev_fail` for evidence, `entry_command_failed` for entry, `task_lookup_failed` for task); it is never reported as `not_merged`.
2. A refusal prints `escalated why=not_merged` through the step's own printer, exits 1 and writes nothing. New closed token `not_merged`; fixed sentence: "The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges."
3. Placements (each keeps an existing pinned test; do not change them):
   - issue and audit: gate inside `load_pr` (one jq test on the existing `PRJ`), set `ISSUE_N=$OPT_ISSUE` before the refusal so the line carries `n=`; keep the literal `issue_out escalated why=not_merged` inside `load_pr` (the source scan at `tests/skills/test_closeout_protocol.py:4097-4109` reads only `cmd_audit`, `load_pr`, `find_issue`, `read_issue`); keep the `cmd_audit` body free of the substrings `gh `, `orca`, `git ` and keep exactly one `PRJ=$(gh pr view ...` line (`:4129-4136`). A small helper that only returns "merged or not" is allowed if each step keeps its own literal printer line.
   - evidence: gate on the `tpr` already read at `settle.sh:956-958`, after its object check and before the timeline read; remove the evidence directory as `ev_fail` does; print `EVIDENCE escalated why=not_merged`; no new gh read and no reorder (`tests/skills/test_closeout_protocol.py:2548-2559` and `:2607` pin the first five gh calls).
   - task: gate after `resolve_repo` and after the `not_reached` branch (`:1194-1197`), before `make_work` and the orca checks, with one `gh pr view --json mergedAt` read; `--dispatch` skips `not_reached` and reaches the gate (`tests/skills/test_closeout_protocol.py:3013-3019` must keep passing).
   - entry: accept `--pr N` at parse; require it with `setfail usage` (exit 2) only after the `--match differs` check (`:1103`); run the gate before the `--issue-open` early return (`:1107-1110`) and before the `report-entry` call; call `resolve_repo` and read the PR with `gh pr view --json mergedAt`.
4. Do not gate on the PR `state` field; the single predicate is `mergedAt`. `branch-landed.sh` is unchanged. `check` stays an offline validator. No change to the watcher, coordinator or Orca implementations.

## Files to change

- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (gates, `entry --pr`, header usage `:17`, comments `:21-22` and `:36`)
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (rows and paragraphs at `:25`, `:28`, `:32`, `:36` and a new `| any | not_merged | ... |` row after `:61`)
- `src/superclaude/skills/sc-closeout-protocol/refs/result.md` (`:27` audit reasons, `:66` entry usage), `templates/result.md:12`, `SKILL.md` (`:63-67`, `:89`; every `settle.sh entry` call shape gains `--pr <PR>`)
- `docs/designs/sc-closeout.md` (`:180`, `:187`, `:232`, `:235`, `:285`, `:359`, `:412`)
- `tests/skills/test_closeout_protocol.py` (new matrix; `AUDIT_WHY_TOKENS` at `:4026-4034`; entry calls that omit `--pr`: `:2886`, `:2894` (now exit 2), `:2901`, `:3099`, `:3118`, `:3173`, `:3628`, `:3784`; task calls may need a PR in their fixture world)
- `plugins/superclaude/skills/sc-closeout-protocol/` (copy the whole skill directory from `src/superclaude/skills/sc-closeout-protocol/`, keeping exec bits; it differs in 5 files today and nothing in the Makefile writes `plugins/`)
- Never stage anything under `.claude/`. Edit `src/` and `plugins/` only; run `make sync-dev` only if a local `.claude/` copy is wanted, and stage nothing it writes.

## Acceptance criteria

1. For each of issue, audit, evidence, entry, task, plus `task --dispatch` and `entry --issue-open`, with an OPEN and then a CLOSED-without-merge target PR (and a draft PR row), the step prints `escalated why=not_merged`, exits 1, and the only gh call is the PR read, with no orca call, no report-entry call, no marker note and no evidence directory left behind.
2. An unreadable PR (gh exits non-zero, non-JSON stdout, PR absent) keeps each step's own lookup token and never prints `not_merged`; nothing is written.
3. `--match differs` on an open PR still prints `merge_differs` with zero gh calls for every step.
4. `entry` without `--pr` (and without `--match differs`) exits 2 with `SETTLE_FAIL usage`.
5. `settle.sh check` accepts `why=not_merged`; the token and sentence are in `refs/settle.md`, `refs/result.md:27`, `templates/result.md:12`, `SKILL.md`, `docs/designs/sc-closeout.md` and `AUDIT_WHY_TOKENS`.
6. All merged-path tests pass unchanged apart from the added `--pr` and fixture PRs; the pinned tests at `:2607`, `:3013-3019`, `:2905`, `:3134` and `:4097-4136` pass.
7. `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` passes; `scripts/branch-landed.sh` is byte-identical to HEAD.
8. `make lint`, `make verify-sync` and `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` pass.
9. Optional, pending permission: one live read-only `gh pr view <a merged PR> --repo IronbellyOrg/IronClaude --json mergedAt` confirms a non-empty `mergedAt` (assumption A-001). Record the result in the plan's closing note; never run it against the upstream repository.

## Constraints that bind the plan

- The new reason token must be inside the closed sets that `check` reads from `refs/settle.md` at run time (keep the table format exact).
- No em dash or en dash in any text written into the skill, refs, templates or tests (`settle.sh` refuses them in posted text, and the source scan forbids `/home/`, `src/superclaude`, `gh pr merge` and `--method` in the script).
- Run commands with UV (`uv run pytest ...`), never bare `pytest` or `python`.
- No commit and no push by the plan; staging is the user's later step.

## References

- Diagnosis: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/REPORT.md`
- Merged proposal: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/merged-output.md`
- Debate: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/adversarial/debate-transcript.md`, `base-selection.md`
- Impact warning (advisory, text-search only; the code graph does not index these bash functions): `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/impact/impact.md`
- Impact summary: `load_pr` 2 production callers (`settle.sh:801`, `:875`) and 2 test references; `cmd_evidence`, `cmd_entry`, `cmd_task` each dispatched from `settle.sh:1265-1267` and copied in the plugin twin (`:1193-1195`)
- Issue summary and analysis: `.dev/issues/1030/issue-summary.md`, `.dev/issues/1030/analysis/analyze-settle.sh.md`

## Pipeline Hardening

Applicable: true. Closure verdict from the diagnosis: `blocked` (NOT PROVEN, HC1 and HC5 proofs are outputs of this plan). The plan must carry these as required steps; downstream stages may not turn the closure into plain success.

- HC1 runtime-entrypoint proof (`runtime-entrypoint-card.md`): run the new matrix against the unfixed script first (the negative witness: each step prints a success-like line or writes on an open PR) and record the output; then after the fix show every step printing `escalated why=not_merged`. The replay runs the real `settle.sh` through the existing fake-`gh`/`orca` harness, not a helper.
- HC2 contract ledger (`contract-ledger.md`, 16 classified rows): after the change, re-check that no consumer in the ledger is left unclassified (every `settle.sh entry` call shape, the closed token sets, the plugin twin).
- HC3 sibling sweep: `K_true` = 5 steps; `K_swept` must equal 5 (the matrix above covers all five).
- HC4: not applicable (the fix changes no review selector).
- HC5 off-path review: a `/sc:reflect --mode post --spec <REPORT.md> --tasklist <package>/<id>.md --task-log <package>/progress.md --diff <baseline_ref>` run by a reviewer other than the implementer is required after `/sc:implement`; record it before any commit.
- Evidence cards: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/runtime-entrypoint-card.md`, `contract-ledger.md`, `unmask-sweep.md`, `effective-input.md`, `pipeline-hardening.md`.

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261201-223554 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261201-223554/)
- Review report: .dev/reflect/pre-remediationSourc-20261201223933/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
