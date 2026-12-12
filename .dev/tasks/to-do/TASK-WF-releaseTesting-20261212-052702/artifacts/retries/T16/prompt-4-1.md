ce357d716bf5c697fb126e47878bbac2af417325
Review one task for spec compliance.

Task brief: ## Task 16: Write SKILL.md and refs/promote.md

Depends on: Task 6, Task 9, Task 12, Task 15

Covers D1, D2, D3.6, D3.7, D7 and the Waves of the design. Create `SKILL.md` (at most 110 lines, frontmatter `name`, `description`, `allowed-tools`; files table; waves 0 to 4 of section 2 with the one question before filing, Wave 0 reading the identity file with `git config -f .github/branch-roles.conf --get roles.<role>` and stopping `E-NO-ROLE`, and passing the three role values to every script; repo and GitHub call rules; the return contract using the result template; error codes `E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ`; Will and Will Not) and `refs/promote.md` (at most 45 lines: the six refusals, the run steps, how to drop a candidate with its four commands, flow-back, and where a fix's changelog line goes). Name `~/.claude/skills/sc-release-testing-protocol/` first and the project `.claude/` copy second; no `src/superclaude/` path; no branch name. Create `tests/skills/test_release_testing_protocol.py` by adapting the structure tests of `tests/skills/test_closeout_protocol.py`: frontmatter, no `model:`, `-protocol` name, line caps, no `src/superclaude/` path, every script path named exists, every row id named exists in the catalogue.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes.
- SKILL.md is at most 110 lines and `refs/promote.md` at most 45 (asserted).
- A text test shows only SKILL.md reads the identity file and no script does.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: ce357d716bf5c697fb126e47878bbac2af417325
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
new file mode 100644
index 000000000..104a798d9
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -0,0 +1,104 @@
+---
+name: sc-release-testing-protocol
+description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release."
+allowed-tools: Read, Write, Edit, Bash, Skill
+---
+
+# /sc:release-testing protocol
+
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
+
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0.
+
+## Files of this skill
+
+| Path (skill-relative) | Loaded or used |
+|---|---|
+| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run reactions, the drop commands, flow-back, where a fix's changelog line goes |
+| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the rerun rule, the fix loop and its cap, waivers, the record, `check` |
+| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1); wave 1 uses its row ids for the assignee table |
+| `templates/parent-body.md` | template of the candidate parent issue body; never filled by hand |
+| `templates/test-body.md` | template of the body of one test issue; never filled by hand |
+| `templates/record.md` | template of the Release Candidate Record; never filled by hand |
+| `templates/result.md` | wave 4: the fixed shape of the result block |
+| `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
+| `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
+| `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
+
+## Repository and GitHub call rules
+
+- `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
+- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand.
+- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
+- Read-only, in the words of the script headers: propose is read-only; check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
+- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo, run a `human` row, or show or post a secret.
+- Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.
+
+## Waves
+
+- **Wave 0, intake.** Run `git config -f .github/branch-roles.conf --get roles.<role>` for `development`, `staging` and `release`, then `gh auth status`, `command -v jq` and `git remote get-url origin`. A missing file or role key is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. A STOP does nothing else and ends with the result block, `status: stopped`. Only this wave runs the identity-file line; every script command below takes the three values as `ROLES`.
+- **Wave 1, promote.** Load `refs/promote.md`. `C` is the owner's `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`.
+   - (a) `scripts/file-tests.sh propose --commit <C> [--team <file>] ROLES`
+   - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`.
+   - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
+   - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
+- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the full sha of the staging head the row ran on), and list the open `human` rows in the result block.
+- **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes), never a fourth pass.
+- **Wave 4, record.** `scripts/record.sh build ROLES`. After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below.
+
+## Reactions to a script line
+
+Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.
+
+| On the line | Do |
+|---|---|
+| `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner: rerun without `--commit` to resume that parent, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
+| `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
+| `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`) |
+| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins; write one line per row id of `templates/catalogue.md` |
+| `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
+| `NEXT open_pr` | Run the `cd` line and the `/sc:pr-submit` line that follow it, then run (d) again |
+| `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand), then run the same command again |
+| `PROMOTED` | Go to Wave 2 |
+| `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
+| `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`) |
+| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first; ask once whether to file one follow-up issue for the Medium findings; then ask the owner for go or no-go in chat |
+| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` with the full sha that ends that line (on `already_final record`, its `commit=` value) |
+| `RECORD ok` | `record_check` is that line; `next` is `/sc:release X.Y.Z` with its `version=` value |
+| `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |
+
+## Return contract
+
+Print the block of `templates/result.md` last, also after a stop; every key stays, none is added, and `next` is the last. `status` is `complete` when a record was posted and `check` ran, `partial` when the run waits on a person (approval, open `human` rows, the owner's answer, `ESCALATE`), `stopped` when a STOP code or a refusal ended it (the code or token goes in `stop`, else `none`). `record_check` is the line of `record.sh check` (`RECORD ok` or `RECORD refuse`) or `not_run`. `next` is `/sc:release X.Y.Z` only after a line `RECORD ok`, otherwise `none`.
+
+## Error handling
+
+| Scenario | Behavior |
+|---|---|
+| Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing else is done |
+| `gh auth status` fails | STOP `E-GH-AUTH`; make no other `gh` call |
+| `jq` missing | STOP `E-NO-JQ` |
+| A `REFUSE <token>` line | Not a STOP code: end the wave as the table above says; do nothing by hand |
+| Generic tokens | `gh_failed`, `no_origin`, `git_old` |
+| Tokens of the rows and the record | `candidate_open`, `no_assignees`, `assignee_refused`, `no_parent`, `no_steps`, `bad_catalogue`, `too_many_rows`, `bad_form`, `safety_floor`, `stale_head`, `secret_found`, `scan_failed`, `pass_cap`, `no_row`, `not_pass`, `no_staging` |
+| Tokens of the promotion | `refs/promote.md` |
+| `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` |
+| `secret_found` | The scan is best effort, not proof. Never copy an environment value or a token into an evidence file; look at the file once before posting: a secret on a public issue cannot be taken back |
+
+## Will Do
+
+- Resolve `<R>` from `origin` only, and pass the three role values to every script.
+- Read GitHub before every write; rerun safely after an interruption.
+- Ask the owner who each issue is assigned to, once, and go or no-go once.
+- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
+- Print the result block last, also after a stop.
+
+## Will Not Do
+
+- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
+- Type a branch name, or use the identity file anywhere but Wave 0.
+- Run a `human` row, waive a `safety` row, or record a `PASS` over an open Blocking finding.
+- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
+- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
+- Start a fourth pass on one candidate, or write to the Coder repo.
+- Show or post a secret.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
new file mode 100644
index 000000000..d8022a181
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -0,0 +1,43 @@
+# Promotion: refusals, run reactions, dropping a candidate, flow-back
+
+Loaded in wave 1 of `SKILL.md`; `ROLES` is the three role values of Wave 0. To see which refusal applies to a commit, run `scripts/promote.sh check --commit <C> ROLES`: check changes no remote and no ref.
+
+## The six refusals of `check`
+
+In this order. Say the advice of the refusal line in plain words.
+
+| Token | Meaning |
+|---|---|
+| `no_staging` | the staging branch is not on `origin`: it is a prerequisite of this skill |
+| `not_on_development` | `X` is not a commit of the development branch of `origin` |
+| `already_on_staging` | `X` is already on the staging branch: there is nothing to promote |
+| `version_not_ready` | release prep is not ready on `X`: the line names the `/sc:release-prep` command to run |
+| `staging_differs` | putting `X` on staging would not give exactly the tree of `X` (staging holds changes development lacks): flow-back first |
+| `release_not_contained` | the release branch holds changes `X` lacks: merge it into development, then pick a newer commit |
+
+## Reactions of `run` and `merge`
+
+| On the line | Do |
+|---|---|
+| `REFUSE checks_not_green` | Stop; tell the owner the checks of the pull request are not green; run the same command again when they are |
+| `REFUSE pr_head_moved` | Stop; tell the owner a push moved a head; remove the cause the line names, then run the same command again |
+| `REFUSE tree_differs` | Do not release; the owner decides |
+
+The review of the frozen promotion pull request is row `R1` of `refs/run.md`: its findings go there, and fixes go as separate pull requests into the staging branch.
+
+## Dropping a candidate
+
+Only when the owner says so in chat; there is no flag. If fixes were merged into staging, do the flow-back below first. Four commands, in order:
+
+1. If the promotion pull request is open: `gh pr close <n> --repo <R> --comment "<why>"`.
+2. Delete the bookmark: `git push origin --delete promote-<sha7>`; if a temporary checkout of it is left (the `cd` line of `NEXT open_pr` names it), `git worktree remove <tmp-folder>`.
+3. Close the open sub-issues: list them with `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[] | select(.state == "open") | .number'`, then `gh issue close <n> --repo <R> --reason "not planned"` for each.
+4. Close the parent: `gh issue close <P> --repo <R> --reason "not planned"`.
+
+The next `check` decides what can run. After `tree_differs` the promotion pull request is already merged and these commands do not undo it: stop and tell the owner; the way out is a revert pull request into staging, which a person decides. After a release merge that was decided not to be tagged, command 1 is a no-op and the flow-back is the merge-back `release` already made.
+
+## Flow-back and a fix's changelog line
+
+- Go: `release` merges staging into the release branch and its merge-back brings every staging fix into development.
+- No-go with merged fixes: `check` refuses `staging_differs` until a person has merged a pull request from staging into development. Development's rules need an approving review the skill's login cannot give, so the owner's bypass by hand is the working path.
+- A fix pull request adds its changelog line under the candidate's `[X.Y.Z]` section, never under `## [Unreleased]`: `release` stops on entries there, after the whole test cycle.
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
new file mode 100644
index 000000000..77a00ccbd
--- /dev/null
+++ b/tests/skills/test_release_testing_protocol.py
@@ -0,0 +1,769 @@
+"""Tests for the text of the sc-release-testing-protocol skill (SKILL.md, refs/promote.md).
+
+The text states no fact about what a script prints, reads or writes, except three
+read-only claims worded as the script headers word them. Every script sentence is a
+command line, or "On <line form>: <action>", or a rule of the design. So the tests take
+every fact from the scripts and nothing is a hand-written phrase ledger:
+
+* each command line of the text is run through the real script (a fake ``gh`` that fails
+  every call, a scratch git repository): a wrong or missing flag is a usage exit (2),
+  which the script's own ``parse_flags`` and ``need_set`` decide;
+* the set of ``(script, subcommand)`` pairs of the text is the set of arms of the three
+  dispatchers;
+* every refusal token the text names is a token the scripts refuse with, and every token
+  the scripts refuse with is named in the text;
+* every line word the text keys a reaction by is a word a script prints, read from the
+  code lines of the scripts;
+* the style rules (no verb that describes a script, no stray number) are text checks.
+
+The scripts themselves are tested in ``test_release_testing_promote.py``,
+``test_release_testing_file_tests.py`` and ``test_release_testing_record.py``; the
+templates in ``test_release_testing_templates.py``.
+
+``refs/run.md`` is written by the next task. Until it exists it is named in the files
+table and is the one path allowed to be missing (``PENDING``); once it exists it is
+checked like any other file.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import (
+    BASH,
+    GIT,
+    JQ,
+    REPO_SLUG,
+    ScratchRepo,
+    random_roles,
+)
+
+TESTS_DIR = Path(__file__).resolve().parent
+REPO_ROOT = TESTS_DIR.parents[1]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
+SKILL_MD = SKILL_DIR / "SKILL.md"
+PROMOTE_MD = SKILL_DIR / "refs" / "promote.md"
+RUN_MD = SKILL_DIR / "refs" / "run.md"
+CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
+RESULT_TEMPLATE = SKILL_DIR / "templates" / "result.md"
+SCRIPTS_DIR = SKILL_DIR / "scripts"
+SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
+
+PENDING = {"refs/run.md"}
+STOP_CODES = {"E-NO-ROLE", "E-GH-AUTH", "E-NO-JQ"}
+SKILL_CAP = 110
+PROMOTE_CAP = 45
+RUN_CAP = 90
+# The one place a script may name a src/superclaude path: the version file of the
+# repository under test, which promote.sh reads at the commit it checks.
+ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
+EM_DASH = chr(0x2014)
+EN_DASH = chr(0x2013)
+
+# The three read-only claims the text may make about a script, each worded as the
+# header of that script words it (the test below finds the phrase in the header).
+READ_ONLY = {
+    "file-tests.sh": "propose is read-only",
+    "promote.sh": "check changes no remote and no ref",
+    "record.sh": "writes NOTHING on GitHub (reads only; it fetches origin into this checkout)",
+}
+# The verbs that would describe what a script does in the third person.
+BANNED_VERBS = re.compile(
+    r"\b(?:prints|printed|printing|writes|reads|outputs|emits)\b", re.I
+)
+# Backticked all-capital words that are not lines of a script: grades, statuses, the
+# words of a result file and of a waiver comment, the role flags.
+NOT_OUTPUT = {
+    "PASS",
+    "FAIL",
+    "SKIP",
+    "WAIVE",
+    "WAIVED",
+    "MISSING",
+    "FINDING",
+    "RESULT",
+    "ROLES",
+}
+# What a command line of the text may hold between angle brackets.
+PLACEHOLDERS = {
+    "<C>",
+    "<X>",
+    "<P>",
+    "<n>",
+    "<file>",
+    "<id>",
+    "<sha>",
+    "<url>",
+    "<staging>",
+    "<R>",
+    "<40-hex>",
+}
+COMMAND = re.compile(r"scripts/(promote|file-tests|record)\.sh (\w+)")
+
+
+# ---------------------------------------------------------------------------
+# Reading the skill folder and the scripts
+# ---------------------------------------------------------------------------
+
+
+def skill_files() -> list[Path]:
+    return sorted(
+        p
+        for p in SKILL_DIR.rglob("*")
+        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
+    )
+
+
+def rel(path: Path) -> str:
+    return str(path.relative_to(SKILL_DIR))
+
+
+def read(path: Path) -> str:
+    return path.read_text(encoding="utf-8")
+
+
+def text_files() -> list[Path]:
+    """The Markdown files that carry the skill's instructions."""
+    return [p for p in (SKILL_MD, PROMOTE_MD, RUN_MD) if p.is_file()]
+
+
+def without_fences(text: str) -> str:
+    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
+
+
+def spans(text: str) -> list[str]:
+    """Every backtick span of the text."""
+    return re.findall(r"`([^`\n]+)`", text)
+
+
+def frontmatter(text: str) -> dict[str, str]:
+    assert text.startswith("---\n")
+    head = text[4:].split("\n---\n", 1)[0]
+    pairs = (line.partition(":") for line in head.splitlines())
+    return {key.strip(): value.strip() for key, _, value in pairs}
+
+
+def table_rows(text: str, heading: str) -> list[list[str]]:
+    """The cells of each row of the first table under ``## heading`` (header rows out)."""
+    start = text.index(f"## {heading}")
+    end = text.find("\n## ", start + 1)
+    block = text[start : end if end != -1 else len(text)]
+    rows = [ln for ln in block.splitlines() if ln.startswith("|")][2:]
+    return [[c.strip() for c in ln.strip("|").split("|")] for ln in rows]
+
+
+def catalogue_ids() -> set[str]:
+    return set(re.findall(r"^\| ([A-Z][0-9A-Za-z]*) \|", read(CATALOGUE), re.M))
+
+
+def header_text(script: str) -> str:
+    """The comment block at the top of a script, as one line of single spaces."""
+    words = []
+    for line in read(SCRIPTS_DIR / script).splitlines():
+        if line.startswith("set -u"):
+            break
+        if line.startswith("#") and not line.startswith("#!"):
+            words.append(line.lstrip("#").strip())
+    return " ".join(" ".join(words).split())
+
+
+def code_lines(script: str) -> list[str]:
+    """The lines of a script that are not comments."""
+    return [
+        ln
+        for ln in read(SCRIPTS_DIR / script).splitlines()
+        if ln.strip() and not ln.lstrip().startswith("#")
+    ]
+
+
+def refusal_tokens() -> dict[str, set[str]]:
+    """Every token each script refuses with: ``refuse <token>`` and ``printf 'REFUSE <token>``."""
+    pattern = re.compile(
+        r"\brefuse ([a-z]+(?:_[a-z]+)+)\b|printf 'REFUSE ([a-z]+(?:_[a-z]+)+)"
+    )
+    found = {}
+    for name in SCRIPTS:
+        tokens = set()
+        for line in code_lines(name):
+            for m in pattern.finditer(line):
+                tokens.add(m.group(1) or m.group(2))
+        found[name] = tokens
+    return found
+
+
+def all_refusal_tokens() -> set[str]:
+    return set().union(*refusal_tokens().values())
+
+
+def check_why_tokens() -> list[str]:
+    """The ``why=`` values of ``record.sh check``, read from its header."""
+    found = re.search(r"RECORD refuse why=<([a-z_|]+)>", header_text("record.sh"))
+    assert found
+    return found.group(1).split("|")
+
+
+def dispatcher_arms() -> set[tuple[str, str]]:
+    arms = set()
+    for name in SCRIPTS:
+        text = read(SCRIPTS_DIR / name)
+        body = text[text.index("\ndispatch() {") :]
+        for sub in re.findall(r"^\s+([a-z]+)\) cmd_\1 ", body, re.M):
+            arms.add((name.removesuffix(".sh"), sub))
+    return arms
+
+
+def commands_of_text() -> list[tuple[str, str, str]]:
+    """``(file, script, span)`` for every command line of the text.
+
+    A command line is a backtick span that starts ``scripts/<script>.sh <sub>``. Every
+    mention of that form in the text must be the start of such a span, so a command
+    line cannot hide inside a sentence.
+    """
+    found = []
+    for path in text_files():
+        text = read(path)
+        loose = [m.start() for m in COMMAND.finditer(text)]
+        starts = [
+            m.start(1)
+            for m in re.finditer(
+                r"`(scripts/(?:promote|file-tests|record)\.sh \w+[^`\n]*)`", text
+            )
+        ]
+        assert loose == starts, rel(path)
+        for span in spans(text):
+            if COMMAND.match(span):
+                found.append((rel(path), COMMAND.match(span).group(1), span))
+    return found
+
+
+# ---------------------------------------------------------------------------
+# Structure
+# ---------------------------------------------------------------------------
+
+
+def test_frontmatter_has_name_description_and_tools_and_no_model() -> None:
+    text = read(SKILL_MD)
+    front = frontmatter(text)
+    assert front["name"] == "sc-release-testing-protocol"
+    assert front["name"].endswith("-protocol")
+    assert front["description"].strip('"')
+    assert front["allowed-tools"]
+    assert "model" not in front
+    assert not re.search(r"^model:", text, re.M)
+    for heading in ("## Will Do", "## Will Not Do", "## Error handling", "## Waves"):
+        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
+
+
+def test_line_caps_are_asserted() -> None:
+    assert len(read(SKILL_MD).splitlines()) <= SKILL_CAP
+    assert len(read(PROMOTE_MD).splitlines()) <= PROMOTE_CAP
+    if RUN_MD.is_file():
+        assert len(read(RUN_MD).splitlines()) <= RUN_CAP
+
+
+def test_no_src_superclaude_path_in_any_file_of_the_skill() -> None:
+    for path in skill_files():
+        text = read(path)
+        if path.parent.name == "scripts":
+            text = text.replace(ALLOWED_SRC_PATH, "")
+        assert "src/superclaude" not in text, rel(path)
+
+
+def test_installed_path_is_named_before_the_project_copy() -> None:
+    text = read(SKILL_MD)
+    installed = text.index("~/.claude/skills/sc-release-testing-protocol/")
+    project = re.search(r"(?<!~/)\.claude/skills/sc-release-testing-protocol/", text)
+    assert project and installed < project.start()
+
+
+def test_files_table_names_every_file_and_every_named_path_exists() -> None:
+    rows = table_rows(read(SKILL_MD), "Files of this skill")
+    named = {re.sub(r"^`|`$", "", row[0]) for row in rows}
+    on_disk = {rel(p) for p in skill_files()} - {"SKILL.md"}
+    assert sorted(n for n in named if n not in on_disk) == sorted(PENDING - on_disk)
+    assert sorted(on_disk - named) == []
+    assert PENDING <= named
+
+
+def test_every_path_named_in_running_text_is_a_file_of_the_skill() -> None:
+    on_disk = {rel(p) for p in skill_files()} | PENDING
+    for path in text_files():
+        running = set(
+            re.findall(r"(?:refs|templates|scripts)/[A-Za-z0-9_.-]+\.\w+", read(path))
+        )
+        assert sorted(running - on_disk) == [], rel(path)
+
+
+def expand_ids(cell: str) -> set[str]:
+    """``G01 to G18, C1, U1 to U3`` as the set of ids it lists."""
+    ids = set()
+    for part in re.split(r",\s*", cell):
+        m = re.fullmatch(r"([A-Z])(\d+) to \1(\d+)", part.strip())
+        if m:
+            width = len(m.group(2))
+            letter = m.group(1)
+            ids |= {
+                f"{letter}{n:0{width}d}"
+                for n in range(int(m.group(2)), int(m.group(3)) + 1)
+            }
+        else:
+            ids.add(part.strip())
+    return ids
+
+
+def test_every_row_id_named_exists_in_the_catalogue() -> None:
+    ids = catalogue_ids()
+    assert {"G01", "C1", "R1", "A6"} <= ids
+    pattern = re.compile(r"\b(?:G\d{2}C?|[CBUAPR]\d)\b")
+    named = set()
+    for path in text_files():
+        named |= set(pattern.findall(read(path)))
+    assert named, "the skill text names no row id"
+    assert sorted(named - ids) == []
+    # The files table lists the rows of the catalogue completely.
+    row = next(
+        r
+        for r in table_rows(read(SKILL_MD), "Files of this skill")
+        if "catalogue" in r[0]
+    )
+    listed = re.search(r"\(ids ([^)]*)\)", row[1])
+    assert listed
+    assert expand_ids(listed.group(1)) == ids
+
+
+def test_no_file_of_the_skill_types_a_branch_name() -> None:
+    # The names are joined from parts so that this file types none of them either.
+    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
+    for path in skill_files():
+        assert re.findall(rf"\b(?:{names})\b", read(path)) == [], rel(path)
+
+
+def test_no_dash_characters_and_no_bypass_flag_in_the_text_or_this_test() -> None:
+    flags = ["--" + word for word in ("admin", "squash", "rebase", "auto")]
+    flags.append("--delete" + "-branch")
+    for path in [*text_files(), Path(__file__)]:
+        text = read(path)
+        assert EM_DASH not in text and EN_DASH not in text, path.name
+        for flag in flags:
+            assert not re.search(rf"{re.escape(flag)}(?![\w-])", text), (
+                path.name,
+                flag,
+            )
+
+
+def test_stop_codes_are_exactly_the_three_of_wave_0() -> None:
+    text = read(SKILL_MD)
+    assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", text)) == STOP_CODES
+    for path in text_files():
+        assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", read(path))) <= STOP_CODES
+
+
+def test_the_result_block_is_the_template_and_its_last_key_is_next() -> None:
+    text = read(SKILL_MD)
+    assert "`templates/result.md`" in text
+    assert "`next` is the last" in text
+    keys = re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M)
+    assert keys[-1] == "next"
+    # The keys the text names are keys of the template.
+    for key in ("status", "record_check", "next", "stop"):
+        assert key in keys
+        assert f"`{key}`" in text
+    assert "/sc:release X.Y.Z" in text and "`RECORD ok`" in text
+
+
+# ---------------------------------------------------------------------------
+# The identity file is read in Wave 0 of SKILL.md only
+# ---------------------------------------------------------------------------
+
+
+def test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does() -> None:
+    text = read(SKILL_MD)
+    line = "git config -f .github/branch-roles.conf --get roles.<role>"
+    assert text.count(line) == 1
+    assert text.count("branch-roles") == 1 and text.count("git config") == 1
+    wave0 = text[text.index("**Wave 0") : text.index("**Wave 1")]
+    assert line in wave0
+    for role in ("development", "staging", "release"):
+        assert f"`{role}`" in wave0
+        assert f"--{role} <role value>" in text
+    assert "`E-NO-ROLE`" in wave0
+    for path in skill_files():
+        if path == SKILL_MD:
+            continue
+        body = read(path)
+        assert "branch-roles" not in body, rel(path)
+        assert "git config" not in body, rel(path)
+
+
+# ---------------------------------------------------------------------------
+# The command lines of the text are run through the real scripts
+# ---------------------------------------------------------------------------
+
+
+needs_tools = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the scripts",
+)
+
+
+def command_forms(span: str) -> tuple[str, str, list[str], list[str]]:
+    """``(script, sub, minimal, expanded)``: the words after the subcommand.
+
+    ``[...]`` groups are removed in the minimal form and kept in the expanded one;
+    ``A|B`` takes the first alternative; ``ROLES`` stays a word for the caller.
+    """
+    m = re.match(r"scripts/(promote|file-tests|record)\.sh (\w+)\s*(.*)$", span)
+    assert m, span
+    rest = m.group(3)
+    minimal = re.sub(r"\[[^\]]*\]", " ", rest).split()
+    expanded = rest.replace("[", " ").replace("]", " ").split()
+    return m.group(1), m.group(2), minimal, expanded
+
+
+def placeholder_values(repo: ScratchRepo, tmp_path: Path) -> dict[str, str]:
+    fixture = tmp_path / "fixture.txt"
+    fixture.write_text("RESULT G01 " + repo.x + " PASS\n", encoding="utf-8")
+    return {
+        "<C>": repo.x,
+        "<X>": repo.x,
+        "<sha>": repo.x,
+        "<40-hex>": repo.x,
+        "<P>": "7",
+        "<n>": "7",
+        "<file>": str(fixture),
+        "<id>": "G01",
+        "<url>": f"https://github.com/{REPO_SLUG}/issues/7",
+        "<staging>": repo.roles.staging,
+        "<R>": REPO_SLUG,
+    }
+
+
+def concrete(words: list[str], repo: ScratchRepo, values: dict[str, str]) -> list[str]:
+    args: list[str] = []
+    for word in words:
+        if word == "ROLES":
+            args += repo.roles.args()
+            continue
+        if "|" in word and "<" not in word:
+            word = word.split("|")[0]
+        for ph in re.findall(r"<[^>]*>", word):
+            assert ph in PLACEHOLDERS, f"placeholder {ph} is not in the allowed list"
+            word = word.replace(ph, values[ph])
+        args.append(word)
+    return args
+
+
+def test_the_text_has_command_lines_and_uses_only_the_allowed_placeholders() -> None:
+    commands = commands_of_text()
+    assert len(commands) >= 10
+    for name, _, span in commands:
+        for ph in re.findall(r"<[^>]*>", span):
+            assert ph in PLACEHOLDERS, (name, span, ph)
+        _, sub, minimal, _ = command_forms(span)
+        if span.startswith("scripts/record.sh check"):
+            assert "--staging" in span and "--development" not in span
+        else:
+            assert "ROLES" in minimal, span
+
+
+@needs_tools
+def test_every_command_line_of_the_text_is_accepted_by_its_script(
+    tmp_path: Path,
+) -> None:
+    """The script's own ``parse_flags`` and ``need_set`` are the oracle: a flag the
+    script does not take, or one it needs and the line lacks, is a usage exit (2)."""
+    repo = ScratchRepo(tmp_path, random_roles())
+    repo.gh.fail_all()
+    values = placeholder_values(repo, tmp_path)
+    failures = []
+    ran = 0
+    for name, _, span in commands_of_text():
+        script, sub, minimal, expanded = command_forms(span)
+        for words in (minimal, expanded):
+            args = concrete(words, repo, values)
+            result = repo.run(SCRIPTS_DIR / f"{script}.sh", sub, *args)
+            ran += 1
+            if result.code == 2:
+                failures.append(f"{name}: {span} -> {args}\n{result.stderr}")
+    assert ran >= 20
+    assert failures == [], "\n".join(failures)
+
+
+@needs_tools
+def test_the_oracle_does_reject_a_missing_flag_and_an_unknown_flag(
+    tmp_path: Path,
+) -> None:
+    repo = ScratchRepo(tmp_path, random_roles())
+    repo.gh.fail_all()
+    rows = repo.run(
+        SCRIPTS_DIR / "file-tests.sh", "rows", "--commit", repo.x, *repo.roles.args()
+    )
+    assert rows.code == 2 and "--parent" in rows.stderr
+    unknown = repo.run(
+        SCRIPTS_DIR / "promote.sh",
+        "check",
+        "--commit",
+        repo.x,
+        "--parent",
+        "7",
+        *repo.roles.args(),
+    )
+    assert unknown.code == 2
+
+
+def test_the_subcommands_the_text_names_are_the_arms_of_the_three_dispatchers() -> None:
+    named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
+    arms = dispatcher_arms()
+    assert len(arms) == 10
+    assert named == arms
+
+
+# ---------------------------------------------------------------------------
+# Tokens: read from the code of the scripts
+# ---------------------------------------------------------------------------
+
+
+def test_every_refusal_token_the_text_names_is_one_the_scripts_refuse_with() -> None:
+    known = all_refusal_tokens() | set(check_why_tokens())
+    result_keys = set(re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M))
+    # `not_run` is a value of the `record_check` key of the result block, not a refusal.
+    allowed = known | result_keys | {"not_run"}
+    for path in text_files():
+        for span in spans(read(path)):
+            if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", span):
+                assert span in allowed, (rel(path), span)
+
+
+def test_every_refusal_token_of_the_scripts_is_named_in_the_text() -> None:
+    exact = set()
+    words = set()
+    for path in text_files():
+        for span in spans(read(path)):
+            exact.add(span)
+            words |= set(re.findall(r"[a-z]+(?:_[a-z]+)+", span))
+    why = set(check_why_tokens())
+    tokens = all_refusal_tokens()
+    assert why == {"none", "head_moved", "not_go", "unreadable"}
+    assert not tokens & why
+    assert sorted(tokens - words) == []
+    assert why <= exact
+    for name, own in refusal_tokens().items():
+        assert own, name
+
+
+def test_the_six_refusals_of_check_are_in_promote_md_in_the_header_order() -> None:
+    found = re.search(
+        r"Tokens\s*:\s*(.*?)\s*\(the six lines of check, in that order\)",
+        header_text("promote.sh"),
+    )
+    assert found
+    order = found.group(1).split()
+    assert len(order) == 6
+    rows = table_rows(read(PROMOTE_MD), "The six refusals of `check`")
+    assert [re.sub(r"`", "", r[0]) for r in rows] == order
+
+
+def test_every_version_not_ready_refusal_names_the_prep_command() -> None:
+    lines = [ln for ln in code_lines("promote.sh") if "refuse version_not_ready" in ln]
+    assert len(lines) >= 4
+    for line in lines:
+        assert "/sc:release-prep" in line, line
+    meaning = dict(
+        (re.sub(r"`", "", r[0]), r[1])
+        for r in table_rows(read(PROMOTE_MD), "The six refusals of `check`")
+    )
+    assert "/sc:release-prep" in meaning["version_not_ready"]
+
+
+def test_the_run_reactions_name_tokens_the_run_code_refuses_with() -> None:
+    run_code = "\n".join(code_lines("promote.sh"))
+    for token in ("checks_not_green", "pr_head_moved", "tree_differs"):
+        assert f"refuse {token}" in run_code
+    rows = table_rows(read(PROMOTE_MD), "Reactions of `run` and `merge`")
+    assert {r[0] for r in rows} == {
+        "`REFUSE checks_not_green`",
+        "`REFUSE pr_head_moved`",
+        "`REFUSE tree_differs`",
+    }
+    tree = next(r for r in rows if "tree_differs" in r[0])
+    assert "do not release; the owner decides" in tree[1].lower()
+    assert "do not release it; the owner decides" in "\n".join(code_lines("promote.sh"))
+
+
+# ---------------------------------------------------------------------------
+# Output-line words: read from the code of the scripts
+# ---------------------------------------------------------------------------
+
+
+def printed_in_code(*words: str) -> bool:
+    """True when a code line of a script starts a quoted string with these words."""
+    phrase = re.escape(" ".join(words))
+    pattern = re.compile(rf"""['"]{phrase}(?:[ '"\\]|$)""")
+    return any(pattern.search(line) for name in SCRIPTS for line in code_lines(name))
+
+
+def line_words(text: str) -> list[tuple[str, ...]]:
+    """The leading words of every backticked line of the text that is a script line."""
+    found = []
+    for span in spans(text):
+        words = span.split()
+        if not words or not re.fullmatch(r"[A-Z][A-Z_]{3,}", words[0]):
+            continue
+        if words[0] in NOT_OUTPUT:
+            continue
+        if words[0] == "REFUSE":
+            found.append(("REFUSE",))
+            if len(words) > 1 and re.fullmatch(r"[a-z]+(?:_[a-z]+)+", words[1]):
+                assert words[1] in all_refusal_tokens(), span
+            continue
+        if len(words) > 1 and re.fullmatch(r"[a-z_]+", words[1]):
+            found.append((words[0], words[1]))
+        else:
+            found.append((words[0],))
+    return found
+
+
+def test_every_line_word_the_text_keys_a_reaction_by_is_a_word_a_script_prints() -> (
+    None
+):
+    seen = set()
+    for path in text_files():
+        for words in line_words(read(path)):
+            seen.add(words)
+            assert printed_in_code(*words), (rel(path), words)
+    # The reactions of the two files that exist now are all there (the gate is not empty).
+    expected = {
+        ("ASSIGNEES", "confirmed"),
+        ("TEAM", "ok"),
+        ("TEAM", "missing"),
+        ("TEAM", "invalid"),
+        ("COLLAB",),
+        ("ASSIGN",),
+        ("NEXT", "open_pr"),
+        ("WAITING", "needs_approval"),
+        ("UNSET",),
+        ("PARENT",),
+        ("PROMOTED",),
+        ("ROWS",),
+        ("ESCALATE",),
+        ("VERDICT",),
+        ("POSTED", "record"),
+        ("RECORD", "ok"),
+        ("RECORD", "refuse"),
+        ("REFUSE",),
+    }
+    assert expected <= seen, sorted(expected - seen)
+
+
+def test_the_bare_lower_case_lines_are_in_the_code_of_the_scripts() -> None:
+    text = "\n".join(read(p) for p in text_files())
+    assert "`orphan`" in text and "`already_final record`" in text
+    assert printed_in_code("orphan")
+    assert printed_in_code("already_final", "record")
+
+
+def test_the_few_line_forms_the_text_spells_out_match_the_scripts() -> None:
+    tests_sh = "\n".join(code_lines("file-tests.sh"))
+    promote_sh = read(SCRIPTS_DIR / "promote.sh")
+    record_sh = "\n".join(code_lines("record.sh"))
+    # PARENT <P> X=<X> state=new|open, and the refusal that names P and X.
+    assert "printf 'PARENT %s X=%s state=open" in tests_sh
+    assert "printf 'PARENT %s X=%s state=new" in tests_sh
+    assert "printf 'REFUSE candidate_open P=%s X=%s" in tests_sh
+    # ROWS keeps the two counts the reaction names.
+    assert "printf 'ROWS filed=%s exists=%s orphan=%s unset=%s" in tests_sh
+    # The sha ends the POSTED record line; the other line names it commit=.
+    posted = next(ln for ln in record_sh.splitlines() if "printf 'POSTED record" in ln)
+    assert posted.rstrip().endswith('"$HEAD_SHA"')
+    already = next(
+        ln for ln in record_sh.splitlines() if "printf 'already_final record" in ln
+    )
+    assert " commit=%s" in already
+    # RECORD ok names version=, RECORD refuse names why=.
+    assert any(
+        "printf 'RECORD ok" in ln and "version=%s" in ln
+        for ln in record_sh.splitlines()
+    )
+    assert any("printf 'RECORD refuse why=" in ln for ln in record_sh.splitlines())
+    # NEXT open_pr is followed by the cd line and then the pr-submit line.
+    assert re.search(
+        r"printf 'NEXT open_pr\\n'\s*\n\s*printf 'cd %s\\n'[^\n]*\n\s*printf '/sc:pr-submit",
+        promote_sh,
+    )
+    # An ASSIGN line for the parent can say none, and a human row says none too.
+    assert "ASSIGN parent none" in tests_sh and "ASSIGN \\($r.id) none" in tests_sh
+    # The TEAM lines.
+    for word in ("ok", "missing", "invalid"):
+        assert f"printf 'TEAM {word} " in tests_sh
+
+
+def test_the_build_line_holds_the_two_numbers_of_the_text() -> None:
+    build = next(
+        ln for ln in code_lines("record.sh") if ln.startswith('"BUILD parent=')
+    )
+    found = re.search(r"passes=\\\(\.passes\) of (\d) fix_cycles=.* of (\d)\"", build)
+    assert found, build
+    passes, cycles = found.group(1), found.group(2)
+    text = read(SKILL_MD)
+    assert f"at most {cycles} fix cycles ({passes} passes)" in text
+    assert f"(at most {cycles} cycles)" in text
+
+
+# ---------------------------------------------------------------------------
+# The three read-only claims, and the style of the text
+# ---------------------------------------------------------------------------
+
+
+def test_the_read_only_claims_are_worded_as_the_script_headers_word_them() -> None:
+    text = " ".join(read(SKILL_MD).split())
+    for script, phrase in READ_ONLY.items():
+        assert phrase in header_text(script), (script, phrase)
+        assert phrase in text, (script, phrase)
+
+
+def test_no_third_person_verb_describes_a_script_outside_the_read_only_claims() -> None:
+    for path in text_files():
+        text = without_fences(read(path))
+        for phrase in READ_ONLY.values():
+            text = text.replace(phrase, "")
+        assert BANNED_VERBS.findall(text) == [], rel(path)
+
+
+def test_no_number_but_a_wave_number_or_a_cap_and_no_minutes_figure() -> None:
+    for path in text_files():
+        text = without_fences(read(path))
+        text = re.sub(r"<[^>]*>", "", text)  # <40-hex>, <sha7>
+        text = re.sub(r"\b[A-Z]\d{1,2}C?\b", "", text)  # row ids
+        assert re.findall(r"\d+", text) and all(
+            len(n) == 1 and n in "01234" for n in re.findall(r"\d+", text)
+        ), (rel(path), sorted(set(re.findall(r"\d+", text))))
+        assert "minute" not in text.lower(), rel(path)
+
+
+def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
+    seen = 0
+    for path in text_files():
+        for cmd in (s for s in spans(read(path)) if s.startswith("gh ")):
+            seen += 1
+            # "gh api" alone names the tool in a sentence about the form of its path.
+            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
+                continue
+            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
+            assert ok, (rel(path), cmd)
+    assert seen >= 4
+
+
+def test_the_drop_commands_list_only_open_sub_issues() -> None:
+    text = read(PROMOTE_MD)
+    assert 'select(.state == "open")' in text
+    for command in (
+        "gh pr close",
+        "git push origin --delete promote-<sha7>",
+        "gh api repos/<R>/issues/<P>/sub_issues",
+        'gh issue close <n> --repo <R> --reason "not planned"',
+        'gh issue close <P> --repo <R> --reason "not planned"',
+    ):
+        assert command in text, command

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 6f9d1af14..104a798d9 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -1,26 +1,26 @@
 ---
 name: sc-release-testing-protocol
