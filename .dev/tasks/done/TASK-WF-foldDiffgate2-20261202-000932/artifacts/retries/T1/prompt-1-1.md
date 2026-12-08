f07b7b4f90c24cb79442b0b011593d60fb449ad3
Review one task for spec compliance.

Task brief: ## Task 1: Tighten Review Loop bullets 5 and 6 in the source command

Covers R-001, R-002, R-003, R-004 and the source-copy side of R-005.

First write the base commit: run `git merge-base HEAD origin/integration` and save its output as `./artifacts/base-sha.txt` (one line). Then edit `src/superclaude/commands/spec-panel.md` (bullet 5 is line 262, bullet 6 is line 263 at the base; each stays one single line). Read the archive bullets in `.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md` at lines 260, 261 and 271 for intent only; copy none of their program-specific text.

Bullet 5, change A (changed-surface review, R-004). Replace this fragment:

- `then findings on lines changed against the baseline, ignoring whitespace-only changes, each with `origin=changed|unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it;`

with:

- `then findings on the review surface, which is the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings, each with `origin=changed|unchanged`; the rest of the specification is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it, and an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; a finding outside the surface is never blocking;`

Bullet 5, change B (held-count disclosure, R-002). Replace this fragment:

- `with the coverage line `scoped PASS: changed lines + prior blockers`, and whole-document assurance`

with:

- `with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0), and whole-document assurance`

Bullet 6 (fix map per hunk, R-003). Replace the final fragment `and reports the byte size before and after, with the bytes added and deleted per finding id.` with:

- `and reports the byte size before and after, with the bytes added and deleted per finding id; the reviser also ends its output with a fix map that names, for each blocking finding id it applied, the changed hunk it edited (inside the one-sentence reason of that id's line in the `fixmap-v1` block), and `declined <id>` with a reason for each it did not apply (the `rejected` line of that block), so a re-review can see which changed hunk answers which finding.`

Keep unchanged every phrase the existing tests pin: `each keeps its id from the prior report`, `deferred or withdrew`, `cannot match to a prior id with certainty, counts as open`, `` `resolved|open|regressed` ``, `` `scoped PASS: changed lines + prior blockers` `` (with both backticks), `whole-document assurance needs a separate, labelled first review`, `never start a fourth review`, `listing only blocking finding ids`, `prefers deleting or narrowing to adding`, `byte size before and after`, `bytes added and deleted per finding id`. The words parser, script, state machine, transcript and asynchronous must not appear anywhere in the section, and bullet 6 must hold no `<number> bytes` or `<number> words` budget.

Acceptance criteria:
- [T1.AC1] `./artifacts/base-sha.txt` holds one 40-character commit id that `git cat-file -e` accepts and that is an ancestor of `HEAD`.
- [T1.AC2] In `src/superclaude/commands/spec-panel.md` the line starting `5. **Re-review output**` contains both new fragments and the line starting `6. **Reviser contract**` contains the fix map sentence. With `MB` read and guarded as the Constraints say, `git diff --numstat "$MB" -- src/superclaude/commands/spec-panel.md` prints `2`, `2` and the path (two lines added, two deleted), and `git diff -U0 "$MB" -- src/superclaude/commands/spec-panel.md | grep '^@@'` prints exactly one header, `@@ -262,2 +262,2 @@` (the two bullets are adjacent lines, so git reports them as one hunk).
- [T1.AC3] Bullets 1 to 4 and 7, the hard-gate section and the `## Unattended mode` section are unchanged against the base (the single-hunk check above: any change outside lines 262 and 263 adds a second hunk header), and `grep -c -- '--unattended' src/superclaude/commands/spec-panel.md` still prints 4.
- [T1.AC4] `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_severity_rule.py -q` passes for the source-copy cases with no edit to those test files.
Global constraints: - Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
Start sha: f07b7b4f90c24cb79442b0b011593d60fb449ad3
Diff against the start snapshot: diff --git a/src/superclaude/commands/spec-panel.md b/src/superclaude/commands/spec-panel.md
index 98b950605..b2a1b37fd 100644
--- a/src/superclaude/commands/spec-panel.md
+++ b/src/superclaude/commands/spec-panel.md
@@ -259,8 +259,8 @@ When `--focus correctness` is active, the panel MUST produce a State Variable Re
 2. **Grading**: grade by consequence, not by label; CRITICAL is blocking; a MAJOR or an FR-8/FR-9 finding is blocking only if it names a concrete wrong outcome an implementer would produce or a security, data-loss or safety-boundary risk, otherwise it is Medium (a warning listed under `follow-up candidates`); MINOR is a note; Medium and minor findings never trigger a revision, never fail a review and never appear in the Reviser brief.
 3. **Verdict**: a critique-mode report's last line is `verdict: PASS` (minor notes and Medium warnings allowed) or `verdict: FAIL` (a blocking finding is open); the report lists Medium and minor findings under `follow-up candidates`, the session that ran the review asks the user once per loop whether to open an issue for them and creates none without the user's answer, and an `--unattended` run only records the list; a coordinator treats a re-review report with no prior-findings table, any report whose final `verdict:` line is missing or ambiguous, and any report that cites a finding id absent from its table as `verdict: FAIL`, never as PASS and never as zero findings.
 4. **Cap**: at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings; the report header is `review: N of 3`, where N is the prior report's N plus 1 (1 for a first review); a prior-findings file at `review: 3` (a higher value counts as 3) with `verdict: FAIL` means do not review (this check runs before the first-review default of bullet 1), HALT and escalate to the user with the open blocking findings; every run is one review whatever `--iterations` says, and with `--re-review` the command ignores `--iterations`, skips the Improve step and writes no revised specification; Iteration 2 and 3 themes set order of attention, not a mandate to add text. The coordinator keeps the review count, the prior-findings file and the saved copy; without them the run is a first review; after the second fix cycle only the third review runs, and a severity or necessity audit before it only reports and edits nothing.
-5. **Re-review output**: first a table of prior blocking findings `resolved|open|regressed` (`regressed` = a finding the prior report marked resolved that fails again; each keeps its id from the prior report, and a finding the reviser deferred or withdrew, or one the reviewer cannot match to a prior id with certainty, counts as open); then findings on lines changed against the baseline, ignoring whitespace-only changes, each with `origin=changed|unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; in a re-review FR-8 to FR-10 and the Guard Condition Boundary Table cover guards on changed lines only; an empty diff leaves every prior blocking finding open and still counts as a review; a re-review with no open blocking finding ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, and whole-document assurance needs a separate, labelled first review whose blockers are escalated and never start a fourth review. The re-check of prior blocking findings follows steps 1-5 of the Process of the Fix Cycle phase in the project `.claude/agents/rf-qa.md` first, else `~/.claude/agents/rf-qa.md`; the rules in this section apply on top of it and stand alone when that file is unread.
-6. **Reviser contract**: the report carries a `Reviser brief` just above the final `verdict:` line, listing only blocking finding ids and restating this bullet (the reviser reads the report, not the command), and omits it at `review: 3`, where the run escalates instead; revise only text a blocking finding names; add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; the reviser prefers deleting or narrowing to adding and reports the byte size before and after, with the bytes added and deleted per finding id.
+5. **Re-review output**: first a table of prior blocking findings `resolved|open|regressed` (`regressed` = a finding the prior report marked resolved that fails again; each keeps its id from the prior report, and a finding the reviser deferred or withdrew, or one the reviewer cannot match to a prior id with certainty, counts as open); then findings on the review surface, which is the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings, each with `origin=changed|unchanged`; the rest of the specification is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it, and an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; a finding outside the surface is never blocking; in a re-review FR-8 to FR-10 and the Guard Condition Boundary Table cover guards on changed lines only; an empty diff leaves every prior blocking finding open and still counts as a review; a re-review with no open blocking finding ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0), and whole-document assurance needs a separate, labelled first review whose blockers are escalated and never start a fourth review. The re-check of prior blocking findings follows steps 1-5 of the Process of the Fix Cycle phase in the project `.claude/agents/rf-qa.md` first, else `~/.claude/agents/rf-qa.md`; the rules in this section apply on top of it and stand alone when that file is unread.
+6. **Reviser contract**: the report carries a `Reviser brief` just above the final `verdict:` line, listing only blocking finding ids and restating this bullet (the reviser reads the report, not the command), and omits it at `review: 3`, where the run escalates instead; revise only text a blocking finding names; add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; the reviser prefers deleting or narrowing to adding and reports the byte size before and after, with the bytes added and deleted per finding id; the reviser also ends its output with a fix map that names, for each blocking finding id it applied, the changed hunk it edited (inside the one-sentence reason of that id's line in the `fixmap-v1` block), and `declined <id>` with a reason for each it did not apply (the `rejected` line of that block), so a re-review can see which changed hunk answers which finding.
 7. **Precedence**: a brief may narrow this scope; it may not widen it past the changed lines and the prior blocking findings, and may not grade a minor finding as blocking. A brief also cannot make a minor or Medium finding fail the review or authorize editing one, including through "apply all findings", and the report names any brief clause it overrode.
 
 ## Review-loop prompts (hard gate)

--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/base-sha.txt ---
ca3435a9bd91feccad28811a70d9d692baa1887e

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/base-sha.txt ---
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
