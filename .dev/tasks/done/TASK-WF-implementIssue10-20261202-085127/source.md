Implement issue 1004 (RP-7, commit stoprule into the repo) as scoped in @.dev/issues/1004/issue-summary.md: merged pull request 1035 already ported the stoprule command, skill, script, grader agent, refs, mirror, fixtures and tests, so the work that remains is verification: run the G2 stoprule tests and the G-A gate on current integration, justify the one src/superclaude grep hit, and record the output. Change no product file unless a test fails.

---

Snapshot of the referenced scope file `.dev/issues/1004/issue-summary.md` (read 2026-12-02):

# Summary: #1004 [Review Panel RP-7] Commit stoprule into the repo

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1004
- Type: feature
- Complexity: simple (what remains is a verification step in one area, under 4 hours)
- Effort estimate: 2 hours

## What the issue asks for

Put the stoprule command, skill, script and `finding-grader` agent into `src/superclaude/` so the same sealed ledger gives the same computed verdict (review cap 3), justify every `src/superclaude` grep hit in installed primitives, and pass the G-A gate. The issue body is out of date: merged PR 1035 already did the porting of the four artifacts, refs, plugin mirror, fixtures and two test files. The 11-contract port list is not RP-7's work: RP-4's plan (PR 1067, open) hands those rows to RP-5, RP-6, RP-9 or leaves them inside stoprule.

What remains for RP-7, by Done-when item:

- G2 test: run `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` (and `tests/skills/test_stoprule_script.py`, which holds the ctl-r1 same-ledger-same-verdict check) on current integration and post the output; confirm cap 3 in the script and the command. Nothing to code unless a test fails.
- Grep hits: post the justification. The one stoprule hit is `src/superclaude/commands/spec-panel-stoprule.md:228`, the inherited examples path (owner choice (a) in PR 1035, a pinned follow-up). Every other hit among 50 files belongs to other primitives.
- G-A gate: run in order `make sync-dev`, `make verify-sync`, `make lint`, the pytest set, and the `grep -c` check (38 today); post the output with the integration commit. Re-run if PR 953 or 951 merges.
- Close-out comment: what changed (PR 1035 link), gate output, old items closed (for example 520 AC3), anything that changes a later step.
- Allowed-files list: stale (every file is already present). The owner may decide to amend the list or close the issue after the evidence is posted; a code PR may not be needed at all.

Not owed by RP-7: the shared-model digest field and ledger map (RP-5, issue 1002), the telemetry model field (RP-9), the prose folds (RP-6, issue 1003), and the 14-case test matrix (deferred in PR 1035).

Key paths: `src/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` (`scripts/stoprule.py` default `--cap 3` at line 1940), `src/superclaude/agents/finding-grader.md`, `plugins/superclaude/`, `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_stoprule_script.py`, `tests/skills/fixtures/stoprule/`, `tests/cli/reflect/test_verdict_mapping.py` (38 tests), `tests/cli/reflect/test_panel_contract_lint.py`.

Step rule from `.dev/issues/1004/next-steps.md`: run the two stoprule test files and the G-A gate in the order of the Done-when list and keep the output in the plan package's artifacts. If a stoprule test fails, stop, put the failing test ids in the pull request body and change no product file. Post nothing on any issue; the coordinator posts the closing comment.