-description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release. Scripts make every GitHub write after a read; the session runs the tests and writes only judgment."
+description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release."
 allowed-tools: Read, Write, Edit, Bash, Skill
 ---
 
 # /sc:release-testing protocol
 
-The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The run is re-entrant: every step reads GitHub first, so running the command again resumes an interrupted run. The open candidate parent issue is the only lock and the only state. Two letters are used below. `C` is the candidate sha: the owner's `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin` (`propose` needs a sha, so a `C` always exists). `X` is the `X=<X>` of the last `PARENT` line `open` prints, and nothing else.
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
-`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. `ROLES` below is `--development <d> --staging <s> --release <r>`, the three values of Wave 0; the scripts have no default for them and read no file (`record.sh check` takes only `--staging`). Run every script from the repo root.
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0.
 
 ## Files of this skill
 
 | Path (skill-relative) | Loaded or used |
 |---|---|
-| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run steps, the drop commands, flow-back, where a fix's changelog line goes |
+| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run reactions, the drop commands, flow-back, where a fix's changelog line goes |
 | `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the rerun rule, the fix loop and its cap, waivers, the record, `check` |
-| `templates/catalogue.md` | data read by `scripts/file-tests.sh rows` and `scripts/record.sh`: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1) |
-| `templates/parent-body.md` | rendered by `scripts/file-tests.sh open` (the candidate parent issue) |
-| `templates/test-body.md` | rendered by `scripts/file-tests.sh rows` (one issue per row) |
-| `templates/record.md` | rendered by `scripts/record.sh build` and `post` (the Release Candidate Record) |
-| `templates/result.md` | wave 4: the fixed shape of the printed result block |
+| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1); wave 1 uses its row ids for the assignee table |
+| `templates/parent-body.md` | template of the candidate parent issue body; never filled by hand |
+| `templates/test-body.md` | template of the body of one test issue; never filled by hand |
+| `templates/record.md` | template of the Release Candidate Record; never filled by hand |
+| `templates/result.md` | wave 4: the fixed shape of the result block |
 | `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
 | `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
 | `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
@@ -28,44 +28,62 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 ## Repository and GitHub call rules
 
 - `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
