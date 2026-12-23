bbc6ea86e70a744e6f495568bb0aafbe241eca55
Review one task for spec compliance.

Task brief: ## Task 10: Write `refs/submit.md`, waves 6 and 7, and classify the five write-verb lines

Depends on: Task 9

Serves: REQ-19, REQ-20, REQ-38 to REQ-43 (design step 5, third ref).

Create `src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md` (loads in waves 6 and 7). It holds the Wave 6 procedure and Wave 7 procedure of section 2.6 in order, the four git lines in one fenced `bash` block, each alone on its line and written out with every path and value (no variable, glob or force option): `git add .dev/tasks`, `git add -- <each path of the stage list, written out>`, the `git commit --only -m "feat: add /sc:<x> command and sc-<x>-protocol skill" -m "Skill-creator-run: <key>" -- <each path of the stage list, written out>` line, and `git push -u origin <branch>`, with the note that the session's own required closing lines go in as a further `-m`; the pull request title rule and body (the spec's `## In plain words` text, then `## How it was made` with the run key, rating, both depths, plan id, gate evidence path and the `left out:` list); the three pr-submit call forms of section 2.3 with `--monitor 3` or `--resume`, where the base is `--base <development-branch>` read from `roles.development` and `--head` is the branch of `commit.md`; the table "What a wave 7 stop prints"; the five-check identification rule; and the statement that a recorded unsuccessful result is never retried by the creator. Before wave 5 and again before wave 6 it states the worker rule: before any staging, commit, push, review or submission the worker may not perform, hand the run files to the authorized coordinator or stop `E-SKC-STEP-FAILED`; a narrow end-of-task local commit grant does not authorize this chain; a governed worker with Full Submit approval continues only on its recorded branch after the plan gate, within its one authorized submission and review.

