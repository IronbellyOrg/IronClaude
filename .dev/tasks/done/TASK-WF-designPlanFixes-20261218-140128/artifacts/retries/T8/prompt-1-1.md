a235a56b0c3d0667f630a06fb3c0921bc4450ff9
Review one task for spec compliance.

Task brief: ## Task 8: Edit the Wave steps, reactions and error tables of `SKILL.md` and the generic protocol tests

Depends on: Task 7

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1) and the matching generic tests in `tests/skills/test_release_testing_protocol.py`, tests first. In `SKILL.md`: below the origin-only rule (line 44) add the one exception sentence for `scripts/build-template.sh` on its own new physical line, a separate line and not appended to line 44, which stays byte-identical because `tests/skills/test_worker_contract.py` keys on that exact stripped line (MR-1); that new line holds none of the audited write verbs (`gh api`, `gh pr`, `git add`, `git commit`, `git push`, `git merge`, `git stash`, `git update-ref`, `git worktree`), and the new script header, the new `refs/promote.md` section and the command text add no line holding those verbs either (MR-1); change line 48 to "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret."; in the Wave 1 row (line 64) add `build-template.sh run` to Commands and change Ends when to say the build of step (e) is launched in the background; add Wave 1 step (e) after step (d) (line 78) with the exact text of section 4.1; add the Wave 2 sentence (line 79) and the Wave 3 sentence (line 80) of section 4.1 (one build per fix cycle for the last `commit=`, started after an earlier session-started build has ended); change the reaction row `PROMOTED | Go to Wave 2` (line 100) to say: run step (e) of Wave 1, then go to Wave 2; add the one `TEMPLATE_BUILD` row to the "Reactions to a script line" table and the one error-table row with the Stops? cell `No`, both written with the full forms `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain` and never a lone backticked `not_started`. The text states no bound number and prints no command for a person; it says in words that a person with template admin rights makes the version active and updates the test workspace.

