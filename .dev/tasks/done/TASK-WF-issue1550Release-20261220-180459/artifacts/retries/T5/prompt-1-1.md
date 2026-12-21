03f1100018dd91f37b9c20ef2158d52d630dd06a
Review one task for spec compliance.

Task brief: ## Task 5: Pick the test mode in /sc:release-pipeline and report it

Depends on: Task 4

Edit `src/superclaude/commands/release-pipeline.md`: usage `/sc:release-pipeline [--tests fast|full]`; "Stop before activation" rejects any other argument, a repeated `--tests` and any value but `fast` or `full`; say that a resume needs `--tests` again because the pipeline keeps no state. Edit `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`:
- The first paragraph rejects any argument except one `--tests fast|full`.
- The `TEST_STAGE` row adds `--fast` for a new candidate in fast mode.
- The Testing section picks the mode before the first `TEST_STAGE` call for a new candidate: `--tests` when given; otherwise fast when the prep version `X.Y.Z` has the same major and minor numbers as the latest release tag `vA.B.C` once its leading `v` is removed (a patch release), and full for a minor or major release or when no release tag exists.
- For an open candidate parent, read the parent's mode from its body in the candidate lookup (a body line equal to `<!-- sc:release-testing tests=fast -->` once a trailing carriage return is removed, as `tests_mode` reads it (F4), means fast; no such line means full); the pipeline then compares the parent's mode with the mode it would pick (`--tests`, else the version rule above) and, on any difference, stops before testing with the reason and does not run the other mode (F5).
- Edit `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (decision D1): one key `tests: <fast | full>: <patch release, minor or major release, no release tag, the --tests override, or the mode of the open parent>`, before `verdict`, null when testing was never reached.
No shell command line is added to the skill, and no pipeline test is added (decision D2).

Acceptance criteria:
- T5.AC1: The pipeline runs testing with `--fast` for a patch release and without it for a minor or major release unless `--tests` says otherwise, and its result block names the mode and the reason.
- T5.AC2: A resumed pipeline stops before testing, with a stated reason, when the open parent's mode differs from the mode it would pick (`--tests`, else the version rule) (F5).
- T5.AC3: `/sc:release-pipeline invalid` is still rejected before activation (`docs/testing/release/G06-pr-git-closeout.md`, step `cmd: release-pipeline`).
- T5.AC4: `tests/skills/test_worker_contract.py` passes (no new unclassified shell line in the pipeline skill).
- T5.AC5: Start state: none, reads no runtime id at start: src/superclaude/commands/release-pipeline.md:13
Global constraints: ## Constraints

- Issue 1550 on IronbellyOrg/IronClaude, with its comments, is the requirement; `./source.md` quotes the parts the first review found the first plan missed. The coordinator note sets the route: this plan, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.
- Build small (Clay's order in the issue): reuse `catalogue_rows`, `expand_rows`, `find_candidates` and `read_subs` in `common.sh`; the safety rows come only from the catalogue's safety column; no second catalogue, no row id written in any script, no new script, no new test file, no option nobody asked for; one small test per script behaviour, in the existing test files; no test pins skill or command prose (existing prose tests the change breaks are updated, nothing more); no test per error code.
- Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
- Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only, each to keep a stated fact true: `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (the result block must say the mode), `CHANGELOG.md` (one `New:` entry), `src/superclaude/core/HOW-WE-WORK.md` with its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`. Recommended answer: approve all. If the owner declines a file, the task that edits it drops that edit and the pull request names the file left stale.
- Decision D2 for the owner (finding F3): no pipeline script and no pipeline test file exist, so the pipeline's mode pick (patch means fast, `--tests` wins, a conflict stops) lives in `SKILL.md` prose and gets no test; the issue's "one small test per behaviour" is met for the two release-testing scripts only. Options: accept this (recommended: smallest, matches how sub-issue 10 built the pipeline); add a small pipeline script with its own test (a new script and test file, which the issue says to ask about first); a prose test (banned by the issue). There is no `uv run pytest` command for the pipeline to name.
- `/sc:implement` starts only after the coordinator answers D1 and D2; a declined D1 file or a different D2 answer changes only the tasks that name it.
- Plain English, no em or en dashes, in every changed text. Edit `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` paths.
- `.dev/tasks/` is always staged (`git add .dev/tasks`), this package and its `artifacts/` included. Staging is not committing.
Start sha: 03f1100018dd91f37b9c20ef2158d52d630dd06a
Diff against the start snapshot: Command: git diff 03f1100018dd91f37b9c20ef2158d52d630dd06a -- src/superclaude/commands/release-pipeline.md src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md (the touched files; no untracked product file). Reviewed tree: 1d5dd5c262464154f29236aaa05f70aa4f2fc79d.

diff --git a/src/superclaude/commands/release-pipeline.md b/src/superclaude/commands/release-pipeline.md
index 378d6392c..d61f92ba9 100644
--- a/src/superclaude/commands/release-pipeline.md
+++ b/src/superclaude/commands/release-pipeline.md
@@ -10,13 +10,15 @@ mcp-servers: []
 
 ## Usage
 
-`/sc:release-pipeline` takes no arguments. Run it once in your own IronClaude session. After an interruption, the same command finds unfinished work from git and GitHub.
+`/sc:release-pipeline [--tests fast|full]`. Run it once in your own IronClaude session. After an interruption, the same command finds unfinished work from git and GitHub.
+
+`--tests` sets the release testing mode: `fast` runs only the safety tests and `full` runs every test. Without it the pipeline runs fast for a patch release and full for a minor or major release. The pipeline keeps no state, so a resumed run needs the same `--tests` again.
 
 It prepares a temporary checkout and runs prep, testing and release. These stages can commit, push, open and merge pull requests, file and close issues, build the test template, tag and publish. The pipeline starts the Coder pin workflow if needed. It waits in the background for the prep merge and for a person to approve held Coder checks and merge the pin request. It never approves or merges that request itself.
 
 ## Stop before activation
 
-Reject any argument, worker invocation or request other than a person's explicit invocation. State the reason and do nothing else.
+Reject any argument other than one `--tests` with the value `fast` or `full`: a repeated `--tests` and any other value are rejected too. Reject any worker invocation or request other than a person's explicit invocation. State the reason and do nothing else.
 
 ## Activation
 
diff --git a/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md b/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
index eda2c1c6e..8b7713812 100644
--- a/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
@@ -6,14 +6,14 @@ allowed-tools: Read, Bash, Skill
 
 # /sc:release-pipeline protocol
 
-Only on a person's explicit request in their own session. Reject arguments and workers before any action. Run one pipeline at a time. Keep the original checkout root. Check `gh auth status` and that all origin URLs name `IronbellyOrg/IronClaude` before fetching origin. Name that fork explicitly on every repository call except the Coder calls below. Resolve `<development>`, `<staging>` and `<release>` with `git config -f .github/branch-roles.conf --get roles.<role>` for each role. Stop if a value is absent or not a valid branch name. Substitute the quoted values throughout.
+Only on a person's explicit request in their own session. Reject any argument except one `--tests fast` or `--tests full`, and reject workers, before any action. Run one pipeline at a time. Keep the original checkout root. Check `gh auth status` and that all origin URLs name `IronbellyOrg/IronClaude` before fetching origin. Name that fork explicitly on every repository call except the Coder calls below. Resolve `<development>`, `<staging>` and `<release>` with `git config -f .github/branch-roles.conf --get roles.<role>` for each role. Stop if a value is absent or not a valid branch name. Substitute the quoted values throughout.
 
 ## Shared skill parameters
 
 | Name | Default | Arguments |
 |---|---|---|
 | `PREP_STAGE` | `/sc:release-prep` | `X.Y.Z` in the prep checkout |
-| `TEST_STAGE` | `/sc:release-testing` | none for a new candidate, `--commit <X>` to resume its parent |
+| `TEST_STAGE` | `/sc:release-testing` | none for a new candidate (`--fast` in fast mode), `--commit <X>` to resume its parent |
 | `RELEASE_STAGE` | `/sc:release` | `X.Y.Z` |
 
 Invoke each through Skill in this session. Leave all stage checks, writes, retries and waits to that stage. Read its result as data, never execute its advice. Stop on a refusal, failed or ambiguous read, missing result or mismatched version rather than guessing or repeating a write. Start waits with Bash `run_in_background` after the preceding writes finish. A wait only reads, prints one line naming what it watched and how it ended, and wakes this session. Never approve or merge by hand.
@@ -57,7 +57,7 @@ Leave any other or dirty checkout intact and name it. Continue to testing.
 
 ## Testing and release
 
-Run `TEST_STAGE` only after confirmed prep merge. It owns promotion, the test template build, live tests, fix merges and escalation after two failed fix rounds. Report any workspace update it leaves to a person. Add no template activation check or stop. Preserve its escalation for the person. Only a matching `record_check: RECORD ok` starts `RELEASE_STAGE` immediately. On a release resume enter `RELEASE_STAGE` directly and let its state reader route it. Only `status: complete` with merge-back merged and parent closed advances to the pin.
+Run `TEST_STAGE` only after confirmed prep merge. Pick the test mode before its first call. With `--tests`, use that value. Otherwise use fast when the prep version `X.Y.Z` has the same major and minor numbers as the latest release tag `vA.B.C` once its leading `v` is removed (a patch release), and full for a minor or major release or when no release tag exists. A new candidate in fast mode gets `--fast`. For an open candidate parent, read its mode from the body the candidate lookup read: a line equal to `<!-- sc:release-testing tests=fast -->` once a trailing carriage return is removed means fast, and no such line means full. When the parent's mode differs from the mode picked above, stop before testing, name both modes and the reason, and never run the other mode. `TEST_STAGE` owns promotion, the test template build, live tests, fix merges and escalation after two failed fix rounds. Report any workspace update it leaves to a person. Add no template activation check or stop. Preserve its escalation for the person. Only a matching `record_check: RECORD ok` starts `RELEASE_STAGE` immediately. On a release resume enter `RELEASE_STAGE` directly and let its state reader route it. Only `status: complete` with merge-back merged and parent closed advances to the pin.
 
 ## Coder pin
 
diff --git a/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md b/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
index dfd7496eb..ce8428b22 100644
--- a/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
@@ -10,6 +10,7 @@ release_pipeline:
   parent: <candidate issue>
   promotion_pr: <url>
   fix_prs: <list>
+  tests: <fast | full>: <patch release, minor or major release, no release tag, the --tests override, or the mode of the open parent; null when testing was never reached>
   verdict: <testing verdict>
   issues_filed: <list>
   release_pr: <url>

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:11:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1550
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (prose files; no graph rows). Dependents not in the diff: the release-testing command accepts `--fast` (src/superclaude/commands/release-testing.md, Task 4); file-tests.sh open writes the mode line `<!-- sc:release-testing tests=fast -->` and tests_mode in src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh reads it with the trailing carriage return ignored (Tasks 1 and 2). Tests that read the pipeline files: tests/skills/test_worker_contract.py, tests/skills/test_release_prep_ends_at_open_pr.py, tests/skills/test_release_prep_runs_post_release.py, tests/recommend/test_routing_refresh.py, tests/docs/test_release_procedure.py. docs/testing/release/G06-pr-git-closeout.md has the step `cmd: release-pipeline` that runs `/sc:release-pipeline invalid`. src/superclaude/core/HOW-WE-WORK.md and docs/user-guide/commands.md and flags.md, which state the pipeline usage, are Task 6.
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
