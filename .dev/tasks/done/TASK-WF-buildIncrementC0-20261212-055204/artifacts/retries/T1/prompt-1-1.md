a823b439285b22e8f0c548688cfcfebc9a4ce9a4
Review one task for spec compliance.

Task brief: ## Task 1: Read the installer's copy step and the repository gates, record what they do to a folder with no SKILL.md, and make `scripts/lib/` trackable

Section 18 ("Shipping C-0") says to read the installer's copy step first and follow the rule it states: when a skill folder with no `SKILL.md` would be installed, C-0 is merged in one pull request with C-1. Read, from disk and in full: `src/superclaude/cli/install_skill.py` (`install_skill_command`, `_get_skill_source`, `_is_valid_skill_dir`, `list_available_skills`), `src/superclaude/cli/install_skills.py` (`install_all_skills`, `_has_corresponding_command`, `list_installed_skills`), the `Makefile` targets `sync-dev`, `verify-sync` and `lint-architecture` (its Check 2, and the globs of Checks 8 and 9), `.github/workflows/test.yml` (the steps that run those targets, in order) and `.gitignore` line 13 (`lib/`). Write `./artifacts/t1-installer-copy-step.md` stating, with file and line for each claim, what each of them does to a skill folder with no `SKILL.md`, and the decision taken.

Reading at planning time, which the executor must re-check and correct if the files say otherwise: `_is_valid_skill_dir` accepts a folder with no manifest only when it has a top-level file ending `.ts`, `.js`, `.py` or `.json` (it does not look inside subfolders), so a folder whose files are all under `scripts/` and `data/` is not listed by `list_available_skills` and is not installed by `superclaude install`; `sync-dev` copies a skill folder only when it holds `SKILL.md` or `skill.md`; `verify-sync` fails with its "MISSING" line for a source skill folder that `sync-dev` skipped (the folder has no copy in the gitignored dev mirror); `lint-architecture` Check 2 requires a command file `src/superclaude/commands/<name>.md` for every `sc-*-protocol` folder, while Checks 8 and 9 loop over `sc-*-protocol/SKILL.md` files that exist and so never see a folder with none; in CI `verify-sync` runs before `lint-architecture`, only the last step of that job has an `if:`, and ruff runs as its own earlier step; and `.gitignore` line 13 (`lib/`) makes git ignore `scripts/lib/`, so `scripts/lib/clickup_api.py` would silently stay out of any commit.

Decision to implement and record: keep every C-0 file below `scripts/` or `data/` so the installer does not install the folder; add one negation line under the `lib/` line of `.gitignore` that re-includes only skill script libraries, `!src/superclaude/skills/*/scripts/lib/`; edit nothing else (no `Makefile`, no `SKILL.md`, no command file, no workflow file). If the re-read shows the installer would install the folder, say so in the file and apply the section 18 rule instead: keep the pull request open and unmerged and state in the result that C-0 must merge together with C-1. In both cases state in the file that `verify-sync` and `lint-architecture` Check 2 are expected to fail on this folder until C-1 adds `SKILL.md` and the command, that in CI `verify-sync` fails first and `lint-architecture` is then skipped, that this increment does not change those gates, and that the pull request is therefore not to be merged alone; Task 9 runs the gates and records what they really print.

Acceptance criteria:
- `./artifacts/t1-installer-copy-step.md` exists and, for `_is_valid_skill_dir`, `list_available_skills`, `install_skill_command`, `sync-dev`, `verify-sync`, `lint-architecture` Check 2 (and the globs of Checks 8 and 9), the CI step order and the `.gitignore` `lib/` line, gives a file and line range and one sentence on the effect on a folder with no `SKILL.md`; it states whether the folder is installed and which rule of section 18 was followed.
- `.gitignore` gains exactly the one negation line and nothing else; `git check-ignore -v src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` prints nothing once that file exists (Task 4), and `git check-ignore -v` still ignores a `lib/` folder elsewhere (for example `tests/skills/iteration_clickup/lib/x.py`).
- No `Makefile`, `SKILL.md`, command file or workflow file is edited by this task.

