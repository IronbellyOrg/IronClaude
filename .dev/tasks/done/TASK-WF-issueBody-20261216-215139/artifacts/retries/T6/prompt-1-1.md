b506ce374445483d19949486072b349d607eca22
Review one task for spec compliance.

Task brief: ## Task 6: Add the package, Orca and Project steps to the runbook

Depends on: Task 1

Edit `docs/testing/release/rehearsal.md` (prerequisites start at line 26, block 2 at line 57, block 6 at line 135) in the repository's existing style (plain sentences, fenced blocks that set their own variables, `<real-checkout>`, `<scratch-owner>`, `<scratch-repo>` and `<scratch-clone>` placeholders):

- Under the scratch-repository prerequisites add a bullet that the Python package `superclaude` installed on the machine must be current, with the command `pipx install --force <real-checkout>` and the check `pipx list --short`, and says why: an old package (6.1.0 in the first rehearsal) has no `worktree_same_repo`, and `/sc:pr-submit --worktree` and the claim then stop with nothing created, not with `pr_head_mismatch` or `worktree_invalid`. `worktree_same_repo` is defined in `src/superclaude/pr_submit/fsm.py`.
- In block 6, after the clone, add a block that registers the scratch clone in Orca (`orca repo add --path <scratch-clone> --kind git --json`) and says that without it `/sc:issue --claim` stops at its worktree step with `W-ORCA-LIST-FAILED` and writes a failed handoff. `W-ORCA-LIST-FAILED` is a code of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.
- In block 7 or block 2, add the step that adds the parent issue to the linked Project by hand when `file-tests.sh open` stops with `UNSET parent Status Backlog: issue is not in the Project`, with the command `gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>`, then run `open` again. The sentence says that a Project copied from the template has no workflow that adds new issues, so only the parent needs this step because the script adds each row itself.

Acceptance criteria:
- `docs/testing/release/rehearsal.md` holds the exact strings `pipx install --force <real-checkout>`, `worktree_same_repo`, `orca repo add --path <scratch-clone> --kind git`, `W-ORCA-LIST-FAILED`, `gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>` and `issue is not in the Project`.
- The runbook holds no em dash or en dash and no upstream repository name, and every new fenced block sets the variables it uses.
- `worktree_same_repo` appears in `src/superclaude/pr_submit/fsm.py` and `W-ORCA-LIST-FAILED` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (Task 8 pins both).

AC ids (in source order):
T6.AC1: `docs/testing/release/rehearsal.md` holds the exact strings `pipx install --force <real-checkout>`, `worktree_same_repo`, `orca repo add --path <scratch-clone> --kind git`, `W-ORCA-LIST-FAILED`, `gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>` and `issue is not in the Project`.
T6.AC2: The runbook holds no em dash or en dash and no upstream repository name, and every new fenced block sets the variables it uses.
T6.AC3: `worktree_same_repo` appears in `src/superclaude/pr_submit/fsm.py` and `W-ORCA-LIST-FAILED` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (Task 8 pins both).
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: b506ce374445483d19949486072b349d607eca22
Diff against the start snapshot: diff --git a/docs/testing/release/rehearsal.md b/docs/testing/release/rehearsal.md
index a477d4bcd..4388c7d7d 100644
--- a/docs/testing/release/rehearsal.md
+++ b/docs/testing/release/rehearsal.md
@@ -31,6 +31,7 @@ The same section lists two more: that the staging ruleset lets the script create
 - The label `enhancement` in the scratch repository (GitHub creates it by default).
 - The settings pass of `file-tests.sh` sets Complexity, Priority, Status and the Project Iteration on every issue, and a setting that fails prints `UNSET` and stops the run. So the organization needs the issue fields `Complexity` and `Priority`, and a Project linked to the scratch repository with a `Status` field and an `Iteration` field. If any is missing the run stops at the first `UNSET`: write that down as a finding, then add the missing piece and run again.
 - Orca installed and running on the machine (`/sc:issue --claim` stops with `E-ORCA-REQUIRED` without it), `gh` signed in as the person, and `jq`.
+- The Python package `superclaude` installed on that machine must be current. Update it from your checkout before you start: `pipx install --force <real-checkout>`, then read the installed version with `pipx list --short`. An old package (6.1.0 in the first rehearsal) has no `worktree_same_repo`, the check in `src/superclaude/pr_submit/fsm.py` that tells whether a worktree belongs to the same repository, and `/sc:pr-submit --worktree` then stops with nothing created, not with `pr_head_mismatch` or `worktree_invalid`.
 - The skill under test installed on that machine: `~/.claude/skills/sc-release-testing-protocol/SKILL.md` exists.
 
 ## Commands, in order
@@ -142,7 +143,17 @@ ls ~/.claude/skills/sc-release-testing-protocol/SKILL.md
 TZ=America/Chicago date '+%Y-%m-%d %H:%M:%S %Z'
 ```
 
-The `origin` line must show the scratch repository. The skill reads `origin` and nothing else, so a clone whose `origin` is the real repository would run against the real repository: check that line before going on. Open Claude Code in `<scratch-clone>` and type:
+The `origin` line must show the scratch repository. The skill reads `origin` and nothing else, so a clone whose `origin` is the real repository would run against the real repository: check that line before going on.
+
+Register the clone in Orca before the session starts:
+
+```bash
+orca repo add --path <scratch-clone> --kind git --json
+```
+
+Without this, `/sc:issue --claim` stops at its worktree step with `W-ORCA-LIST-FAILED` (a code of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`): no worktree is created and the handoff is written with the outcome `failed`. If that has already happened, register the clone, settle the failed handoff and run the claim again.
+
+Open Claude Code in `<scratch-clone>` and type:
 
 ```text
 /sc:release-testing --commit <X>
@@ -153,6 +164,13 @@ Write down the time of each wave start and stop in US Central. Get the time with
 ### 7. What to do at each stop of the session
 
 - **The assignee question (Wave 1).** Answer with the approver account for the parent and any account with write access for the rows, or `Unassigned`.
+- **`file-tests.sh open` stops with `UNSET parent Status Backlog: issue is not in the Project`.** A Project made from a template has no workflow that adds new issues to it, so the parent issue is not in the Project and its Status cannot be set. Add the parent issue by hand (`<P>` is the parent number the `PARENT` line printed), then tell the session to run `open` again:
+
+```bash
+gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>
+```
+
+If a later `UNSET` line gives the same reason for another issue, add that issue the same way.
 - **`NEXT open_pr`.** The session runs the `/sc:pr-submit --monitor 3 --frozen-head --worktree <tmp> ...` line that `promote.sh` printed. Do not change the line. Watch whether pr-submit opens the pull request or halts with `pr_head_mismatch` (this is R-19). Then the session runs `promote.sh run` again.
 - **`WAITING needs_approval pr=<n>`.** Check that the review decision is still open, then approve as the second account in a shell signed in as the approver, never in the session:
 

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