In the same task edit `tests/skills/test_worker_contract.py` so the write-verb scan stays green from here on: add the two reason constants `_SKILL_CREATOR_REASON` and `_SKILL_CREATOR_READ` after `_ITERPLAN_REASON`, and the five rows of section 9 R10 before the closing brace of `WRITE_VERB_CLASSIFICATION` (four `no-command` rows keyed by the exact lines of `refs/submit.md`, one `read-only` row keyed by the exact `gh pr list` line of `scripts/creator.sh` from Task 7). Make no change to any worker permission, `UNATTENDED_EXPECT` or exclusion list.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`, and the only write-verb rows added are the five of section 9 R10.
- The four git lines appear exactly as the keys of the classification rows in section 9 R10 (in the order stage `.dev/tasks`, stage the stage list, commit, push) and are the only `WRITE_VERB_RE` matches in `refs/submit.md`.
- The three pr-submit forms match section 2.3 (create with `--monitor 3 --base <development-branch> --head <branch> --title --body --output-dir <F>`, attach with `--monitor 3 --pr <N> --output-dir <F>`, resume with `--resume <log>`); there is no retry form and no round option.
- The table "What a wave 7 stop prints" has one row per terminal status of section 2.3 with its `Recovery:` pointer, and the file holds no `DECISION NEEDED:` text.
- The worker rule and the authorized-continuation rule of the Constraints are present in the words of section 2.2 "Who can continue the run (REQ-41)".
- The file types no branch name and `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q` passes.

AC ids: T10.AC1, T10.AC2, T10.AC3, T10.AC4, T10.AC5, T10.AC6
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: bbc6ea86e70a744e6f495568bb0aafbe241eca55
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md b/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md
new file mode 100644
index 000000000..f1463e43c
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md
@@ -0,0 +1,126 @@
+Loaded in waves 6 (Commit and push) and 7 (Pull request) of `/sc:skill-creator`, and only then; read it when the session reaches wave 6 and keep it for wave 7.
+
+Waves 6 and 7 publish what the build made: wave 6 stages, commits and pushes the approved files on the feature branch, and wave 7 opens the pull request on the fork and arms the review monitor of `/sc:pr-submit`. They are waves of their own because they are the only waves that write outside the run folder and the working tree, and every one of those writes must be a plain, visible command with every value written out. Every decision (what may be committed, whether the plan gate passed, whether the push is needed, which pull request call to make) is a verb of `scripts/creator.sh`; the session runs the verb, reads its one stdout line and acts on it. From the moment `intake.md` read `Status: complete` nothing in these waves asks the person anything: only a real failure stops the run.
+
+## Who can continue the run
+
+Workers may invoke this command. The session applies its existing brief, launch rules and worker contract before each action, including the effects of a nested call. Invocation, nesting and a successful review grant no rights. The ordinary authorized session continues end to end. A narrow end-of-task local commit grant does not authorize this chain's staging, commit or push. A governed worker with Full Submit approval may continue for its own approved issue on its recorded branch, after the plan gate and within the limits of its one authorized submission and review. No grant passes to another session.
+
+Apply this rule before wave 5 (attended Implement stages `.dev/tasks` itself, so a worker that may not stage hands over there) and again before wave 6. Before any staging, commit, push, review or submission that the worker may not perform, the worker yields exclusive use and hands the original invocation, the checkout and branch, the run folder, the last proof, the plan and ledger if present, and the next action to the already authorized coordinator through the existing reporting route. The coordinator reads those files and continues the same run under its own authority, not a new intake. There is no permission request, no worker flag, no dispatch inside the command, no guard bypass and no routine pause. If no authorized continuation is available or the transfer fails, stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line. A transfer alone is not completion.
+
+## Inputs
+
+- `<run>/baseline.txt`, every build record, the package ledger `progress.md` and its last `FINAL:` record, the working tree status and the index, as `scripts/creator.sh` reads them.
+- `<run>/stage.txt`, `<run>/commit.md` and `<run>/gate.json`, which only `scripts/creator.sh` writes; the session never edits them.
+- For wave 7: the spec's `## In plain words` text, `<run>/commit.md`, the package id, the pull request lookup, and every `monitor-run-<N>.jsonl` log of the run's `<run>/pr-submit*/` folders and of pr-submit's default folders `.dev/pr-monitor/pr-<N>-*/`.
+- `<run>` is the run folder `.dev/skill-creator/<key>/`; `<key>` is the twelve hex characters of its name; `<id>` is the plan id saved by wave 4.
+
+## The four git lines
+
+These are the only four lines in the creator that write to git. They stand alone in one block so the launch-level guard can read each one. Each is run as its own Bash call, with every path and value written out: no variable, no glob, no force option and no `--no-verify`. Where the block shows an angle-bracket word, the session writes the real value in its place: `<each path of the stage list, written out>` stands for the paths of the `stage:` list of `<run>/stage.txt`, one after the other, and `<branch>` stands for the `branch:` line of `<run>/commit.md`.
+
+```bash
+git add .dev/tasks
+git add -- <each path of the stage list, written out>
+git commit --only -m "feat: add /sc:<x> command and sc-<x>-protocol skill" -m "Skill-creator-run: <key>" -- <each path of the stage list, written out>
+git push -u origin <branch>
+```
+
+The closing lines that the session's own instructions require for a commit message go in as a further `-m` value when the session runs the commit line. The block above stays as it is.
+
+What the first line does: it stages all of `.dev/tasks`, the repository rule, so every other package under it is staged here and never committed. What the third line does: `--only` records the current content of exactly the listed paths and disregards anything else already staged, so the commit holds only the stage list; the other packages and the person's own staged files stay staged and are not committed.
+
+## Procedure
+
+### Wave 6: commit and push
+
+A rerun that finds `<run>/commit.md` with a commit id skips steps 1 to 4.
+
+1. `scripts/creator.sh stage-plan --run <run> --plan-id <id> --key <key>` writes `<run>/stage.txt` and prints one line. `stage-plan: ok stage=<n> left_out=<m>` goes on. `stage-plan: adopt <40-hex>` means the stage list is empty and the HEAD commit message already holds the line `Skill-creator-run: <key>` (a rerun after a commit whose `commit.md` was not written); go to step 4 with the adopt form. `stage-plan: refused E-SKC-OWNERSHIP <stretch> <path>...` stops the run: it also wrote `<run>/conflict.md`, and the stop prints a fourth line, the recovery line below. `stage-plan: refused E-SKC-COMMIT <nothing_to_commit|outside_repo> ...` stops the run with that code. The script stages nothing.
+2. On `ok`, run `scripts/creator.sh stage-guard --run <run> --at commit`. It checks `.dev/tasks/` and the approved set for a path that is staged only in part. `stage-guard: refused E-SKC-PARTIAL-STAGE <path>...` stops the run before any git line: the person's partly staged version stays exactly as it was, and the stop names each path and says to commit, stage in full or unstage it by hand, then rerun the same line.
+3. On `stage-guard: ok`, run the first three git lines of the block above, in order, each as its own Bash call: stage all of `.dev/tasks`; stage each path of the stage list; commit those paths. A failed stage or commit (for example a hook refused it) stops `E-SKC-COMMIT`: what the staging lines added stays staged and the person's work is untouched. Never force, never skip a hook.
+4. `scripts/creator.sh record-commit --run <run> --key <key>` (with `--adopt` after an `adopt` line) checks that the branch is the one `preflight.md` recorded, that the only parent of HEAD is the saved baseline commit, that the HEAD message holds the `Skill-creator-run: <key>` line and that the commit's own file list equals the stage list. It writes `<run>/commit.md` with `plan gate: not run` and `pushed: no`, and prints `record-commit: ok <40-hex>`, else `record-commit: refused E-SKC-COMMIT ...` (stop).
+5. `scripts/creator.sh gate --run <run>` runs the plan gate of the workflow skill and keeps its JSON in `<run>/gate.json`. It prints `gate: ok` and sets `plan gate: ok`, or `gate: refused E-SKC-PLAN-GATE` and sets `plan gate: refused`; name each refused package id and its code from `gate.json` in the stop, and say that a failed package of an earlier wave 4 attempt is the common cause: archive it, then rerun. A rerun whose `commit.md` already says `ok` prints `gate: kept`.
+6. `scripts/creator.sh push-check --run <run>` needs `plan gate: ok`. It refuses `E-SKC-PUSH` with `branch_moved`, `commit_gone` or `head_moved` when the current branch is not the recorded one, a branch named by a role of the roles file or by the shared protected-branch list, or HEAD is not the recorded commit. It prints `push-check: done` when the remote already holds the recorded commit, else `push-check: needed <branch>`. A failed read also prints `needed`: pushing a commit the remote already has changes nothing.
+7. On `needed`, run the fourth git line of the block as its own command with the branch name written out. It is the one form the launch-level guard accepts; never a force push; it pushes only the current feature branch. A failed push stops `E-SKC-PUSH` with `pushed: no`: the commit stays local, and a rerun after the person restores the recorded branch and commit pushes it.
+8. `scripts/creator.sh record-push --run <run>` reads the remote tip again. Equal to `commit:` it sets `pushed: yes` and prints `record-push: ok`; otherwise `record-push: refused E-SKC-PUSH not_on_origin`.
+
+An `E-SKC-OWNERSHIP` stop prints the three stop lines and then this fourth line: `Recovery: read <run>/conflict.md and inspect with the git diff lines it lists (they only read); preserve your changes separately and restore the last verified state of each affected file before rerunning the same /sc:skill-creator line. For an unfinished task without an end record, use its verified start state so Implement can redo the work. If that state cannot be established, do not guess.` Nothing is reverted, reset, stashed, staged or committed by the run, and no flag publishes a path of uncertain ownership.
+
+The approved set that `stage-plan` computes is every path in the `files=` field of the latest `complete` record of each task of the package ledger, plus every path under this run's package folder (except an entry added to the index and then removed from the tree by the archive move), minus every `.claude/` path other than `.claude/settings.json`, every path under `.dev/skill-creator/` and any path that is absolute, holds `..` or leaves the repository. Everything else the status lists is left out and named in `left out:` of `commit.md` with its reason (`before the run`, `during the run`, `not approved`, or `other package: staged, not committed`); the person's own work is never committed.
+
+### Wave 7: pull request
+
+1. `scripts/creator.sh pr-lookup --run <run>` prints one line. It takes no base argument: it reads the development role of `.github/branch-roles.conf` itself. It makes one read-only pull request list read for `origin`'s `owner/repo`, the head branch of `commit.md` and that base, all states included, and never creates, writes or guesses. Its lines:
+   - `pr: done <N> <url>`: the newest `<run>/pr-submit*/` folder holds a log whose last terminal event is `terminal_clean`; wave 7 is finished (the URL is `#<N>` when the read fails).
+   - `pr: done <N> <url> person-run=<log path>`: a recorded failure was followed by exactly one later person-run log that passes the identification rule below and ends `terminal_clean`.
+   - `pr: resume <log path>`: a log with no terminal event.
+   - `pr: create <F>`: no pull request exists for the branch.
+   - `pr: attach <N> <F>`: one open pull request for the branch and no run log of that number anywhere the creator reads (the lost-create case).
+   - `pr: refused E-SKC-PR-LOOKUP <reason>`: the read failed (`read_failed`), more than one pull request or log was found (`ambiguous`, `ambiguous_log`), the one found differs in head, base, repository or fork flag (`mismatch`), or it is closed or merged (`closed <state>`). No pull request is created or attached; name what was found and say what the person checks before the rerun.
+   - `pr: refused E-SKC-STEP-FAILED <status> reason=<recorded reason or none> [<detail>]`: a recorded failure with no passing person-run log. No call is made; print the stop with its `Recovery:` line (table below).
+   `<F>` is the next free `<run>/pr-submit-<k>/` folder.
+2. Make the one call that line gives. Every form carries `--monitor 3`, or resumes a log pr-submit wrote at that level, so the review monitor is armed in every case. `<development-branch>` is the value `git config -f .github/branch-roles.conf --get roles.development` prints, and `<branch>` is the `branch:` line of `<run>/commit.md`; write both out.
+
+   ```text
+   Skill sc:pr-submit-protocol --monitor 3 --base <development-branch> --head <branch> --title "<title>" --body "<body>" --output-dir <F>
+   Skill sc:pr-submit-protocol --monitor 3 --pr <N> --output-dir <F>
+   Skill sc:pr-submit-protocol --resume <log>
+   ```
+
+   The first form follows `pr: create <F>`, the second `pr: attach <N> <F>` (and only that line), the third `pr: resume <log>`. No other form exists: there is no retry form, no round option and no way to start a new review of a pull request whose review already ended without a clean result. `--output-dir` keeps the run log inside the run folder. The pr-submit skill runs the plan gate again before it creates a pull request or attaches to one; the wave 6 gate has already run, so a refused package was never pushed.
+3. After the call returns, run `scripts/creator.sh wave-check --run <run> --wave 7`. `wave-check: ok 7` means the last terminal event of the log is `terminal_clean`; run `pr-lookup` once more for the `pr: done <N> <url>` line, which finishes wave 7 (an `attach` adds `W-SKC-PR-ATTACHED`). `wave-check: refused 7 E-SKC-STEP-FAILED <status> reason=<reason>` stops the run naming wave 7, the pull request, the status (`terminal_max_rounds`, `terminal_halted`, `terminal_timeout`, `terminal_augment_no_response`, `terminal_failed`, `no_terminal_event` or `no_run_log`) and its recorded reason, followed by the `Recovery:` line below; the result block says `status: stopped`, `pr_submit_status: <status>` and `pr_submit_reason: <reason>`.
+
+A rerun goes back to step 1: it resumes a log with no terminal event, stops again on a recorded failure unless a person-run review passes the identification rule, and for a folder with no log sees any pull request pr-submit did open and attaches only when no log of it exists. So a rerun never opens a second pull request, never starts a new review after a recorded failure and never skips wave 7.
+
+An attached pull request after a lost create stays a draft: pr-submit finds a draft with no guard record, treats it as owned by a person, settles it as skipped and never marks it ready. Add `W-SKC-PR-ATTACHED`, report `draft_guard: human-owned`, and say that the person checks the pull request and marks it ready by hand with the clear command pr-submit prints.
+
+### The pull request title and body
+
+- Title: `feat: add /sc:<x> command and sc-<x>-protocol skill`.
+- Body: the text of the spec's `## In plain words` section, then a `## How it was made` part holding the run key, the complexity rating and both depths, the plan id, the path of the gate evidence in the package `artifacts/` folder, and the `left out:` list of `commit.md` when it is not empty; then the closing lines the session's own instructions require for a pull request body, if any.
+
+## What a wave 7 stop prints
+
+A stop prints the three stop lines of `## Result` with the status and its recorded reason in the first line, then one `Recovery:` line that points at pr-submit's own instructions. The reason is the `reason` field of the last terminal event, read at the top level of the event and, if absent there, in its `payload`; when neither holds one, the line says `reason: none recorded`. The pointers name the installed copy `~/.claude/skills/sc-pr-submit-protocol/` (project copy `.claude/skills/sc-pr-submit-protocol/` second).
+
+| Last terminal event | First stop line says | `Recovery:` line points at |
+|---|---|---|
+| `terminal_max_rounds` | pr-submit stopped at its round limit with findings still open, and the reason if one is recorded (a held final decision names its hold reason) | the round limit (the default is 4, the hard cap 6) and "round cap reached with residual findings"; the person reads the open findings on the pull request and decides; the creator does not raise the limit |
+| `terminal_halted`, reason `needs_human_decision` or any reason a finding that needs a person records | pr-submit stopped for a decision only a person makes | the "needs_human_decision finding" row of pr-submit's Error Handling table and its rule that this halts at every monitor level, even level 3; the person decides the finding on the pull request |
+| `terminal_halted`, reason `fix_commit_failed`, `pr_head_mismatch`, `push_range_mismatch` or `pr_not_open` | the reason as recorded | pr-submit's own HALT message for that reason, word for word as pr-submit printed it, and its row in the Error Handling table; for `fix_commit_failed`: separate the files by hand (do not discard them), then re-run with `--pr <N>` |
+| `terminal_halted`, a conflict reason (`conflict_tier3`, `late_conflict`, `tier_above_cap`, `github_disagrees`, `probe_failed`, `merge_tree_unsupported`, `sync_cap`, `merge_preflight_dirty`, `sync_*`, `push_rejected`, `push_failed`) | the reason as recorded | the conflict rows of pr-submit's Error Handling table and the HALT message of its `refs/conflict-mechanical.md` |
+| `terminal_halted`, a draft-guard reason (`draft_guard_unavailable`, `draft_guard_release_failed`, `redraft_without_progress`, `auto_merge_armed`, `timeline_unreadable`) | the reason as recorded | the exit table of pr-submit's `refs/merge-guard.md` and the clear command pr-submit printed |
+| `terminal_halted`, any other or no recorded reason | the reason, or `reason: none recorded` | pr-submit's Error Handling table |
+| `terminal_timeout` | no reviewer completed in time, and the reason if recorded (`post_ready_window_timeout`) | the row "Review starts but never completes" of pr-submit's Error Handling table: `terminal_timeout`, no edits, no push |
+| `terminal_augment_no_response` | no configured reviewer answered | the row of pr-submit's Error Handling table that says to check the App trigger mode, the allowlist and the quota, and to comment `augment review` by hand |
+| `terminal_failed` | pr-submit failed, and the reason if recorded | "misrouted PR, corrupt run-log, or other unrecoverable failure" in pr-submit's state machine and, for a misrouted pull request, its instruction to halt and have the operator close it |
+
+Each stop also prints, as a fact and never as an action the creator takes: if the person decides to run pr-submit again on this pull request, adding `--output-dir <run>/pr-submit-<k>/` (the next free folder, named in the line) lets a later rerun of the creator find that run's log; without it the creator also looks in pr-submit's default folders.
+
+## A recorded unsuccessful result is never retried
+
+pr-submit's terminal states are final: it never moves out of one, and `--resume` of a log that already holds a terminal event runs no new review round. So `--resume` is used only for a log with no terminal event (a run that was cut off). A log whose last terminal event is not `terminal_clean` stops the run with `E-SKC-STEP-FAILED` naming wave 7, the status and its recorded reason, and every rerun stops again the same way. The creator never types the `--pr <N>` retry, never raises or resets the round limit and never answers a decision pr-submit left to a person. The re-run pr-submit's own halt messages describe is the person's; the creator only recognises its result afterwards, by the rule below.
+
+## How a later, person-run review is recognised
+
+`pr-lookup` and `wave-check --wave 7` apply this identification rule, read-only, whenever the newest `<run>/pr-submit*/` folder holds a log `F` whose last terminal event is not `terminal_clean`. A candidate log `L` counts only when all five checks hold:
+
+1. Same repository: every event of `L` that carries `pr.repo` names `origin`'s `owner/repo`, and at least one does.
+2. Same pull request: `L` is named `monitor-run-<N>.jsonl`, `<N>` being the number in `F`'s own name, and the `pr.number` of its events is `<N>`.
+3. Same head branch: the `pr.head` of its events is the `branch:` of `commit.md`, and the read-only lookup finds exactly one row, number `<N>`, with this head, base, repository and fork flag.
+4. Same revision: the remote branch tip equals the last recorded revision of this pull request (the `target_sha` of the last `push_completed` event of `L`, else that of `F`, else `commit:` of `commit.md`), and `commit:` is an ancestor of that tip.
+5. Written after the failure: `L` is not `F`, its `run_id` differs from `F`'s, and the `timestamp` of its first event is later than the `timestamp` of `F`'s last terminal event. When either timestamp is missing or unreadable the logs cannot be ordered, so `L` does not count. File times are never used.
+
+It looks at every `<run>/pr-submit*/monitor-run-<N>.jsonl` other than `F` and every `.dev/pr-monitor/pr-<N>-*/monitor-run-<N>.jsonl`. Exactly one candidate counts and its last terminal event is `terminal_clean`: wave 7 is finished with `W-SKC-PR-ATTACHED`, which records that log's path and that the person ran that review (`pr: done <N> <url> person-run=<log path>`). No candidate counts: stop again with `F`'s status and reason, listing each log found and the check it failed (`unmatched`). More than one counts: stop (`ambiguous_person_runs`). The one that counts has no terminal event (`person_run_unfinished`) or a last terminal event that is not clean: stop with that log's own status and reason. A log that cannot be read as JSON lines: stop (`unreadable_log <path>`). The creator never picks a log by file time and never guesses.
+
+## Output
+
+- Wave 6 writes `<run>/stage.txt`, `<run>/conflict.md` when `stage-plan` refuses `E-SKC-OWNERSHIP`, `<run>/gate.json` and `<run>/commit.md`, all through `scripts/creator.sh`; and the commit and the push to `origin` through the git lines above.
+- Wave 7 writes only the `<run>/pr-submit*/monitor-run-<N>.jsonl` log and the pull request, both through pr-submit.
+
+## Ending check
+
+- Wave 6 is finished when `<run>/commit.md` holds `commit:` with a 40-hex id, `plan gate: ok` and `pushed: yes`.
+- Wave 7 is finished when `scripts/creator.sh wave-check --run <run> --wave 7` printed `ok`: the newest `<run>/pr-submit*/` folder holds exactly one `monitor-run-<N>.jsonl` and the last terminal event of that log is `terminal_clean`; or `warn` (`W-SKC-PR-ATTACHED`) after a lost-create attach, or after a recorded failure followed by exactly one later person-run log that passes the identification rule and ends `terminal_clean`.
+- A stop of either wave prints the three stop lines (and the fourth line where this file says so), then the result block with `status: stopped`; the run has ended and nothing is pending.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index ae87fec94..5672d04f4 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3405,6 +3405,14 @@ _ITERPLAN_REASON = (
     "/sc:iteration-plan is on the never-as-worker list; the line is error text or a source label of its "
     "gh wrapper, which refuses every write call outside a closed list of writes"
 )
