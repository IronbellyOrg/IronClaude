28d9db0dc5a6dd7c9551ef70bcd6d917f4e01898
Review one task for spec compliance.

Task brief: ## Task 3: Remove the rf-task-executor agent and everything that depends on it. Covers: REQ-002, REQ-003, REQ-004, REQ-007, REQ-008, REQ-009, REQ-011. Delete `src/superclaude/agents/rf-task-executor.md` (no command or skill names it). In the same pull request:
- `tests/unit/test_cli_install.py` line 64: remove `rf-task-executor.md` from the baseline agent names (the test requires every listed file to exist).
- `tests/agents/test_agent_frontmatter_policy.py`: delete the `rf-task-executor` entry of `_BODY_SHA256` (line 292) and, after the owner's yes, refresh the pins of `rf-assembler` and `rf-task-researcher`, which are edited below.
- `tests/skills/fixtures/review_severity_cap_edits.yaml`: delete row C-017, the only row that names the executor file, and delete the same row from `.dev/review-severity-rule/cap-edits.yaml` (the test requires the two files to be byte-identical); change `assert len(rows) == 58` in `tests/skills/test_review_severity_rule.py` line 285 to 57.
- Rewrite every whole-word occurrence of rf-task-executor (live-teammate sentences and also comments, examples and guidance text, so that the acceptance search below finds nothing) so that it names a kept agent or no agent, in `src/superclaude/agents/rf-assembler.md` (line 47), `src/superclaude/agents/rf-task-researcher.md` (lines 40 and 59) and `src/superclaude/templates/documents/agent_template_worker.md`. Leave `rf-task-builder.md` and `rf-team-lead.md` alone: they leave in Tasks 4 and 5.
- `CHANGELOG.md`: under the Unreleased heading add `### Breaking: three rf-* agents removed (IronClaude issue 572)` with the first bullet, for rf-task-executor: no command or skill used it, the installer removes an unchanged installed copy through the retire step, and the retire step removes only copies whose bytes match a released tag, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. Tasks 4 and 5 add their bullets under the same heading.
- Retire data: regenerate it (see Constraints), set `_REMOVED_IN_6_1_0_AGENTS` in `tests/cli/test_install_retired_files.py` (line 170) to `("rf-task-executor",)`, and change the comment above those constants (lines 135 and 136) to say the data is generated from the v5.0.0, v6.0.0 and v6.1.0 tags.
- Run `make sync-dev` and `make verify-sync`.
Acceptance criteria:
T3.AC1: `git grep -n -w rf-task-executor -- src tests plugins ':!src/superclaude/agents/rf-task-builder.md' ':!src/superclaude/agents/rf-team-lead.md' ':!src/superclaude/cli/install_retired_data.py' ':!tests/cli/test_install_retired_files.py' ':!tests/audit/fixtures'` prints nothing, and `git grep -n -w rf-task-executor -- plugins` prints nothing.
T3.AC2: `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills tests/cli/test_install_retired_files.py -q` passes.
T3.AC3: The generator with `--check` exits 0, and `RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py` holds exactly `rf-task-executor`.
T3.AC4: `CHANGELOG.md` has the Breaking heading exactly once, with the rf-task-executor bullet and the sentence about copies installed from a development branch.
T3.AC5: `make verify-sync` exits 0 and `git diff --name-only origin/integration` lists no path under the ignored `.claude` mirror folder and no rf-* agent file other than the deleted one, `rf-assembler.md` and `rf-task-researcher.md`.

Global constraints: Scope: record dispositions for all 54 agents, fix the stale text in rf-qa, and remove only rf-task-executor, rf-task-builder and rf-team-lead. Delivery: each phase is its own pull request. Source of truth: edit agents and templates under `src/superclaude/` only, then run `make sync-dev` and `make verify-sync`. Never stage anything under the ignored `.claude` mirror folder. When an earlier `make sync-dev` left a copy of a deleted agent in that mirror folder, delete that one ignored file before `make verify-sync`. Pins: the issue 769 owner's yes for the pin refreshes of Tasks 2 to 5 was given in chat on 2026-12-04 (relayed by the coordinator). Search scope: the acceptance searches leave out the agent files still waiting for removal, `src/superclaude/cli/install_retired_data.py`, `tests/cli/test_install_retired_files.py` and the audit fixtures `tests/audit/fixtures/`. Retire data: regenerate it with `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0` and confirm with `--check`. The only allowed differences from the committed file are the `RETIRED_AGENTS` entries for the agents removed so far and the added `v6.1.0` tag line; entries already in the committed file stay; if any other entry appears or disappears, stop and report.

Start sha: 28d9db0dc5a6dd7c9551ef70bcd6d917f4e01898
Diff against the start snapshot: `git diff 28d9db0dc5a6dd7c9551ef70bcd6d917f4e01898` in /home/coder/workspaces/worktrees/IronClaude/issue-572 (read-only git use only). It shows the deletion of `src/superclaude/agents/rf-task-executor.md` (staged with `git rm`) and edits to the files named in the brief; `.dev/review-severity-rule/cap-edits.yaml` is a tracked file. Untracked paths under `.dev/issues/` and the ledger folder are not this task's product files. The orchestrator reports: `uv run pytest ...` of AC2 gave 6225 passed, 4 skipped, 2 xfailed; `make verify-sync` rc 0 after removing the stale ignored mirror copy `.claude/agents/rf-task-executor.md`; generator `--check` rc 0 (these are reports, not evidence; re-derive what you can).
Codegraph context: index_state: stale; checked_at: 2026-12-04T00:23:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-572; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-572. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the deleted agent's dependents (installer baseline list, pin table, severity fixture row and count, retire data and its test constant, teammate lists in rf-assembler and rf-task-researcher, the worker template examples) were found by `git grep -w rf-task-executor` and are all in the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
