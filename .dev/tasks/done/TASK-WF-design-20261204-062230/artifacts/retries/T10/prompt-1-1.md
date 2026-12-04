70aa8becc15b8b58bdadf3c35be3ab2af45081ce
Review one task for spec compliance.

Task brief: ## Task 10: Wire `--prepare` into `SKILL.md`

Depends on: Task 9, Task 7

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md` (source section 3.2, 3.3 and decision 8). Files table: add rows for `refs/prepare.md` (loaded by claim Wave 3b and create step 6b with `--prepare`) and `scripts/issue_prepare.py`. Claim list: add a "Wave 3b" step after Wave 3 (assign) that loads `refs/prepare.md` and runs the helper only with `--prepare`. Create list: add "step 6b" after the dependency writes. Reword the call rule at line 89 (every `gh api` path is `user` or spells `repos/<R>/...`) to add one exception for the GraphQL calls of `scripts/issue_prepare.py`, whose repository comes only from `<R>` passed as variables. Reword the allowed-write list at line 90 to add `gh issue edit <N> --repo <R> --add-label "<name>"` and the one Project-field mutation of `scripts/issue_prepare.py`. In the create description at line 18 change the self-assignment sentence to "no self-assignment except with `--prepare`". Add the Will sentence and the five Will Not prohibitions of source section 3.1 while keeping `Write any issue field other than Complexity.`. Add the five STOP codes and the row "`--prepare` write refused, not applied, or unreadable: continue, list `not set: ...`, `status` stays `success`" to the error table. In `## Return contract` add a fourth yaml block that both modes print last, holding `prepare: not_requested | complete | partial | failed` and `prepare_not_set: [...]`, with the sentence that a `partial` or `failed` result never changes `status: success`.

Acceptance criteria:
T10.AC1: The Files table lists `refs/prepare.md` and `scripts/issue_prepare.py`, and the claim and create lists name Wave 3b and step 6b.
T10.AC2: `## Return contract` holds four yaml blocks and the fourth has exactly the keys `prepare` and `prepare_not_set`; the first three blocks are unchanged.
T10.AC3: The Will Not list still contains `Write any issue field other than Complexity.` and names `Approved`, a grant row, adding to a Project and approved issues.
T10.AC4: The error table contains the five new STOP codes.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 70aa8becc15b8b58bdadf3c35be3ab2af45081ce
Diff against the start snapshot: --- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -15,7 +15,7 @@
 Two modes, chosen by the command (`~/.claude/commands/sc/issue.md`), which has already validated the flags:
 
 - **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and write one handoff record (`superclaude issue-pipeline handoff-create`) for the project's primary coordinator, which starts the one work agent there with `worker-start` at the level `--pipeline` names: `worktree` plans and waits for approval. `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the work agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
-- **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment (B6).
+- **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment except with `--prepare` (B6).
 
 For issues filed through `/sc:issue --create`, its four templates replace the template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed without `/sc:issue`.
 
@@ -30,11 +30,13 @@
 | `refs/chains.md` | claim Wave 5: the six default next-step chains and the `/sc:recommend` goal format |
 | `refs/labels.md` | create Wave 5: the mode labels, the issue type and Complexity field rules, the output lines and the maintainer's one-time label creation lines |
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
+| `refs/prepare.md` | claim Wave 3b and create step 6b, only with `--prepare`: the helper call, the output lines, the consent line, the return-contract values, the repeat and partial-failure rules and what is never written |
 | `refs/estimate.md` | claim Wave 4, the estimate job (phase 3, adoption): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
+| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login, applies the watcher's trigger label, sets the Project Status and Pipeline, reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: runs the read-only searches and body GETs for the related-issue check itself, writes `<D>/candidates.json` and prints counts only, never a title or a body |
@@ -86,8 +88,8 @@
 ## Repository and GitHub call rules
 
 - `<R>` is the `origin` repo, printed by `uv run --no-project python "<skill base>/scripts/origin_repo.py"`. Nothing else is consulted: not `gh repo set-default`, not gh's fork-parent default, not a `--repo` flag (B10). There is no `--repo` option on the command.
-- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule).
-- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.
+- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule). A second exception is the GraphQL calls of `scripts/issue_prepare.py` (only with `--prepare`): the repository comes only from `<R>`, passed as the `owner` and `name` variables, never as inline names or a brace placeholder.
+- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher's trigger label, only with `--prepare`), the GraphQL reads and the one Project-field mutation of `scripts/issue_prepare.py` (only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.
 - `git fetch origin` is the only fetch; no other remote is added or fetched.
 - Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one combined question, for a supported contradiction of the user's own description, instruction or flag, for a Duplicate ruling or for an Overlap ruling, never for added material (`refs/create.md`, default D14).
 - `.dev/issues/` is never staged or committed by this skill (default D24).
@@ -101,6 +103,7 @@
 2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13); it writes `<D>/scout.md` from `templates/scout-report.md`.
 3. **Wave 2, edge cases** from `scout.md`: a pull request is STOP `E-NOT-AN-ISSUE`; closed or assigned to someone else stops with the stated message and no write (B9); re-claim continues; earlier marked comment IDs are kept for Wave 6. A read-only blocker check follows (the GitHub "blocked by" list of the issue, read before the Wave 3 assignment): an open blocker is STOP `E-BLOCKED` naming each one, with no write; none or only closed blockers continues; an unreadable list continues and the final output says the check could not run.
 4. **Wave 3, assign.** `gh issue edit <N> --repo <R> --add-assignee @me` (failure STOP `E-ASSIGN-FAILED`, before ClickUp and any comment), then `scripts/clickup_claim.py` with stdout to `<D>/clickup.json`; every ClickUp outcome except an argument error is non-fatal.
+4b. **Wave 3b, prepare.** Only with `--prepare`: load `refs/prepare.md` and run `scripts/issue_prepare.py` with `--membership-reads 1`; its lines go to the final output and its JSON to `<D>/prepare.json`. Exit 1 or 2 is one warning line `prepare unchecked: <reason>`, never a STOP: the Wave 3 assignment already happened.
 5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then step 4b (`refs/claim.md`, phase 3): `scripts/estimate_filter.py` writes the facts file and the pointer, the `issue-estimator` agent (never pass the `model` parameter) writes `<D>/estimate/<run-id>/output.md`, and `scripts/estimate_lookup.py` `validate-breakdown`, `classify` and `apply` add the marked estimate block to `<D>/issue-summary.md`, rewrite its `Complexity:` and `Effort estimate:` lines from the estimate (`spec-route:` stays as the worker wrote it) and write `result.json`; a failure is recorded as `estimate job: <cause>` and never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`. Then the orchestrator runs `scripts/issue_criteria.py extract` and `append` to put the issue's acceptance criteria into `<D>/issue-summary.md` (a failure is one warning, never a STOP).
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 (worktree) and Wave 8 (handoff), except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
@@ -118,6 +121,7 @@
 4. **Wave 3, pick the template**: mode selects feature or bug; `quick`/`standard` select the simple template, `deep` the complex one.
 5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth the worker fills `## Priority`, `## Fix approach` and `## Test plan` from the `/sc:analyze` pass and never writes "Not known yet" there (rules in `refs/create.md`). Ask no question when `draft-notes.md` holds only additions or nothing and `related-issues.md` holds no Duplicate or Overlap ruling; ask one combined question only for a supported contradiction of the user's own description, instruction or flag, a Duplicate ruling or an Overlap ruling.
 6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); record each Blocked by and Blocks pair with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:`, `unjudged:` and `check did not run:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).
