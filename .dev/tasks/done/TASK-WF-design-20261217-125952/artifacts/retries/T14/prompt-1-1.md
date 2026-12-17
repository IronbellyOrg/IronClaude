9fc8ba3e8641c72970307bd8a9be86cf4ab11a6e
Review one task for spec compliance.

Task brief: ## Task 14: Update the routing guide and its copies

Depends on: Task 12

Section 5.5 (routing guide). Edit `src/superclaude/core/HOW-WE-WORK.md` where it says post-release is tagged-release follow-through, runs after `/sc:release`, or needs an existing tag, so post-release is the repair and the engine behind the prep run, and release testing and release no longer route to a post-tag docs run; keep the six case S13 phrases (`<existing release tag>`, `supplied output`, `tagged commit`, `consolidated-plan gate`, `separate outward-action approval`, `never fabricated success`). Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and re-run the level-table copy into `src/superclaude/core/CLAUDE.md` as the project `CLAUDE.md` section "Key Documentation Files" says. Read `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py` and `tests/cli/test_how_we_work_install.py` first.

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing; the level-table copy in `src/superclaude/core/CLAUDE.md` matches its source as the tests check.
- `uv run pytest tests/core tests/recommend tests/cli/test_how_we_work_install.py -v` passes with the six S13 phrases present.
- `make sync-dev` then `make verify-sync` report no drift and no `.claude/` file is staged.

AC ids (in source order):
T14.AC1: `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing; th
T14.AC2: `uv run pytest tests/core tests/recommend tests/cli/test_how_we_work_install.py -v` passes with the six S13 phrases pres
T14.AC3: `make sync-dev` then `make verify-sync` report no drift and no `.claude/` file is staged.
Global constraints: - `./source.md` is the spec: sections 0 to 11 of the design plus a "Revision 1" section at its end that wins where it differs. A reference such as "section 5.2" means a section of that file. Line numbers in it are from `origin/integration` at acc38359b and are re-read in the live file before any edit relies on them.
- Edit only tracked repository files: skills, commands, refs, templates and scripts under `src/superclaude/`, `scripts/release_prep.py`, `docs/`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `README.md`, `CHANGELOG.md`, and tests under `tests/`. Never edit or stage a generated `.claude/` copy, except Task 1's one retry, restored with `make sync-dev` (finding N3): after editing `src/superclaude/` run `make sync-dev`, then `make verify-sync`. Never edit anything under the user's `~/.claude/` folder.
- Installed skill and command text never types a literal branch name (`integration`, `master`, `main`), never names a `src/superclaude/...` path (the prep skill's two pinned paths are the only exception), and prints no command for a person to run post-release. New or edited lines hold no em dash or en dash; untouched lines of the post-release command, skill, refs and templates keep theirs, and the staging guardrail line of the post-release skill is a worker-contract key (`tests/skills/test_worker_contract.py:3869-3871`) kept word for word.
- Every test of a new behavior is run first on the unchanged code and seen to fail (save the failing output under `./artifacts/t<N>-red.log`). A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. A new test reads only files tracked in the pull request, never `.dev/`. No test or text adds a size, line-count or file-count limit.
- Read each existing test file named in a task before editing it; a test that pins old wording changes deliberately with the new contract.
- Use UV for Python (`uv run pytest ...`). Do not use `rm`. Python helper scripts keep the read-only rules they have today (the same git read verbs).
- Text written for people names things by what they are and never by a bare issue or pull request number.
- Nothing in this build is a real release run, and nobody merges the pull request. The model run of `/sc:release-prep` on a scratch repository is an after-merge handoff: the build records it as a handoff in `.dev/issues/1374/progress.md` and does not run it. The final report and the pull request body list what is not proven: nested helper agents beyond the dry run, run time and permission prompts, install by tag name, and real install evidence (which only release testing's own rows give).
- End gates, run once after the last task and compared against a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v`, `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (report skips; never call it a real install proof), `make test`, `make lint`, `make sync-dev` then `make verify-sync`, `make verify-deps`, `make lint-architecture`, and `git diff --check`.
- One pull request into the development branch through `/sc:pr-submit --monitor 3`, never a hand-made `gh pr create`, never stacked on another pull request.
- Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. Later tasks were renumbered down by one (the release-testing task is now Task 10).
Start sha: 9fc8ba3e8641c72970307bd8a9be86cf4ab11a6e
Diff against the start snapshot: diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 41f8ba0b8..8571d44ae 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -235,8 +235,8 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Run an existing evaluation suite | `/sc:cli-eval run --suite <name> --eval <id>` retains supplied selectors; absent suite is an interactive selection. | Confirm invocation and safety controls, supervise real execution and report actual results/artifacts. No invented resume mode or claim of read-only execution. |
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
 | Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | One go from the owner covers the merge, the annotated tag, the GitHub release and the merge-back; an unapproved pull request stops at your hand merge and the same command resumes. For a person, never a worker. |
-| Tagged-release follow-through | `/sc:post-release <existing-tag>` with requested output. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
-| Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>]` runs after `sc:release-prep` and before `sc:release`, which runs before `/sc:post-release`. Without `--commit` it tests the tip of the development branch; `--team` names the team file that proposes who each issue is assigned to. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
+| Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
+| Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the tip of the development branch; `--team` names the team file that proposes who each issue is assigned to. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
 
 If evaluation intent is ambiguous, ask whether the user wants a new suite or a supervised existing-suite run. If tasklist intent is ambiguous, distinguish a checked workflow plan from a plain checklist before selecting. A business review of a PRD, placeholder review of translations and a compile of existing code keep their specialized outcomes; a broken build instead needs diagnosis.
