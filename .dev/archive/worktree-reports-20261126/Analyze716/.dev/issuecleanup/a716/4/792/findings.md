# Findings for #792 (C11): Define and validate a valid worker_done message

Checked against master `f2894fc44` (origin/master, 2026-11-24). Evidence run: `/sc:analyze src/superclaude/cli/issue_pipeline --focus architecture --depth quick` (`.dev/issuecleanup/a716/4/analyze/analyze-report.md`). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

Still real, but narrower than written.

- What a `worker_done` is today is defined by prose: the dispatch preamble sets the syntax (`src/superclaude/core/WORKER-CONTRACT.md:7`), WC-5 maps the contract's `worker_status` to `--outcome` (`WORKER-CONTRACT.md:60`), and WC-4 lists the contract fields (`WORKER-CONTRACT.md:33`). A second `worker_done` for the same dispatch is already "logged and ignored" and a mismatched id is quarantined (`WORKER-CONTRACT.md:107, 109`).
- The only code validator on master is for the launched agent's result file: a closed three-line format `outcome`, `artifacts`, `pull_request`, with path and PR-number checks (`src/superclaude/cli/issue_pipeline/complete.py:144-168`) and a check that the file's outcome word agrees with the call (`complete.py:364-366`). The outcome word itself is checked at `complete.py:184-185`.
- Nothing validates the `worker_done` message or `return-contract.yaml`: `worker_contract_version` appears only in docs and text-pinning tests (`grep -rl worker_contract_version src tests`). "Regression-gate result" is in no worker shape (the only regression-gate text in `src` is the issue template, `skills/sc-issue-protocol/refs/create.md:67`).
- PR #693 (merged `dd7bdf2f7`) saved `launch-result.json`, which is a launch record and not a completion validator, as the #716 closing review states.
- The coordinator is a session that reads the contract itself (`WORKER-CONTRACT.md:94`), so a code validator is needed only where a script consumes the result (FR-83, SPEC.md:243).

## Value

- Lets `issue-pipeline complete` and the coordinator rely on a worker's outcome, paths and PR number from one checked shape, and makes a malformed or missing-outcome report a refusal instead of a silent success.
- Depends on it: C19 (#800, settle each worker) and the merge-gate and closeout steps named in the item.
- Without it: the coordinator reads the contract by eye; `complete.py` still protects GitHub writes because it validates its own inputs, so the risk is a wrong outcome being trusted earlier in the chain.

## Contradictions

- Duplicate-reader risk: two readers already exist: `complete.py:144-168` reads the closed three-line result file, and `src/superclaude/cli/sweep/probes.py:722-783` (`_yaml_top`, `_contract_from_text`, `read_contract`) parses `return-contract.yaml` (`worker_status`, `report_path`, `artifacts`, `command`) without requiring any field. A third parser would give three definitions of the shape; the field check should build on `read_contract`. SPEC.md:243 (FR-83) says "validated paths, PR number only", so one shared reader is the plan's direction.
- The coordinator must not send or synthesize a `worker_done` (`WORKER-CONTRACT.md:109`); the validator may only read.
- "Message sent twice" is settled by Orca and the contract (`WORKER-CONTRACT.md:109`); a coordinator-side test can only check that the second is ignored, not that it is rejected. Whether Orca itself rejects a missing `--outcome` is UNVERIFIED.
- The item's "wave 5" refers to 655's wave plan; no wave structure exists on master (C1, #782, not built).
- The shape of the launched agent's `result.md` and of `worker_done` is UNVERIFIED in the plan (SPEC.md:677), but the closed result-file format is now on master (`complete.py:144`), which settles one of the two shapes.
- No conflict with a merged PR or a decision found.

## Conflicts with other open issues

(checked `gh issue list --state open`)

- #790 (C9, handoff template with regression gate): blocked by, for the regression-gate field; the field must be defined once there.
- #800 (C19, settle each worker): blocks; it relies on a valid `worker_done`.
- #770 (watcher hands claim to coordinator, results come back): overlap; it notes the sweep does not read `result.md`, and C11 covers that file's shape.
- #590 (sweep classifies finished workers only with an unread contract) and #766 (read workers show Could not Determine; body not read, UNVERIFIED): related; both depend on the contract shape.
- #774 (docs refresh, contract contradiction): related; edits the same contract text.
- #784 (C3, coordinator's own return contract): distinct, different file.

## Recommended priority

P2: later steps (completion, closeout, settle) trust this shape and no code checks it, but `complete.py` already guards the one write that matters.

## Recommended complexity and size

simple, S: one table-driven validator and its fixtures, once the field list (including the regression-gate result) is fixed.

## Suggested action

keep open with changes: (1) validate `return-contract.yaml` (WC-4 fields) by adding the required-field check on the existing `read_contract` in `src/superclaude/cli/sweep/probes.py:781`, and keep the `complete.py` reader only for the three-line result file (a text file, not YAML), instead of writing a third parser; (2) fix the regression-gate field in C9 (#790) first or drop it; (3) change the duplicate-message test to "second message ignored"; (4) remove "before wave 5 ends".
