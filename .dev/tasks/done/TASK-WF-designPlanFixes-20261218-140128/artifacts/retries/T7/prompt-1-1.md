b89eabbfa11e5d9033d95437ec280667f74048d8
Review one task for spec compliance.

Task brief: ## Task 7: Change the Will Do and Will Not Do bullets, the role-values sentences and the command file together

Depends on: Task 6

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` and `src/superclaude/commands/release-testing.md` in one task (section 4.1, section 4.5), because `tests/skills/test_release_testing_protocol.py` lines 1709 to 1716 and `tests/commands/test_release_testing_command.py` line 173 both require the two files' bullets equal. In both files make the Will Do and Will Not Do bullets word for word equal: Will Do gains "Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on." and "Resolve `<R>` from `origin` only, and pass the three role values to every script." becomes "... to every script except `scripts/build-template.sh`."; Will Not changes "Start a fourth pass on one candidate, or write to the Coder repo." to "Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`." and "Type a branch name, or use the identity file anywhere but Wave 0." to "Type a branch name of the origin repository, or use the identity file anywhere but Wave 0." In `SKILL.md` also extend (do not replace) the opening sentence of line 15 so it still holds "`--commit <sha>` and `--team <path>`" and then names `--coder-repo <owner/repo>` and `--coder-workflow <file>`, and reword line 17 (the `ROLES` shorthand) and line 71 ("every script command below takes the three values as `ROLES`") to say every script command except `scripts/build-template.sh` takes them.

In the command file: `argument-hint` (line 9) and the Usage block (line 31) become `[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]`; the Options table gains two rows, `--coder-repo` and `--coder-workflow`, each "no", naming the skill settings `CODER_REPO` and `CODER_WORKFLOW` as their defaults and typing no value; the STOP rules (line 43) add "a `--coder-repo` that is not `owner/repo`", "a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case)" and "a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`"; the opening list gains the bullet "**Builds the Coder test template.**" after the Promotes bullet; the Outputs paragraph gains one clause that the result block is unchanged and the build is said in plain words where it happens.

Change the tests first. In `tests/commands/test_release_testing_command.py`: `OPTION_ROWS` (line 15) gains the two options; the `argument-hint` check (line 68) and the usage check (line 95) expect the new text; the STOP-rule strings (lines 104 to 109) gain the three new rules; `--repo` stays forbidden as an option and `assert "--repo" not in _text()` still holds (`--coder-repo` does not contain it); add a check that the extended `SKILL.md` sentence keeps the pin of line 91 and names both new options; the no-branch-name test (line 165) and the Will and Will Not parity test (line 173) stay. In the protocol test add a check that the bullets that name `scripts/build-template.sh` are equal in the two files and that no sentence of `SKILL.md` says every script takes the role values without the exception.

Acceptance criteria:
- The changed tests fail before the edits (output in `./artifacts/t7-red.log`) and `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes after, in full: the parity tests of both files see equal bullets.
- The command file holds no branch name (the regex of command-test line 165 finds nothing), no em dash or en dash and no `src/superclaude` path.
- `SKILL.md` and the command file are consistent: the exception for `scripts/build-template.sh` appears in the Will Do bullet of both and in `SKILL.md` lines 17 and 71.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).
- Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:31

AC ids (in source order):
T7.AC1: The changed tests fail before the edits (output in `./artifacts/t7-red.log`) and `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes after, in full: the parity tests of both files see equal bullets.
T7.AC2: The command file holds no branch name (the regex of command-test line 165 finds nothing), no em dash or en dash and no `src/superclaude` path.
T7.AC3: `SKILL.md` and the command file are consistent: the exception for `scripts/build-template.sh` appears in the Will Do bullet of both and in `SKILL.md` lines 17 and 71.
T7.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).
T7.AC5: Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:31
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: b89eabbfa11e5d9033d95437ec280667f74048d8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 9e9e3c5f5..ce2bcb8e8 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -12,9 +12,9 @@ mcp-servers: []
 
 # /sc:release-testing protocol
 
