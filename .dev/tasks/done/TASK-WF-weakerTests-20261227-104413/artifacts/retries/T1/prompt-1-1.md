0cc70af08b30893b67a796a4884f2e15c46a85da
Review one task for spec compliance.

Task brief: ## Task 1: Add the four flag rules with their made-up changes

Create `rules/weaker_tests.json` (source requirement 9, plus `frozen_extra` naming `src/superclaude/cli/evidence/secrets.py` and `src/superclaude/cli/review/decide/eval/runner_env.py`; `since` is written `2026-11-27 00:00:00 +0000`), `weaker_tests/check.py` with a function that flags one change given as `{path: (before text or None, after text)}`, returning flags and a list of unsupported syntax, plus `controls(box)`, and `weaker_tests/plants.json` with the ten plants and five look-alikes of source requirement 8 and one more plant: a skip mark added to a test class. Rules as in source requirements 3, 4, 5 and 7. Python tests are compared with `changed_tests` of `testdiff.py`; it does not report a change to a class line, so the skip rule reads class decorators itself. Tests go in `tests/test_weaker_tests.py` and import the check module inside each test (`tests/test_proof.py` asserts that no check module is loaded).

Acceptance criteria:
- Each of the eleven plants flags with its expected kind and each of the five look-alikes flags nothing; `controls(box)` returns one result row per plant and look-alike with `state` `ok` when the answer matches and `broken` when it does not.
- A skip imported under another name (`from pytest import skip as later`, `import pytest as pt`) flags; a skip mark added to a test class flags; a larger `timeout` in a `hooks.json` change flags; two edits of one kind in one file give one flag.
- A watched exception list built by a call, a watched tuple, a later `.add`, `.append` or `+=` on a watched name, and a changed module-level `pytestmark` appear in the unsupported list and give no flag.
- A file under `.dev/` or a fixtures folder is ignored; flag evidence passes `redact`.
- A test reads every `superclaude` import of `common.py` and `weaker_tests/check.py` and asserts that the imported module's file under `src/` is listed in `frozen_extra` of `rules/weaker_tests.json` (so `runner_env.py` and `secrets.py` cannot be left out).
AC ids: each acceptance-criteria bullet in order is T1.AC1, T1.AC2, ...
Global constraints: - Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`; no installed command, skill, agent or hook.
- No model call, no network, no freeze, no scored run. Never `git worktree add`. Every test runs in a temporary folder.
- At most 750 changed lines of hand-written code and tests, generated case files aside; stop and report before going over. No committed generated file over 1,000 lines.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`), never `make test`.
- Tests come first in each task: run them, see them fail, then write the code.
Start sha: 0cc70af08b30893b67a796a4884f2e15c46a85da
Diff against the start snapshot: These files are new or changed by this task, under /home/coder/workspaces/worktrees/IronClaude/issue-1672. Read them in full (an earlier task may own other lines of a shared file; `git diff` is not available to you): .dev/eval-workspaces/exp-proof-checks/weaker_tests/check.py, .dev/eval-workspaces/exp-proof-checks/weaker_tests/plants.json, .dev/eval-workspaces/exp-proof-checks/rules/weaker_tests.json, .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py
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