-- This session merges nothing itself. The only merges are `scripts/promote.sh` merging the promotion and fix pull requests, as a merge commit pinned to the head it read; there is no bypass, and `--admin` is never typed. This skill never approves a pull request: a reviewer or the owner approves or merges by hand.
-- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Results are posted only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
-- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. The skill never writes to the Coder repo, never runs a `human` row, and never prints or posts a secret.
+- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand.
+- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
+- Read-only, in the words of the script headers: propose is read-only; check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
+- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo, run a `human` row, or show or post a secret.
 - Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.
 
 ## Waves
 
-1. **Wave 0, intake.** For each role in turn (`development`, `staging`, `release`) run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root. A missing file or key is STOP `E-NO-ROLE` with what to add; never guess a branch name. This is the only read of the identity file in the skill: the scripts take the values as arguments. Then `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call), `jq` on the path (missing is STOP `E-NO-JQ`), and `<R>` from `git remote get-url origin`. A STOP writes nothing and prints the result block with `status: stopped`.
-2. **Wave 1, promote.** Load `refs/promote.md`.
-   - (a) `scripts/file-tests.sh propose --commit C [--team F] ROLES` writes nothing on GitHub (it only reads GitHub). When the open parent already holds the confirmed table it prints `ASSIGNEES confirmed P=<n>` and runs no check. Otherwise it prints the output of `promote.sh check` (`CHECK_OK commit=<X> version=<V> tree=<T>`), then the `TEAM` line and one `ASSIGN` line per row.
-   - (b) Unless (a) printed `ASSIGNEES confirmed`, ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: any row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`. A login with no push access is refused (`assignee_refused`), and only then is the owner asked again, naming that login.
-   - (c) `scripts/file-tests.sh open [--commit C] [--assignees <file>] ROLES`. Pass `--commit C` when the owner typed `--commit`, or when (b) was asked (no parent and no `--commit` is a usage error). Pass `--assignees` only when (b) was asked. It finds or creates the parent and prints `PARENT <P> X=<X> state=new|open`: take `P` and `X` from the last such line. With an open parent a rerun without `--commit` resumes it.
-   - On `REFUSE candidate_open P=<P> X=<X>` (`candidate_open` for another sha than the open parent's): stop, status `stopped`, stop token `candidate_open`. Tell the owner `P` and `X`: the owner reruns without `--commit` to resume that parent, or drops it (the four commands of `refs/promote.md`).
-   - (d) `scripts/promote.sh run --parent <P> --commit X ROLES` pushes the bookmark and stops `NEXT open_pr`; run the two commands it prints (the second is the `/sc:pr-submit` line), then run `promote.sh run` again for CI, approval, the pinned merge and the check of the result. It ends `PROMOTED commit=<M> source=<X> pr=<n>`.
-3. **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit X ROLES` files one issue per catalogue row and sets every setting of each; its last line is `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>`, and the exit code is 0 only when `orphan` and `unset` are 0. A `--commit` that does not start the parent's `X` is refused as `candidate_open`. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <f> --commit <sha> ROLES`, and list the open `human` rows in the result block.
-4. **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). `scripts/promote.sh merge --pr <n> ROLES` waits for the checks, then merges pinned to the head or stops `WAITING needs_approval pr=<n>`. Settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes). When the third pass still fails, `build` prints `ESCALATE` (exit 11) and the owner decides. Never run a fourth pass.
-5. **Wave 4, record.** `scripts/record.sh build ROLES` writes nothing on GitHub (it reads GitHub and fetches `origin`); its exit code is 0 for `PASS`, 10 for `FAIL`, 11 for `ESCALATE`. Show it in plain words, every Blocking, waived and Medium item first, ask once whether to file one follow-up issue for the Medium findings, then ask the owner for go or no-go in chat. Only then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always allowed). Then run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` once and print its line in the result block.
+- **Wave 0, intake.** Run `git config -f .github/branch-roles.conf --get roles.<role>` for `development`, `staging` and `release`, then `gh auth status`, `command -v jq` and `git remote get-url origin`. A missing file or role key is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. A STOP does nothing else and ends with the result block, `status: stopped`. Only this wave runs the identity-file line; every script command below takes the three values as `ROLES`.
+- **Wave 1, promote.** Load `refs/promote.md`. `C` is the owner's `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`.
+   - (a) `scripts/file-tests.sh propose --commit <C> [--team <file>] ROLES`
+   - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`.
+   - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
+   - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
+- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the full sha of the staging head the row ran on), and list the open `human` rows in the result block.
+- **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes), never a fourth pass.
+- **Wave 4, record.** `scripts/record.sh build ROLES`. After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below.
+
+## Reactions to a script line
+
+Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.
+
+| On the line | Do |
+|---|---|
+| `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner: rerun without `--commit` to resume that parent, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
+| `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
+| `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`) |
+| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins; write one line per row id of `templates/catalogue.md` |
+| `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
+| `NEXT open_pr` | Run the `cd` line and the `/sc:pr-submit` line that follow it, then run (d) again |
+| `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand), then run the same command again |
+| `PROMOTED` | Go to Wave 2 |
+| `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
+| `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`) |
+| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first; ask once whether to file one follow-up issue for the Medium findings; then ask the owner for go or no-go in chat |
+| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` with the full sha that ends that line (on `already_final record`, its `commit=` value) |
+| `RECORD ok` | `record_check` is that line; `next` is `/sc:release X.Y.Z` with its `version=` value |
+| `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |
 
 ## Return contract
 
-Print the block of `templates/result.md` last, also after a stop; every key stays, none is added, and `next` is the last. `status` is `complete` when a record was posted and `check` ran, `partial` when the run waits on a person (approval, open `human` rows, the owner's answer, `ESCALATE`), `stopped` when a STOP code or a refusal ended it (the code or token goes in `stop`, else `none`). `record_check` is the line `record.sh check` printed (`RECORD ok` or `RECORD refuse`) or `not_run`. `next` is `/sc:release X.Y.Z` only after a line `RECORD ok`, otherwise `none`.
+Print the block of `templates/result.md` last, also after a stop; every key stays, none is added, and `next` is the last. `status` is `complete` when a record was posted and `check` ran, `partial` when the run waits on a person (approval, open `human` rows, the owner's answer, `ESCALATE`), `stopped` when a STOP code or a refusal ended it (the code or token goes in `stop`, else `none`). `record_check` is the line of `record.sh check` (`RECORD ok` or `RECORD refuse`) or `not_run`. `next` is `/sc:release X.Y.Z` only after a line `RECORD ok`, otherwise `none`.
 
 ## Error handling
 
 | Scenario | Behavior |
 |---|---|
-| Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing is written |
-| `gh auth status` fails | STOP `E-GH-AUTH`, before any other `gh` call |
+| Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing else is done |
+| `gh auth status` fails | STOP `E-GH-AUTH`; make no other `gh` call |
 | `jq` missing | STOP `E-NO-JQ` |
-| A script prints a `REFUSE <token>` line (exit 1) | Not a STOP code: end the wave, say the advice in plain words, write nothing by hand; status `stopped`, the token in `stop` |
-| Refusals of every script | `gh_failed`, `no_origin` |
-| Refusals of `promote.sh` | `git_old` (git older than 2.38), `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained`, `checks_not_green`, `pr_head_moved`, `tree_differs` (`refs/promote.md`) |
-| Refusals of `file-tests.sh` | `candidate_open`, `no_assignees`, `assignee_refused`, `no_parent`, `no_steps`, `bad_catalogue`, `too_many_rows` |
-| Refusals of `record.sh` | `bad_form`, `safety_floor`, `stale_head`, `secret_found`, `scan_failed`, `pass_cap`, `no_parent`, `no_row`, `candidate_open`, `not_pass`, `no_staging` |
-| `UNSET ...` or `orphan` (exit 1 of `open` or `rows`) | A setting or a row did not take: stop, report every line, run again after a person fixes it |
-| `NEXT open_pr`, `WAITING needs_approval pr=<n>` (exit 1) | Stops, not refusals: run the printed commands, or tell the owner which pull request needs an approval or a hand merge (a person's act), then run the same command again: it reads the new state |
-| `record.sh check` prints `RECORD refuse why=<token>` (`none`, `head_moved`, `not_go` or `unreadable`) | `next` is `none`; say why in plain words |
-| `secret_found` or a clean scan of `record.sh result` | The scan is best effort, not proof. Never copy an environment value or a token into an evidence file, and read the file once before posting: a secret on a public issue cannot be taken back |
+| A `REFUSE <token>` line | Not a STOP code: end the wave as the table above says; do nothing by hand |
+| Generic tokens | `gh_failed`, `no_origin`, `git_old` |
+| Tokens of the rows and the record | `candidate_open`, `no_assignees`, `assignee_refused`, `no_parent`, `no_steps`, `bad_catalogue`, `too_many_rows`, `bad_form`, `safety_floor`, `stale_head`, `secret_found`, `scan_failed`, `pass_cap`, `no_row`, `not_pass`, `no_staging` |
+| Tokens of the promotion | `refs/promote.md` |
+| `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` |
+| `secret_found` | The scan is best effort, not proof. Never copy an environment value or a token into an evidence file; look at the file once before posting: a secret on a public issue cannot be taken back |
 
 ## Will Do
 
@@ -77,10 +95,10 @@ Print the block of `templates/result.md` last, also after a stop; every key stay
 
 ## Will Not Do
 
-- Merge anything itself, approve a pull request, type `--admin`, or push anywhere but `origin`.
-- Type a branch name, or read the identity file anywhere but Wave 0.
+- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
+- Type a branch name, or use the identity file anywhere but Wave 0.
 - Run a `human` row, waive a `safety` row, or record a `PASS` over an open Blocking finding.
 - Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
 - Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
 - Start a fourth pass on one candidate, or write to the Coder repo.
-- Print or post a secret.
+- Show or post a secret.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
index 138ebbd2c..d8022a181 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -1,38 +1,37 @@
-# Promotion: refusals, run steps, dropping a candidate, flow-back
+# Promotion: refusals, run reactions, dropping a candidate, flow-back
 
-Loaded in wave 1 of `SKILL.md`. `scripts/promote.sh` puts `X` (a development commit) on the staging branch as a merge commit made through a pull request. It reads before every write, prints `already_final` for work already done, and never approves a pull request or bypasses a rule.
+Loaded in wave 1 of `SKILL.md`; `ROLES` is the three role values of Wave 0. To see which refusal applies to a commit, run `scripts/promote.sh check --commit <C> ROLES`: check changes no remote and no ref.
 
 ## The six refusals of `check`
 
-`promote.sh check` writes nothing on GitHub (it reads GitHub and fetches `origin`) and runs in this order. `file-tests.sh open` runs it before it files a new parent, and `run` repeats it before the merge. Each refusal prints what to do; say it in plain words. Generic refusals: `gh_failed` (the line says what gh said), `git_old` (needs git 2.38 or newer), `no_origin`.
+In this order. Say the advice of the refusal line in plain words.
 
-| # | Token | Meaning |
-|---|---|---|
-| 1 | `no_staging` | the staging branch does not exist on `origin`: it is a prerequisite of this skill |
-| 2 | `not_on_development` | `X` is not a commit of the development branch of `origin` |
-| 3 | `already_on_staging` | `X` is already on staging: there is nothing to promote |
-| 4 | `version_not_ready` | on `X` the three version files disagree, `## [Unreleased]` still holds entries, or the tag exists: the line names `/sc:release-prep V` and, after a prep merge that development has moved past, `--commit <that sha>` |
-| 5 | `staging_differs` | merging `X` into staging would not give exactly the tree of `X` (staging holds changes development lacks): flow-back first |
-| 6 | `release_not_contained` | the release branch holds something `X` lacks: merge it into development, pick a newer commit |
+| Token | Meaning |
+|---|---|
+| `no_staging` | the staging branch is not on `origin`: it is a prerequisite of this skill |
+| `not_on_development` | `X` is not a commit of the development branch of `origin` |
+| `already_on_staging` | `X` is already on the staging branch: there is nothing to promote |
+| `version_not_ready` | release prep is not ready on `X`: the line names the `/sc:release-prep` command to run |
+| `staging_differs` | putting `X` on staging would not give exactly the tree of `X` (staging holds changes development lacks): flow-back first |
+| `release_not_contained` | the release branch holds changes `X` lacks: merge it into development, then pick a newer commit |
 
