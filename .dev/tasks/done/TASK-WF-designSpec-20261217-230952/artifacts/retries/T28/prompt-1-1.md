8b91c8af118c77ce3246e5b08eeedb6aca4c736c
Review one task for spec compliance.

Task brief: ## Task 28: Record the red-then-green and mutation evidence

Depends on: Task 9, Task 12, Task 13, Task 6, Task 14

Using `./artifacts/red-run.txt` (Task 8) and a green run of the same tests now, record the red-then-green evidence in `./artifacts/mutation-runs.md`. Then, on a scratch copy of the working tree that is never committed, run three mutations and record the failing test names for each: delete the rule heading `#### Documents a person decides on` from `src/superclaude/output-styles/pragmatic.md`; delete one required field line (`Risks:`) from the section of one template of Task 12; delete one hard check from `src/superclaude/cli/sweep/ask_format.py`. Each mutation must make at least one named test fail; if one does not, add the missing test to `tests/commands/test_plain_language_rule.py` or `tests/cli/test_ask_format.py` and repeat. Use a copy made with the repository's own tooling or a temporary directory; do not mutate the real tree and do not commit the copy.

Covers: REQ-1298002

Acceptance criteria:
- `./artifacts/mutation-runs.md` quotes the red run (tests selected and failing on the unedited tree), the green run, and for each of the three mutations the names of the failing tests, so a test that fails without the change and passes with it is shown for the rule, a template and the ask module.
- The real working tree is unchanged by this task (`git status` shows no new modification caused by the mutations).

AC ids (source order):
T28.AC1: `./artifacts/mutation-runs.md` quotes the red run (tests selected and failing on the unedited tree), the green run, and for each of the three mutations the names of the failing tests, so a test that fails without the change and passes with it is shown for the rule, a template and the ask module.
T28.AC2: The real working tree is unchanged by this task (`git status` shows no new modification caused by the mutations).
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 8b91c8af118c77ce3246e5b08eeedb6aca4c736c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/mutation-runs.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/mutation-runs.md
new file mode 100644
index 000000000..c245d1542
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/mutation-runs.md
@@ -0,0 +1,42 @@
+# Red-then-green and mutation evidence (Task 28)
+
+## Red run (unedited tree, before Tasks 9 to 13)
+
+Recorded by Task 8 in `./artifacts/red-run.txt`, taken before the rule, the helper sentence and the template sections existed.
+
+- Command: `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`
+- Result: 22 failed (the last line of the file reads `22 failed in 28.57s`). The failing tests cover the rule heading (once, after `#### Decision requests`), the six in-set and five out-set document names, the section description and its limits, the machine-readable header rule, the helper sentence, the six templates (`issue-summary.md`, `flags-decision.md`, the reflect and troubleshoot `report-template.md` files, `closing-note.md`, `not-done-note.md`) and the reflect template header order.
+
+## Green run (now, after Tasks 9 to 14)
+
+- Command: `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`
+- Result: `22 passed in 0.07s`. The same 22 tests that failed in the red run pass.
+
+## Mutations on a scratch copy
+
+How: a temporary folder outside the repository (`/tmp/sc-mutation-28-<random>/`, made with `shutil.copytree` of `src/` plus the two test files, `tests/conftest.py`, `tests/paid/`, `tests/fixtures/` and `pyproject.toml`), with `PYTHONPATH` pointing at its `src/` so that the copy is what the tests import (checked: `superclaude.__file__` resolved to `<scratch>/src/superclaude/__init__.py`). One mutation at a time was applied, the tests were run with `uv run --project <real tree> --no-sync pytest tests/commands/test_plain_language_rule.py tests/cli/test_ask_format.py -q`, and the file was restored before the next one. The folder was deleted at the end. Nothing was committed.
+
+| Run | Change in the copy | Result |
+|---|---|---|
+| Baseline (copy, no change) | none | 75 passed |
+| 1. The rule | delete the line `#### Documents a person decides on` from `src/superclaude/output-styles/pragmatic.md` | 14 failed, 61 passed |
+| 2. A template | delete the line `Risks:` from the `## In plain words` section of `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` | 1 failed, 74 passed |
+| 3. The ask module | delete the T1 hard check (`if _words(question) < LIMITS["T1_words"]:` and `ids.add("T1")`) from `src/superclaude/cli/sweep/ask_format.py` | 1 failed, 74 passed |
+| Restored (copy) | all three files put back | 75 passed |
+
+Failing tests per mutation:
+
+1. Rule heading deleted (14), all in `tests/commands/test_plain_language_rule.py`:
+   - `test_plain_language_rule_heading_occurs_once_and_after_decision_requests`
+   - `test_plain_language_rule_describes_the_section_and_its_limits`
+   - `test_plain_language_rule_keeps_a_machine_readable_header_first`
+   - `test_plain_language_rule_names_each_document_kind_it_covers` for `ask_format: 1`, `closeout comments`, `hold files`, `issue bodies`, `issue summaries`, `review reports`
+   - `test_plain_language_rule_names_each_document_kind_it_leaves_out` for `JSON`, `ledgers`, `logs`, `other machine-read files`, `return contracts`
+2. `Risks:` deleted from one template (1): `tests/commands/test_plain_language_rule.py::test_plain_language_template_has_the_section_once_with_its_three_lines[src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md]`
+3. T1 hard check deleted (1): `tests/cli/test_ask_format.py::test_each_hard_check_fails_its_case[T1-text0]`
+
+Every mutation made at least one named test fail, so no test had to be added. Each of these tests passes on the real tree, which shows a test that fails without the change and passes with it for the rule, a template and the ask module.
+
+## The real tree
+
+`git status --short` printed the same lines before and after the mutation script, and the sha256 of the three mutated files in the real tree did not change.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task writes one file, `.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/mutation-runs.md`, and changes no code. The three source files that the mutations target (`src/superclaude/output-styles/pragmatic.md`, `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` and `src/superclaude/cli/sweep/ask_format.py`) are listed in the diff paths and their diffs since the start of this task are empty. The mutation script `/tmp/sc-implement-review/mutate28.py` made a scratch copy under `/tmp` outside the repository, applied the three mutations one at a time, and deleted the copy; its result file is `/tmp/sc-implement-review/mutation28.json` (baseline 75 passed; mutation 1 14 failed; mutation 2 1 failed; mutation 3 1 failed; restored 75 passed; `real_tree_status_unchanged` true and `real_files_unchanged` true). The red run quoted is the existing `artifacts/red-run.txt` of Task 8 (22 failed); the green run was taken now on the real tree (`uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`: 22 passed).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