Generic test changes, each made here because this task causes the failure: `SCRIPTS` (line 56) and `COMMAND` (line 119) include `build-template`; `PLACEHOLDERS` (lines 106 to 118) gains `<M>`, `<CODER_REPO>`, `<CODER_WORKFLOW>` and `<CODER_REF>`; `placeholder_values` (line 805) and `concrete` (line 823) give them values so the step (e) command line runs through the real script; `command_forms` (line 791) and `commands_of_text` (line 233, whose two patterns at lines 244 to 254 name the script list) match `build-template`; the assertion that every command line carries `ROLES` (line 848) excepts `build-template.sh`; `len(arms) == 10` (line 899) becomes 11; the refusal-token assertion `for name, own in refusal_tokens().items(): assert own, name` (lines 936 to 937) excepts `build-template.sh`, which prints no REFUSE line by design (section 3.4); the line-word and key-word tests (lines 1012 to 1019 and 1298 to 1302) are checked against the quoted literals of the script. Add the new text tests: step (e) fires only on `PROMOTED`, takes `commit=` and never `source=`; the `PROMOTED` row sends the session to step (e) then Wave 2; the reaction row names every `TEMPLATE_BUILD` state the script prints and says no version is claimed for the non-success states; the error-table row says `No`; the first-`live`-row rule of Wave 2 and the once-per-cycle rule of Wave 3.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t8-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/commands/test_release_testing_command.py -q` passes after it, in full (the exemption for `gh workflow run` in `refs/run.md` is still in place until Task 9).
- The existing tests that read the skill text still pass: the Files table lists every file on disk, every path named in running text is a file of the skill, the snake_case-span test (lines 917 to 920) sees no lone `not_started` span, the parameter-table tests hold with the three rows of Task 2.
- `SKILL.md` carries the `PROMOTED` row text that runs step (e) first, and no text of `SKILL.md` prints a `gh workflow run` command or a `coder update` command.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, with no edit to that file and line 44 of `SKILL.md` unchanged (MR-1).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:15

AC ids (in source order):
T8.AC1: The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t8-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/commands/test_release_testing_command.py -q` passes after it, in full (the exemption for `gh workflow run` in `refs/run.md` is still in place until Task 9).
T8.AC2: The existing tests that read the skill text still pass: the Files table lists every file on disk, every path named in running text is a file of the skill, the snake_case-span test (lines 917 to 920) sees no lone `not_started` span, the parameter-table tests hold with the three rows of Task 2.
T8.AC3: `SKILL.md` carries the `PROMOTED` row text that runs step (e) first, and no text of `SKILL.md` prints a `gh workflow run` command or a `coder update` command.
T8.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, with no edit to that file and line 44 of `SKILL.md` unchanged (MR-1).
T8.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:15
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: a235a56b0c3d0667f630a06fb3c0921bc4450ff9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index ce2bcb8e8..b93c1e473 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -43,10 +43,11 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 ## Repository and GitHub call rules
 
 - `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
+- The one exception is `scripts/build-template.sh`: it starts one run of one workflow in the repository named by `CODER_REPO` and reads that run back, with `--repo <coder-repo>` on every call.
 - This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand.
 - Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
 - Read-only, in the words of the script headers: propose is read-only; check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
-- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo, run a `human` row, or show or post a secret.
+- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret.
 - Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.
 
 ## Shared skill parameters
@@ -65,7 +66,7 @@ Run the waves in order. A wave is over only when its Ends when cell is true. A s
 | Wave | Ref | Commands | Template | Ends when |
 |---|---|---|---|---|
 | 0 | none | `git remote get-url origin`, then `git config -f .github/branch-roles.conf --get roles.<role>` for `development`, `staging` and `release`, then `gh auth status` and `command -v jq`, then `WORK=$(mktemp -d)` | none | the three role values are known and no stop fired; a stop is `no_origin` (no GitHub owner/repo origin), `upstream_origin` (origin is `superclaude-org/superclaude_framework` in any letter case), `E-NO-ROLE`, `E-GH-AUTH` or `E-NO-JQ` |
-| 1 | `refs/promote.md` | `release_prep.py propose` and `check --pr` (step 0), `file-tests.sh propose`, `file-tests.sh open`, `promote.sh run` | `templates/catalogue.md`, `templates/parent-body.md`, `templates/assignees.md` | the `PROMOTED` line is shown: the staging branch holds exactly `X` and the parent `<P>` is open |
+| 1 | `refs/promote.md` | `release_prep.py propose` and `check --pr` (step 0), `file-tests.sh propose`, `file-tests.sh open`, `promote.sh run`, `build-template.sh run` | `templates/catalogue.md`, `templates/parent-body.md`, `templates/assignees.md` | the `PROMOTED` line is shown: the staging branch holds exactly `X` and the parent `<P>` is open, and the Coder build of step (e) is launched in the background |
 | 2 | `refs/run.md`, `refs/helpers.md` | `file-tests.sh rows`, `record.sh result` | `templates/test-body.md`, `templates/evidence.md`, `templates/waiver.md` | every `agent` and `live` row has a posted result on the live staging head, or an owner waiver, and the open `human` rows are listed |
 | 3 | `refs/fix.md` | `/sc:issue --create --mode bug`, `/sc:pr-submit --monitor 3`, `promote.sh merge`, `/sc:closeout` | none | no row is left in `FAIL`, or the loop stopped at `ESCALATE` or at the cap of 2 fix cycles (3 passes); skipped when no row failed |
 | 4 | `refs/result.md`, `refs/record.md` | `record.sh build`, `DOCS_DRIFT`, `record.sh post`, `record.sh check` | `templates/record.md`, `templates/result.md` | the owner has been asked go or no-go once, the decision is posted, the `RECORD ok` or `RECORD refuse` line is read and the result block is the last thing shown; while `human` rows are open `status` stays `partial` until they are posted or waived |
@@ -80,8 +81,9 @@ Steps of each wave:
    - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). End that message with a last line `DECISION NEEDED:` and the question. Write the confirmed answer to a file in `$WORK`, from `templates/assignees.md`, of lines `parent <login>` and `<row> <login|->`.
    - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
    - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
-- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block.
-- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass.
+   - (e) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
+- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it.
+- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (e) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first.
 - **Wave 4, record.** Load `refs/result.md` and `refs/record.md`. `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three). Then run `DOCS_DRIFT` once through the Skill tool, with `<40-hex>` and `X.Y.Z` taken from the `head=` and `version=` of the `BUILD` line (`record.sh build` has already fetched the staging branch). It is read-only and writes nothing. Show its lines in the go message under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run, never changes the verdict (the verdict comes from the rows only), and is run again only after an `ESCALATE`. When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and ask the go as usual. Go or no-go is asked once, on the first `VERDICT`; open `human` rows do not add a second question, and `status` stays `partial` until they are posted or waived. After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).
 
 ## Reactions to a script line