AC ids (in source order):
T1.AC1: `./artifacts/t1-installer-copy-step.md` exists and, for `_is_valid_skill_dir`, `list_available_skills`, `install_skill_command`, `sync-dev`, `verify-sync`, `lint-architecture` Check 2 (and the globs of Checks 8 and 9), the CI step order and the `.gitignore` `lib/` line, gives a file and line range and one sentence on the effect on a folder with no `SKILL.md`; it states whether the folder is installed and which rule of section 18 was followed.
T1.AC2: `.gitignore` gains exactly the one negation line and nothing else; `git check-ignore -v src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` prints nothing once that file exists (Task 4), and `git check-ignore -v` still ignores a `lib/` folder elsewhere (for example `tests/skills/iteration_clickup/lib/x.py`).
T1.AC3: No `Makefile`, `SKILL.md`, command file or workflow file is edited by this task.
Global constraints: - The design that governs is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`, sections 14 (scripts and library), 16 (tests), 18 (build increments, "C-0 read half" row and "Shipping C-0") and 19 (unverified facts); the file-table row for `data/api-surface.json` (line 273) is also binding. It is called "the design" below. Section numbers in this plan are the design's.
- Build only the read half of C-0. Do not build the write half: no `--scratch-list`, no scratch task, no delete, no `probe --cleanup`, no probe journal or probe run folder, no `probe-results.md`, no `probe-delete` line, no `lib/approvals.py`, no `test_no_delete_no_time.py`, no write part of `test_live_smoke.py`. Do not build C-1, C-2, C-3 or C-4: no command file, no `SKILL.md`, no `refs/`, no `templates/`, no other `lib/` module, no registration edit (`HOW-WE-WORK.md`, `WORKER-CONTRACT.md`, `CHANGELOG.md`, user guide, developer guide).
- No `DELETE` anywhere: the HTTP method `DELETE` is not in `METHODS`, there is no `delete_task` method and no `DELETE` row in `data/api-surface.json`. The write half adds all three.
- No live ClickUp call and no live GitHub call or write of any kind while building. Every test runs on a fake transport and a fake `gh` runner, with scrubbed fixtures whose ids are made up. The live read probe is a documented verb tested only on fixtures; it is not run.
- The ClickUp token variable (`CLICKUP_API_TOKEN`) is exported in the shell that runs this plan. So every command this plan runs (`uv run pytest`, `uv run ... iterclick.py`, `make lint`, `make test`, `make sync-dev`, `make verify-sync`) is run under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, and `tests/skills/iteration_clickup/conftest.py` also clears the three variables for every test except the one live smoke test (Task 2, Task 8). A command run without that prefix is a breach of the no-live-call limit.
- The token variable is never printed, written to a file, put in a prompt or put in a fixture. Its name is written in no file of the skill folder except `scripts/lib/clickup_api.py`. Tests may set it on the process environment with a made-up sentinel value only.
- The skill folder is `src/superclaude/skills/sc-iteration-clickup-protocol/`. Every file of this increment sits under its `scripts/` or `data/` subfolder: nothing at the top level of the folder (no `SKILL.md`, no `__init__.py`, no `.py`, `.json`, `.js` or `.ts` file), because the installer's own test of a skill folder looks at top-level files (Task 1). Tests sit under `tests/skills/iteration_clickup/`.
- Scripts import only the Python standard library and the skill's own `scripts/lib/`. Run Python only through `uv run` (for example `uv run pytest tests/skills/iteration_clickup -v`), never `python -m`, `pip` or a bare `python`.
- Every scan of the skill folder or of `scripts/` that a test makes skips `__pycache__` folders and `*.pyc` files.
- Accepted CI failures: the skill folder has no `SKILL.md` and no command, so `make verify-sync` and `lint-architecture` Check 2 are expected to fail on it until C-1 (Task 1, Task 9). Do not edit the `Makefile`, add a `SKILL.md` or add a command to make them pass. The later pull request step is told this in its own prompt and in the pull request body.
- No typing of a branch name into any file, skill or test. Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` or its test.
- Notes carried from `.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, as notes and never as blocking work for this increment (all three concern the write half): the owner's statement that the scratch list is private is made once and not re-checked at cleanup; the sentence the owner approves says "only you" while the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. Task 9 copies them into the result file.
- Plain English and no em dashes or en dashes in any file written. Never use a general-purpose agent to edit files.
Start sha: a823b439285b22e8f0c548688cfcfebc9a4ce9a4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t1-installer-copy-step.md b/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t1-installer-copy-step.md
new file mode 100644
index 000000000..e9e79671f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t1-installer-copy-step.md
@@ -0,0 +1,34 @@
+# T1: what the installer and the repository gates do to a skill folder with no SKILL.md
+
+Read on 2026-12-12 from the files on disk, in this checkout (line numbers are of these files today). The folder in question is `src/superclaude/skills/sc-iteration-clickup-protocol/`, which in increment C-0 holds only `scripts/` and `data/` (nothing at its top level).
+
+## The installer
+
+| Piece | File and lines | Effect on a folder with no `SKILL.md` and no top-level content file |
+|---|---|---|
+| `_is_valid_skill_dir` | `src/superclaude/cli/install_skill.py:99-112` | Accepts a folder with `SKILL.md`, `skill.md` or `implementation.md` (lines 104-106); otherwise only when a top-level file ends `.ts`, `.js`, `.py` or `.json` (lines 109-111, `iterdir()` is not recursive). A folder with only `scripts/` and `data/` returns False. |
+| `list_available_skills` | `src/superclaude/cli/install_skill.py:115-150` | Skips every folder for which `_is_valid_skill_dir` is False (lines 140-141), so the folder is not listed. |
+| `install_skill_command` | `src/superclaude/cli/install_skill.py:12-55`, via `_get_skill_source` lines 58-96 | `_get_skill_source` returns None for an invalid folder (lines 92-96), so the call answers `Skill '<name>' not found` (lines 29-30). Nothing is copied. |
+| `install_all_skills` | `src/superclaude/cli/install_skills.py:62-150` | Takes its names from `list_available_skills()` (line 78), so the folder is never copied by `superclaude install`. |
+| `list_installed_skills` | `src/superclaude/cli/install_skills.py:153-173` | Counts only folders with `SKILL.md` or `skill.md` (lines 169-171). |
+
+Finding: with every C-0 file under `scripts/` or `data/` and nothing at the folder's top level, the installer does not install the folder. If a top-level `.py`, `.json`, `.js` or `.ts` file (or a `SKILL.md`) were added, `list_available_skills` would list it and `superclaude install` would copy it. This increment adds none.
+
+## The repository gates
+
+| Piece | File and lines | Effect on this folder |
+|---|---|---|
+| `make sync-dev` | `Makefile:110-120` (the `SKILL.md` test is line 116) | Copies a skill folder into the gitignored `.claude/skills/` only when it holds `SKILL.md` or `skill.md`; this folder is skipped. |
+| `make verify-sync` | `Makefile:176-203` (MISSING line 185) | Loops over every `src/superclaude/skills/*/`; a folder with no `.claude/skills/<name>` prints `MISSING in .claude/skills/: <name>` and sets drift. Because `sync-dev` skipped it, `verify-sync` fails on this folder. |
+| `make lint-architecture` Check 2 | `Makefile:422-432` (error line 427) | For every `src/superclaude/skills/sc-*-protocol/` the command file `src/superclaude/commands/<name>.md` must exist; `sc-iteration-clickup-protocol` has none until C-1, so Check 2 fails. |
+| Checks 8 and 9 | `Makefile:466-476` and `Makefile:478-485` | Loop over the glob `sc-*-protocol/SKILL.md`, so a folder with no `SKILL.md` is never visited; they do not complain. |
+| CI step order | `.github/workflows/test.yml:100-106` (ruff check and format), `:125-127` (sync-dev), `:129-131` (verify-sync), `:133-135` (lint-architecture), `:137-142` (last step, the only one with `if:`) | Ruff runs as its own step before `sync-dev`. `verify-sync` fails first; the next step `lint-architecture` has no `if:`, so it is skipped after that failure. |
+| `make lint` | `Makefile:48-50` | Runs `lint-architecture` before ruff, so ruff never runs when Check 2 fails; Task 9 runs ruff on its own. |
+| `.gitignore` | `.gitignore:13` (`lib/`) | Makes git ignore any folder named `lib`, including `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/`, so `clickup_api.py` would silently stay out of any commit. |
+
+## Decision taken
+
+- Keep every C-0 file below `scripts/` or `data/`, with nothing at the folder's top level: the installer then does not install the folder (section 18 "Shipping C-0": the rule of merging C-0 with C-1 applies only when the folder would be installed, so the folder-not-installed branch holds).
+- Add one negation line under `lib/` in `.gitignore`: `!src/superclaude/skills/*/scripts/lib/` (now `.gitignore:14`). Checked: `git check-ignore -v src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` prints nothing, and `git check-ignore -v tests/skills/iteration_clickup/lib/x.py` still prints `.gitignore:13:lib/`.
+- Edit nothing else: no `Makefile`, no `SKILL.md`, no command file, no workflow file.
+- `verify-sync` (MISSING in `.claude/skills/`) and `lint-architecture` Check 2 (no command file) are expected to fail on this folder until C-1 adds `SKILL.md` and the command. In CI `verify-sync` fails first and `lint-architecture` is then skipped. This increment does not change those gates. So the pull request is not to be merged alone: C-0 merges together with C-1, or a maintainer relaxes those two checks. Task 9 runs the gates and records what they print.
diff --git a/.gitignore b/.gitignore
index 5f56fdc31..e3e13a57a 100644
--- a/.gitignore
+++ b/.gitignore
@@ -11,6 +11,7 @@ downloads/
 eggs/
 .eggs/
 lib/
+!src/superclaude/skills/*/scripts/lib/
 lib64/
 parts/
 sdist/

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