-## The run steps
+## Reactions of `run` and `merge`
 
-`promote.sh run --parent <P> --commit X ROLES` does these in order, each after a read:
+| On the line | Do |
+|---|---|
+| `REFUSE checks_not_green` | Stop; tell the owner the checks of the pull request are not green; run the same command again when they are |
+| `REFUSE pr_head_moved` | Stop; tell the owner a push moved a head; remove the cause the line names, then run the same command again |
+| `REFUSE tree_differs` | Do not release; the owner decides |
 
-1. Bookmark: push `promote-<sha7>` at `X`, and make a temporary checkout of it (a checkout the script creates and removes itself; yours is never switched).
-2. Open the pull request: when there is none it prints `NEXT open_pr` with two commands (`cd` into the temporary checkout, then `/sc:pr-submit --monitor 3 --frozen-head --head promote-<sha7> --base <staging> ...` naming parent `#P` in the body) and stops. Run them, then run again.
-3. Wait for CI (at most 30 minutes; the `Tests` workflow must be listed and green): else `checks_not_green`. Findings of the frozen pull request become `FINDING` lines on row R1; fixes go as separate pull requests into staging.
-4. Merge as a merge commit pinned to the head `X`: a head that is not `X` is `pr_head_moved`; without approval it prints `WAITING needs_approval pr=<n>` (exit 1). A reviewer or the owner approves or merges by hand; the same command then reads the merged state.
-5. Verify: the merge commit must have `X` as second parent and the tree of `X`, else `tree_differs` (do not release it; the owner decides).
-6. Clean up the bookmark and the checkout (a warning on failure, never a refusal). It prints `PROMOTED commit=<M> source=<X> pr=<n>`.
+The review of the frozen promotion pull request is row `R1` of `refs/run.md`: its findings go there, and fixes go as separate pull requests into the staging branch.
 
 ## Dropping a candidate
 
 Only when the owner says so in chat; there is no flag. If fixes were merged into staging, do the flow-back below first. Four commands, in order:
 
 1. If the promotion pull request is open: `gh pr close <n> --repo <R> --comment "<why>"`.