-The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
-`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0.
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0; every script command except `scripts/build-template.sh` takes them (that script takes no role flag).
 
 ## Files of this skill
 
@@ -72,7 +72,7 @@ Run the waves in order. A wave is over only when its Ends when cell is true. A s
 
 Steps of each wave:
 
-- **Wave 0, intake.** Run the commands of its row in that order. No `origin`, or a URL that is not a GitHub owner/repo, stops before any `gh` call, and so does the upstream, which is never touched. A missing file or role key, or a role value that is not a plain branch name (only letters, digits, `.`, `_`, `-` and `/`, no leading `-` and no `..`: the rule the scripts apply to `--staging`, and the reason no role value reaches a shell command line, a double-quoted prompt included, with a `$`, a backtick or a quote in it), is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. Then make the private working folder with `WORK=$(mktemp -d)` and print its path with `echo "$WORK"`: it is under the system temporary folder, outside the checkout. A shell variable does not last from one command to the next, so write the path that `echo` shows in full wherever a later step says `$WORK`. Every file this session makes during the run (the assignee file, each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A STOP or a refusal here does nothing else and ends with the result block, `status: stopped`, with the code or token in `stop`. Only this wave runs the identity-file line; every script command below takes the three values as `ROLES`.
+- **Wave 0, intake.** Run the commands of its row in that order. No `origin`, or a URL that is not a GitHub owner/repo, stops before any `gh` call, and so does the upstream, which is never touched. A missing file or role key, or a role value that is not a plain branch name (only letters, digits, `.`, `_`, `-` and `/`, no leading `-` and no `..`: the rule the scripts apply to `--staging`, and the reason no role value reaches a shell command line, a double-quoted prompt included, with a `$`, a backtick or a quote in it), is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. Then make the private working folder with `WORK=$(mktemp -d)` and print its path with `echo "$WORK"`: it is under the system temporary folder, outside the checkout. A shell variable does not last from one command to the next, so write the path that `echo` shows in full wherever a later step says `$WORK`. Every file this session makes during the run (the assignee file, each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A STOP or a refusal here does nothing else and ends with the result block, `status: stopped`, with the code or token in `stop`. Only this wave runs the identity-file line; every script command below except `scripts/build-template.sh` takes the three values as `ROLES`.
 - **Wave 1, promote.** Load `refs/promote.md`. `C` is the owner's `--commit`, else the `commit=` of the prep check (0).
    - (0) The prep check, once, before anything else of this wave: the commit to test is the merge commit of the merged prep pull request. Run `git fetch --no-tags origin`, then read `V` from the `version = "..."` line of `pyproject.toml` at the owner's `--commit`, else at `origin/<development>` (`git show <ref>:pyproject.toml`). From the repo root run `uv run --no-project python scripts/release_prep.py propose V`. On `PREP_PR_MERGED` take its `pr=<n>` and run `uv run --no-project python scripts/release_prep.py check V --pr <n>` (with `--commit`, `release_prep.py check V --pr <n>` for the `n` of the next bullet). On `PREP_MERGED` the merged pull request holds only the allowed release and docs files, and its `commit=` is the commit to test; when the owner typed a different `--commit`, say so in one line and keep the owner's. Any other result (`PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line) stops the run (error table). Both commands are read-only.
      - When the owner typed `--commit`, take `n` from the merged pull request whose merge commit it is (`gh api repos/<R>/commits/<C>/pulls`, the one merged into `<development>`), so that a merged fix pull request is checked and not only the first prep pull request, and run `release_prep.py propose V --pr <n>` first; with `--commit`, skip the plain `propose V` call.
@@ -159,21 +159,22 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 
 ## Will Do
 
-- Resolve `<R>` from `origin` only, and pass the three role values to every script.
+- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/build-template.sh`.
 - Read GitHub before every write; rerun safely after an interruption.
 - Ask the owner who each issue is assigned to, once, and go or no-go once.
 - Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
 - Run `DOCS_DRIFT` once before go or no-go and show its list.
 - Print the result block last, also after a stop; on a wait, only the `DECISION NEEDED:` line follows it.
+- Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.
 
 ## Will Not Do
 
 - Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
-- Type a branch name, or use the identity file anywhere but Wave 0.
+- Type a branch name of the origin repository, or use the identity file anywhere but Wave 0.
 - Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
 - Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
 - Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
 - Edit product source in the owner's checkout: a fix is authored by an agent in its own worktree.
-- Start a fourth pass on one candidate, or write to the Coder repo.
+- Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`.
 - Run a docs update, or print a command for a person to run one.
 - Show or post a secret.