@@ -303,9 +303,9 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
-| `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>` and `--team <path>`). Order: `sc:release-prep`, then `/sc:release-testing`, then `sc:release`, then `/sc:post-release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
-| `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check, opens the prep pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge and then prints the commit to test. The order is prep, then release testing, then release, then `/sc:post-release`. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
-| `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags, publishes the GitHub release and settles the merge-back; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and `/sc:post-release` follows the tag. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
+| `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>` and `--team <path>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
+| `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check and makes one commit, runs the docs update itself and makes a second commit, opens the prep pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge and then prints the commit to test. The order is prep, then release testing, then release; the docs update is inside prep. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
+| `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags, publishes the GitHub release and settles the merge-back; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
@@ -355,7 +355,7 @@ The `changes_files` column is not a zero-write promise: `yes` includes requested
 | cli-eval-create | author new cliEval suite from supplied design and suite name | - | 1. `/sc:cli-eval create` with supplied name/from/agents<br>2. retain fresh-contract load and owned design/critique/debate/author/validate/document lifecycle<br>3. stop at authored, schema-validated suite and documentation | - | yes | 3.13 | preserve `/sc:cli-eval create --name <stem> --from @<design>` and supported agents; verify live CLI/schema and required capabilities; no automatic suite run, application coverage test, new PRD or task-builder |
 | cli-eval-run | select and supervise existing cliEval suite, optionally restricted to supplied eval ID | - | 1. `/sc:cli-eval run` with supplied suite/eval selectors<br>2. load current contracts, confirm exact invocation/safety settings, then supervise authorized run<br>3. report actual status, run artifacts and preserved failure evidence | - | asks first | 3.13 | preserve `/sc:cli-eval run --suite <name> --eval <id>`; menu only when selector absent; real execution and artifact writes, not read-only inspection; no invented resume mode or suite creation; ask create or run when ambiguous; missing runtime prerequisites remain blockers |
 | release-boundary | assess release split versus intact release; explicit no-split or validated-proposal continuation | - | 1. `/sc:release-split <release-artifact>` with supplied controls<br>2. stop at neutral decision, generated release artifacts and fidelity evidence | - | no | 3.13 | artifact needs identifiable scope; preserve `/sc:release-split --output <dir> --depth <depth> --interactive --no-split --resume-from <validated proposal>` only as applicable, do not combine conflicting branches; no-split is valid, not a failure; no product execution or Git changes; Release 2 planning waits for real Release 1 validation |