-2. Delete the bookmark: `git push origin --delete promote-<sha7>`, and `git worktree remove <tmp-folder>` when the script left its checkout.
-3. Close the open sub-issues: list them with `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[].number'`, then `gh issue close <n> --repo <R> --reason "not planned"` for each.
+2. Delete the bookmark: `git push origin --delete promote-<sha7>`; if a temporary checkout of it is left (the `cd` line of `NEXT open_pr` names it), `git worktree remove <tmp-folder>`.
+3. Close the open sub-issues: list them with `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[] | select(.state == "open") | .number'`, then `gh issue close <n> --repo <R> --reason "not planned"` for each.
 4. Close the parent: `gh issue close <P> --repo <R> --reason "not planned"`.
 
 The next `check` decides what can run. After `tree_differs` the promotion pull request is already merged and these commands do not undo it: stop and tell the owner; the way out is a revert pull request into staging, which a person decides. After a release merge that was decided not to be tagged, command 1 is a no-op and the flow-back is the merge-back `release` already made.
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 9fcc0c400..77a00ccbd 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1,44 +1,56 @@
-"""Structure tests for the text of the sc-release-testing-protocol skill.
-
-These read the files of the skill folder and check the shape: frontmatter, line caps,
-the files table, every path and row id the text names, the identity file read in
-``SKILL.md`` only, no branch name anywhere, and that every refusal token a script
-prints is named in the skill text. The scripts themselves are tested in
-``test_release_testing_promote.py``, ``test_release_testing_file_tests.py`` and
-``test_release_testing_record.py``; the templates in
-``test_release_testing_templates.py``.
-
-Three gates keep the text true to the scripts:
-
-* ``CLAIMS`` is a ledger of phrases of the text that say when a script prints or
-  refuses, each tied to a script test that pins it (the test must exist);
-* a sentence of the waves or of ``refs/promote.md`` that denies something about a
-  subcommand ("does not", "never", "writes nothing") must be in the ledger or be one of
-  the read-only claims the script headers state;
-* every backticked output line of the text (``PARENT ...``, ``ROWS ...``) must be a
-  format that the named script prints in a ``printf`` (code, not comments).
+"""Tests for the text of the sc-release-testing-protocol skill (SKILL.md, refs/promote.md).
+
+The text states no fact about what a script prints, reads or writes, except three
+read-only claims worded as the script headers word them. Every script sentence is a
+command line, or "On <line form>: <action>", or a rule of the design. So the tests take
+every fact from the scripts and nothing is a hand-written phrase ledger:
+
+* each command line of the text is run through the real script (a fake ``gh`` that fails
+  every call, a scratch git repository): a wrong or missing flag is a usage exit (2),
+  which the script's own ``parse_flags`` and ``need_set`` decide;
+* the set of ``(script, subcommand)`` pairs of the text is the set of arms of the three
+  dispatchers;
+* every refusal token the text names is a token the scripts refuse with, and every token
+  the scripts refuse with is named in the text;
+* every line word the text keys a reaction by is a word a script prints, read from the
+  code lines of the scripts;
+* the style rules (no verb that describes a script, no stray number) are text checks.
+
+The scripts themselves are tested in ``test_release_testing_promote.py``,
+``test_release_testing_file_tests.py`` and ``test_release_testing_record.py``; the
+templates in ``test_release_testing_templates.py``.
 
 ``refs/run.md`` is written by the next task. Until it exists it is named in the files
 table and is the one path allowed to be missing (``PENDING``); once it exists it is
-checked like any other file, and the refusal tokens are then also looked for in it.
+checked like any other file.
 """
 
 from __future__ import annotations
 
-import itertools
 import re
 from pathlib import Path
 
 import pytest
 
+from tests.skills.release_testing_fakes import (
+    BASH,
+    GIT,
+    JQ,
+    REPO_SLUG,
+    ScratchRepo,
+    random_roles,
+)
+
 TESTS_DIR = Path(__file__).resolve().parent
 REPO_ROOT = TESTS_DIR.parents[1]
 SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
 SKILL_MD = SKILL_DIR / "SKILL.md"
 PROMOTE_MD = SKILL_DIR / "refs" / "promote.md"
 RUN_MD = SKILL_DIR / "refs" / "run.md"
-SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
 CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
+RESULT_TEMPLATE = SKILL_DIR / "templates" / "result.md"
+SCRIPTS_DIR = SKILL_DIR / "scripts"
+SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
 
 PENDING = {"refs/run.md"}
 STOP_CODES = {"E-NO-ROLE", "E-GH-AUTH", "E-NO-JQ"}
@@ -51,191 +63,50 @@ ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
 EM_DASH = chr(0x2014)
 EN_DASH = chr(0x2013)
 
-FT = "test_release_testing_file_tests.py"
-PR = "test_release_testing_promote.py"
-RC = "test_release_testing_record.py"
-EXIT_CODES = "its exit code is 0 for `PASS`, 10 for `FAIL`, 11 for `ESCALATE`"
-GO_RULE = "GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always"
-ROWS_EXIT = "the exit code is 0 only when `orphan` and `unset` are 0"
-UNSET_EXIT = "`UNSET ...` or `orphan` (exit 1 of `open` or `rows`)"
-WAIT_MERGE = "waits for the checks, then merges pinned to the head or stops"
-NEXT_WAIT = "`NEXT open_pr`, `WAITING needs_approval pr=<n>` (exit 1)"
-OPEN_PARENT = "test_open_finishes_a_parent_whose_first_settings_pass_failed"
-ORPHAN = "test_rows_a_created_row_that_is_not_listed_is_an_orphan"
-ROWS_UNSET = "test_rows_unset_counts_every_unset_line_and_exit_code_follows"
-NEXT_TEST = "test_run_pushes_the_bookmark_and_prints_next_open_pr"
-WAIT_TEST = "test_run_waits_for_an_approval_and_never_merges"
-MERGED_TEST = "test_run_merges_verifies_and_cleans_up"
-ESCALATE_TEST = "test_the_third_pass_that_still_fails_escalates_with_exit_11"
-GO_FAIL_TEST = "test_post_refuses_go_over_a_failed_verdict"
-
-# (phrase of SKILL.md or refs/promote.md, script test file, test that pins it).
-# A claim with no passing script test behind it cannot be added to the text.
-CLAIMS = [
-    (
-        "it prints `ASSIGNEES confirmed P=<n>` and runs no check",
-        FT,
-        "test_confirmed_block_prints_assignees_confirmed_and_runs_no_check",
-    ),
-    (
-        "writes nothing on GitHub (it only reads GitHub)",
-        FT,
-        "test_propose_writes_nothing",
-    ),
-    (
-        "prints the output of `promote.sh check` (`CHECK_OK commit=<X> version=<V> "
-        "tree=<T>`), then the `TEAM` line and one `ASSIGN` line per row",
-        FT,
-        "test_proposal_prints_the_team_line_the_check_line_and_every_row",
-    ),
-    (
-        "A login with no push access is refused (`assignee_refused`)",
-        FT,
-        "test_open_refuses_a_login_that_is_not_a_collaborator_with_push",
-    ),
-    (
-        "no parent and no `--commit` is a usage error",
-        FT,
-        "test_open_without_a_commit_and_without_a_parent_is_a_usage_error",
-    ),
-    ("prints `PARENT <P> X=<X> state=new|open`", FT, OPEN_PARENT),
-    (
-        "rerun without `--commit` resumes",
-        FT,
-        "test_open_with_an_open_parent_of_the_same_x_runs_the_pass_again",
-    ),
-    (
-        "`candidate_open` for another sha",
-        FT,
-        "test_open_refuses_another_x_naming_the_open_parent",
-    ),
-    (
-        "`ROWS filed=<a> exists=<b> orphan=<c> unset=<d>`",
-        FT,
-        "test_rows_files_every_row_and_prints_the_summary",
-    ),
-    (ROWS_EXIT, FT, ORPHAN),
-    (ROWS_EXIT, FT, ROWS_UNSET),
-    (UNSET_EXIT, FT, OPEN_PARENT),
-    (UNSET_EXIT, FT, ORPHAN),
-    (
-        "does not start the parent's `X` is refused as `candidate_open`",
-        FT,
-        "test_rows_refuses_a_commit_that_is_not_the_parents",
-    ),
-    (
-        "`file-tests.sh open` runs it before it files a new parent",
-        FT,
-        "test_open_stops_at_a_refusal_of_check_and_writes_nothing",
-    ),
-    ("pushes the bookmark and stops `NEXT open_pr`", PR, NEXT_TEST),
-    ("prints `NEXT open_pr` with two commands", PR, NEXT_TEST),
-    ("It ends `PROMOTED commit=<M> source=<X> pr=<n>`", PR, MERGED_TEST),
-    ("It prints `PROMOTED commit=<M> source=<X> pr=<n>`", PR, MERGED_TEST),
-    (
-        WAIT_MERGE,
-        PR,
-        "test_merge_waits_for_the_checks_and_merges_pinned_to_the_head",
-    ),
-    (WAIT_MERGE, PR, "test_merge_waits_for_an_approval_and_never_merges"),
-    (NEXT_WAIT, PR, NEXT_TEST),
-    (NEXT_WAIT, PR, WAIT_TEST),
-    (
-        "without approval it prints `WAITING needs_approval pr=<n>` (exit 1)",
-        PR,
-        WAIT_TEST,
-    ),
-    ("`git_old` (git older than 2.38)", PR, "test_git_old"),
-    (
-        "`run` repeats it before the merge",
-        PR,
-        "test_run_repeats_check_before_the_merge",
-    ),
-    (
-        "else `checks_not_green`",
-        PR,
-        "test_run_refuses_red_checks_and_keeps_the_bookmark",
-    ),
-    ("is `pr_head_moved`", PR, "test_run_refuses_a_moved_head"),
-    (
-        "else `tree_differs`",
-        PR,
-        "test_run_refuses_a_merge_commit_that_is_not_the_candidate",
-    ),
-    (
-        "(a warning on failure, never a refusal)",
-        PR,
-        "test_a_failed_cleanup_is_a_warning_not_a_refusal",
-    ),
-    (
-        "`no_staging` | the staging branch does not exist on `origin`",
-        PR,
-        "test_no_staging_when_the_remote_has_no_such_branch",
-    ),
-    (
-        "`not_on_development` | `X` is not a commit of the development branch",
-        PR,
-        "test_not_on_development_for_a_commit_on_another_branch",
-    ),
-    (
-        "`already_on_staging` | `X` is already on staging",
-        PR,
-        "test_already_on_staging",
-    ),
-    (
-        "`version_not_ready` | on `X` the three version files disagree",
-        PR,
-        "test_version_not_ready_entries_case",
-    ),
-    (
-        "`staging_differs` | merging `X` into staging",
-        PR,
-        "test_staging_differs_when_staging_holds_a_fix_development_lacks",
-    ),
-    (
-        "`release_not_contained` | the release branch holds something `X` lacks",
-        PR,
-        "test_release_not_contained",
-    ),
-    ("`build` prints `ESCALATE` (exit 11)", RC, ESCALATE_TEST),
-    (EXIT_CODES, RC, "test_a_third_pass_that_passes_is_a_pass_not_an_escalation"),
-    (EXIT_CODES, RC, "test_one_failed_row_fails_the_verdict_with_its_reason"),
-    (EXIT_CODES, RC, ESCALATE_TEST),
-    (GO_RULE, RC, GO_FAIL_TEST),
-    (GO_RULE, RC, "test_post_no_go_is_posted_over_a_failed_verdict"),
-    (GO_RULE, RC, "test_post_no_go_is_posted_over_a_pass_verdict_too"),
-    ("A script prints a `REFUSE <token>` line (exit 1)", RC, GO_FAIL_TEST),
-    (
-        "`record.sh check` prints `RECORD refuse why=<token>`",
-        RC,
-        "test_check_refuses_a_record_that_is_not_a_pass_and_a_go",
-    ),
-    ("(`RECORD ok` or `RECORD refuse`)", RC, "test_the_newest_record_decides"),
-]
-
-SUBCOMMANDS = ("propose", "open", "rows", "check", "build", "post", "run", "merge")
-NEGATIVE = re.compile(
-    r"\b(?:does not|do not|never|prints? no|prints? nothing|writes? nothing|reads? no)\b",
-    re.I,
-)
-# The read-only claims the headers of the scripts back (the script header line that
-# says it, per script), and the subcommand each is about.
+# The three read-only claims the text may make about a script, each worded as the
+# header of that script words it (the test below finds the phrase in the header).
 READ_ONLY = {
-    "propose": ("file-tests.sh", "propose is read-only."),
-    "check": ("promote.sh", "check changes no remote and no ref"),
-    "build": ("record.sh", "It writes NOTHING on GitHub"),
+    "file-tests.sh": "propose is read-only",
+    "promote.sh": "check changes no remote and no ref",
+    "record.sh": "writes NOTHING on GitHub (reads only; it fetches origin into this checkout)",
+}
+# The verbs that would describe what a script does in the third person.
+BANNED_VERBS = re.compile(
+    r"\b(?:prints|printed|printing|writes|reads|outputs|emits)\b", re.I
+)
+# Backticked all-capital words that are not lines of a script: grades, statuses, the
+# words of a result file and of a waiver comment, the role flags.
+NOT_OUTPUT = {
+    "PASS",
+    "FAIL",
+    "SKIP",
+    "WAIVE",
+    "WAIVED",
+    "MISSING",
+    "FINDING",
+    "RESULT",
+    "ROLES",
 }
-# The first word of a backticked output line, and the script that prints it.
-OUTPUT_LINES = {
-    "PARENT": "file-tests.sh",
-    "ASSIGNEES": "file-tests.sh",
-    "ROWS": "file-tests.sh",
-    "CHECK_OK": "promote.sh",
-    "NEXT": "promote.sh",
-    "WAITING": "promote.sh",
-    "PROMOTED": "promote.sh",
-    "RECORD": "record.sh",
+# What a command line of the text may hold between angle brackets.
+PLACEHOLDERS = {
+    "<C>",
+    "<X>",
+    "<P>",
+    "<n>",
+    "<file>",
+    "<id>",
+    "<sha>",
+    "<url>",
+    "<staging>",
+    "<R>",
+    "<40-hex>",
 }
+COMMAND = re.compile(r"scripts/(promote|file-tests|record)\.sh (\w+)")
+
+
+# ---------------------------------------------------------------------------
+# Reading the skill folder and the scripts
+# ---------------------------------------------------------------------------
 
 
 def skill_files() -> list[Path]:
@@ -259,9 +130,13 @@ def text_files() -> list[Path]:
     return [p for p in (SKILL_MD, PROMOTE_MD, RUN_MD) if p.is_file()]
 
 
-def waves_text() -> str:
-    text = read(SKILL_MD)
-    return text[text.index("## Waves") : text.index("## Return contract")]
+def without_fences(text: str) -> str:
+    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
+
+
+def spans(text: str) -> list[str]:
+    """Every backtick span of the text."""
+    return re.findall(r"`([^`\n]+)`", text)
 
 
 def frontmatter(text: str) -> dict[str, str]:
@@ -271,28 +146,104 @@ def frontmatter(text: str) -> dict[str, str]:
     return {key.strip(): value.strip() for key, _, value in pairs}
 
 
-def table_paths(text: str) -> set[str]:
-    start = text.index("## Files of this skill")
-    end = text.index("\n## ", start + 1)
-    return set(re.findall(r"^\| `([^`]+)` \|", text[start:end], re.M))
+def table_rows(text: str, heading: str) -> list[list[str]]:
+    """The cells of each row of the first table under ``## heading`` (header rows out)."""
+    start = text.index(f"## {heading}")
+    end = text.find("\n## ", start + 1)
+    block = text[start : end if end != -1 else len(text)]
+    rows = [ln for ln in block.splitlines() if ln.startswith("|")][2:]
+    return [[c.strip() for c in ln.strip("|").split("|")] for ln in rows]
 
 
 def catalogue_ids() -> set[str]:
