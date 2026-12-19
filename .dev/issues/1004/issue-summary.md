# Summary: #1004 [Review Panel RP-7] Commit stoprule into the repo

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1004
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; the issue body would size as complex, but what remains is a verification step in one area, under 4 hours)
- Effort estimate: 2 hours
- spec-route: design — Simple with a stated acceptance criterion (the Done-when list: `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` passes, the grep hits are justified, G-A passes); the content is already merged, so there is nothing to brainstorm

## What the issue asks for

Put the stoprule command, skill, script and `finding-grader` agent into `src/superclaude/` so the same sealed ledger gives the same computed verdict (review cap 3), justify every `src/superclaude` grep hit in installed primitives, and pass the G-A gate. The issue body is out of date: merged PR 1035 already did the porting of the four artifacts, refs, plugin mirror, fixtures and two test files. The 11-contract port list is not RP-7's work: RP-4's plan (PR 1067, open) hands those rows to RP-5, RP-6, RP-9 or leaves them inside stoprule.

What remains for RP-7, by Done-when item:

1. G2 test: run `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` (and `tests/skills/test_stoprule_script.py`, which holds the ctl-r1 same-ledger-same-verdict check) on current integration and post the output; confirm cap 3 in the script and the command. Nothing to code unless a test fails.
2. Grep hits: post the justification. The one stoprule hit is `src/superclaude/commands/spec-panel-stoprule.md:228`, the inherited examples path (owner choice (a) in PR 1035, a pinned follow-up). Every other hit among 50 files belongs to other primitives.
3. G-A gate: run in order `make sync-dev`, `make verify-sync`, `make lint`, the pytest set, and the `grep -c` check (38 today); post the output with the integration commit. Re-run if PR 953 or 951 merges.
4. Close-out comment: what changed (PR 1035 link), gate output, old items closed (for example 520 AC3), anything that changes a later step.
5. Allowed-files list: stale (every file is already present). The owner may decide to amend the list or close the issue after the evidence is posted; a code PR may not be needed at all.

Not owed by RP-7: the shared-model digest field and ledger map (RP-5, issue 1002), the telemetry model field (RP-9), the prose folds (RP-6, issue 1003), and the 14-case test matrix (deferred in PR 1035).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/commands/spec-panel-stoprule.md` | The command, merged by PR 1035; line 228 is the one justified hit |
| `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` | Skill, `refs/canaries.json`, `refs/rubric.md`, `scripts/stoprule.py` (2,050 lines, default `--cap 3` at line 1940) |
| `src/superclaude/agents/finding-grader.md` | The grader agent, merged |
| `plugins/superclaude/` | Mirror of all of the above |
| `tests/skills/test_spec_panel_stoprule.py` | The G2 command named in Done-when (24 tests per PR 1035) |
| `tests/skills/test_stoprule_script.py` | 68 tests, including the ctl-r1 fixture compared to `review3-expected.json` |
| `tests/skills/fixtures/stoprule/` | Fixtures for both test files |
| `tests/cli/reflect/test_verdict_mapping.py`, `tests/cli/reflect/test_panel_contract_lint.py` | G-A inputs (38 tests; RP-1's lint test exists) |
| `.dev/research/spec-panel-variants-877/findings.md` lines 516-548 | The port list |
| `.dev/research/review-panel-unify/rp-4-unification-plan.md` (only on `origin/ironbelly/issue-1001`, PR 1067 open) | Where each of the 11 contracts goes; section 8 flags RP-7's scope check |
| PRs 1067, 1068, 1070, 1064 (open) | RP-4, RP-5, RP-6 plans and RP-3 inventory; files only on `origin/ironbelly/issue-1001`, `issue-1002`, `issue-1003`, `issue-1000` |

## Analysis

- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1004/accuracy-check.md`
- Codebase pass: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1004/analysis/analyze-stoprule.md`
