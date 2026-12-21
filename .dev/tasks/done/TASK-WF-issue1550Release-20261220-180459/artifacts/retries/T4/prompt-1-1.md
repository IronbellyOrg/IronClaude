5579322f6571cfd135ea051e99417173b59ea4bb
Review one task for spec compliance.

Task brief: ## Task 4: Add --fast to the release testing command and skill

Depends on: Task 2, Task 3

Edit `src/superclaude/commands/release-testing.md`: the argument hint, Usage, the Options table (a `--fast` row after `--commit`: no value; files and runs only the catalogue rows whose safety column is yes; the mode is fixed when the parent is filed, and a `--fast` against an open full parent stops), the STOP rules (`--fast` takes no value; a repeated flag still stops), one example, and the "Files and runs" bullet. Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`: name `--fast` with the other options in the opening paragraph; Wave 1 step (a) passes `--tests fast` to `file-tests.sh open` when the owner typed `--fast`; say once that a resumed run, `rows` and `build` read the mode from the parent, so the same rows are filed, run and counted; add one error-table row for `REFUSE mode_conflict` (the parent's mode differs from the one asked for: stop, and the owner runs again with the matching option or none; a fast parent holds a non-safety row: stop, because rerunning and closing the stray issue do not clear it, so the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue, and `record.sh post --decision NO-GO` is refused the same way) (F10). In fast mode the stop questions in `SKILL.md` offer new evidence or dropping the candidate instead of waiving the non-safety rows, which a fast selection does not hold (F11). No script verb is restated. Update only the existing prose tests this breaks in `tests/commands/test_release_testing_command.py` (`OPTION_ROWS`, the argument hint, the usage line, the name of the test that says three options).

Acceptance criteria:
- T4.AC1: The command's Options table lists `--commit`, `--fast`, `--coder-repo`, `--coder-workflow`; the argument hint and the usage line show `[--fast]`; the skill's opening paragraph names `--fast`.
- T4.AC2: `tests/skills/test_release_testing_protocol.py` passes, including the rule that every refusal token the scripts print is named in the skill text (`mode_conflict`).
- T4.AC3: `tests/commands/test_release_testing_command.py` passes.
- T4.AC4: `/sc:release-testing --fast` against an open full parent stops with `mode_conflict`; it is never silently ignored (F3).
- T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:43
Global constraints: ## Constraints

- Issue 1550 on IronbellyOrg/IronClaude, with its comments, is the requirement; `./source.md` quotes the parts the first review found the first plan missed. The coordinator note sets the route: this plan, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.
- Build small (Clay's order in the issue): reuse `catalogue_rows`, `expand_rows`, `find_candidates` and `read_subs` in `common.sh`; the safety rows come only from the catalogue's safety column; no second catalogue, no row id written in any script, no new script, no new test file, no option nobody asked for; one small test per script behaviour, in the existing test files; no test pins skill or command prose (existing prose tests the change breaks are updated, nothing more); no test per error code.
- Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
- Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only, each to keep a stated fact true: `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (the result block must say the mode), `CHANGELOG.md` (one `New:` entry), `src/superclaude/core/HOW-WE-WORK.md` with its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`. Recommended answer: approve all. If the owner declines a file, the task that edits it drops that edit and the pull request names the file left stale.
- Decision D2 for the owner (finding F3): no pipeline script and no pipeline test file exist, so the pipeline's mode pick (patch means fast, `--tests` wins, a conflict stops) lives in `SKILL.md` prose and gets no test; the issue's "one small test per behaviour" is met for the two release-testing scripts only. Options: accept this (recommended: smallest, matches how sub-issue 10 built the pipeline); add a small pipeline script with its own test (a new script and test file, which the issue says to ask about first); a prose test (banned by the issue). There is no `uv run pytest` command for the pipeline to name.
- `/sc:implement` starts only after the coordinator answers D1 and D2; a declined D1 file or a different D2 answer changes only the tasks that name it.
- Plain English, no em or en dashes, in every changed text. Edit `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` paths.
- `.dev/tasks/` is always staged (`git add .dev/tasks`), this package and its `artifacts/` included. Staging is not committing.
Start sha: 5579322f6571cfd135ea051e99417173b59ea4bb
Diff against the start snapshot: Command: git diff 5579322f6571cfd135ea051e99417173b59ea4bb -- src/superclaude/commands/release-testing.md src/superclaude/skills/sc-release-testing-protocol/SKILL.md tests/commands/test_release_testing_command.py (the touched files; no untracked product file). Reviewed tree: 74f1f33b3c8363ac06fb2890bed14f49c6f2e351.

diff --git a/src/superclaude/commands/release-testing.md b/src/superclaude/commands/release-testing.md
index 90c0bce2d..8dbf6aea9 100644
--- a/src/superclaude/commands/release-testing.md
+++ b/src/superclaude/commands/release-testing.md
@@ -6,7 +6,7 @@ category: workflow
 complexity: advanced
 mcp-servers: []
 personas: []
-argument-hint: "[--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
+argument-hint: "[--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
 ---
 
 # /sc:release-testing: Test a Release Candidate
@@ -16,7 +16,7 @@ Running `/sc:release-testing` is the owner's "promote now". On the repository th
 - **Checks the start.** One script checks the repository, the branch roles, `gh` and `jq`, and the merged prep pull request first: it holds only the allowed release and docs files, and its merge commit is the commit to test (a read-only check; release prep is not run again after the merge).
 - **Promotes.** Puts one development commit on the staging branch through a pull request pinned to that commit, after the checks of the skill pass.
 - **Builds the Coder test template.** Starts the Coder test template build for the promoted commit, reads that one run back and reports the template version it built. A build that fails or cannot be proven is reported in one plain line and the tests go on.
-- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test (every issue is filed unassigned and nothing is asked first), runs the tests, and posts each result as evidence on its issue.
+- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test (with `--fast`, only the tests whose safety column is yes; every issue is filed unassigned and nothing is asked first), runs the tests, and posts each result as evidence on its issue.
 - **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, waits for that pull request to land (it asks nobody to run it again), and reruns the rows the fix touches, at most 2 fix cycles.
 - **Records.** Builds the Release Candidate Record and its verdict, files one issue for each Medium finding (a Medium finding never changes the verdict), shows the read-only list of files changed since the docs update, posts GO when the verdict is PASS without asking, and runs the one check that `/sc:release` runs.
 
@@ -29,7 +29,7 @@ Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself
 ## Usage
 
 ```text