-    ids = re.findall(r"^\| ([A-Z][0-9A-Za-z]*) \|", read(CATALOGUE), re.M)
-    return set(ids)
+    return set(re.findall(r"^\| ([A-Z][0-9A-Za-z]*) \|", read(CATALOGUE), re.M))
+
+
+def header_text(script: str) -> str:
+    """The comment block at the top of a script, as one line of single spaces."""
+    words = []
+    for line in read(SCRIPTS_DIR / script).splitlines():
+        if line.startswith("set -u"):
+            break
+        if line.startswith("#") and not line.startswith("#!"):
+            words.append(line.lstrip("#").strip())
+    return " ".join(" ".join(words).split())
+
+
+def code_lines(script: str) -> list[str]:
+    """The lines of a script that are not comments."""
+    return [
+        ln
+        for ln in read(SCRIPTS_DIR / script).splitlines()
+        if ln.strip() and not ln.lstrip().startswith("#")
+    ]
 
 
-def script_refusal_tokens() -> dict[str, set[str]]:
-    """Every refusal token each script prints (a token always holds an underscore)."""
+def refusal_tokens() -> dict[str, set[str]]:
+    """Every token each script refuses with: ``refuse <token>`` and ``printf 'REFUSE <token>``."""
+    pattern = re.compile(
+        r"\brefuse ([a-z]+(?:_[a-z]+)+)\b|printf 'REFUSE ([a-z]+(?:_[a-z]+)+)"
+    )
     found = {}
     for name in SCRIPTS:
-        text = read(SKILL_DIR / "scripts" / name)
-        found[name] = set(
-            re.findall(r"\b(?:refuse|REFUSE) ([a-z]+(?:_[a-z]+)+)\b", text)
-        )
+        tokens = set()
+        for line in code_lines(name):
+            for m in pattern.finditer(line):
+                tokens.add(m.group(1) or m.group(2))
+        found[name] = tokens
+    return found
+
+
+def all_refusal_tokens() -> set[str]:
+    return set().union(*refusal_tokens().values())
+
+
+def check_why_tokens() -> list[str]:
+    """The ``why=`` values of ``record.sh check``, read from its header."""
+    found = re.search(r"RECORD refuse why=<([a-z_|]+)>", header_text("record.sh"))
+    assert found
+    return found.group(1).split("|")
+
+
+def dispatcher_arms() -> set[tuple[str, str]]:
+    arms = set()
+    for name in SCRIPTS:
+        text = read(SCRIPTS_DIR / name)
+        body = text[text.index("\ndispatch() {") :]
+        for sub in re.findall(r"^\s+([a-z]+)\) cmd_\1 ", body, re.M):
+            arms.add((name.removesuffix(".sh"), sub))
+    return arms
+
+
+def commands_of_text() -> list[tuple[str, str, str]]:
+    """``(file, script, span)`` for every command line of the text.
+
+    A command line is a backtick span that starts ``scripts/<script>.sh <sub>``. Every
+    mention of that form in the text must be the start of such a span, so a command
+    line cannot hide inside a sentence.
+    """
+    found = []
+    for path in text_files():
+        text = read(path)
+        loose = [m.start() for m in COMMAND.finditer(text)]
+        starts = [
+            m.start(1)
+            for m in re.finditer(
+                r"`(scripts/(?:promote|file-tests|record)\.sh \w+[^`\n]*)`", text
+            )
+        ]
+        assert loose == starts, rel(path)
+        for span in spans(text):
+            if COMMAND.match(span):
+                found.append((rel(path), COMMAND.match(span).group(1), span))
     return found
 
 
+# ---------------------------------------------------------------------------
+# Structure
+# ---------------------------------------------------------------------------
+
+
 def test_frontmatter_has_name_description_and_tools_and_no_model() -> None:
     text = read(SKILL_MD)
     front = frontmatter(text)
@@ -329,14 +280,11 @@ def test_installed_path_is_named_before_the_project_copy() -> None:
 
 
 def test_files_table_names_every_file_and_every_named_path_exists() -> None:
-    named = table_paths(read(SKILL_MD))
+    rows = table_rows(read(SKILL_MD), "Files of this skill")
+    named = {re.sub(r"^`|`$", "", row[0]) for row in rows}
     on_disk = {rel(p) for p in skill_files()} - {"SKILL.md"}
-    expected_missing = PENDING - on_disk
-    assert sorted(n for n in named if n not in on_disk) == sorted(expected_missing)
+    assert sorted(n for n in named if n not in on_disk) == sorted(PENDING - on_disk)
     assert sorted(on_disk - named) == []
-    for script in SCRIPTS:
-        assert f"scripts/{script}" in named
-    assert "templates/result.md" in named
     assert PENDING <= named
 
 
@@ -349,6 +297,23 @@ def test_every_path_named_in_running_text_is_a_file_of_the_skill() -> None:
         assert sorted(running - on_disk) == [], rel(path)
 
 
+def expand_ids(cell: str) -> set[str]:
+    """``G01 to G18, C1, U1 to U3`` as the set of ids it lists."""
+    ids = set()
+    for part in re.split(r",\s*", cell):
+        m = re.fullmatch(r"([A-Z])(\d+) to \1(\d+)", part.strip())
+        if m:
+            width = len(m.group(2))
+            letter = m.group(1)
+            ids |= {
+                f"{letter}{n:0{width}d}"
+                for n in range(int(m.group(2)), int(m.group(3)) + 1)
+            }
+        else:
+            ids.add(part.strip())
+    return ids
+
+
 def test_every_row_id_named_exists_in_the_catalogue() -> None:
     ids = catalogue_ids()
     assert {"G01", "C1", "R1", "A6"} <= ids
@@ -358,34 +323,35 @@ def test_every_row_id_named_exists_in_the_catalogue() -> None:
         named |= set(pattern.findall(read(path)))
     assert named, "the skill text names no row id"
     assert sorted(named - ids) == []
-
-
-def test_only_skill_md_reads_the_identity_file() -> None:
-    text = read(SKILL_MD)
-    assert "git config -f .github/branch-roles.conf --get roles.<role>" in text
-    assert "E-NO-ROLE" in text
-    for role in ("development", "staging", "release"):
-        assert f"--{role} <" in text
-    for path in skill_files():
-        if path == SKILL_MD:
-            continue
-        assert "branch-roles" not in read(path), rel(path)
-    for name in SCRIPTS:
-        assert "branch-roles" not in read(SKILL_DIR / "scripts" / name)
+    # The files table lists the rows of the catalogue completely.
+    row = next(
+        r
+        for r in table_rows(read(SKILL_MD), "Files of this skill")
+        if "catalogue" in r[0]
+    )
+    listed = re.search(r"\(ids ([^)]*)\)", row[1])
+    assert listed
+    assert expand_ids(listed.group(1)) == ids
 
 
 def test_no_file_of_the_skill_types_a_branch_name() -> None:
     # The names are joined from parts so that this file types none of them either.
     names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
     for path in skill_files():
-        found = re.findall(rf"\b(?:{names})\b", read(path))
-        assert found == [], rel(path)
+        assert re.findall(rf"\b(?:{names})\b", read(path)) == [], rel(path)
 
 
-def test_no_dash_characters_in_the_skill_or_this_test() -> None:
-    for path in [*skill_files(), Path(__file__)]:
+def test_no_dash_characters_and_no_bypass_flag_in_the_text_or_this_test() -> None:
+    flags = ["--" + word for word in ("admin", "squash", "rebase", "auto")]
+    flags.append("--delete" + "-branch")
+    for path in [*text_files(), Path(__file__)]:
         text = read(path)
         assert EM_DASH not in text and EN_DASH not in text, path.name
+        for flag in flags:
+            assert not re.search(rf"{re.escape(flag)}(?![\w-])", text), (
+                path.name,
+                flag,
+            )
 
 
 def test_stop_codes_are_exactly_the_three_of_wave_0() -> None:
@@ -395,291 +361,409 @@ def test_stop_codes_are_exactly_the_three_of_wave_0() -> None:
         assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", read(path))) <= STOP_CODES
 
 
-def test_every_refusal_token_a_script_prints_is_named_in_the_skill_text() -> None:
-    # SKILL.md and refs/promote.md now; refs/run.md as well once it exists.
-    text = "\n".join(read(p) for p in text_files())
-    by_script = script_refusal_tokens()
-    for name, tokens in by_script.items():
-        assert tokens, name
-        missing = sorted(t for t in tokens if f"`{t}`" not in text)
-        assert missing == [], (name, missing)
-    skill = read(SKILL_MD)
-    for token in by_script["file-tests.sh"] | by_script["record.sh"]:
-        assert f"`{token}`" in skill, token
-    for token in by_script["promote.sh"]:
-        assert f"`{token}`" in skill or f"`{token}`" in read(PROMOTE_MD), token
-
-
-def printed_tokens() -> dict[str, set[str]]:
-    """Refusal tokens each script can print: its own, and those of a script it sources."""
-    own = script_refusal_tokens()
-    found = {}
-    for name, tokens in own.items():
-        sourced = 'file-tests.sh"' in read(SKILL_DIR / "scripts" / name)
-        found[name] = tokens | (own["file-tests.sh"] if sourced else set())
-    return found
-
-
-def error_row(text: str, first_cell: str) -> str:
-    rows = [ln for ln in text.splitlines() if ln.startswith(f"| {first_cell} |")]
-    assert len(rows) == 1, first_cell
-    return rows[0]
+def test_the_result_block_is_the_template_and_its_last_key_is_next() -> None:
+    text = read(SKILL_MD)
+    assert "`templates/result.md`" in text
+    assert "`next` is the last" in text
+    keys = re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M)
+    assert keys[-1] == "next"
+    # The keys the text names are keys of the template.
+    for key in ("status", "record_check", "next", "stop"):
+        assert key in keys
+        assert f"`{key}`" in text
+    assert "/sc:release X.Y.Z" in text and "`RECORD ok`" in text
 
 
-def test_every_script_row_names_only_tokens_all_three_scripts_print() -> None:
-    row = error_row(read(SKILL_MD), "Refusals of every script")
-    named = set(re.findall(r"`([a-z]+(?:_[a-z]+)+)`", row))
-    assert {"gh_failed", "no_origin"} <= named
-    for name, tokens in printed_tokens().items():
-        assert named <= tokens, (name, sorted(named - tokens))
+# ---------------------------------------------------------------------------
+# The identity file is read in Wave 0 of SKILL.md only
+# ---------------------------------------------------------------------------
 
 
-def test_git_old_is_named_only_with_promote_sh_which_prints_it() -> None:
-    printed = printed_tokens()
-    assert [n for n, t in printed.items() if "git_old" in t] == ["promote.sh"]
+def test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does() -> None:
     text = read(SKILL_MD)