+_SKILL_CREATOR_REASON = (
+    "/sc:skill-creator has no unattended conversion; workers can invoke it but only a session "
+    "already authorized for this action performs it, after transfer to the coordinator if needed"
+)
+_SKILL_CREATOR_READ = (
+    "a read-only pull request lookup (gh pr list with --repo, --head, --base and --state all) "
+    "that decides attach or create; it writes nothing"
+)
 
 # (repo-relative path, verb(s), stripped line) -> (category, one-line reason)
 WRITE_VERB_CLASSIFICATION = {
@@ -5262,6 +5270,31 @@ WRITE_VERB_CLASSIFICATION = {
         "gh pr",
         'M=$(gh pr view "$N" --repo "$R" --json mergeCommit </dev/null 2>/dev/null | jq -r \'.mergeCommit.oid // empty\' 2>/dev/null)',
     ): ("read-only", _RT_READ),
+    (
+        "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md",
+        "git add",
+        "git add .dev/tasks",
+    ): ("no-command", _SKILL_CREATOR_REASON),
+    (
+        "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md",
+        "git add",
+        "git add -- <each path of the stage list, written out>",
+    ): ("no-command", _SKILL_CREATOR_REASON),
+    (
+        "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md",
+        "git commit",
+        'git commit --only -m "feat: add /sc:<x> command and sc-<x>-protocol skill" -m "Skill-creator-run: <key>" -- <each path of the stage list, written out>',
+    ): ("no-command", _SKILL_CREATOR_REASON),
+    (
+        "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md",
+        "git push",
+        "git push -u origin <branch>",
+    ): ("no-command", _SKILL_CREATOR_REASON),
+    (
+        "src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh",
+        "gh pr",
+        'out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq \'.[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv\' </dev/null 2>/dev/null) || refuse pr-lookup E-SKC-PR-LOOKUP read_failed',
+    ): ("read-only", _SKILL_CREATOR_READ),
 }
 
 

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