diff --git a/src/superclaude/commands/release-testing.md b/src/superclaude/commands/release-testing.md
index 742fbd8e0..916714f68 100644
--- a/src/superclaude/commands/release-testing.md
+++ b/src/superclaude/commands/release-testing.md
@@ -6,7 +6,7 @@ category: workflow
 complexity: advanced
 mcp-servers: []
 personas: []
-argument-hint: "[--commit <sha>] [--team <path>]"
+argument-hint: "[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
 ---
 
 # /sc:release-testing: Test a Release Candidate
@@ -15,6 +15,7 @@ Running `/sc:release-testing` is the owner's "promote now". On the repository th
 
 - **Checks the prep.** It checks the merged prep pull request first: it holds only the allowed release and docs files, and its merge commit is the commit to test (a read-only check; release prep is not run again after the merge).
 - **Promotes.** Puts one development commit on the staging branch through a pull request pinned to that commit, after the checks of the skill pass.
+- **Builds the Coder test template.** Starts the Coder test template build for the promoted commit, reads that one run back and reports the template version it built. A build that fails or cannot be proven is reported in one plain line and the tests go on.
 - **Files and runs.** Opens one candidate parent issue and one issue per catalogue test, runs the tests, and posts each result as evidence on its issue.
 - **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, and reruns the rows the fix touches, at most 2 fix cycles.
 - **Records.** Builds the Release Candidate Record and its verdict, asks the owner for go or no-go in chat (with the read-only list of files changed since the docs update), posts it, and runs the one check that `/sc:release` runs.
@@ -28,7 +29,7 @@ Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself
 ## Usage
 
 ```text
-/sc:release-testing [--commit <sha>] [--team <path>]
+/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]
 ```
 
 ## Options
@@ -37,10 +38,12 @@ Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself
 |---|---|---|
 | `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
 | `--team <path>` | no | The team file (or its pointer file) that proposes who each issue is assigned to. Without it, the default team file is used; when it is missing the owner names the people |
+| `--coder-repo <owner/repo>` | no | The Coder repository that holds the staging template workflow. Without it, the skill setting `CODER_REPO` is used |
+| `--coder-workflow <file>` | no | The workflow file of that repository that builds the Coder test template. Without it, the skill setting `CODER_WORKFLOW` is used |
 
 ## STOP rules (checked before Activation)
 
-Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--team` whose value starts with a dash; any argument that is not a flag.
+Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--team` whose value starts with a dash; a `--coder-repo` that is not `owner/repo`; a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case); a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`; any argument that is not a flag.
 
 ## Examples
 
@@ -52,26 +55,27 @@ Print the usage block and stop, with no write, for: an unknown flag; a flag with
 
 ## Outputs
 
-One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which is `/sc:release X.Y.Z` only after a passing record check. The skill keeps its working files in a private temporary directory outside the checkout. Each time the session waits on the owner (the assignee question, a pull request approval, an escalation, the follow-up question, go or no-go) it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block.
+One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which is `/sc:release X.Y.Z` only after a passing record check. The result block is unchanged (no new key), and the Coder test template build is said in plain words where it happens. The skill keeps its working files in a private temporary directory outside the checkout. Each time the session waits on the owner (the assignee question, a pull request approval, an escalation, the follow-up question, go or no-go) it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block.
 
 ## Boundaries
 
 **Will:**
-- Resolve `<R>` from `origin` only, and pass the three role values to every script.
+- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/build-template.sh`.
 - Read GitHub before every write; rerun safely after an interruption.
 - Ask the owner who each issue is assigned to, once, and go or no-go once.
 - Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
 - Run `DOCS_DRIFT` once before go or no-go and show its list.
 - Print the result block last, also after a stop; on a wait, only the `DECISION NEEDED:` line follows it.
+- Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.
 
 **Will Not:**
 - Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
-- Type a branch name, or use the identity file anywhere but Wave 0.
+- Type a branch name of the origin repository, or use the identity file anywhere but Wave 0.
 - Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
 - Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
 - Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
 - Edit product source in the owner's checkout: a fix is authored by an agent in its own worktree.
-- Start a fourth pass on one candidate, or write to the Coder repo.
+- Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`.
 - Run a docs update, or print a command for a person to run one.
 - Show or post a secret.
 