@@ -101,7 +103,8 @@ Which rule wins: a reaction of `refs/run.md` or `refs/promote.md` for a token wi
 | `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
 | `NEXT open_pr` | Run the `/sc:pr-submit` line that follows it (its `--worktree` value is the temporary checkout, so stay where you are), then run (d) again. Under `--worktree` pr-submit skips graph context and the oversized-PR fallback review, so row R1 covers neither |
 | `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand) and end with `DECISION NEEDED:` and the question; when the owner answers, run the same command again |
-| `PROMOTED` | Go to Wave 2 |
+| `PROMOTED` | Run step (e) of Wave 1, then go to Wave 2 |
+| `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), that it is inactive, and that a person with template admin rights makes it the active version and updates the test workspace; this session does neither and prints no command for it. `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `TEMPLATE_BUILD uncertain`, the `why=` in plain words; for `TEMPLATE_BUILD failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; this text states no number), then run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `TEMPLATE_BUILD uncertain` while an earlier start is still running; after a `TEMPLATE_BUILD failed` build it starts a new build. |
 | `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
 | `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`); end with `DECISION NEEDED:` and that question |
 | `QUESTION follow_up:` | Ask the owner once the follow-up question of `refs/run.md`, before go or no-go, ending the message with `DECISION NEEDED:` and the question; ask it on no other line |
@@ -155,6 +158,7 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 | `REFUSE tree_differs`: the merged tree is not the tree of the commit | Do not release; the owner decides (`refs/promote.md`) | Yes |
 | A `REFUSE <token>` line with a token no row above names | Show the line; change nothing by hand | Yes |
 | `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` | No: the record is posted |
+| `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` | Say it in one plain line; the tests go on; no version is claimed | No |
 | `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the go is asked as usual | No |
 
 ## Will Do
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 7a4036e65..95829ed8c 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -53,7 +53,7 @@ COMMAND_MD = REPO_ROOT / "src" / "superclaude" / "commands" / "release-testing.m
 CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
 RESULT_TEMPLATE = SKILL_DIR / "templates" / "result.md"
 SCRIPTS_DIR = SKILL_DIR / "scripts"
-SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
+SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh", "build-template.sh")
 # A library is sourced, never run: it has no dispatcher and no subcommand, so the dispatcher
 # checks read SCRIPTS only; the checks of what a file prints, refuses and writes read both.
 LIBRARIES = ("common.sh",)
@@ -120,8 +120,13 @@ PLACEHOLDERS = {
     "<staging>",
     "<R>",
     "<40-hex>",
+    # the command line of step (e): the promoted commit and the three Coder settings
+    "<M>",
+    "<CODER_REPO>",
+    "<CODER_WORKFLOW>",
+    "<CODER_REF>",
 }
-COMMAND = re.compile(r"scripts/(promote|file-tests|record)\.sh (\w+)")
+COMMAND = re.compile(r"scripts/(promote|file-tests|record|build-template)\.sh (\w+)")
 
 
 # ---------------------------------------------------------------------------
@@ -250,7 +255,7 @@ def commands_of_text() -> list[tuple[str, str, str]]:
         starts = [
             m.start(1)
             for m in re.finditer(
-                r"`(scripts/(?:promote|file-tests|record)\.sh \w+[^`\n]*)`", text
+                r"`(scripts/(?:promote|file-tests|record|build-template)\.sh \w+[^`\n]*)`", text
             )
         ]
         assert loose == starts, rel(path)