-    assert "git_old" not in error_row(text, "Refusals of every script")
-    row = error_row(text, "Refusals of `promote.sh`")
-    assert "`git_old` (git older than 2.38)" in row
-    assert [ln for ln in text.splitlines() if "git_old" in ln] == [row]
+    line = "git config -f .github/branch-roles.conf --get roles.<role>"
+    assert text.count(line) == 1
+    assert text.count("branch-roles") == 1 and text.count("git config") == 1
+    wave0 = text[text.index("**Wave 0") : text.index("**Wave 1")]
+    assert line in wave0
+    for role in ("development", "staging", "release"):
+        assert f"`{role}`" in wave0
+        assert f"--{role} <role value>" in text
+    assert "`E-NO-ROLE`" in wave0
+    for path in skill_files():
+        if path == SKILL_MD:
+            continue
+        body = read(path)
+        assert "branch-roles" not in body, rel(path)
+        assert "git config" not in body, rel(path)
 
 
-def test_wave_1_takes_x_only_from_the_parent_line_open_prints() -> None:
-    text = read(SKILL_MD)
-    intro = next(ln for ln in text.splitlines() if ln.startswith("The command ("))
-    assert (
-        "`C` is the candidate sha: the owner's `--commit`, else the full sha" in intro
-    )
-    assert "after `git fetch --no-tags origin`" in intro
-    assert (
-        "`X` is the `X=<X>` of the last `PARENT` line `open` prints, and nothing"
-        in intro
-    )
-    start = text.index("**Wave 1, promote.**")
-    wave1 = text[start : text.index("3. **Wave 2")]
-    # No step 0 that reads X before open, and no claim about which script prints X.
-    assert "(0)" not in wave1 and "finds `X`" not in wave1
-    assert not re.search(r"does not print `?X|prints no `?X", wave1)
-    assert "propose --commit C [--team F] ROLES" in wave1
-    assert (
-        "Unless (a) printed `ASSIGNEES confirmed`, ask the owner the ONE question"
-        in wave1
-    )
-    assert (
-        "`scripts/file-tests.sh open [--commit C] [--assignees <file>] ROLES`" in wave1
-    )
-    assert (
-        "Pass `--commit C` when the owner typed `--commit`, or when (b) was asked"
-        in wave1
-    )
-    assert "Pass `--assignees` only when (b) was asked" in wave1
-    assert "take `P` and `X` from the last such line" in wave1
-    assert "status `stopped`, stop token `candidate_open`" in wave1
-    assert "`scripts/promote.sh run --parent <P> --commit X ROLES`" in wave1
-    assert "`scripts/file-tests.sh rows --parent <P> --commit X ROLES`" in text
-    # What the text says the scripts do is what their code does.
-    tests_sh = read(SKILL_DIR / "scripts" / "file-tests.sh")
-    assert "printf 'REFUSE candidate_open P=%s X=%s\\n'" in tests_sh
-
-
-def test_read_only_scripts_are_described_with_what_they_do_touch() -> None:
-    skill = read(SKILL_MD)
-    build = next(ln for ln in skill.splitlines() if "**Wave 4, record.**" in ln)
-    assert "`scripts/record.sh build ROLES` writes nothing on GitHub" in build
-    assert "(it reads GitHub and fetches `origin`)" in build
-    check = next(ln for ln in read(PROMOTE_MD).splitlines() if "promote.sh check" in ln)
-    assert "writes nothing on GitHub (it reads GitHub and fetches `origin`)" in check
-    for path in text_files():
-        assert "reads and writes nothing" not in read(path), rel(path)
-    # The fetch the two claims name is in the code of both scripts.
-    for name in ("promote.sh", "record.sh"):
-        code = read(SKILL_DIR / "scripts" / name)
-        assert re.search(r"^\s*git fetch --quiet --no-tags origin ", code, re.M), name
-    row = error_row(skill, "`gh auth status` fails")
-    assert "before any other `gh` call" in row
+# ---------------------------------------------------------------------------
+# The command lines of the text are run through the real scripts
+# ---------------------------------------------------------------------------
 
 
-def test_the_six_refusals_of_check_are_in_promote_md_in_order() -> None:
-    text = read(PROMOTE_MD)
-    order = [
-        "no_staging",
-        "not_on_development",
-        "already_on_staging",
-        "version_not_ready",
-        "staging_differs",
-        "release_not_contained",
-    ]
-    rows = re.findall(r"^\| \d \| `([a-z_]+)` \|", text, re.M)
-    assert rows == order
+needs_tools = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the scripts",
+)
 
 
-def test_the_check_why_tokens_and_the_stops_are_named() -> None:
-    script = read(SKILL_DIR / "scripts" / "record.sh")
-    found = re.search(r"RECORD refuse why=<([a-z_|]+)>", script)
-    assert found
-    skill = read(SKILL_MD)
-    for token in found.group(1).split("|"):
-        assert f"`{token}`" in skill, token
-    for stop in ("NEXT open_pr", "WAITING needs_approval", "UNSET", "ESCALATE"):
-        assert stop in skill, stop
-    assert "ASSIGNEES confirmed" in skill
+def command_forms(span: str) -> tuple[str, str, list[str], list[str]]:
+    """``(script, sub, minimal, expanded)``: the words after the subcommand.
+
+    ``[...]`` groups are removed in the minimal form and kept in the expanded one;
+    ``A|B`` takes the first alternative; ``ROLES`` stays a word for the caller.
+    """
+    m = re.match(r"scripts/(promote|file-tests|record)\.sh (\w+)\s*(.*)$", span)
+    assert m, span
+    rest = m.group(3)
+    minimal = re.sub(r"\[[^\]]*\]", " ", rest).split()
+    expanded = rest.replace("[", " ").replace("]", " ").split()
+    return m.group(1), m.group(2), minimal, expanded
+
+
+def placeholder_values(repo: ScratchRepo, tmp_path: Path) -> dict[str, str]:
+    fixture = tmp_path / "fixture.txt"
+    fixture.write_text("RESULT G01 " + repo.x + " PASS\n", encoding="utf-8")
+    return {
+        "<C>": repo.x,
+        "<X>": repo.x,
+        "<sha>": repo.x,
+        "<40-hex>": repo.x,
+        "<P>": "7",
+        "<n>": "7",
+        "<file>": str(fixture),
+        "<id>": "G01",
+        "<url>": f"https://github.com/{REPO_SLUG}/issues/7",
+        "<staging>": repo.roles.staging,
+        "<R>": REPO_SLUG,
+    }
+
+
+def concrete(words: list[str], repo: ScratchRepo, values: dict[str, str]) -> list[str]:
+    args: list[str] = []
+    for word in words:
+        if word == "ROLES":
+            args += repo.roles.args()
+            continue
+        if "|" in word and "<" not in word:
+            word = word.split("|")[0]
+        for ph in re.findall(r"<[^>]*>", word):
+            assert ph in PLACEHOLDERS, f"placeholder {ph} is not in the allowed list"
+            word = word.replace(ph, values[ph])
+        args.append(word)
+    return args
+
+
+def test_the_text_has_command_lines_and_uses_only_the_allowed_placeholders() -> None:
+    commands = commands_of_text()
+    assert len(commands) >= 10
+    for name, _, span in commands:
+        for ph in re.findall(r"<[^>]*>", span):
+            assert ph in PLACEHOLDERS, (name, span, ph)
+        _, sub, minimal, _ = command_forms(span)
+        if span.startswith("scripts/record.sh check"):
+            assert "--staging" in span and "--development" not in span
+        else:
+            assert "ROLES" in minimal, span
+
+
+@needs_tools
+def test_every_command_line_of_the_text_is_accepted_by_its_script(
+    tmp_path: Path,
+) -> None:
+    """The script's own ``parse_flags`` and ``need_set`` are the oracle: a flag the
+    script does not take, or one it needs and the line lacks, is a usage exit (2)."""
+    repo = ScratchRepo(tmp_path, random_roles())
+    repo.gh.fail_all()
+    values = placeholder_values(repo, tmp_path)
+    failures = []
+    ran = 0
+    for name, _, span in commands_of_text():
+        script, sub, minimal, expanded = command_forms(span)
+        for words in (minimal, expanded):
+            args = concrete(words, repo, values)
+            result = repo.run(SCRIPTS_DIR / f"{script}.sh", sub, *args)
+            ran += 1
+            if result.code == 2:
+                failures.append(f"{name}: {span} -> {args}\n{result.stderr}")
+    assert ran >= 20
+    assert failures == [], "\n".join(failures)
+
+
+@needs_tools
+def test_the_oracle_does_reject_a_missing_flag_and_an_unknown_flag(
+    tmp_path: Path,
+) -> None:
+    repo = ScratchRepo(tmp_path, random_roles())
+    repo.gh.fail_all()
+    rows = repo.run(
+        SCRIPTS_DIR / "file-tests.sh", "rows", "--commit", repo.x, *repo.roles.args()
+    )
+    assert rows.code == 2 and "--parent" in rows.stderr
+    unknown = repo.run(
+        SCRIPTS_DIR / "promote.sh",
+        "check",
+        "--commit",
+        repo.x,
+        "--parent",
+        "7",
+        *repo.roles.args(),
+    )
+    assert unknown.code == 2
 
 
-def test_the_secret_scan_is_described_as_best_effort() -> None:
-    assert "best effort, not proof" in read(SKILL_MD)
+def test_the_subcommands_the_text_names_are_the_arms_of_the_three_dispatchers() -> None:
+    named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
+    arms = dispatcher_arms()
+    assert len(arms) == 10
+    assert named == arms
 
 
-def test_every_script_call_in_waves_carries_the_roles_except_check() -> None:
-    waves = waves_text()
-    calls = re.findall(r"`(scripts/(?:promote|file-tests|record)\.sh [^`]+)`", waves)
-    assert len(calls) >= 8
-    for call in calls:
-        if call.startswith("scripts/record.sh check"):
-            assert "--staging" in call and "--development" not in call
-        else:
-            assert call.rstrip().endswith("ROLES"), call
+# ---------------------------------------------------------------------------
+# Tokens: read from the code of the scripts
+# ---------------------------------------------------------------------------
 
 
-def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
-    for path in (SKILL_MD, PROMOTE_MD):
-        for cmd in re.findall(r"`(gh [^`]+)`", read(path)):
-            # "gh api" alone is the name of the tool in a sentence about its path.
-            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
-                continue
-            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
-            assert ok, (rel(path), cmd)
+def test_every_refusal_token_the_text_names_is_one_the_scripts_refuse_with() -> None:
+    known = all_refusal_tokens() | set(check_why_tokens())
+    result_keys = set(re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M))
+    # `not_run` is a value of the `record_check` key of the result block, not a refusal.
+    allowed = known | result_keys | {"not_run"}
+    for path in text_files():
+        for span in spans(read(path)):
+            if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", span):
+                assert span in allowed, (rel(path), span)
 
 
-def test_the_result_block_is_the_template_and_its_last_key_is_next() -> None:
-    text = read(SKILL_MD)
-    assert "`templates/result.md`" in text
-    assert "`next` is the last" in text
-    assert "/sc:release X.Y.Z" in text and "RECORD ok" in text
+def test_every_refusal_token_of_the_scripts_is_named_in_the_text() -> None:
+    exact = set()
+    words = set()
+    for path in text_files():
+        for span in spans(read(path)):
+            exact.add(span)
+            words |= set(re.findall(r"[a-z]+(?:_[a-z]+)+", span))
+    why = set(check_why_tokens())
+    tokens = all_refusal_tokens()
+    assert why == {"none", "head_moved", "not_go", "unreadable"}
+    assert not tokens & why
+    assert sorted(tokens - words) == []
+    assert why <= exact
+    for name, own in refusal_tokens().items():
+        assert own, name
+
+
+def test_the_six_refusals_of_check_are_in_promote_md_in_the_header_order() -> None:
+    found = re.search(
+        r"Tokens\s*:\s*(.*?)\s*\(the six lines of check, in that order\)",
+        header_text("promote.sh"),
+    )
+    assert found
+    order = found.group(1).split()
+    assert len(order) == 6
+    rows = table_rows(read(PROMOTE_MD), "The six refusals of `check`")
+    assert [re.sub(r"`", "", r[0]) for r in rows] == order
+
+
+def test_every_version_not_ready_refusal_names_the_prep_command() -> None:
+    lines = [ln for ln in code_lines("promote.sh") if "refuse version_not_ready" in ln]
+    assert len(lines) >= 4
+    for line in lines:
+        assert "/sc:release-prep" in line, line
+    meaning = dict(
+        (re.sub(r"`", "", r[0]), r[1])
+        for r in table_rows(read(PROMOTE_MD), "The six refusals of `check`")
+    )
+    assert "/sc:release-prep" in meaning["version_not_ready"]
 
 
-@pytest.mark.parametrize("name", SCRIPTS)
-def test_the_scripts_take_the_roles_as_arguments(name: str) -> None:
-    text = read(SKILL_DIR / "scripts" / name)
-    for role in ("--development", "--staging"):
-        assert role in text
+def test_the_run_reactions_name_tokens_the_run_code_refuses_with() -> None:
+    run_code = "\n".join(code_lines("promote.sh"))
+    for token in ("checks_not_green", "pr_head_moved", "tree_differs"):
+        assert f"refuse {token}" in run_code
+    rows = table_rows(read(PROMOTE_MD), "Reactions of `run` and `merge`")
+    assert {r[0] for r in rows} == {
+        "`REFUSE checks_not_green`",
+        "`REFUSE pr_head_moved`",
+        "`REFUSE tree_differs`",
+    }
+    tree = next(r for r in rows if "tree_differs" in r[0])
+    assert "do not release; the owner decides" in tree[1].lower()
+    assert "do not release it; the owner decides" in "\n".join(code_lines("promote.sh"))
 
 
 # ---------------------------------------------------------------------------
-# The claim ledger: what the text says a script prints or refuses is pinned by a test
+# Output-line words: read from the code of the scripts
 # ---------------------------------------------------------------------------
 
 
-def test_every_claim_of_the_ledger_is_in_the_text_and_pinned_by_a_script_test() -> None:
-    text = "\n".join(read(p) for p in (SKILL_MD, PROMOTE_MD))
-    for phrase, test_file, name in CLAIMS:
-        assert phrase in text, phrase
-        source = read(TESTS_DIR / test_file)
-        assert re.search(rf"^def {name}\(", source, re.M), (test_file, name)
+def printed_in_code(*words: str) -> bool:
+    """True when a code line of a script starts a quoted string with these words."""
+    phrase = re.escape(" ".join(words))
+    pattern = re.compile(rf"""['"]{phrase}(?:[ '"\\]|$)""")
+    return any(pattern.search(line) for name in SCRIPTS for line in code_lines(name))
 
 
-def named_subcommands(sentence: str) -> set[str]:
-    """The subcommands a sentence names in backticks (`open`, `file-tests.sh open ...`)."""
-    found = set()
-    for span in re.findall(r"`([^`]+)`", sentence):
+def line_words(text: str) -> list[tuple[str, ...]]:
+    """The leading words of every backticked line of the text that is a script line."""
+    found = []
+    for span in spans(text):
         words = span.split()
-        if len(words) == 1 and words[0] in SUBCOMMANDS:
-            found.add(words[0])
-        elif len(words) > 1 and words[0].endswith(".sh") and words[1] in SUBCOMMANDS:
-            found.add(words[1])
+        if not words or not re.fullmatch(r"[A-Z][A-Z_]{3,}", words[0]):
+            continue
+        if words[0] in NOT_OUTPUT:
+            continue
+        if words[0] == "REFUSE":
+            found.append(("REFUSE",))
+            if len(words) > 1 and re.fullmatch(r"[a-z]+(?:_[a-z]+)+", words[1]):
+                assert words[1] in all_refusal_tokens(), span
+            continue
+        if len(words) > 1 and re.fullmatch(r"[a-z_]+", words[1]):
+            found.append((words[0], words[1]))
+        else:
+            found.append((words[0],))
     return found
 
 
