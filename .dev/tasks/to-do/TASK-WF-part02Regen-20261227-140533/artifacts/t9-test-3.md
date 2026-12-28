argv: uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py tests/unit/test_shadow_results_rules.py -v -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=34 of=2013 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t9-test-3-20261228T115917Z-54849ede.log sha256=54849ede5e2fc1b635bff02750de93437b1a8b1d5ce0c5d2986bac659edb964c bytes=272610 lines=2013 redactions=0
@@ raw 1-7 sha256=9e3e63da947f1261735d743f3e932c1df845be87bf24eb5014dc37b9c696844c
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1442/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1442
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 1971 items
@@ raw 1981-2002 sha256=ac26406fb4edc2e9f2d12ddcf291b0961630c34ab6d8ff77c8def7df84d8a950
=================================== FAILURES ===================================
_______________ test_contract_states_rule[git-github-ownership] ________________
tests/skills/test_worker_contract.py:1594: in test_contract_states_rule
    _check_rule(_contract(), rule)
tests/skills/test_worker_contract.py:1443: in _check_rule
    assert phrase in text, f"{rule}: missing phrase {phrase!r}"
E   AssertionError: git-github-ownership: missing phrase 'stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run'
E   assert 'stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run' in "# Worker contract: IronClaude commands as Orca workers\n\nThis file is installed to `~/.claude/WORKER-CONTRACT.md`. It holds the rules that let an Orca coordinator run IronClaude `/sc:` commands as workers: the terms, the rules a command follows under `--unattended`, the duties of the worker session, and the coordinator's rules with its brief template. Each changed command adds a short `## Unattended mode` section that lists only its own gate resolutions and report file and points to this file, so the shared rules are written once.\n\nA coordinator plans the work, creates Tasks, starts one worker per Task and reads each worker's report. Each `/sc:` command stays a self-contained unit of work: one worker (a top-level Claude session in its own Orca terminal) runs the `Command:` lines of its brief, in order, and reports them with one `worker_done`. Commands themselves contain no Orca calls.\n\nThe dispatch preamble that Orca gives each worker is the authority for Orca verb syntax and heartbeat cadence. This file never copies them, because the preamble is issued per dispatch by the running Orca version.\n\n## 1. Terms\n\n- **Worker run**: a session that received an Orca preamble car...ded --report-dir <dir> --plan-review <stoprule report>`, plus `--plan-only` for a preflight Task, placed before the plan path (flags first); never `--ledger`, `--force`, or `--skip-final-review` on a managed plan; `--waive-plan-review` instead of `--plan-review` only under the waiver rule |\n| `/sc:init-lite` | `--output <file>` (names the report file); `--report-dir <dir>` |\n| `/sc:reflect` | `--remediate` is allowed under `--unattended` (the headless rule answers it); `--no-promote` when the coordinator owns folder moves |\n| `/sc:release-split` | spec-shaped input; default `--r1-scope`; never `--interactive`; its gates resolve as blocked under `--unattended` |\n| `/sc:spec-panel` | `--report-dir <dir>`; `--target-release <release>` for TDD inputs |\n| `/sc:spec-panel-stoprule` | `--report-dir <dir>`; `--mode critique` only; `--re-review <prior report> --baseline <saved copy>` for review 2 or 3; its own Task, never the planning or the implement Task |\n| `/sc:troubleshoot` | no `--fix` under `--unattended` (the offer resolves as blocked); a short `--depth deep` input resolves as blocked |\n| `/sc:workflow` | `--handoff none`; `--report-dir <dir>`; its `--output` is retired |\n"
___________________ test_every_write_verb_hit_is_classified ____________________
tests/skills/test_worker_contract.py:5346: in test_every_write_verb_hit_is_classified
    _check_all_classified()
tests/skills/test_worker_contract.py:3360: in _check_all_classified
    assert not missing, "unclassified git/gh write-verb hits:\n" + "\n".join(
E   AssertionError: unclassified git/gh write-verb hits:
E     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md [git commit+git add] 4. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` (where `.dev` is a submodule, inside i
E   assert not [('src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md', 'git commit+git add', '4. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` (where `.dev` is a submodule, inside it with `git -C .dev add tasks`, then commit and push there on a branch named like yours) and the files you changed; never anything under `.claude/` and never `.dev/issues/`.')]
________________ test_classification_table_has_no_stale_entries ________________
tests/skills/test_worker_contract.py:5352: in test_classification_table_has_no_stale_entries
    assert not stale, "classified lines no longer present:\n" + "\n".join(
E   AssertionError: classified lines no longer present:
E     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md [git commit] 4. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` and the files you changed; never anyth
E   assert not [('src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md', 'git commit', '4. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` and the files you changed; never anything under `.claude/` and never `.dev/issues/`.')]
@@ raw 2009-2013 sha256=de5710e65c7aa3684c6f6eba42a4650d9b3827ffa22997c7029c9eb3c1ea7caa
=========================== short test summary info ============================
FAILED tests/skills/test_worker_contract.py::test_contract_states_rule[git-github-ownership]
FAILED tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified
FAILED tests/skills/test_worker_contract.py::test_classification_table_has_no_stale_entries
============ 3 failed, 1956 passed, 12 skipped, 1 warning in 9.70s =============