@@ -843,7 +848,7 @@ def command_forms(span: str) -> tuple[str, str, list[str], list[str]]:
     ``[...]`` groups are removed in the minimal form and kept in the expanded one;
     ``A|B`` takes the first alternative; ``ROLES`` stays a word for the caller.
     """
-    m = re.match(r"scripts/(promote|file-tests|record)\.sh (\w+)\s*(.*)$", span)
+    m = re.match(r"scripts/(promote|file-tests|record|build-template)\.sh (\w+)\s*(.*)$", span)
     assert m, span
     rest = m.group(3)
     minimal = re.sub(r"\[[^\]]*\]", " ", rest).split()
@@ -866,6 +871,10 @@ def placeholder_values(repo: ScratchRepo, tmp_path: Path) -> dict[str, str]:
         "<url>": f"https://github.com/{REPO_SLUG}/issues/7",
         "<staging>": repo.roles.staging,
         "<R>": REPO_SLUG,
+        "<M>": repo.x,
+        "<CODER_REPO>": "acme/tools",
+        "<CODER_WORKFLOW>": "build.yml",
+        "<CODER_REF>": "stage",
     }
 
 
@@ -893,6 +902,11 @@ def test_the_text_has_command_lines_and_uses_only_the_allowed_placeholders() ->
         _, sub, minimal, _ = command_forms(span)
         if span.startswith("scripts/record.sh check"):
             assert "--staging" in span and "--development" not in span
+        elif span.startswith("scripts/build-template.sh"):
+            # the one script that takes no role flag: it takes the commit and the three Coder settings
+            assert "ROLES" not in span and "--development" not in span, span
+            for flag in ("--commit", "--coder-repo", "--coder-workflow", "--coder-ref"):
+                assert flag in minimal, (span, flag)
         else:
             assert "ROLES" in minimal, span
 
@@ -942,10 +956,10 @@ def test_the_oracle_does_reject_a_missing_flag_and_an_unknown_flag(
     assert unknown.code == 2
 
 
-def test_the_subcommands_the_text_names_are_the_arms_of_the_three_dispatchers() -> None:
+def test_the_subcommands_the_text_names_are_the_arms_of_the_dispatchers() -> None:
     named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
     arms = dispatcher_arms()
-    assert len(arms) == 10
+    assert len(arms) == 11
     assert named == arms
 
 
@@ -983,6 +997,11 @@ def test_every_refusal_token_of_the_scripts_is_named_in_the_text() -> None:
     assert sorted(tokens - words) == []
     assert why <= exact
     for name, own in refusal_tokens().items():
+        if name == "build-template.sh":
+            # by design the build script prints no REFUSE line (a refusal line would be read as a
+            # stop of release testing, and a failed build never stops it)
+            assert not own, (name, own)
+            continue
         assert own, name
 
 
@@ -1755,6 +1774,94 @@ def test_the_precedence_rule_stands_and_the_table_marks_each_correct_and_post_ag
         assert rows[token][0][2].startswith("Yes"), token
 
 
+BUILD_STATES = ("done", "resumed", "failed", "timeout", "not_started", "uncertain")
+
+
+def step_e() -> str:
+    lines = [ln for ln in read(SKILL_MD).splitlines() if ln.lstrip().startswith("- (e)")]
+    assert len(lines) == 1, lines
+    return flat(lines[0])
+
+
+def test_step_e_of_wave_1_starts_the_build_only_on_promoted_and_takes_the_commit_not_the_source() -> None:
+    step = step_e()
+    assert step.startswith("- (e) Only on the `PROMOTED` line:")
+    assert (
+        "`scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> "
+        "--coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>`"
+    ) in step
+    assert "in the background" in step
+    assert "the `commit=` value of that line (never `source=`)" in step
+    assert "Do not wait for it" in step and "whatever it later prints" in step
+    for other in ("`REFUSE`", "`WAITING needs_approval`", "`NEXT open_pr`"):
+        assert other in step.split("No other line starts it:")[1], other
+    # step (e) sits after step (d) of Wave 1 and before the Wave 2 step
+    skill = read(SKILL_MD)
+    assert skill.index("   - (d) ") < skill.index("   - (e) ") < skill.index("- **Wave 2, file and run.**")
+
+
+def test_the_promoted_row_runs_step_e_then_wave_2_and_wave_1_ends_when_the_build_is_launched() -> None:
+    skill = read(SKILL_MD)
+    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
+    assert rows["`PROMOTED`"] == "Run step (e) of Wave 1, then go to Wave 2"
+    wave1 = wave_row(skill, 1)
+    assert "`build-template.sh run`" in wave1
+    assert "the Coder build of step (e) is launched in the background" in wave1
+
+
+def test_the_reactions_row_names_every_state_the_script_prints_and_claims_no_version_for_the_rest() -> None:
+    skill = read(SKILL_MD)
+    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
+    row = flat(rows["`TEMPLATE_BUILD`"])
+    for state in BUILD_STATES:
+        assert f"`TEMPLATE_BUILD {state}`" in row, state
+        assert printed_in_code("TEMPLATE_BUILD", state), state  # the script prints it
+    assert "`TEMPLATE_BUILD dispatched`: say nothing yet" in row
+    assert "`TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`" in row
+    assert "that no version is claimed, and that release testing goes on" in row
+    assert "makes it the active version and updates the test workspace" in row
+    assert "prints no command for it" in row
+    # no lone backticked state word: the word is always inside the full line form
+    assert not re.search(r"`(not_started|uncertain|resumed|timeout)`", skill)
+
+
+def test_the_error_table_row_for_a_template_build_that_did_not_succeed_says_no() -> None:
+    rows = table_rows(read(SKILL_MD), "Error handling")
+    (row,) = [r for r in rows if r[0].startswith("`TEMPLATE_BUILD failed`")]
+    for state in ("failed", "timeout", "not_started", "uncertain"):
+        assert f"`TEMPLATE_BUILD {state}`" in row[0], state
+    assert "the tests go on; no version is claimed" in row[1]
+    assert row[2] == "No"
+
+
+def test_wave_2_reads_the_build_before_the_first_live_row_and_wave_3_starts_one_build_per_cycle() -> None:
+    skill = read(SKILL_MD)
+    steps = section(skill, "Waves")
+    wave2 = flat(steps[steps.index("- **Wave 2") : steps.index("- **Wave 3")])
+    wave3 = flat(steps[steps.index("- **Wave 3") : steps.index("- **Wave 4")])
+    assert "Before the first `live` row, read the line that ends the build script" in wave2
+    assert "rows of the other runners do not wait for it" in wave2
+    for state in BUILD_STATES:
+        assert f"`TEMPLATE_BUILD {state}`" in wave2, state
+    assert "Start the build once per fix cycle" in wave3
+    assert "for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed" in wave3
+    assert "started after an earlier session-started build has ended" in wave3
+    assert "`source=`" not in wave3  # the commit of the build is the merge commit, never a source
+
+
+def test_the_exception_sentence_sits_on_its_own_line_below_the_origin_only_rule() -> None:
+    lines = read(SKILL_MD).splitlines()
+    rule = next(i for i, ln in enumerate(lines) if ln.startswith("- `<R>` is the owner/repo in the URL of `origin`"))
+    assert "and the upstream is never touched." in lines[rule]  # the rule line itself is unchanged
+    sentence = lines[rule + 1]
+    assert sentence.startswith("- The one exception is `scripts/build-template.sh`:")
+    assert "`CODER_REPO`" in sentence and "`--repo <coder-repo>` on every call" in sentence
+    # no audited write verb on that line (the worker-contract audit keys on exact lines)
+    assert not re.search(r"\bgh (?:pr|api)\b|\bgit (?:add|commit|push|merge|stash|update-ref|worktree)\b", sentence)
+    never = next(ln for ln in lines if ln.startswith("- A test row gets no trigger label"))
+    assert "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret." in never
+
+
 def test_the_build_template_exception_is_in_both_files_and_no_sentence_hides_it() -> None:
     skill = flat(read(SKILL_MD))
     # every sentence of the running text (table rows left out) that says a script takes the role


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor: markdown and test code; context only, not in the touched set):
- tests/skills/test_worker_contract.py audits the write-verb lines of SKILL.md by exact text (the origin-only rule line is unchanged; the new exception sentence is its own line with no audited verb); it passes (t8-green.log).
- refs/run.md still holds the old gh workflow run and coder update text and the exemption for it in tests/skills/test_release_testing_protocol.py; the next task of the plan replaces both (the plan, Task 9), so this task's AC says the exemption is still in place.
- docs/user-guide/commands.md and src/superclaude/core/HOW-WE-WORK.md are edited by the last task.
- Changed generic tests in test_release_testing_protocol.py (PLACEHOLDERS, command_forms, the ROLES assertion, the arm count, the refusal-token loop) are changes this task forces by adding the script to SCRIPTS; they pass before and after by design, and the new text tests listed in the plan fail before the SKILL.md edit (t8-red.log: 7 failed).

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
