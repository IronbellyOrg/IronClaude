# Analysis: issue_watch and the coordinator contract (issue 918)

Scope: `src/superclaude/cli/issue_watch/`, `src/superclaude/core/WORKER-CONTRACT.md`, the claim wave in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`. Checked on `origin/integration` at 806810a3a. Method: targeted Grep and file reads through git; codegraph was not used (read-only git views of a ref, not the checkout). Depth: deep on the claim-source path, lighter elsewhere.

## Findings

1. Source of the defect (still present). `WORKER-CONTRACT.md:394` says the claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`; `:402` (H3) repeats that "the claim's own file is the source". `refs/claim.md:98-103` writes that file only at Wave 5, so a claim that stops after scout leaves nothing to read. Severity: medium (the coordinator guesses and asks the owner; a wrong guess at level `full --submit` could start a second worker).
2. The true source exists. `cycle.py:1785-1804` keeps the claim line per issue in `launch-prompts.json` beside the store; the line carries `--pipeline` and `--stage` (`launch.py:82`, `:207-210`). It is best effort, so the contract needs a fallback rule (ask the owner), as the issue proposes.
3. `status` blind spot. `cycle.py:1915` lists an `unknown` entry under `retry` only with an operation id and a cwd; otherwise it shows only after 24 h under `stale` (`:46`, `:1766`), with no level, stage or claim line. The blind spot remains for entries with no operation id.
4. Changed since the issue: PR #1069 added a gated one-time replay of an `unknown` launch (`cycle.py:795`, `:1470`), and PR #1092 fixed reading the operation id (`result.operationId`), which was probably the reason 534 had none. The issue's sentence "the watcher never relaunches an `unknown` launch" is no longer exact. Whether a no-id entry can be replayed is not verified.
5. Test pin. `tests/skills/test_worker_contract.py:4266` and `:4780` select the adoption bullet by its start `- **Adopt from sources`; a rewrite must keep that start and any pinned strings.
6. Conflict risk. The same contract file was edited by #1069, #1094 and #980 since the issue was written; line numbers in the issue are stale (bullet now at 394).

## Risks

- Naming `launch-prompts.json` in the contract couples it to a watcher file layout (issue drawback 2); a test on the file name does not catch a rename in code. Mitigation: the contract bullet cites `superclaude issue-watch status` first if Part B ships, else the file.
- Live Project fields move after launch; the contract must call them a cross-check only.

## Recommendations

1. Part A: rewrite the adoption bullet and H3 sentence to read the kept claim line first, treat `next-steps.md` lines as a copy, ask the owner when neither exists, and not start a worker above level `none`; add a test. Small diff.
2. Update the "never relaunches" wording to match the W11 replay.
3. Re-evaluate Part B (decision D2) after #1092; fewer entries lack an operation id.