diff --git a/tests/commands/test_release_testing_command.py b/tests/commands/test_release_testing_command.py
index 18b49264b..7045c0de1 100644
--- a/tests/commands/test_release_testing_command.py
+++ b/tests/commands/test_release_testing_command.py
@@ -12,7 +12,7 @@ ROOT = Path(__file__).resolve().parents[2]
 COMMAND = ROOT / "src/superclaude/commands/release-testing.md"
 SKILL = ROOT / "src/superclaude/skills/sc-release-testing-protocol/SKILL.md"
 
-OPTION_ROWS = ["--commit", "--team"]
+OPTION_ROWS = ["--commit", "--team", "--coder-repo", "--coder-workflow"]
 FORBIDDEN_OPTIONS = [
     "--repo",
     "--dry-run",
@@ -65,7 +65,9 @@ def test_frontmatter_fields():
     assert fields["complexity"]
     assert "mcp-servers" in fields
     assert "personas" in fields
-    assert fields["argument-hint"] == '"[--commit <sha>] [--team <path>]"'
+    assert fields["argument-hint"] == (
+        '"[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"'
+    )
 
 
 def test_no_model_is_set():
@@ -73,7 +75,7 @@ def test_no_model_is_set():
     assert not re.search(r"^model:", _text(), re.M)
 
 
-def test_options_table_lists_exactly_the_two_arguments():
+def test_options_table_lists_exactly_the_four_arguments():
     assert _options_first_cells() == OPTION_ROWS
 
 
@@ -86,13 +88,18 @@ def test_no_forbidden_option_is_listed():
 
 
 def test_options_agree_with_the_skill_text():
-    """The skill's opening paragraph names the same two options."""
+    """The skill's opening paragraph names the same four options."""
     skill = SKILL.read_text(encoding="utf-8")
+    # the sentence keeps its old pin and names the two new options after it
     assert "`--commit <sha>` and `--team <path>`" in skill
+    assert "`--coder-repo <owner/repo>`" in skill and "`--coder-workflow <file>`" in skill
     text = _text()
     assert "`--commit <sha>`" in text and "`--team <path>`" in text
     usage = text.split("## Usage", 1)[1].split("```", 2)[1]
-    assert "[--commit <sha>] [--team <path>]" in usage
+    assert (
+        "[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
+        in usage
+    )
 
 
 def test_stop_rules_come_before_activation():
@@ -106,6 +113,10 @@ def test_stop_rules_come_before_activation():
         "a repeated flag",
         "a `--commit` that is not 7 to 40 hex digits",
         "a `--team` whose value starts with a dash",
+        "a `--coder-repo` that is not `owner/repo`",
+        "a `--coder-repo` that names the public upstream project "
+        "(`superclaude-org/superclaude_framework`, in any letter case)",
+        "a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`",
         "any argument that is not a flag",
     ):
         assert rule in rules
@@ -220,3 +231,52 @@ def test_the_boundaries_hold_the_drift_will_do_and_the_no_docs_update_will_not()
     will_not = _bullets(_text(), "**Will Not:**", "## Activation")
     assert "Run `DOCS_DRIFT` once before go or no-go and show its list." in will
     assert "Run a docs update, or print a command for a person to run one." in will_not