-/sc:release-testing [--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]
+/sc:release-testing [--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]
 ```
 
 ## Options
@@ -37,18 +37,20 @@ Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself
 | Argument | Required | Meaning |
 |---|---|---|
 | `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
+| `--fast` | no | No value. Files and runs only the catalogue rows whose safety column is yes. The mode is fixed when the parent is filed: a resumed run keeps it, and `--fast` against an open full parent stops |
 | `--coder-repo <owner/repo>` | no | The Coder repository that holds the staging template workflow. Without it, the skill setting `CODER_REPO` is used |
 | `--coder-workflow <file>` | no | The workflow file of that repository that builds the Coder test template. Without it, the skill setting `CODER_WORKFLOW` is used |
 
 ## STOP rules (checked before Activation)
 
-Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--coder-repo` that is not `owner/repo`; a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case); a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`; any argument that is not a flag.
+Print the usage block and stop, with no write, for: an unknown flag; a flag with no value (`--fast` is the one flag that takes none); a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--coder-repo` that is not `owner/repo`; a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case); a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`; any argument that is not a flag.
 
 ## Examples
 
 ```text
 /sc:release-testing
 /sc:release-testing --commit 3f2a9c1
+/sc:release-testing --fast
 ```
 
 ## Outputs
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 0ba996376..7bfec1758 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -12,7 +12,7 @@ mcp-servers: []
 
 # /sc:release-testing protocol
 
