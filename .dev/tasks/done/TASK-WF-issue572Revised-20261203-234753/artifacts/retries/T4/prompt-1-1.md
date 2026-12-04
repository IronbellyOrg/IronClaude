03ee8cf60a185cda03bb6cd1fefa6e4df204ac30
Review one task for spec compliance.

Task brief: ## Task 4: Remove the rf-task-builder agent and everything that depends on it. Depends on: Task 3. Covers: REQ-002, REQ-003, REQ-004, REQ-006, REQ-007, REQ-008, REQ-009. Delete `src/superclaude/agents/rf-task-builder.md`; this also removes its stale routing to the complex task template 02 (lines 69, 81, 115, 123, 124, 321, 353). No command or skill names it. In the same pull request:
- `tests/unit/test_cli_install.py` line 63: remove `rf-task-builder.md` from the baseline agent names.
- `tests/agents/test_agent_frontmatter_policy.py`: delete the `rf-task-builder` entry of `_BODY_SHA256` (line 291); after the owner's yes, change `_MEMORY_PROJECT` (line 47) to `frozenset({"rf-task-researcher"})`, rename the test `test_memory_project_only_on_two_rf_agents` and fix its message so they no longer say two, and refresh the pin of `rf-task-researcher`.
- `tests/skills/fixtures/review_severity_cap_edits.yaml`: delete rows C-012, C-013, C-014, C-015 and C-016 (they name the builder file), delete the same rows from `.dev/review-severity-rule/cap-edits.yaml`, and change the pinned count in `tests/skills/test_review_severity_rule.py` line 285 from 57 to 52.
- `tests/audit/test_hidden_input_guard.py`: delete the constant `RF_TASK_BUILDER_PATH` (lines 62 to 64), the test `test_rule_artifact_paths_exist` (lines 129 and 130) and the class `TestRuleArtifactsExcludeDoneReadback` (from line 138, two tests that read the builder file), and reword the module docstring and comments so that no line of the file contains the hyphenated name `rf-task-builder`. Keep every fixture-based test and do not edit the fixtures under `tests/audit/fixtures/`.
- Rewrite every whole-word occurrence of rf-task-builder (live-teammate sentences and also comments, examples and guidance text, so that the acceptance search below finds nothing) so that it names a kept agent or no agent, in `src/superclaude/agents/rf-task-researcher.md` (lines 3, 35, 39, 49, 50 and 58), `src/superclaude/templates/documents/skill_template.md`, `src/superclaude/templates/documents/agent_template_worker.md`, `src/superclaude/templates/documents/agent_template_analysis.md` and `src/superclaude/templates/workflow/03_component_authoring_template.md`. Do not change the review-severity bullets those templates carry (`tests/skills/test_review_severity_rule.py` pins them). Leave `rf-team-lead.md` alone.
- `CHANGELOG.md`: add the rf-task-builder bullet under the Breaking heading from Task 3, and say that its routing to task template 02 goes away with it.
- Retire data: regenerate it, and set `_REMOVED_IN_6_1_0_AGENTS` in `tests/cli/test_install_retired_files.py` to `("rf-task-builder", "rf-task-executor")`.
- Run `make sync-dev` and `make verify-sync`.
Acceptance criteria:
T4.AC1: `git grep -n -w rf-task-builder -- src tests plugins ':!src/superclaude/agents/rf-team-lead.md' ':!src/superclaude/cli/install_retired_data.py' ':!tests/cli/test_install_retired_files.py' ':!tests/audit/fixtures'` prints nothing, and `git grep -n -E "template 02|02_mdtm_template_complex" -- src/superclaude/agents ':!src/superclaude/agents/rf-team-lead.md'` prints nothing.
T4.AC2: `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills tests/cli/test_install_retired_files.py -q` passes.
T4.AC3: The generator with `--check` exits 0, and `RETIRED_AGENTS` holds exactly `rf-task-builder` and `rf-task-executor`.
T4.AC4: `CHANGELOG.md` still has the Breaking heading exactly once, now with two bullets.
T4.AC5: `make verify-sync` exits 0 and `git diff --name-only origin/integration` lists no path under the ignored `.claude` mirror folder.

Global constraints: Scope: record dispositions for all 54 agents, fix the stale text in rf-qa, and remove only rf-task-executor, rf-task-builder and rf-team-lead. Delivery: each phase is its own pull request. Source of truth: edit agents and templates under `src/superclaude/` only, then run `make sync-dev` and `make verify-sync`. Never stage anything under the ignored `.claude` mirror folder. When an earlier `make sync-dev` left a copy of a deleted agent in that mirror folder, delete that one ignored file before `make verify-sync`. Pins: the issue 769 owner's yes for the pin refreshes of Tasks 2 to 5 was given in chat on 2026-12-04 (relayed by the coordinator). Search scope: the acceptance searches leave out the agent files still waiting for removal (rf-team-lead.md), `src/superclaude/cli/install_retired_data.py`, `tests/cli/test_install_retired_files.py` and the audit fixtures `tests/audit/fixtures/execution_context/` and `tests/audit/fixtures/hidden_input_guard/` (never edit them). Retire data: regenerate it with `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0` and confirm with `--check`. The only allowed differences from the committed file are the `RETIRED_AGENTS` entries for the agents removed so far and the added `v6.1.0` tag line; entries already in the committed file stay; if any other entry appears or disappears, stop and report.

Start sha: 03ee8cf60a185cda03bb6cd1fefa6e4df204ac30
Diff against the start snapshot: `git diff 03ee8cf60a185cda03bb6cd1fefa6e4df204ac30` in /home/coder/workspaces/worktrees/IronClaude/issue-572 (read-only git use only). It shows the deletion of `src/superclaude/agents/rf-task-builder.md` (staged with `git rm`) and edits to the files named in the brief; `.dev/review-severity-rule/cap-edits.yaml` is a tracked file. Untracked paths under `.dev/issues/` and the ledger folder are not this task's product files (the diff against the start tree also lists the `.dev/issues/572/` files as deleted: integration merges removed them from tracking; ignore that). The orchestrator reports: the AC2 command gave 6219 passed, 4 skipped, 2 xfailed; `make verify-sync` rc 0 after removing the stale ignored mirror copy of the deleted agent; generator `--check` rc 0 (these are reports, not evidence; re-derive what you can).
Codegraph context: index_state: stale; checked_at: 2026-12-04T00:23:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-572; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-572. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the deleted agent's dependents (installer baseline list, pin table and `_MEMORY_PROJECT`, severity fixture rows and count, the hidden-input guard test, retire data and its test constant, the researcher's teammate lists, the templates) were found by `git grep -w rf-task-builder` and are all in the diff.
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
