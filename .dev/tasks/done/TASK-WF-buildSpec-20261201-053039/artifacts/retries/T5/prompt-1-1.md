c8bf0374cfd63cd6e02624947770a19c38244e55
Review one task for spec compliance.

Task brief: ## Task 5: Add the criteria steps to claim Wave 4 and name the script in SKILL.md

Depends on: Task 3

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, after the Wave 4 paragraph "Missing or empty file: retry the worker once...", add a paragraph for the orchestrator: after the worker returns (and after its one retry) run `"<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N> --out <D>/criteria.md` and then `append --criteria <D>/criteria.md --to <D>/issue-summary.md`, each through `uv run --no-project python`. A failure of either is one warning line in the final output ("criteria handoff unchecked: <reason>") and never a STOP, because the Wave 3 assignment has already happened. State that a re-claim rewrites the summary from its template and appends again, so the block is replaced in place, and that existing plans keep their byte-exact snapshot. Add the matching warning line to the Final output section's warning list. In `src/superclaude/skills/sc-issue-protocol/SKILL.md`, add the files-inventory row for `scripts/issue_criteria.py` (claim Wave 4: writes the issue's acceptance criteria into the summary) and one clause in claim step 5 naming the two commands. Leave the summary template, the worker's job, the `spec-route` rule, the hours rubric and the create depth mapping unchanged.

Acceptance criteria:
- `SKILL.md` names `scripts/issue_criteria.py` so the two-way inventory check of `tests/skills/test_issue_protocol.py` passes, and stays under 500 lines.
- `refs/claim.md` Wave 4 names `extract` and `append` after the worker and states the warning-only failure rule.
- `tests/commands/test_issue_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_t1_fallback.py` and `tests/skills/test_issue_orca_worktree.py` still pass.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: c8bf0374cfd63cd6e02624947770a19c38244e55
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 528096fc4..ced638189 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -32,6 +32,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
+| `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 chains and the plan gate carry and cite them |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): the only file that calls `orca` |
 | `templates/scout-report.md` | `scout.md` (both modes) |
 | `templates/accuracy-check-comment.md` | `accuracy-check.md` (claim, posted) |
@@ -85,7 +86,7 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13); it writes `<D>/scout.md` from `templates/scout-report.md`.
 3. **Wave 2, edge cases** from `scout.md`: a pull request is STOP `E-NOT-AN-ISSUE`; closed or assigned to someone else stops with the stated message and no write (B9); re-claim continues; earlier marked comment IDs are kept for Wave 6. A read-only blocker check follows (the GitHub "blocked by" list of the issue, read before the Wave 3 assignment): an open blocker is STOP `E-BLOCKED` naming each one, with no write; none or only closed blockers continues; an unreadable list continues and the final output says the check could not run.
 4. **Wave 3, assign.** `gh issue edit <N> --repo <R> --add-assignee @me` (failure STOP `E-ASSIGN-FAILED`, before ClickUp and any comment), then `scripts/clickup_claim.py` with stdout to `<D>/clickup.json`; every ClickUp outcome except an argument error is non-fatal.
-5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings.
+5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then the orchestrator runs `scripts/issue_criteria.py extract` and `append` to put the issue's acceptance criteria into `<D>/issue-summary.md` (a failure is one warning, never a STOP).
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 and Wave 8, except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. The step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step. Every failure is a warning: the claim `status` stays `success`.
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index ce186c155..49acefa82 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -63,6 +63,8 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 
 Missing or empty file: retry the worker once, then STOP `E-WORKER-NO-OUTPUT` naming the missing path.
 
+Acceptance criteria handoff (orchestrator). After the worker returns, and after its one retry, run `uv run --no-project python "<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N> --out "<D>/criteria.md"` and then `uv run --no-project python "<skill base>/scripts/issue_criteria.py" append --criteria "<D>/criteria.md" --to "<D>/issue-summary.md"`. The script reads the issue body once, writes the issue's acceptance criteria as one `sc:issue:criteria` block of `REQ-<N><ddd>` bullets, and the second command puts that block into the summary. A failure of either command is one warning line in the final output, `criteria handoff unchecked: <reason>`, and never a STOP, because the Wave 3 assignment has already happened. A re-claim rewrites the summary from its template and appends again, so the block is replaced in place; plans that already exist keep their byte-exact snapshot. The summary template, the worker's job, the `spec-route` rule and the hours rubric below do not change. Wave 7 copies `<D>`, `criteria.md` included, into the worktree.
+
 ### Effort and complexity rubric (default D5)
 
 | Complexity | Rule |
@@ -156,5 +158,5 @@ Print, in this order:
    - `already_launched`: "agent already launched at <launched_at>" plus the script's `detail`, which names the two files that hold the `launch` entry (`<D>/worktree.json` and a file in the worktree's git directory); the user removes the entry from both to launch again. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from the `launch` entry of `<D>/worktree.json` or, when that file has none, from the mirror file the script's `detail` names; the stored level wins over the level picked in Wave 5.
    - Failed worktree (Wave 7 `status` `failed`) or failed launch (`status` `failed`): print no `Level:` line; the launch result and the warnings below name the failure.
    - `--pipeline none`: "No worktree created and no agent launched. Open .dev/issues/<N>/next-steps.md in this checkout and run its commands in your own session."
-4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the two tables above. For `W-LAUNCH-FAILED`, also print the launch JSON's `hand_command` when it is not null (the remedy line promises it), and tell the user that an agent started by hand is not governed by the enforcement hook. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too.
+4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the two tables above. For `W-LAUNCH-FAILED`, also print the launch JSON's `hand_command` when it is not null (the remedy line promises it), and tell the user that an agent started by hand is not governed by the enforcement hook. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too. When the Wave 4 acceptance criteria handoff failed, also print the held `criteria handoff unchecked: <reason>` line, for `--pipeline none` too.
 5. The return contract (`SKILL.md`) and STOP.

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents of claim.md and SKILL.md looked up with Grep (tests named in the task acceptance criteria were run and pass); no symbol changed.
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
