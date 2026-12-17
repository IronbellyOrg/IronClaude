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
index 000000000..351f15170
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
+| `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run the same script again with `--commit <X>`, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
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
index 000000000..57ebf50bc
--- /dev/null
+++ b/tests/skills/test_release_testing_protocol.py
@@ -0,0 +1,827 @@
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
+def printing_lines(words: tuple[str, ...]) -> list[str]:
+    """``script:line`` of every code line that starts a quoted string with these words.
+
+    A string may carry the ``REFUSE `` prefix before the words (``REFUSE candidate_open P=...``).
+    """
+    phrase = re.escape(" ".join(words))
+    pattern = re.compile(rf"""['"](?:REFUSE )?{phrase}(?:[ '"\\]|$)""")
+    hits = []
+    for name in SCRIPTS:
+        for number, line in enumerate(read(SCRIPTS_DIR / name).splitlines(), 1):
+            if not line.lstrip().startswith("#") and pattern.search(line):
+                hits.append(f"{name}:{number}")
+    return hits
+
+
+def reaction_keys(key_cell: str, do_cell: str) -> list[tuple[str, ...]]:
+    """The line words a reaction row is keyed by: its first cell and each "On <line>" of its second."""
+    keys = []
+    for span in [*spans(key_cell), *re.findall(r"\bOn `([^`]+)`", do_cell)]:
+        words = []
+        for word in span.split():
+            if "<" in word or "=" in word:
+                break
+            words.append(word)
+        if words:
+            keys.append(tuple(words))
+    return keys
+
+
+def test_a_reaction_to_a_line_more_than_one_script_prints_is_true_for_each_printer() -> (
+    None
+):
+    # The phrase "without `--commit`" is the wrong generic rule: `rows` needs `--commit`.
+    for path in text_files():
+        assert "without `--commit`" not in read(path), rel(path)
+    tables = (
+        (SKILL_MD, "Reactions to a script line"),
+        (PROMOTE_MD, "Reactions of `run` and `merge`"),
+    )
+    shared = {}
+    for path, heading in tables:
+        for row in table_rows(read(path), heading):
+            do_cell = " ".join(row[1:])
+            for words in reaction_keys(row[0], do_cell):
+                printers = printing_lines(words)
+                if len(printers) > 1:
+                    shared[words] = printers
+                    assert "rerun without" not in do_cell.lower(), (
+                        rel(path),
+                        words,
+                        printers,
+                    )
+    # The gate is not empty: the refusal of an open parent printed by `open` and by `rows`.
+    assert len(shared[("candidate_open",)]) == 2, shared
+    assert {p.split(":")[0] for p in shared[("candidate_open",)]} == {"file-tests.sh"}
+    assert ("REFUSE",) in shared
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
index 104a798d9..351f15170 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -52,7 +52,7 @@ Run the command, then look at its lines. Each row is a command to this session,
 
 | On the line | Do |
 |---|---|
-| `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner: rerun without `--commit` to resume that parent, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
+| `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run the same script again with `--commit <X>`, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
 | `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
 | `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`) |
 | `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins; write one line per row id of `templates/catalogue.md` |
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 77a00ccbd..57ebf50bc 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -700,6 +700,64 @@ def test_the_few_line_forms_the_text_spells_out_match_the_scripts() -> None:
         assert f"printf 'TEAM {word} " in tests_sh
 
 
+def printing_lines(words: tuple[str, ...]) -> list[str]:
+    """``script:line`` of every code line that starts a quoted string with these words.
+
+    A string may carry the ``REFUSE `` prefix before the words (``REFUSE candidate_open P=...``).
+    """
+    phrase = re.escape(" ".join(words))
+    pattern = re.compile(rf"""['"](?:REFUSE )?{phrase}(?:[ '"\\]|$)""")
+    hits = []
+    for name in SCRIPTS:
+        for number, line in enumerate(read(SCRIPTS_DIR / name).splitlines(), 1):
+            if not line.lstrip().startswith("#") and pattern.search(line):
+                hits.append(f"{name}:{number}")
+    return hits
+
+
+def reaction_keys(key_cell: str, do_cell: str) -> list[tuple[str, ...]]:
+    """The line words a reaction row is keyed by: its first cell and each "On <line>" of its second."""
+    keys = []
+    for span in [*spans(key_cell), *re.findall(r"\bOn `([^`]+)`", do_cell)]:
+        words = []
+        for word in span.split():
+            if "<" in word or "=" in word:
+                break
+            words.append(word)
+        if words:
+            keys.append(tuple(words))
+    return keys
+
+
+def test_a_reaction_to_a_line_more_than_one_script_prints_is_true_for_each_printer() -> (
+    None
+):
+    # The phrase "without `--commit`" is the wrong generic rule: `rows` needs `--commit`.
+    for path in text_files():
+        assert "without `--commit`" not in read(path), rel(path)
+    tables = (
+        (SKILL_MD, "Reactions to a script line"),
+        (PROMOTE_MD, "Reactions of `run` and `merge`"),
+    )
+    shared = {}
+    for path, heading in tables:
+        for row in table_rows(read(path), heading):
+            do_cell = " ".join(row[1:])
+            for words in reaction_keys(row[0], do_cell):
+                printers = printing_lines(words)
+                if len(printers) > 1:
+                    shared[words] = printers
+                    assert "rerun without" not in do_cell.lower(), (
+                        rel(path),
+                        words,
+                        printers,
+                    )
+    # The gate is not empty: the refusal of an open parent printed by `open` and by `rows`.
+    assert len(shared[("candidate_open",)]) == 2, shared
+    assert {p.split(":")[0] for p in shared[("candidate_open",)]} == {"file-tests.sh"}
+    assert ("REFUSE",) in shared
+
+
 def test_the_build_line_holds_the_two_numbers_of_the_text() -> None:
     build = next(
         ln for ln in code_lines("record.sh") if ln.startswith('"BUILD parent=')

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:9 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:824 chk=n,y,n,n family=resume fix=say X comes from the open candidate parent marker (or from open run without --commit, which prints PARENT <P> X=<X> state=open) when a parent exists, and only otherwise is it --commit or the tip of development first=A1 origin=new: SKILL.md defines X as --commit else the new tip of development, so after development moves a plain rerun passes the new tip to open and gets REFUSE candidate_open; the design resume rule is missing
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:42 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:72 chk=n,y,n,n family=wording fix=change reads and writes nothing to writes nothing on GitHub (it reads GitHub and fetches origin) first=A1 origin=new: build reads GitHub and fetches so the text that says it reads nothing is false
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:56 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:158 chk=n,y,n,n family=tokens fix=write that git_old comes only from promote.sh and is seen through file-tests.sh propose and open which run check first=A1 origin=new: the row for refusals of every script names git_old which only promote.sh prints
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:9 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:824 chk=n,y,n,n family=resume fix=in Wave 1 step 0 say that when the owner gave a --commit and the printed X=<X> does not start with it, stop as candidate_open (status stopped, print the open P and X), because step 0 runs open without --commit and so the script never makes this refusal first=A2 origin=fix-induced: the text says a --commit for another sha is refused as candidate_open and design line 58 says the same, but file-tests.sh refuses only when COMMIT is passed to open, and step 0 tells the model to omit it and then skip to (d), so an owner --commit Y is silently replaced by the parent X
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:530 chk=n,y,n,n family=wording fix=say that propose prints no X when the open parent already holds the confirmed table (only ASSIGNEES confirmed P=<n>) and prints X in its CHECK_OK commit=<40-hex> line otherwise, and change the test at tests/skills/test_release_testing_protocol.py:245 with it first=A2 origin=fix-induced: the unqualified claim that propose does not print X is false because cmd_propose prints the output of promote.sh check which ends in CHECK_OK commit=<X> whenever no confirmed block exists
F3.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:557 chk=n,y,n,n family=propose-output fix=in (a) add the second case: when the team file is missing or invalid propose prints the check output then TEAM missing or TEAM invalid then one COLLAB line per push collaborator and no ASSIGN line; in (b) say the question then names no proposals and lists the COLLAB logins; add a ledger pair pinned to the TEAM missing and COLLAB tests first=A3 origin=new: SKILL.md says propose prints the TEAM line and one ASSIGN line per row but when the team file is missing or invalid the script prints TEAM missing or invalid plus COLLAB lines and no ASSIGN lines, and design D4.6 says the default team file is absent on the owner machine so the first run takes this path
F3.2 sev=blocking trigger=B2 ac=scope at=tests/skills/test_release_testing_protocol.py:188 anchor=tests/skills/test_release_testing_promote.py:169 chk=n,y,n,n family=ledger-pin fix=pin the version_not_ready row to the file case and tag case tests as well and make the ledger check that the pinned test source contains a word of the claim first=A3 origin=new: the ledger pair for the phrase on X the three version files disagree points at test_version_not_ready_entries_case which pins the entries case not the disagree case; the check only matches the def line so a pair re-pointed at another existing test survives
F4.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:1163 chk=n,y,n,n family=reaction-truth fix=word the reaction by source: from open rerun without --commit; from rows rerun with the X of the line (or say only use the X of the line) first=A4 origin=new: the REFUSE row says on candidate_open P=<P> X=<X> tell the owner to rerun without --commit to resume that parent; rows prints the same line at file-tests.sh:1180 but its need_set commit makes a rerun without --commit a usage exit 2, so the reaction is false for one of the two scripts that print the line (the reviewer cited SKILL.md:86 which is the secret_found row; the row is at line 55)

Saved-probe re-check hit locations (may be empty): SKILL.md:9
SKILL.md:40
SKILL.md:41
SKILL.md:43
SKILL.md:44
SKILL.md:45
SKILL.md:55
SKILL.md:83
refs/promote.md:3
SKILL.md:18
SKILL.md:46
SKILL.md:55
SKILL.md:59
SKILL.md:91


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