-The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now", and nothing is asked before anything is filed: every issue is filed unassigned. The session waits for pull requests instead of stopping, files an issue for each Medium finding, and posts GO itself on a PASS verdict. The one stop for the owner is the escalation after two failed fix rounds. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>`, `--fast` (file and run only the catalogue rows whose safety column is yes), `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now", and nothing is asked before anything is filed: every issue is filed unassigned. The session waits for pull requests instead of stopping, files an issue for each Medium finding, and posts GO itself on a PASS verdict. The one stop for the owner is the escalation after two failed fix rounds. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
 `<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).
 
@@ -76,7 +76,7 @@ Steps of each wave:
 
 - **Wave 0, intake.** Run `scripts/preflight.sh [--commit <sha>]` from the repo root, with the owner's `--commit` when typed. It makes every check of the start (origin and the public upstream, the three role values, `gh auth status`, `jq`, the version, the merged prep pull request and the commit to test) and makes the private working folder. Read only its one line: `PREFLIGHT repo=<R> development=<d> staging=<s> release=<r> version=<V> commit=<C> work=<dir>`. `ROLES` is the three role values of the line, `C` is its commit, and `$WORK` is its `work=` folder: write the path in full wherever a later step says `$WORK`, because a shell variable does not last from one command to the next. Every file this session makes during the run (each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A `REFUSE` line ends the run: show its advice in plain words, with the result block, `status: stopped` and the token in `stop`. For `prep`, the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch, then runs this command with `--commit` set to the merge commit of that pull request.
 - **Wave 1, promote.** Load `refs/promote.md`.
-   - (a) `scripts/file-tests.sh open --commit <C> ROLES`.
+   - (a) `scripts/file-tests.sh open --commit <C> ROLES`, with `--tests fast` added only when the owner typed `--fast`. The mode is written on the parent: a resumed run, `rows` and `build` read it from there, so the same rows are filed, run and counted, and `--fast` against an open full parent stops on `REFUSE mode_conflict`.
    - (b) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (a). When it prints `WAITING needs_approval pr=<n>`, or refuses `checks_pending`, wait as `refs/promote.md` says and run the same command again.
    - (c) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
 - **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it.
@@ -89,7 +89,7 @@ Steps of each wave:
 
 Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.
 
-The session waits on the owner in one place only, the escalation: `ESCALATE`, a stop after two failed fix rounds, `REFUSE pass_cap`, and a waiver that needs the owner's own words. It then ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question, in plain text and not inside a code block. `/sc:sweep` finds a waiting session only by that line. When the message also carries the result block of the Return contract, the block comes first and this line follows it as the very last line.
+The session waits on the owner in one place only, the escalation: `ESCALATE`, a stop after two failed fix rounds, `REFUSE pass_cap`, and a waiver that needs the owner's own words. It then ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question, in plain text and not inside a code block. `/sc:sweep` finds a waiting session only by that line. When the message also carries the result block of the Return contract, the block comes first and this line follows it as the very last line. On a parent filed with `--fast` every catalogue row is a safety row, which is never waived, so each of these questions offers new evidence or dropping the candidate instead of waiving non-safety rows.
 
 Which rule wins: a reaction of `refs/run.md` or `refs/promote.md` for a token wins over the generic `REFUSE <token>` row, and a refusal stops the run only when no ref says to correct and post again. The error table below gives every refusal token its own row and says whether the run stops.
 
diff --git a/tests/commands/test_release_testing_command.py b/tests/commands/test_release_testing_command.py
index f758ba887..076f13346 100644
--- a/tests/commands/test_release_testing_command.py
+++ b/tests/commands/test_release_testing_command.py
@@ -12,7 +12,7 @@ ROOT = Path(__file__).resolve().parents[2]
 COMMAND = ROOT / "src/superclaude/commands/release-testing.md"
 SKILL = ROOT / "src/superclaude/skills/sc-release-testing-protocol/SKILL.md"
 
-OPTION_ROWS = ["--commit", "--coder-repo", "--coder-workflow"]
+OPTION_ROWS = ["--commit", "--fast", "--coder-repo", "--coder-workflow"]
 FORBIDDEN_OPTIONS = [
     "--repo",
     "--dry-run",
@@ -66,7 +66,8 @@ def test_frontmatter_fields():
     assert "mcp-servers" in fields
     assert "personas" in fields
     assert fields["argument-hint"] == (
-        '"[--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"'
+        '"[--commit <sha>] [--fast] [--coder-repo <owner/repo>] '
+        '[--coder-workflow <file>]"'
     )
 
 
@@ -75,7 +76,7 @@ def test_no_model_is_set():
     assert not re.search(r"^model:", _text(), re.M)
 
 
-def test_options_table_lists_exactly_the_three_arguments():
+def test_options_table_lists_exactly_the_four_arguments():
     assert _options_first_cells() == OPTION_ROWS
 
 
@@ -99,7 +100,7 @@ def test_options_agree_with_the_skill_text():
     assert "--team" not in skill and "--team" not in _text()
     usage = _text().split("## Usage", 1)[1].split("```", 2)[1]
     assert (
-        "[--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
+        "[--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
         in usage
     )
 

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:11:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1550
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (prose files; no graph rows). Dependents not in the diff: the SKILL.md error-table row for `REFUSE mode_conflict` is at src/superclaude/skills/sc-release-testing-protocol/SKILL.md:134 and is already in the start snapshot: a coordinator ruling (orchestration message msg_8610062eeaf8, recorded in .dev/tasks/to-do/TASK-WF-issue1550Release-20261220-180459/artifacts/comparison-note.md) moved that one row, in the plan's wording, from Task 4 into Task 1 and says Task 4 skips it; no other Task 4 work moved. file-tests.sh open accepts --tests fast and refuses mode_conflict on an open parent of the other mode (src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh, Task 2). tests/skills/test_release_testing_protocol.py reads the skill text (text_files() and the refusal-token test); tests/commands/test_release_testing_command.py reads the command file. Other files that state the command's usage (src/superclaude/core/HOW-WE-WORK.md, docs/user-guide/commands.md, docs/testing/release/G01-routing-help.md) are Task 6.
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