-| post-release | bring shipped tagged-release docs/install/deploy surface current | - | 1. `/sc:post-release <existing release tag>` with supplied output<br>2. retain owned scan/consolidate/update/create/verify lifecycle and its approvals<br>3. stop at observed external-surface results and manifest | - | yes | 3.13 | keep exact tag and `/sc:post-release --output <dir>`; anchor evidence to tagged commit; prerequisite tag and consolidated-plan gate remain; real install/deploy validation can affect external state and needs separate outward-action approval; gaps/failing installs are reported, never fabricated success |
+| post-release | bring a release's docs/install/deploy surface current; run by release prep before the merge, and alone it is the repair after a tag | - | 1. `/sc:post-release <existing release tag>` with supplied output<br>2. retain owned scan/consolidate/update/create/verify lifecycle and its approvals<br>3. stop at observed external-surface results and manifest | - | yes | 3.13 | keep exact tag and `/sc:post-release --output <dir>`; anchor evidence to tagged commit; prerequisite tag and consolidated-plan gate remain; real install/deploy validation can affect external state and needs separate outward-action approval; gaps/failing installs are reported, never fabricated success |
 | tier-validation | validate task-tier behavior against YAML expectations, not application coverage | - | 1. verify supplied YAML file/directory or advertised default suite exists<br>2. `/sc:validate-tests <verified target>` with supplied controls only when prerequisites exist<br>3. stop at classification result and requested report | - | no | 3.13, 3.14 | retain `/sc:validate-tests --verbose --summary --category <name> --stop-on-fail --report <path>` only as requested and without conflicting verbosity; advertised tests/sc-task default is absent here, so report missing prerequisite rather than invent a fixture/result; no code/config repairs or fabricated counts |
 
 <!-- /routing-table -->
diff --git a/tests/core/test_how_we_work_post_release_route.py b/tests/core/test_how_we_work_post_release_route.py
new file mode 100644
index 000000000..94a4898d6
--- /dev/null
+++ b/tests/core/test_how_we_work_post_release_route.py
@@ -0,0 +1,67 @@
+"""The routing guide says post-release is the repair and the engine behind the prep run (issue 1374).
+
+The six case S13 phrases stay pinned by test_how_we_work_routing_table.py and
+tests/recommend/test_routing_refresh.py; this file pins what changed around them.
+"""
+
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[2]
+GUIDE = ROOT / "src/superclaude/core/HOW-WE-WORK.md"
+PLUGIN_COPY = ROOT / "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md"
+TEXT = GUIDE.read_text(encoding="utf-8")
+
+S13_PHRASES = (
+    "<existing release tag>",
+    "supplied output",
+    "tagged commit",
+    "consolidated-plan gate",
+    "separate outward-action approval",
+    "never fabricated success",
+)
+
+
+def _row(start: str) -> str:
+    (row,) = [ln for ln in TEXT.splitlines() if ln.startswith(start)]
+    return row
+
+
+def test_no_line_routes_a_person_to_post_release_after_release():
+    for old in (
+        "which runs before `/sc:post-release`",
+        "then `/sc:post-release`",
+        "`/sc:post-release` follows the tag",
+        "Tagged-release follow-through",
+        "shipped tagged-release docs",
+    ):
+        assert old not in TEXT, old
+
+
+def test_the_docs_row_makes_post_release_the_repair_and_prep_the_normal_caller():
+    row = _row("| Docs repair after a tag |")
+    assert "`/sc:post-release <existing-tag>`" in row
+    assert "only as the repair" in row
+    assert "`/sc:release-prep` runs the docs update itself" in row
+
+
+def test_the_order_rows_name_prep_testing_release_and_no_post_release_step():
+    prep = _row("| `/sc:release-prep` |")
+    assert "runs the docs update itself" in prep and "second commit" in prep
+    assert "then `/sc:post-release`" not in prep
+    release = _row("| `/sc:release` |")
+    assert "ends with `next: none`" in release and "no docs step" in release
+    testing = _row("| `/sc:release-testing` |")
+    assert "`/sc:post-release`" not in testing
+    candidate = _row("| Release candidate testing |")
+    assert "which ends with `next: none`" in candidate
+
+
+def test_the_post_release_route_row_keeps_the_six_s13_phrases_and_names_the_repair_role():
+    row = _row("| post-release |")
+    for phrase in S13_PHRASES:
+        assert phrase in row, phrase
+    assert "run by release prep before the merge" in row and "repair" in row
+
+
+def test_the_plugin_copy_is_a_byte_copy():
+    assert PLUGIN_COPY.read_bytes() == GUIDE.read_bytes()

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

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
