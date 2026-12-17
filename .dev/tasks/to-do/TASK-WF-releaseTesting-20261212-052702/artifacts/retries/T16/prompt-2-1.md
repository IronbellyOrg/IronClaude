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
index 000000000..2507c5c48
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -0,0 +1,81 @@
+---
+name: sc-release-testing-protocol
+description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release. Scripts make every GitHub write after a read; the session runs the tests and writes only judgment."
+allowed-tools: Read, Write, Edit, Bash, Skill
+---
+
+# /sc:release-testing protocol
+
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. `X` is the chosen development commit. The run is re-entrant: every step reads GitHub first, so running the command again resumes an interrupted run. The open candidate parent issue is the only lock and the only state; it holds `X`. When an open candidate parent exists, `X` is the one in its marker, even after development has moved (Wave 1 step 0 reads it; a `--commit` for another sha is refused as `candidate_open`). Only when no parent exists is `X` the `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`.
+
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. `ROLES` below is `--development <d> --staging <s> --release <r>`, the three values of Wave 0; the scripts have no default for them and read no file (`record.sh check` takes only `--staging`). Run every script from the repo root.
+
+## Files of this skill
+
+| Path (skill-relative) | Loaded or used |
+|---|---|
+| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run steps, the drop commands, flow-back, where a fix's changelog line goes |
+| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the rerun rule, the fix loop and its cap, waivers, the record, `check` |
+| `templates/catalogue.md` | data read by `scripts/file-tests.sh rows` and `scripts/record.sh`: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1) |
+| `templates/parent-body.md` | rendered by `scripts/file-tests.sh open` (the candidate parent issue) |
+| `templates/test-body.md` | rendered by `scripts/file-tests.sh rows` (one issue per row) |
+| `templates/record.md` | rendered by `scripts/record.sh build` and `post` (the Release Candidate Record) |
+| `templates/result.md` | wave 4: the fixed shape of the printed result block |
+| `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
+| `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
+| `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
+
+## Repository and GitHub call rules
+
+- `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
+- This session merges nothing itself. The only merges are `scripts/promote.sh` merging the promotion and fix pull requests, as a merge commit pinned to the head it read; there is no bypass, and `--admin` is never typed. This skill never approves a pull request: a reviewer or the owner approves or merges by hand.
+- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Results are posted only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
+- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. The skill never writes to the Coder repo, never runs a `human` row, and never prints or posts a secret.
+- Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.
+
+## Waves
+
+1. **Wave 0, intake.** For each role in turn (`development`, `staging`, `release`) run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root. A missing file or key is STOP `E-NO-ROLE` with what to add; never guess a branch name. This is the only read of the identity file in the skill: the scripts take the values as arguments. Then `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call), `jq` on the path (missing is STOP `E-NO-JQ`), and `<R>` from `git remote get-url origin`. A STOP writes nothing and prints the result block with `status: stopped`.
+2. **Wave 1, promote.** Load `refs/promote.md`. (0) `scripts/file-tests.sh open ROLES` with no `--commit` finds `X`: with an open parent it repeats the settings pass on it and prints `PARENT <P> X=<X> state=open` (`X` is that `<X>`; skip to (d), the assignees are in the parent); with no parent it exits 2 with usage text on stderr and writes nothing (then `X` is the `--commit`, else the development tip, and you go on with (a)). `propose` does not print `X`. (a) `scripts/file-tests.sh propose --commit X [--team F] ROLES`: it writes nothing on GitHub (it reads GitHub and fetches `origin`); it prints the assignee proposals, or `ASSIGNEES confirmed P=<n>` when the open parent already holds the confirmed table. (b) Unless it printed `ASSIGNEES confirmed`, ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: any row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`. A login with no push access is refused (`assignee_refused`), and only then is the owner asked again, naming that login. (c) `scripts/file-tests.sh open --commit X --assignees <file> ROLES` finds or creates the parent and prints `PARENT <P> X=<X> state=new|open`. (d) `scripts/promote.sh run --parent <P> --commit X ROLES` pushes the bookmark and stops `NEXT open_pr`; run the two commands it prints (the second is the `/sc:pr-submit` line), then run `promote.sh run` again for CI, approval, the pinned merge and the check of the result. It ends `PROMOTED commit=<M> source=<X> pr=<n>`.
+3. **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit X ROLES` files one issue per catalogue row and sets every setting of each; its last line is `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>`, and the exit code is 0 only when `orphan` and `unset` are 0. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <f> --commit <sha> ROLES`, and list the open `human` rows in the result block.
+4. **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). `scripts/promote.sh merge --pr <n> ROLES` waits for the checks, then merges pinned to the head or stops `WAITING needs_approval pr=<n>`. Settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes), then `build` prints `ESCALATE` and the owner decides. Never run a fourth pass.
+5. **Wave 4, record.** `scripts/record.sh build ROLES` writes nothing on GitHub (it reads GitHub and fetches `origin`; exit 0 `PASS`, 10 `FAIL`, 11 `ESCALATE`). Show it in plain words, every Blocking, waived and Medium item first, ask once whether to file one follow-up issue for the Medium findings, then ask the owner for go or no-go in chat. Only then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always allowed). Then run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` once and print its line in the result block.
+
+## Return contract
+
+Print the block of `templates/result.md` last, also after a stop; every key stays, none is added, and `next` is the last. `status` is `complete` when a record was posted and `check` ran, `partial` when the run waits on a person (approval, open `human` rows, the owner's answer, `ESCALATE`), `stopped` when a STOP code or a refusal ended it (the code or token goes in `stop`, else `none`). `record_check` is the `RECORD ...` line or `not_run`. `next` is `/sc:release X.Y.Z` only after a line `RECORD ok`, otherwise `none`.
+
+## Error handling
+
+| Scenario | Behavior |
+|---|---|
+| Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing is written |
+| `gh auth status` fails | STOP `E-GH-AUTH`, before any other `gh` call |
+| `jq` missing | STOP `E-NO-JQ` |
+| Any script prints `REFUSE <token>: <advice>` (exit 1) | Not a STOP code: end the wave, say the advice in plain words, write nothing by hand; status `stopped`, the token in `stop` |
+| Refusals of every script | `gh_failed`, `no_origin` |
+| Refusals of `promote.sh` | `git_old` (git older than 2.38; `file-tests.sh propose` and `open` show it too when they run `promote.sh check`), `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained`, `checks_not_green`, `pr_head_moved`, `tree_differs` (`refs/promote.md`) |
+| Refusals of `file-tests.sh` | `candidate_open`, `no_assignees`, `assignee_refused`, `no_parent`, `no_steps`, `bad_catalogue`, `too_many_rows` |
+| Refusals of `record.sh` | `bad_form`, `safety_floor`, `stale_head`, `secret_found`, `scan_failed`, `pass_cap`, `no_parent`, `no_row`, `candidate_open`, `not_pass`, `no_staging` |
+| `UNSET ...` or `orphan` (exit 1 of `open` or `rows`) | A setting or a row did not take: stop, report every line, run again after a person fixes it |
+| `NEXT open_pr`, `WAITING needs_approval pr=<n>` (exit 1) | Stops, not refusals: run the printed commands, or tell the owner which pull request needs an approval or a hand merge (a person's act), then run the same command again: it reads the new state |
+| `record.sh check` prints `RECORD refuse why=<token>` (`none`, `head_moved`, `not_go` or `unreadable`) | `next` is `none`; say why in plain words |
+| `secret_found` or a clean scan of `record.sh result` | The scan is best effort, not proof: `comment_scan.py` first, then the script's own environment-dump test, and each misses some forms. Never copy an environment value or a token into an evidence file, and read the file once before posting: a secret on a public issue cannot be taken back |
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
+- Merge anything itself, approve a pull request, type `--admin`, or push anywhere but `origin`.
+- Type a branch name, or read the identity file anywhere but Wave 0.
+- Run a `human` row, waive a `safety` row, or record a `PASS` over an open Blocking finding.
+- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
+- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
+- Start a fourth pass on one candidate, or write to the Coder repo.
+- Print or post a secret.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
new file mode 100644
index 000000000..156ee7cb4
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -0,0 +1,44 @@
+# Promotion: refusals, run steps, dropping a candidate, flow-back
+
+Loaded in wave 1 of `SKILL.md`. `scripts/promote.sh` puts `X` (a development commit) on the staging branch as a merge commit made through a pull request. It reads before every write, prints `already_final` for work already done, and never approves a pull request or bypasses a rule.
+
+## The six refusals of `check`
+
+`promote.sh check` writes nothing on GitHub (it reads GitHub and fetches `origin`) and runs in this order; `open` runs it before anything is written and `run` repeats it before the merge. Each refusal prints what to do; say it in plain words. Generic refusals: `gh_failed` (the line says what gh said), `git_old` (needs git 2.38 or newer), `no_origin`.
+
+| # | Token | Meaning |
+|---|---|---|
+| 1 | `no_staging` | the staging branch does not exist on `origin`: it is a prerequisite of this skill |
+| 2 | `not_on_development` | `X` is not a commit of the development branch of `origin` |
+| 3 | `already_on_staging` | `X` is already on staging: there is nothing to promote |
+| 4 | `version_not_ready` | on `X` the three version files disagree, `## [Unreleased]` still holds entries, or the tag exists: the line names `/sc:release-prep V` and, after a prep merge that development has moved past, `--commit <that sha>` |
+| 5 | `staging_differs` | merging `X` into staging would not give exactly the tree of `X` (staging holds changes development lacks): flow-back first |
+| 6 | `release_not_contained` | the release branch holds something `X` lacks: merge it into development, pick a newer commit |
+
+## The run steps
+
+`promote.sh run --parent <P> --commit X ROLES` does these in order, each after a read:
+
+1. Bookmark: push `promote-<sha7>` at `X`, and make a temporary checkout of it (a checkout the script creates and removes itself; yours is never switched).
+2. Open the pull request: when there is none it prints `NEXT open_pr` with two commands (`cd` into the temporary checkout, then `/sc:pr-submit --monitor 3 --frozen-head --head promote-<sha7> --base <staging> ...` naming parent `#P` in the body) and stops. Run them, then run again.
+3. Wait for CI (at most 30 minutes; the `Tests` workflow must be listed and green): else `checks_not_green`. Findings of the frozen pull request become `FINDING` lines on row R1; fixes go as separate pull requests into staging.
+4. Merge as a merge commit pinned to the head `X`: a head that is not `X` is `pr_head_moved`; without approval it prints `WAITING needs_approval pr=<n>` (exit 1). A reviewer or the owner approves or merges by hand; the same command then reads the merged state.
+5. Verify: the merge commit must have `X` as second parent and the tree of `X`, else `tree_differs` (do not release it; the owner decides).
+6. Clean up the bookmark and the checkout (a warning on failure, never a refusal). It prints `PROMOTED commit=<M> source=<X> pr=<n>`.
+
+## Dropping a candidate
+
+Only when the owner says so in chat; there is no flag. If fixes were merged into staging, do the flow-back below first. Four commands, in order:
+
+1. If the promotion pull request is open: `gh pr close <n> --repo <R> --comment "<why>"`.
+2. Delete the bookmark: `git push origin --delete promote-<sha7>`, and `git worktree remove <tmp-folder>` when the script left its checkout.
+3. Close the open sub-issues: list them with `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[].number'`, then `gh issue close <n> --repo <R> --reason "not planned"` for each.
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
index 000000000..7abcce38b
--- /dev/null
+++ b/tests/skills/test_release_testing_protocol.py
@@ -0,0 +1,347 @@
+"""Structure tests for the text of the sc-release-testing-protocol skill.
+
+These read the files of the skill folder and check the shape: frontmatter, line caps,
+the files table, every path and row id the text names, the identity file read in
+``SKILL.md`` only, no branch name anywhere, and that every refusal token a script
+prints is named in the skill text. The scripts themselves are tested in
+``test_release_testing_promote.py``, ``test_release_testing_file_tests.py`` and
+``test_release_testing_record.py``; the templates in
+``test_release_testing_templates.py``.
+
+``refs/run.md`` is written by the next task. Until it exists it is named in the files
+table and is the one path allowed to be missing (``PENDING``); once it exists it is
+checked like any other file, and the refusal tokens are then also looked for in it.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import pytest
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
+SKILL_MD = SKILL_DIR / "SKILL.md"
+PROMOTE_MD = SKILL_DIR / "refs" / "promote.md"
+RUN_MD = SKILL_DIR / "refs" / "run.md"
+SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
+CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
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
+def frontmatter(text: str) -> dict[str, str]:
+    assert text.startswith("---\n")
+    head = text[4:].split("\n---\n", 1)[0]
+    pairs = (line.partition(":") for line in head.splitlines())
+    return {key.strip(): value.strip() for key, _, value in pairs}
+
+
+def table_paths(text: str) -> set[str]:
+    start = text.index("## Files of this skill")
+    end = text.index("\n## ", start + 1)
+    return set(re.findall(r"^\| `([^`]+)` \|", text[start:end], re.M))
+
+
+def catalogue_ids() -> set[str]:
+    ids = re.findall(r"^\| ([A-Z][0-9A-Za-z]*) \|", read(CATALOGUE), re.M)
+    return set(ids)
+
+
+def script_refusal_tokens() -> dict[str, set[str]]:
+    """Every refusal token each script prints (a token always holds an underscore)."""
+    found = {}
+    for name in SCRIPTS:
+        text = read(SKILL_DIR / "scripts" / name)
+        found[name] = set(
+            re.findall(r"\b(?:refuse|REFUSE) ([a-z]+(?:_[a-z]+)+)\b", text)
+        )
+    return found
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
+    named = table_paths(read(SKILL_MD))
+    on_disk = {rel(p) for p in skill_files()} - {"SKILL.md"}
+    expected_missing = PENDING - on_disk
+    assert sorted(n for n in named if n not in on_disk) == sorted(expected_missing)
+    assert sorted(on_disk - named) == []
+    for script in SCRIPTS:
+        assert f"scripts/{script}" in named
+    assert "templates/result.md" in named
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
+def test_every_row_id_named_exists_in_the_catalogue() -> None:
+    ids = catalogue_ids()
+    assert {"G01", "C1", "R1", "A6"} <= ids
+    pattern = re.compile(r"\b(?:G\d{2}C?|[CBUAPR]\d)\b")
+    named = set()
+    for path in text_files():
+        named |= set(pattern.findall(read(path)))
+    assert named, "the skill text names no row id"
+    assert sorted(named - ids) == []
+
+
+def test_only_skill_md_reads_the_identity_file() -> None:
+    text = read(SKILL_MD)
+    assert "git config -f .github/branch-roles.conf --get roles.<role>" in text
+    assert "E-NO-ROLE" in text
+    for role in ("development", "staging", "release"):
+        assert f"--{role} <" in text
+    for path in skill_files():
+        if path == SKILL_MD:
+            continue
+        assert "branch-roles" not in read(path), rel(path)
+    for name in SCRIPTS:
+        assert "branch-roles" not in read(SKILL_DIR / "scripts" / name)
+
+
+def test_no_file_of_the_skill_types_a_branch_name() -> None:
+    # The names are joined from parts so that this file types none of them either.
+    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
+    for path in skill_files():
+        found = re.findall(rf"\b(?:{names})\b", read(path))
+        assert found == [], rel(path)
+
+
+def test_no_dash_characters_in_the_skill_or_this_test() -> None:
+    for path in [*skill_files(), Path(__file__)]:
+        text = read(path)
+        assert EM_DASH not in text and EN_DASH not in text, path.name
+
+
+def test_stop_codes_are_exactly_the_three_of_wave_0() -> None:
+    text = read(SKILL_MD)
+    assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", text)) == STOP_CODES
+    for path in text_files():
+        assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", read(path))) <= STOP_CODES
+
+
+def test_every_refusal_token_a_script_prints_is_named_in_the_skill_text() -> None:
+    # SKILL.md and refs/promote.md now; refs/run.md as well once it exists.
+    text = "\n".join(read(p) for p in text_files())
+    by_script = script_refusal_tokens()
+    for name, tokens in by_script.items():
+        assert tokens, name
+        missing = sorted(t for t in tokens if f"`{t}`" not in text)
+        assert missing == [], (name, missing)
+    skill = read(SKILL_MD)
+    for token in by_script["file-tests.sh"] | by_script["record.sh"]:
+        assert f"`{token}`" in skill, token
+    for token in by_script["promote.sh"]:
+        assert f"`{token}`" in skill or f"`{token}`" in read(PROMOTE_MD), token
+
+
+def printed_tokens() -> dict[str, set[str]]:
+    """Refusal tokens each script can print: its own, and those of a script it sources."""
+    own = script_refusal_tokens()
+    found = {}
+    for name, tokens in own.items():
+        sourced = 'file-tests.sh"' in read(SKILL_DIR / "scripts" / name)
+        found[name] = tokens | (own["file-tests.sh"] if sourced else set())
+    return found
+
+
+def error_row(text: str, first_cell: str) -> str:
+    rows = [ln for ln in text.splitlines() if ln.startswith(f"| {first_cell} |")]
+    assert len(rows) == 1, first_cell
+    return rows[0]
+
+
+def test_every_script_row_names_only_tokens_all_three_scripts_print() -> None:
+    row = error_row(read(SKILL_MD), "Refusals of every script")
+    named = set(re.findall(r"`([a-z]+(?:_[a-z]+)+)`", row))
+    assert {"gh_failed", "no_origin"} <= named
+    for name, tokens in printed_tokens().items():
+        assert named <= tokens, (name, sorted(named - tokens))
+
+
+def test_git_old_is_named_only_with_promote_sh_which_prints_it() -> None:
+    printed = printed_tokens()
+    assert [n for n, t in printed.items() if "git_old" in t] == ["promote.sh"]
+    text = read(SKILL_MD)
+    assert "git_old" not in error_row(text, "Refusals of every script")
+    row = error_row(text, "Refusals of `promote.sh`")
+    assert "`git_old`" in row
+    assert "`file-tests.sh propose` and `open`" in row and "promote.sh check" in row
+    assert [ln for ln in text.splitlines() if "git_old" in ln] == [row]
+
+
+def test_the_resume_rule_takes_x_from_the_open_parent_marker() -> None:
+    text = read(SKILL_MD)
+    intro = next(ln for ln in text.splitlines() if ln.startswith("The command ("))
+    assert "When an open candidate parent exists, `X` is the one in its marker" in intro
+    assert "even after development has moved" in intro
+    assert "`candidate_open`" in intro
+    assert "Only when no parent exists is `X` the `--commit`" in intro
+    wave1 = next(ln for ln in text.splitlines() if "**Wave 1, promote.**" in ln)
+    assert "(0) `scripts/file-tests.sh open ROLES` with no `--commit`" in wave1
+    assert "`PARENT <P> X=<X> state=open`" in wave1
+    assert "`propose` does not print `X`" in wave1
+    # What the text says the scripts do is what their headers say.
+    tests_sh = read(SKILL_DIR / "scripts" / "file-tests.sh")
+    assert "file-tests.sh open [--commit <X>]" in tests_sh
+    assert "file-tests.sh propose --commit <X>" in tests_sh
+    assert "printf 'PARENT %s X=%s state=open\\n'" in tests_sh
+    assert "REFUSE candidate_open P=%s X=%s" in tests_sh
+
+
+def test_read_only_scripts_read_github_and_fetch_origin() -> None:
+    skill = read(SKILL_MD)
+    build = next(ln for ln in skill.splitlines() if "**Wave 4, record.**" in ln)
+    assert "`scripts/record.sh build ROLES` writes nothing on GitHub" in build
+    assert "reads GitHub and fetches `origin`" in build
+    propose = next(ln for ln in skill.splitlines() if "**Wave 1, promote.**" in ln)
+    assert "writes nothing on GitHub (it reads GitHub and fetches `origin`)" in propose
+    check = next(ln for ln in read(PROMOTE_MD).splitlines() if "promote.sh check" in ln)
+    assert "writes nothing on GitHub (it reads GitHub and fetches `origin`)" in check
+    for path in text_files():
+        assert "reads and writes nothing" not in read(path), rel(path)
+    # The scripts really fetch (the claim above is true to their headers).
+    assert "fetches origin" in read(SKILL_DIR / "scripts" / "record.sh")
+    assert "git fetch --no-tags origin" in read(SKILL_DIR / "scripts" / "promote.sh")
+    row = error_row(skill, "`gh auth status` fails")
+    assert "before any other `gh` call" in row
+
+
+def test_the_six_refusals_of_check_are_in_promote_md_in_order() -> None:
+    text = read(PROMOTE_MD)
+    order = [
+        "no_staging",
+        "not_on_development",
+        "already_on_staging",
+        "version_not_ready",
+        "staging_differs",
+        "release_not_contained",
+    ]
+    rows = re.findall(r"^\| \d \| `([a-z_]+)` \|", text, re.M)
+    assert rows == order
+
+
+def test_the_check_why_tokens_and_the_stops_are_named() -> None:
+    script = read(SKILL_DIR / "scripts" / "record.sh")
+    found = re.search(r"RECORD refuse why=<([a-z_|]+)>", script)
+    assert found
+    skill = read(SKILL_MD)
+    for token in found.group(1).split("|"):
+        assert f"`{token}`" in skill, token
+    for stop in ("NEXT open_pr", "WAITING needs_approval", "UNSET", "ESCALATE"):
+        assert stop in skill, stop
+    assert "ASSIGNEES confirmed" in skill
+
+
+def test_the_secret_scan_is_described_as_best_effort() -> None:
+    text = read(SKILL_MD)
+    assert "best effort" in text
+    assert "comment_scan.py" in text
+
+
+def test_every_script_call_in_waves_carries_the_roles_except_check() -> None:
+    text = read(SKILL_MD)
+    waves = text[text.index("## Waves") : text.index("## Return contract")]
+    calls = re.findall(r"`(scripts/(?:promote|file-tests|record)\.sh [^`]+)`", waves)
+    assert len(calls) >= 8
+    for call in calls:
+        if call.startswith("scripts/record.sh check"):
+            assert "--staging" in call and "--development" not in call
+        else:
+            assert call.rstrip().endswith("ROLES"), call
+
+
+def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
+    for path in (SKILL_MD, PROMOTE_MD):
+        for cmd in re.findall(r"`(gh [^`]+)`", read(path)):
+            # "gh api" alone is the name of the tool in a sentence about its path.
+            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
+                continue
+            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
+            assert ok, (rel(path), cmd)
+
+
+def test_the_result_block_is_the_template_and_its_last_key_is_next() -> None:
+    text = read(SKILL_MD)
+    assert "`templates/result.md`" in text
+    assert "`next` is the last" in text
+    assert "/sc:release X.Y.Z" in text and "RECORD ok" in text
+
+
+@pytest.mark.parametrize("name", SCRIPTS)
+def test_the_scripts_take_the_roles_as_arguments(name: str) -> None:
+    text = read(SKILL_DIR / "scripts" / name)
+    for role in ("--development", "--staging"):
+        assert role in text

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index e7b62885a..2507c5c48 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -6,7 +6,7 @@ allowed-tools: Read, Write, Edit, Bash, Skill
 
 # /sc:release-testing protocol
 
-The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. `X` is the chosen development commit: `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`. The run is re-entrant: every step reads GitHub first, so running the command again resumes an interrupted run. The open candidate parent issue is the only lock and the only state; it holds `X`.
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. `X` is the chosen development commit. The run is re-entrant: every step reads GitHub first, so running the command again resumes an interrupted run. The open candidate parent issue is the only lock and the only state; it holds `X`. When an open candidate parent exists, `X` is the one in its marker, even after development has moved (Wave 1 step 0 reads it; a `--commit` for another sha is refused as `candidate_open`). Only when no parent exists is `X` the `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`.
 
 `<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. `ROLES` below is `--development <d> --staging <s> --release <r>`, the three values of Wave 0; the scripts have no default for them and read no file (`record.sh check` takes only `--staging`). Run every script from the repo root.
 
@@ -36,10 +36,10 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 ## Waves
 
 1. **Wave 0, intake.** For each role in turn (`development`, `staging`, `release`) run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root. A missing file or key is STOP `E-NO-ROLE` with what to add; never guess a branch name. This is the only read of the identity file in the skill: the scripts take the values as arguments. Then `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call), `jq` on the path (missing is STOP `E-NO-JQ`), and `<R>` from `git remote get-url origin`. A STOP writes nothing and prints the result block with `status: stopped`.
-2. **Wave 1, promote.** Load `refs/promote.md`. (a) `scripts/file-tests.sh propose --commit X [--team F] ROLES`: read-only; it prints the assignee proposals, or `ASSIGNEES confirmed P=<n>` when the open parent already holds the confirmed table. (b) Unless it printed `ASSIGNEES confirmed`, ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: any row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`. A login with no push access is refused (`assignee_refused`), and only then is the owner asked again, naming that login. (c) `scripts/file-tests.sh open --commit X --assignees <file> ROLES` finds or creates the parent and prints `PARENT <P> X=<X> state=new|open`. (d) `scripts/promote.sh run --parent <P> --commit X ROLES` pushes the bookmark and stops `NEXT open_pr`; run the two commands it prints (the second is the `/sc:pr-submit` line), then run `promote.sh run` again for CI, approval, the pinned merge and the check of the result. It ends `PROMOTED commit=<M> source=<X> pr=<n>`.
+2. **Wave 1, promote.** Load `refs/promote.md`. (0) `scripts/file-tests.sh open ROLES` with no `--commit` finds `X`: with an open parent it repeats the settings pass on it and prints `PARENT <P> X=<X> state=open` (`X` is that `<X>`; skip to (d), the assignees are in the parent); with no parent it exits 2 with usage text on stderr and writes nothing (then `X` is the `--commit`, else the development tip, and you go on with (a)). `propose` does not print `X`. (a) `scripts/file-tests.sh propose --commit X [--team F] ROLES`: it writes nothing on GitHub (it reads GitHub and fetches `origin`); it prints the assignee proposals, or `ASSIGNEES confirmed P=<n>` when the open parent already holds the confirmed table. (b) Unless it printed `ASSIGNEES confirmed`, ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: any row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`. A login with no push access is refused (`assignee_refused`), and only then is the owner asked again, naming that login. (c) `scripts/file-tests.sh open --commit X --assignees <file> ROLES` finds or creates the parent and prints `PARENT <P> X=<X> state=new|open`. (d) `scripts/promote.sh run --parent <P> --commit X ROLES` pushes the bookmark and stops `NEXT open_pr`; run the two commands it prints (the second is the `/sc:pr-submit` line), then run `promote.sh run` again for CI, approval, the pinned merge and the check of the result. It ends `PROMOTED commit=<M> source=<X> pr=<n>`.
 3. **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit X ROLES` files one issue per catalogue row and sets every setting of each; its last line is `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>`, and the exit code is 0 only when `orphan` and `unset` are 0. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <f> --commit <sha> ROLES`, and list the open `human` rows in the result block.
 4. **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). `scripts/promote.sh merge --pr <n> ROLES` waits for the checks, then merges pinned to the head or stops `WAITING needs_approval pr=<n>`. Settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes), then `build` prints `ESCALATE` and the owner decides. Never run a fourth pass.
-5. **Wave 4, record.** `scripts/record.sh build ROLES` reads and writes nothing (exit 0 `PASS`, 10 `FAIL`, 11 `ESCALATE`). Show it in plain words, every Blocking, waived and Medium item first, ask once whether to file one follow-up issue for the Medium findings, then ask the owner for go or no-go in chat. Only then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always allowed). Then run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` once and print its line in the result block.
+5. **Wave 4, record.** `scripts/record.sh build ROLES` writes nothing on GitHub (it reads GitHub and fetches `origin`; exit 0 `PASS`, 10 `FAIL`, 11 `ESCALATE`). Show it in plain words, every Blocking, waived and Medium item first, ask once whether to file one follow-up issue for the Medium findings, then ask the owner for go or no-go in chat. Only then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always allowed). Then run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` once and print its line in the result block.
 
 ## Return contract
 
@@ -50,11 +50,11 @@ Print the block of `templates/result.md` last, also after a stop; every key stay
 | Scenario | Behavior |
 |---|---|
 | Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing is written |
-| `gh auth status` fails | STOP `E-GH-AUTH`, before any other call |
+| `gh auth status` fails | STOP `E-GH-AUTH`, before any other `gh` call |
 | `jq` missing | STOP `E-NO-JQ` |
 | Any script prints `REFUSE <token>: <advice>` (exit 1) | Not a STOP code: end the wave, say the advice in plain words, write nothing by hand; status `stopped`, the token in `stop` |
-| Refusals of every script | `gh_failed`, `git_old`, `no_origin` |
-| Refusals of `promote.sh` | `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained`, `checks_not_green`, `pr_head_moved`, `tree_differs` (`refs/promote.md`) |
+| Refusals of every script | `gh_failed`, `no_origin` |
+| Refusals of `promote.sh` | `git_old` (git older than 2.38; `file-tests.sh propose` and `open` show it too when they run `promote.sh check`), `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained`, `checks_not_green`, `pr_head_moved`, `tree_differs` (`refs/promote.md`) |
 | Refusals of `file-tests.sh` | `candidate_open`, `no_assignees`, `assignee_refused`, `no_parent`, `no_steps`, `bad_catalogue`, `too_many_rows` |
 | Refusals of `record.sh` | `bad_form`, `safety_floor`, `stale_head`, `secret_found`, `scan_failed`, `pass_cap`, `no_parent`, `no_row`, `candidate_open`, `not_pass`, `no_staging` |
 | `UNSET ...` or `orphan` (exit 1 of `open` or `rows`) | A setting or a row did not take: stop, report every line, run again after a person fixes it |
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
index abc2428d1..156ee7cb4 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -4,7 +4,7 @@ Loaded in wave 1 of `SKILL.md`. `scripts/promote.sh` puts `X` (a development com
 
 ## The six refusals of `check`
 
-`promote.sh check` is read-only and runs in this order; `open` runs it before anything is written and `run` repeats it before the merge. Each refusal prints what to do; say it in plain words. Generic refusals: `gh_failed` (the line says what gh said), `git_old` (needs git 2.38 or newer), `no_origin`.
+`promote.sh check` writes nothing on GitHub (it reads GitHub and fetches `origin`) and runs in this order; `open` runs it before anything is written and `run` repeats it before the merge. Each refusal prints what to do; say it in plain words. Generic refusals: `gh_failed` (the line says what gh said), `git_old` (needs git 2.38 or newer), `no_origin`.
 
 | # | Token | Meaning |
 |---|---|---|
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 5d3640f1c..7abcce38b 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -207,6 +207,78 @@ def test_every_refusal_token_a_script_prints_is_named_in_the_skill_text() -> Non
         assert f"`{token}`" in skill or f"`{token}`" in read(PROMOTE_MD), token
 
 
+def printed_tokens() -> dict[str, set[str]]:
+    """Refusal tokens each script can print: its own, and those of a script it sources."""
+    own = script_refusal_tokens()
+    found = {}
+    for name, tokens in own.items():
+        sourced = 'file-tests.sh"' in read(SKILL_DIR / "scripts" / name)
+        found[name] = tokens | (own["file-tests.sh"] if sourced else set())
+    return found
+
+
+def error_row(text: str, first_cell: str) -> str:
+    rows = [ln for ln in text.splitlines() if ln.startswith(f"| {first_cell} |")]
+    assert len(rows) == 1, first_cell
+    return rows[0]
+
+
+def test_every_script_row_names_only_tokens_all_three_scripts_print() -> None:
+    row = error_row(read(SKILL_MD), "Refusals of every script")
+    named = set(re.findall(r"`([a-z]+(?:_[a-z]+)+)`", row))
+    assert {"gh_failed", "no_origin"} <= named
+    for name, tokens in printed_tokens().items():
+        assert named <= tokens, (name, sorted(named - tokens))
+
+
+def test_git_old_is_named_only_with_promote_sh_which_prints_it() -> None:
+    printed = printed_tokens()
+    assert [n for n, t in printed.items() if "git_old" in t] == ["promote.sh"]
+    text = read(SKILL_MD)
+    assert "git_old" not in error_row(text, "Refusals of every script")
+    row = error_row(text, "Refusals of `promote.sh`")
+    assert "`git_old`" in row
+    assert "`file-tests.sh propose` and `open`" in row and "promote.sh check" in row
+    assert [ln for ln in text.splitlines() if "git_old" in ln] == [row]
+
+
+def test_the_resume_rule_takes_x_from_the_open_parent_marker() -> None:
+    text = read(SKILL_MD)
+    intro = next(ln for ln in text.splitlines() if ln.startswith("The command ("))
+    assert "When an open candidate parent exists, `X` is the one in its marker" in intro
+    assert "even after development has moved" in intro
+    assert "`candidate_open`" in intro
+    assert "Only when no parent exists is `X` the `--commit`" in intro
+    wave1 = next(ln for ln in text.splitlines() if "**Wave 1, promote.**" in ln)
+    assert "(0) `scripts/file-tests.sh open ROLES` with no `--commit`" in wave1
+    assert "`PARENT <P> X=<X> state=open`" in wave1
+    assert "`propose` does not print `X`" in wave1
+    # What the text says the scripts do is what their headers say.
+    tests_sh = read(SKILL_DIR / "scripts" / "file-tests.sh")
+    assert "file-tests.sh open [--commit <X>]" in tests_sh
+    assert "file-tests.sh propose --commit <X>" in tests_sh
+    assert "printf 'PARENT %s X=%s state=open\\n'" in tests_sh
+    assert "REFUSE candidate_open P=%s X=%s" in tests_sh
+
+
+def test_read_only_scripts_read_github_and_fetch_origin() -> None:
+    skill = read(SKILL_MD)
+    build = next(ln for ln in skill.splitlines() if "**Wave 4, record.**" in ln)
+    assert "`scripts/record.sh build ROLES` writes nothing on GitHub" in build
+    assert "reads GitHub and fetches `origin`" in build
+    propose = next(ln for ln in skill.splitlines() if "**Wave 1, promote.**" in ln)
+    assert "writes nothing on GitHub (it reads GitHub and fetches `origin`)" in propose
+    check = next(ln for ln in read(PROMOTE_MD).splitlines() if "promote.sh check" in ln)
+    assert "writes nothing on GitHub (it reads GitHub and fetches `origin`)" in check
+    for path in text_files():
+        assert "reads and writes nothing" not in read(path), rel(path)
+    # The scripts really fetch (the claim above is true to their headers).
+    assert "fetches origin" in read(SKILL_DIR / "scripts" / "record.sh")
+    assert "git fetch --no-tags origin" in read(SKILL_DIR / "scripts" / "promote.sh")
+    row = error_row(skill, "`gh auth status` fails")
+    assert "before any other `gh` call" in row
+
+
 def test_the_six_refusals_of_check_are_in_promote_md_in_order() -> None:
     text = read(PROMOTE_MD)
     order = [

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:9 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:824 chk=n,y,n,n family=resume fix=say X comes from the open candidate parent marker (or from open run without --commit, which prints PARENT <P> X=<X> state=open) when a parent exists, and only otherwise is it --commit or the tip of development first=A1 origin=new: SKILL.md defines X as --commit else the new tip of development, so after development moves a plain rerun passes the new tip to open and gets REFUSE candidate_open; the design resume rule is missing
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:42 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:72 chk=n,y,n,n family=wording fix=change reads and writes nothing to writes nothing on GitHub (it reads GitHub and fetches origin) first=A1 origin=new: build reads GitHub and fetches so the text that says it reads nothing is false
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:56 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:158 chk=n,y,n,n family=tokens fix=write that git_old comes only from promote.sh and is seen through file-tests.sh propose and open which run check first=A1 origin=new: the row for refusals of every script names git_old which only promote.sh prints

Saved-probe re-check hit locations (may be empty): SKILL.md:9
SKILL.md:39
SKILL.md:40
refs/promote.md:14
refs/promote.md:20
38:1. **Wave 0, intake.** For each role in turn (`development`, `staging`, `release`) run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root. A missing file or key is STOP `E-NO-ROLE` with what to add; never guess a branch name. This is the only read of the identity file in the skill
39:2. **Wave 1, promote.** Load `refs/promote.md`. (0) `scripts/file-tests.sh open ROLES` with no `--commit` finds `X`
42:5. **Wave 4, record.** `scripts/record.sh build ROLES` writes nothing on GitHub (it reads GitHub and fetches `origin`; exit 0 `PASS`, 10 `FAIL`, 11 `ESCALATE`). Show it in plain words, every Blocking, waived and Medium item first, ask once whether to file one follow-up issue for the Medium findings, then ask the owner for go or no-go in chat. Only then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always allowed). Then run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` once and print its line in the result block.
53:| `gh auth status` fails | STOP `E-GH-AUTH`, before any other `gh` call |
SKILL.md:56
SKILL.md:57
refs/promote.md:7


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
