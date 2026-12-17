fff07242326f86ffc6561c0e2a21aca72238d70f
Review one task for spec compliance.

Task brief: ## Task 15: Write the results of the open checks and the follow-ups into .dev/issues/1321/progress.md

Depends on: Task 5, Task 8, Task 9, Task 11, Task 12, Task 13, Task 14

Run `make sync-dev` and `make verify-sync`, then the regression gate `make lint` and `uv run pytest tests/core tests/commands tests/skills tests/recommend tests/release_prep`, fix anything the new files caused, and record the results in `.dev/issues/1321/progress.md` (the file already exists with a log and a table of ten items; fill the table's Result column, do not delete earlier lines). Items of design section 17 to settle and record, each with how it was checked: the real line count of `scripts/release_prep.py` against the design's 130 to 160; the result of `gh pr list --repo IronbellyOrg/IronClaude --state all --search '"chore(release): prepare 6.1.0" in:title' --json number,title,state,mergeCommit` and `gh pr view 657 --repo IronbellyOrg/IronClaude --json mergeCommit,state,title` (PR 657 is the merged 6.1.0 prep PR; read only); whether `/sc:pr-submit` accepts a branch made by Orca as its head (read the `sc-pr-submit-protocol` skill's `SKILL.md` and its refs from the user's `.claude` folder; report UNVERIFIED if only a run can settle it); whether Orca can name a prep worktree before an issue number exists (read `orca worktree create --help` output only; create nothing); whether the release-testing `templates/result.md` has a `next:` key (read the sibling release-testing worktree design or template if it is on disk, else UNVERIFIED); how many write-verb rows the skill needed (from Task 11); whether the "## Generator-Constraint Considered" section applies (the workflow `.github/workflows/contract3-generator-constraint-lint.yml` selects only `**/gates.py`, `**/structural_checkers.py` and `**/*_validator.py`, so the new script is not selected, and no new file matches those names); whether a scan of typed branch names reaches `scripts/` (search `.github/workflows` and `tests` for such a scan and report what was found); and that the Skill-tool window question stays UNVERIFIED unless a run shows it. Then add a `Follow-ups, not made here` section listing the edits of design section 10 (release-testing design edits 1 to 4, release design edits 1 to 6, the post-release conflict table, and the acceptance and Out-of-Scope edits to issues 1267 and 1269) so the owner can open them.

Acceptance criteria (ids added by the orchestrator):
T15.AC1: `.dev/issues/1321/progress.md` has a result for each of the ten rows (no row left as "not yet") and a section `Follow-ups, not made here`.
T15.AC2: The regression gate result is written in the file: `make verify-sync`, `make lint`, and the pytest paths named above, each with pass or the exact failing test names.
T15.AC3: `git status` shows no staged path under `.claude/` and `.dev/tasks/` is the only `.dev` folder staged.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: fff07242326f86ffc6561c0e2a21aca72238d70f
Diff against the start snapshot: === untracked file .dev/issues/1321/progress.md: diff of the start snapshot (a/) against the file now (b/) ===
diff --git aa/.dev/issues/1321/progress.md b/b/.dev/issues/1321/progress.md
index e2f87e7bd..a9c1989bd 100644
--- aa/b/.dev/issues/1321/progress.md
+++ b/b/.dev/issues/1321/progress.md
@@ -16,15 +16,15 @@ Branch: `clayphi/issue-1321` (cut from `origin/integration` 1b5ece8be, design co
 
 | # | Item | Result |
 |---|---|---|
-| 1 | Script size (design says 130 to 160 lines) | not yet |
-| 2 | `gh pr list --search` with a quoted title phrase, and `gh pr view --json mergeCommit` on a prep PR | not yet |
-| 3 | Does `/sc:pr-submit` accept an Orca-made worktree branch as head | not yet |
-| 4 | Can Orca name a prep worktree before the issue number exists | not yet |
-| 5 | Does the release-testing `templates/result.md` have a `next:` key | not yet |
-| 6 | How many write-verb audit rows `SKILL.md` needs | not yet |
-| 7 | Does the "Generator-Constraint Considered" PR section apply to `scripts/release_prep.py` (workflow selects only `**/gates.py`, `**/structural_checkers.py`, `**/*_validator.py`) | not yet |
-| 8 | Does the T1 branch-name scan reach `scripts/` | not yet |
-| 9 | Skill-tool window sharing | not yet |
+| 1 | Script size (design says 130 to 160 lines) | MEASURED: `scripts/release_prep.py` is 702 lines (`wc -l`), about 4.4 times the guess. Owner ruling: accept the size sentence of Task 3 as unmet; 702 real lines. Per-group counts are in "Script size by function group" below. |
+| 2 | `gh pr list --search` with a quoted title phrase, and `gh pr view --json mergeCommit` on a prep PR | VERIFIED on PR 657 (the merged 6.1.0 prep PR): `gh pr list --repo IronbellyOrg/IronClaude --state all --search '"chore(release): 6.1.0 version, changelog" in:title'` finds it, and `gh pr view 657 --repo IronbellyOrg/IronClaude --json mergeCommit` gives oid `5772d21ad01c725665897597e141af081f6e491f`. Not tested on a prep PR with the new title `chore(release): prepare X.Y.Z`, because none exists yet (the 6.1.0 prep PR used a different title). |
+| 3 | Does `/sc:pr-submit` accept an Orca-made worktree branch as head | UNVERIFIED by a run. Read `~/.claude/skills/sc-pr-submit-protocol/SKILL.md`: it takes `--head <branch>` as plain PR context and states no rule about how the branch was made or named, so nothing there rules an Orca branch out. Only a real run settles it. |
+| 4 | Can Orca name a prep worktree before the issue number exists | YES by the help text, UNVERIFIED by a run (nothing was created). `orca worktree create --help` lists only `--name <name>` as required; `--issue` is optional (and banned for this repo) and `--branch <name>` can set the branch name. The command itself makes no worktree. |
+| 5 | Does the release-testing `templates/result.md` have a `next:` key | YES. The sibling worktree `release-testing-skill` (branch `clayphi/issue-1267`, not merged) has `src/superclaude/skills/sc-release-testing-protocol/templates/result.md` with `next: {{NEXT}}` on line 16. That branch is unmerged, so the key can still change. |
+| 6 | How many write-verb audit rows `SKILL.md` needs | 2 rows, added to `WRITE_VERB_CLASSIFICATION` in `tests/skills/test_worker_contract.py` (Task 11), category `never-worker`: the skill's `git add` line and its `git commit -m` line. |
+| 7 | Does the "Generator-Constraint Considered" PR section apply to `scripts/release_prep.py` (workflow selects only `**/gates.py`, `**/structural_checkers.py`, `**/*_validator.py`) | NO. `.github/workflows/contract3-generator-constraint-lint.yml` `paths:` lists exactly those three globs; none of the new files matches them. The section is not needed in the PR body. |
+| 8 | Does the T1 branch-name scan reach `scripts/` | NO scan found that does. Searched `.github/workflows` and `tests`: the only branch-name scan is `tests/skills/test_post_release_base_branch.py` (post-release skill and command under `src/`). `tests/release_prep/test_script_rules.py` covers the script itself. UNVERIFIED whether a scan exists outside those two places. |
+| 9 | Skill-tool window sharing | UNVERIFIED. Only a run can show it; no run was made. |
 | 10 | Does any open issue already cover prep | answered: none found (search "release-prep", 12 Dec) |
 - 2026-12-12 15:20 UTC: /sc:implement running on plan TASK-WF-design-20261212-060012 (ledger: .dev/tasks/to-do/TASK-WF-design-20261212-060012/progress.md). Tasks 1 and 2 compliant. Task 3: behavior passes; only the "about 130 to 160 lines" sentence is unmet (real size 702 lines). Owner ruling given through the coordinator for Clay and recorded in the ledger; Task 3 marked complete. Conditions from the coordinator: Task 15 reports the line count per function group; nothing added beyond the design.
   - Settled design check: the quoted-title `gh pr list --search` and `gh pr view --json mergeCommit` both work on PR 657 (merge commit 5772d21ad01c725665897597e141af081f6e491f); a prep PR was not available to test.
@@ -32,3 +32,45 @@ Branch: `clayphi/issue-1321` (cut from `origin/integration` 1b5ece8be, design co
 - Design contradiction noted: the plan (design section 7 and 9) says the skill and command name no `src/superclaude/` path, while the skill must name two of the five prep paths that start with it. Read as: no path of another primitive; the tests of Tasks 8 and 9 pin that reading.
 - 15:50Z Task 12 done: routing row added, plugin copy identical, 271 routing tests pass, reviewer no findings. Task 13 started.
 - 15:51Z Task 13 done: commands.md (count 39 wording, index row, section) and flags.md table added; reviewer no findings. Task 14 started.
+- 15:52Z Task 14 done: changelog subsection first under Unreleased, reviewer no findings. Task 15 started.
+
+## Script size by function group (Task 15, condition 1 of the coordinator's answer)
+
+`scripts/release_prep.py` is 702 lines. Counted with Python's `ast` module: each function's lines run from its `def` to the line before the next top-level item, so blank lines belong to the function above them. The design guessed 130 to 160 lines.
+
+| Lines | Group | Functions |
+|---|---|---|
+| 68 | Header: docstring, imports, constants and the verb tables | (module level) |
+| 33 | git and gh runner, and the one output line | `_allowed`, `_run`, `emit`, `refuse` |
+| 99 | Context: roles, origin, tags, file reads | `_role`, `_roles`, `_origin`, `_vt`, `_tags`, `_context`, `_read`, `_show`, `_section`, `_has_version` |
+| 98 | `propose`: prep PR lookup and PR step | `_gh_json`, `_find_prep_pr`, `_other_open`, `_pr_step` |
+| 104 | `propose`: tree state and facts | `_dirty`, `_tree_step`, `_facts` |
+| 64 | `propose`: the command | `cmd_propose` |
+| 121 | `check`: the eight legs and the `LEGS` table | `_leg_version_format`, `_leg_version_files`, `_leg_unreleased_empty`, `_leg_section_ok`, `_leg_entries_kept`, `_leg_tag_absent`, `_leg_source_tags`, `_leg_notes`, `LEGS` |
+| 87 | `check`: merge commit and the command | `_merge_commit`, `cmd_check` |
+| 28 | `main` and the entry line | `main`, `if __name__` |
+| 702 | Total | |
+
+Read from the table (fact): `propose` is 365 lines with the context group, `check` is 208 lines, and the shared plumbing (header, runner, `main`) is 129 lines. Only the shared plumbing is close to the design's whole guess. The two largest single functions are `_tree_step` (63 lines) and `cmd_propose` (62 lines). Why the guess was low is not recorded anywhere I can verify, so I do not claim a cause.
+
+## Regression gate (Task 15), 12 Dec
+
+| Check | Result |
+|---|---|
+| `make sync-dev` | exit 0 |
+| `make verify-sync` | pass: "All components in sync." |
+| `make lint` | pass: `ruff check .` all checks passed; `make lint-architecture` passed with 5 warnings, all on commands that existed before this work |
+| `uv run pytest tests/core tests/commands tests/skills tests/recommend tests/release_prep` | 6386 passed, 2 skipped, 2 xfailed, 1 failed |
+| The one failure | `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`. Not caused by this work: the test file and the issue skill are unchanged by this branch (`git diff origin/integration` on both is empty), and the test runs `git add .claude/settings.local.json` in a temporary repository, which fails because the machine's global ignore file `~/.config/git/ignore` ignores `**/.claude/settings.local.json`. It is expected to fail the same on `integration` on this machine; that was not run. |
+
+## Follow-ups, not made here
+
+These are edits in other designs and issues that design section 10 lists. They are not made in this pull request, so the owner can open them.
+
+1. Release-testing design (issue 1267, branch `clayphi/issue-1267`): edits 1 to 4 of design section 10.
+2. Release design (the release command's design): edits 1 to 6 of design section 10.
+3. The post-release conflict table of design section 10.
+4. Acceptance and Out-of-Scope edits to issues 1267 and 1269.
+5. Two rules were read more narrowly than the design words them, so the owner can confirm or change them: the ban on typed branch names covers the names the script has no need for (`main` and `staging` stay, because the script must contain those words), and the skill and command name no `src/superclaude/` path except the two prep paths that start with it.
+6. Two Medium findings of the plan review were not repaired: F3 (the Task 13 count sentence was about `master`; it is now worded for `master` at the checked commit plus this tree) and N-1 (the backticked-token pin of Tasks 6 and 8 against the `next:` text).
+7. Release testing's `templates/result.md` `next:` key sits on an unmerged branch (item 5 above); recheck it when issue 1267 lands.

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