+6b. **Wave 5, step 6b, prepare.** Only with `--prepare`, and only when the issue exists (never for the Duplicate stop or the comment-instead branch): after the dependency writes of step 6a and before the pushback comment, load `refs/prepare.md` and run `scripts/issue_prepare.py` with `--membership-reads 3`; its JSON goes to `.dev/issues/<N>/prepare.json` and its lines to the final output, after the `not set` lines of the classification. Exit 1 or 2 is one warning line `prepare unchecked: <reason>`, never a STOP.
 
 ## Return contract
 
@@ -168,6 +172,15 @@
 dependencies_recorded: [<each recorded pair as "#<A> blocked by #<B>" (#<A> the blocked issue), or empty>]
 ```
 
+Both modes print this last block after their own fields (claim: after the ten fields above; create: after the seven):
+
+```yaml
+prepare: not_requested | complete | partial | failed
+prepare_not_set: [<each "not set" line without its prefix>, ...]
+```
+
+`prepare` is `not_requested` unless `--prepare` was typed, and `prepare_not_set` is then `[]`. A `partial` or `failed` result never changes `status: success` and never stops the run (`refs/prepare.md`).
+
 On a STOP, also print the STOP code and its message.
 
 ## Error handling
@@ -175,6 +188,8 @@
 | Scenario | Behavior |
 |---|---|
 | Both or neither of `--claim` / `--create`; bad flag value; empty description; `--depth`, `--mode` or `--type` with `--claim` (`E-CREATE-ONLY-FLAG`); `--pipeline` or `--submit` with `--create` (`E-CLAIM-ONLY-FLAG`); `--submit` with a value, without `--pipeline full`, or with no `--pipeline` (`E-SUBMIT-NEEDS-FULL`) | The command STOPs with usage before Activation |
+| `--prepare-status` or `--prepare-level` without `--prepare`, or `--prepare` with a value (`E-PREPARE-NEEDS-FLAG`); a `--prepare-status` or `--prepare-level` value outside its list; `--prepare-status implement`, `in-progress`, `in-review` or `done` (`E-PREPARE-STATUS-NOT-SETTABLE`); `--prepare-status ready` with `--prepare-level none` (`E-PREPARE-READY-NEEDS-LEVEL`); `--claim --prepare` with an explicit `--pipeline worktree` or `full` (`E-PREPARE-PIPELINE-CLASH`) | The command STOPs with usage before Activation |
+| `--prepare` write refused, not applied, or unreadable | Continue; list each `not set: ...` line in the final output; the `status` stays `success` (`refs/prepare.md`) |
 | No `origin`, or `origin` is not GitHub | STOP `E-NO-ORIGIN` |
 | Claim URL on another repo | STOP `E-FOREIGN-REPO` |
 | `gh auth status` fails | STOP `E-GH-AUTH` |
@@ -211,6 +226,7 @@
 - Write every artifact under `.dev/issues/` from its template.
 - Post directly, and edit an earlier marked comment instead of posting a duplicate.
 - After the comments, and unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` through `scripts/orca_worktree.py` and write one handoff for the coordinator through the `superclaude issue-pipeline` verbs; the coordinator, not the claim, starts the work agent at the chosen level; `--pipeline none` stops after the comments with no worktree.
+- With `--prepare`: assign the issue, apply the watcher's trigger label when the repository already has it, set Status and Pipeline on the issue's existing live Project item, read each back, and list everything it could not set.
 
 ## Will Not
 
@@ -219,6 +235,7 @@
 - Pass an Orca link flag, or call `orca` anywhere but `scripts/orca_worktree.py`.
 - Create a label, an issue type, an issue field, a ClickUp task or a GitHub repository setting.
 - Write any issue field other than Complexity.
+- With `--prepare`: write the `Approved` field, record a grant row or any approval; add an issue to a Project; create a Project field or option; move a Status that is neither empty nor Backlog; set Status or Pipeline on an approved issue.
 - Pass the `model` parameter on an Agent call, or fall back to an alias.
 - Touch any repository other than `origin`, or fetch any other remote.
 - Stage or commit `.dev/issues/`, or edit source code.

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