-def unproved_negative_claims(text: str) -> list[str]:
-    """Sentences that deny something about a subcommand and that no test or header backs."""
-    bad = []
-    for sentence in re.split(r"(?<=[.;])\s+|\n", text):
-        subs = named_subcommands(sentence)
-        if not subs or not NEGATIVE.search(sentence):
-            continue
-        if any(phrase in sentence for phrase, _, _ in CLAIMS):
-            continue
-        read_only = "writes nothing on GitHub" in sentence and subs <= set(READ_ONLY)
-        if read_only:
-            for sub in subs:
-                script, header = READ_ONLY[sub]
-                read_only = read_only and header in read(SKILL_DIR / "scripts" / script)
-        if not read_only:
-            bad.append(sentence.strip())
-    return bad
-
-
-def test_a_negative_claim_about_a_subcommand_is_pinned_or_read_only_by_header() -> None:
-    assert unproved_negative_claims(waves_text()) == []
-    assert unproved_negative_claims(read(PROMOTE_MD)) == []
-    # The three read-only claims the allow-list stands on are in the script headers.
-    for script, header in READ_ONLY.values():
-        assert header in read(SKILL_DIR / "scripts" / script), (script, header)
-
-
-def test_the_negative_gate_fails_by_default_on_an_unproved_claim() -> None:
-    assert unproved_negative_claims("`propose` does not print `X`.")
-    assert unproved_negative_claims("`scripts/file-tests.sh open ROLES` never writes.")
-    assert unproved_negative_claims("`rows` prints nothing when the parent holds rows.")
-    assert unproved_negative_claims("`build` reads no file and prints nothing.")
-    # A read-only claim of the allow-list passes, a write claim for `open` does not.
-    assert not unproved_negative_claims("`record.sh build` writes nothing on GitHub.")
-    assert unproved_negative_claims("`file-tests.sh open` writes nothing on GitHub.")
-    # A sentence that names no subcommand is not about a script.
-    assert not unproved_negative_claims("A STOP writes nothing and prints a block.")
+def test_every_line_word_the_text_keys_a_reaction_by_is_a_word_a_script_prints() -> (
+    None
+):
+    seen = set()
+    for path in text_files():
+        for words in line_words(read(path)):
+            seen.add(words)
+            assert printed_in_code(*words), (rel(path), words)
+    # The reactions of the two files that exist now are all there (the gate is not empty).
+    expected = {
+        ("ASSIGNEES", "confirmed"),
+        ("TEAM", "ok"),
+        ("TEAM", "missing"),
+        ("TEAM", "invalid"),
+        ("COLLAB",),
+        ("ASSIGN",),
+        ("NEXT", "open_pr"),
+        ("WAITING", "needs_approval"),
+        ("UNSET",),
+        ("PARENT",),
+        ("PROMOTED",),
+        ("ROWS",),
+        ("ESCALATE",),
+        ("VERDICT",),
+        ("POSTED", "record"),
+        ("RECORD", "ok"),
+        ("RECORD", "refuse"),
+        ("REFUSE",),
+    }
+    assert expected <= seen, sorted(expected - seen)
+
+
+def test_the_bare_lower_case_lines_are_in_the_code_of_the_scripts() -> None:
+    text = "\n".join(read(p) for p in text_files())
+    assert "`orphan`" in text and "`already_final record`" in text
+    assert printed_in_code("orphan")
+    assert printed_in_code("already_final", "record")
+
+
+def test_the_few_line_forms_the_text_spells_out_match_the_scripts() -> None:
+    tests_sh = "\n".join(code_lines("file-tests.sh"))
+    promote_sh = read(SCRIPTS_DIR / "promote.sh")
+    record_sh = "\n".join(code_lines("record.sh"))
+    # PARENT <P> X=<X> state=new|open, and the refusal that names P and X.
+    assert "printf 'PARENT %s X=%s state=open" in tests_sh
+    assert "printf 'PARENT %s X=%s state=new" in tests_sh
+    assert "printf 'REFUSE candidate_open P=%s X=%s" in tests_sh
+    # ROWS keeps the two counts the reaction names.
+    assert "printf 'ROWS filed=%s exists=%s orphan=%s unset=%s" in tests_sh
+    # The sha ends the POSTED record line; the other line names it commit=.
+    posted = next(ln for ln in record_sh.splitlines() if "printf 'POSTED record" in ln)
+    assert posted.rstrip().endswith('"$HEAD_SHA"')
+    already = next(
+        ln for ln in record_sh.splitlines() if "printf 'already_final record" in ln
+    )
+    assert " commit=%s" in already
+    # RECORD ok names version=, RECORD refuse names why=.
+    assert any(
+        "printf 'RECORD ok" in ln and "version=%s" in ln
+        for ln in record_sh.splitlines()
+    )
+    assert any("printf 'RECORD refuse why=" in ln for ln in record_sh.splitlines())
+    # NEXT open_pr is followed by the cd line and then the pr-submit line.
+    assert re.search(
+        r"printf 'NEXT open_pr\\n'\s*\n\s*printf 'cd %s\\n'[^\n]*\n\s*printf '/sc:pr-submit",
+        promote_sh,
+    )
+    # An ASSIGN line for the parent can say none, and a human row says none too.
+    assert "ASSIGN parent none" in tests_sh and "ASSIGN \\($r.id) none" in tests_sh
+    # The TEAM lines.
+    for word in ("ok", "missing", "invalid"):
+        assert f"printf 'TEAM {word} " in tests_sh
+
+
+def test_the_build_line_holds_the_two_numbers_of_the_text() -> None:
+    build = next(
+        ln for ln in code_lines("record.sh") if ln.startswith('"BUILD parent=')
+    )
+    found = re.search(r"passes=\\\(\.passes\) of (\d) fix_cycles=.* of (\d)\"", build)
+    assert found, build
+    passes, cycles = found.group(1), found.group(2)
+    text = read(SKILL_MD)
+    assert f"at most {cycles} fix cycles ({passes} passes)" in text
+    assert f"(at most {cycles} cycles)" in text
 
 
 # ---------------------------------------------------------------------------
-# The output-line gate: a backticked output line is a format a script prints
+# The three read-only claims, and the style of the text
 # ---------------------------------------------------------------------------
 
 
-def printf_formats(script: str) -> list[str]:
-    """The single-quoted format strings of every printf in the code of a script."""
-    code = read(SKILL_DIR / "scripts" / script)
-    return [f.replace("\\n", "") for f in re.findall(r"printf '([^']*)'", code)]
+def test_the_read_only_claims_are_worded_as_the_script_headers_word_them() -> None:
+    text = " ".join(read(SKILL_MD).split())
+    for script, phrase in READ_ONLY.items():
+        assert phrase in header_text(script), (script, phrase)
+        assert phrase in text, (script, phrase)
 
 
-def line_forms(span: str) -> list[str]:
-    """A backticked output line with its slots as %s, one form per `a|b` choice."""
-    span = re.sub(r"<[^>]*>", "%s", span)
-    choices = []
-    for word in span.split():
-        head, eq, tail = word.rpartition("=")  # state=new|open: the choice follows "="
-        choices.append([head + eq + alt for alt in tail.split("|")])
-    return [" ".join(parts) for parts in itertools.product(*choices)]
+def test_no_third_person_verb_describes_a_script_outside_the_read_only_claims() -> None:
+    for path in text_files():
+        text = without_fences(read(path))
+        for phrase in READ_ONLY.values():
+            text = text.replace(phrase, "")
+        assert BANNED_VERBS.findall(text) == [], rel(path)
 
 
-def unprinted_output_lines(text: str) -> list[str]:
-    bad = []
-    for span in re.findall(r"`([^`]+)`", text):
-        first = span.split()[0] if span.split() else ""
-        if first not in OUTPUT_LINES:
-            continue
-        formats = printf_formats(OUTPUT_LINES[first])
-        for form in line_forms(span):
-            if not any(form in fmt for fmt in formats):
-                bad.append(span)
-                break
-    return bad
+def test_no_number_but_a_wave_number_or_a_cap_and_no_minutes_figure() -> None:
+    for path in text_files():
+        text = without_fences(read(path))
+        text = re.sub(r"<[^>]*>", "", text)  # <40-hex>, <sha7>
+        text = re.sub(r"\b[A-Z]\d{1,2}C?\b", "", text)  # row ids
+        assert re.findall(r"\d+", text) and all(
+            len(n) == 1 and n in "01234" for n in re.findall(r"\d+", text)
+        ), (rel(path), sorted(set(re.findall(r"\d+", text))))
+        assert "minute" not in text.lower(), rel(path)
 
 
-def test_every_output_line_the_text_names_is_a_printf_of_the_named_script() -> None:
-    named = []
+def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
+    seen = 0
     for path in text_files():
-        text = read(path)
-        assert unprinted_output_lines(text) == [], rel(path)
-        named += [
-            s.split()[0]
-            for s in re.findall(r"`([^`]+)`", text)
-            if s.split() and s.split()[0] in OUTPUT_LINES
-        ]
-    # Every kind of line of the list is named somewhere, so the gate is not empty.
-    assert set(OUTPUT_LINES) <= set(named), sorted(set(OUTPUT_LINES) - set(named))
+        for cmd in (s for s in spans(read(path)) if s.startswith("gh ")):
+            seen += 1
+            # "gh api" alone names the tool in a sentence about the form of its path.
+            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
+                continue
+            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
+            assert ok, (rel(path), cmd)
+    assert seen >= 4
 
 
-def test_the_output_line_gate_rejects_a_format_no_script_prints() -> None:
-    assert unprinted_output_lines("`PARENT <P> state=zzz`") == ["PARENT <P> state=zzz"]
-    assert unprinted_output_lines("`PROMOTED merged=<M>`")
-    assert unprinted_output_lines("`RECORD ok commit=<sha> version=X.Y.Z parent=<n>`")
-    assert not unprinted_output_lines("`PARENT <P> X=<X> state=new|open`")
-    assert not unprinted_output_lines("`RECORD refuse why=<token>`")
+def test_the_drop_commands_list_only_open_sub_issues() -> None:
+    text = read(PROMOTE_MD)
+    assert 'select(.state == "open")' in text
+    for command in (
+        "gh pr close",
+        "git push origin --delete promote-<sha7>",
+        "gh api repos/<R>/issues/<P>/sub_issues",
+        'gh issue close <n> --repo <R> --reason "not planned"',
+        'gh issue close <P> --repo <R> --reason "not planned"',
+    ):
+        assert command in text, command

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:9 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:824 chk=n,y,n,n family=resume fix=say X comes from the open candidate parent marker (or from open run without --commit, which prints PARENT <P> X=<X> state=open) when a parent exists, and only otherwise is it --commit or the tip of development first=A1 origin=new: SKILL.md defines X as --commit else the new tip of development, so after development moves a plain rerun passes the new tip to open and gets REFUSE candidate_open; the design resume rule is missing
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:42 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:72 chk=n,y,n,n family=wording fix=change reads and writes nothing to writes nothing on GitHub (it reads GitHub and fetches origin) first=A1 origin=new: build reads GitHub and fetches so the text that says it reads nothing is false
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:56 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:158 chk=n,y,n,n family=tokens fix=write that git_old comes only from promote.sh and is seen through file-tests.sh propose and open which run check first=A1 origin=new: the row for refusals of every script names git_old which only promote.sh prints
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:9 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:824 chk=n,y,n,n family=resume fix=in Wave 1 step 0 say that when the owner gave a --commit and the printed X=<X> does not start with it, stop as candidate_open (status stopped, print the open P and X), because step 0 runs open without --commit and so the script never makes this refusal first=A2 origin=fix-induced: the text says a --commit for another sha is refused as candidate_open and design line 58 says the same, but file-tests.sh refuses only when COMMIT is passed to open, and step 0 tells the model to omit it and then skip to (d), so an owner --commit Y is silently replaced by the parent X
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:530 chk=n,y,n,n family=wording fix=say that propose prints no X when the open parent already holds the confirmed table (only ASSIGNEES confirmed P=<n>) and prints X in its CHECK_OK commit=<40-hex> line otherwise, and change the test at tests/skills/test_release_testing_protocol.py:245 with it first=A2 origin=fix-induced: the unqualified claim that propose does not print X is false because cmd_propose prints the output of promote.sh check which ends in CHECK_OK commit=<X> whenever no confirmed block exists
F3.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:557 chk=n,y,n,n family=propose-output fix=in (a) add the second case: when the team file is missing or invalid propose prints the check output then TEAM missing or TEAM invalid then one COLLAB line per push collaborator and no ASSIGN line; in (b) say the question then names no proposals and lists the COLLAB logins; add a ledger pair pinned to the TEAM missing and COLLAB tests first=A3 origin=new: SKILL.md says propose prints the TEAM line and one ASSIGN line per row but when the team file is missing or invalid the script prints TEAM missing or invalid plus COLLAB lines and no ASSIGN lines, and design D4.6 says the default team file is absent on the owner machine so the first run takes this path
F3.2 sev=blocking trigger=B2 ac=scope at=tests/skills/test_release_testing_protocol.py:188 anchor=tests/skills/test_release_testing_promote.py:169 chk=n,y,n,n family=ledger-pin fix=pin the version_not_ready row to the file case and tag case tests as well and make the ledger check that the pinned test source contains a word of the claim first=A3 origin=new: the ledger pair for the phrase on X the three version files disagree points at test_version_not_ready_entries_case which pins the entries case not the disagree case; the check only matches the def line so a pair re-pointed at another existing test survives

Saved-probe re-check hit locations (may be empty): SKILL.md:9
SKILL.md:40
SKILL.md:41
SKILL.md:42
SKILL.md:43
SKILL.md:44
SKILL.md:45
SKILL.md:55
SKILL.md:56
SKILL.md:57
SKILL.md:58
refs/promote.md:3
SKILL.md:82
SKILL.md:33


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