+
+
+def test_the_two_coder_options_name_the_skill_settings_and_type_no_value():
+    section = _text().split("## Options", 1)[1].split("\n## ", 1)[0]
+    rows = {
+        ln.strip().strip("|").split("|")[0].strip().strip("`").split(" ")[0]: [
+            c.strip() for c in ln.strip().strip("|").split("|")
+        ]
+        for ln in section.splitlines()
+        if ln.startswith("| `")
+    }
+    assert rows["--coder-repo"][1] == "no" and "`CODER_REPO`" in rows["--coder-repo"][2]
+    assert rows["--coder-workflow"][1] == "no" and "`CODER_WORKFLOW`" in rows["--coder-workflow"][2]
+    # the defaults live in the skill table only: the command file types none of them
+    assert "IronbellyOrg" not in _text() and "coder-staging-template" not in _text()
+    assert "CODER_REF" not in _text()  # the branch has no option
+
+
+def test_the_opening_list_names_the_template_build_after_the_promotes_bullet():
+    head = _text().split("The open candidate parent issue", 1)[0]
+    bullets = re.findall(r"^- \*\*(.+?)\*\*", head, re.M)
+    assert bullets.index("Builds the Coder test template.") == bullets.index("Promotes.") + 1
+
+
+def test_the_boundaries_carry_the_template_build_and_its_exceptions():
+    will = _bullets(_text(), "**Will:**", "**Will Not:**")
+    will_not = _bullets(_text(), "**Will Not:**", "## Activation")
+    assert (
+        "Start the Coder test template build for the promoted commit, read it back and report "
+        "its version; a build that fails or cannot be proven is reported and the tests go on."
+    ) in will
+    assert (
+        "Resolve `<R>` from `origin` only, and pass the three role values to every script "
+        "except `scripts/build-template.sh`."
+    ) in will
+    assert (
+        "Start a fourth pass on one candidate, or write to the Coder repo other than the one "
+        "dispatch of `scripts/build-template.sh`."
+    ) in will_not
+    assert (
+        "Type a branch name of the origin repository, or use the identity file anywhere but "
+        "Wave 0."
+    ) in will_not
+
+
+def test_the_outputs_say_the_result_block_is_unchanged_and_the_build_is_said_in_plain_words():
+    outputs = " ".join(_text().split("## Outputs", 1)[1].split("\n## ", 1)[0].split())
+    assert "The result block is unchanged (no new key)" in outputs
+    assert "the Coder test template build is said in plain words where it happens" in outputs
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 2be64b814..7a4036e65 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1755,6 +1755,28 @@ def test_the_precedence_rule_stands_and_the_table_marks_each_correct_and_post_ag
         assert rows[token][0][2].startswith("Yes"), token
 
 
+def test_the_build_template_exception_is_in_both_files_and_no_sentence_hides_it() -> None:
+    skill = flat(read(SKILL_MD))
+    # every sentence of the running text (table rows left out) that says a script takes the role
+    # values also names the exception (the dot of a file name such as promote.sh is cut out first,
+    # so it does not end a sentence)
+    for path, name in ((SKILL_MD, "SKILL.md"), (COMMAND_MD, "release-testing.md")):
+        lines = [ln for ln in read(path).splitlines() if not ln.startswith("|")]
+        text = re.sub(r"(?<=\w)\.(?:sh|md)\b", "", "\n".join(lines))
+        sentences = re.findall(r"[^.\n]*(?:every script|three role values|three values)[^.\n]*\.", text)
+        assert sentences, name
+        for sentence in sentences:
+            if re.search(r"role values|ROLES|three values", sentence):
+                assert "build-template" in sentence, (name, sentence)
+    # the Will Do bullet and the Will Not bullets name the one exception in both files
+    for text in (read(SKILL_MD), read(COMMAND_MD)):
+        assert "pass the three role values to every script except `scripts/build-template.sh`." in flat(text)
+        assert "other than the one dispatch of `scripts/build-template.sh`." in flat(text)
+    # the opening sentence of the skill still holds the old pin and names the two new options
+    assert "`--commit <sha>` and `--team <path>`" in skill
+    assert "`--coder-repo <owner/repo>`" in skill and "`--coder-workflow <file>`" in skill
+
+
 def test_will_not_do_of_skill_and_command_are_the_same_and_bar_product_edits() -> None:
     def bullets(text: str, start: str, end: str) -> list[str]:
         block = text.split(start, 1)[1].split(end, 1)[0]


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor: markdown and test code; context only, not in the touched set):
- tests/skills/test_release_testing_protocol.py reads SKILL.md and the command file (the Will and Will Not parity test, the line-word tests, the Files table test); tests/commands/test_release_testing_command.py reads the command file and the SKILL.md opening sentence (pin kept: "`--commit <sha>` and `--team <path>`").
- docs/user-guide/commands.md (lines near 827-853) and src/superclaude/core/HOW-WE-WORK.md (239, 308) describe the options and boundaries; they are edited by the last task of the plan, not this one.
- The related suites and lint are in .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t7-green.log; the failing run before the text edits is t7-red.log.
- The skill folder text must keep the word main only in the CODER_REF table row; the command file holds no branch name.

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
