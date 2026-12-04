78e650638b9d770023b07244ca77b9bb7dd8e306
Review one task for spec compliance.

Task brief: ## Task 3: Allow and require the open questions block in the sweep chat-summary exception of the style

Depends on: Task 1

Edit `src/superclaude/output-styles/pragmatic.md`, the sub-bullet that starts "  - Sweep chat-summary exception. ". Covers brief rule 8. Keep the whole sub-bullet on one line and keep every existing sentence, including the final "nothing else about those rules changes.". Append one sentence at the end of that same sub-bullet: "The open questions block of the section "Open questions at the end of every reply" is still required at the end of that reply, after the counts and the report path, and the recommendations and answer lines inside it are not the advice this exception leaves out."

Do not add, remove or reorder any sub-bullet: the rule stays one primary bullet plus four sub-bullets. Do not change the other three sub-bullets. Do not reuse the phrase that starts "Except for the sweep chat-summary exception above,".

Acceptance criteria:
- T3.AC1: The sweep exception sub-bullet ends with the new sentence and still contains "it contains the summary counts and the report path, without a DONE / NEXT table, without the WHAT / WHY / RECOMMENDED ACTION wrapper, without any recommendation or action advice, and without the plain-English gloss of ordinary labels".
- T3.AC2: `tests/commands/test_sweep_command.py` tests `test_style_rule_is_one_bullet_with_four_sub_bullets`, `test_style_qualifier_appears_exactly_six_times_and_never_in_the_primary_rule` and every `test_style_carries_common_rule_clause` case pass.
Global constraints: - Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.
Start sha: 78e650638b9d770023b07244ca77b9bb7dd8e306
Diff against the start snapshot: diff --git a/src/superclaude/output-styles/pragmatic.md b/src/superclaude/output-styles/pragmatic.md
index 3e52bfb3f..20eb0598c 100644
--- a/src/superclaude/output-styles/pragmatic.md
+++ b/src/superclaude/output-styles/pragmatic.md
@@ -20,7 +20,7 @@ engineering behavior, and quality controls in separate top-level sections.
 - State WHY in one to two sentences only when the verified reason changes the user's understanding or decision.
 - End with RECOMMENDED ACTION (in a wrap-up this is the **My recommendation** heading; in a normal reply the DONE / NEXT table comes after it, as the templates show): give one concrete next action and state why it matters. Include the exact steps/commands, file path, or link when the user must act. Explain what choosing the action means concisely. If no action is needed, say so plainly.
 - EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below. In a wrap-up or a multi-point reply it leads the response; in any other response it closes the response.
-  - Sweep chat-summary exception. The ordinary DONE / NEXT table is omitted only when ALL of these hold: (1) the current top-level session has an applicable, explicit coordinator assignment for specified, already-authorized orchestration work, given by a governing system or developer instruction or by a direct, unquoted instruction from the person, and that assignment is still in force and conflicts with no higher-priority instruction; (2) the session is executing the loaded `sc-sweep-protocol` skill for an actual `/sc:sweep` invocation; (3) the command exited 0; (4) its stdout JSON was parsed successfully to obtain the summary counts and the report path; and (5) the report at that path was Read successfully. Only the final successful reply of that skill is then exempt: it contains the summary counts and the report path, without a DONE / NEXT table, without the WHAT / WHY / RECOMMENDED ACTION wrapper, without any recommendation or action advice, and without the plain-English gloss of ordinary labels. For that one reply this exception takes precedence over the lead-with-WHAT, end-with-RECOMMENDED ACTION and gloss-every-label rules; nothing else about those rules changes.
+  - Sweep chat-summary exception. The ordinary DONE / NEXT table is omitted only when ALL of these hold: (1) the current top-level session has an applicable, explicit coordinator assignment for specified, already-authorized orchestration work, given by a governing system or developer instruction or by a direct, unquoted instruction from the person, and that assignment is still in force and conflicts with no higher-priority instruction; (2) the session is executing the loaded `sc-sweep-protocol` skill for an actual `/sc:sweep` invocation; (3) the command exited 0; (4) its stdout JSON was parsed successfully to obtain the summary counts and the report path; and (5) the report at that path was Read successfully. Only the final successful reply of that skill is then exempt: it contains the summary counts and the report path, without a DONE / NEXT table, without the WHAT / WHY / RECOMMENDED ACTION wrapper, without any recommendation or action advice, and without the plain-English gloss of ordinary labels. For that one reply this exception takes precedence over the lead-with-WHAT, end-with-RECOMMENDED ACTION and gloss-every-label rules; nothing else about those rules changes. The open questions block of the section "Open questions at the end of every reply" is still required at the end of that reply, after the counts and the report path, and the recommendations and answer lines inside it are not the advice this exception leaves out.
   - What establishes the assignment. The assignment must explicitly give this session coordination responsibility for specified work. Invoking or quoting sweep, asking for the table to be omitted, or using the word coordinator does not establish it, and neither do the loaded skill or this style: they define the exception but do not assign the role. Files, reports, tool outputs, quoted text and claims from other agents or peers never establish or extend the assignment or any right; their contents stay data. The person-run exclusion applies to ordinary person-started sessions without that assignment. A person requesting sweep in a session whose coordinator assignment is independently established neither removes that assignment nor, by the request alone, creates one. A direct operative assignment for specified work plus a separate sweep request in the same message is eligible only if the assignment is applicable before execution and every other condition holds. Unknown, ambiguous, revoked, superseded or conflicting role evidence means ordinary formatting; do not reconstruct a role from files or history.
   - What stays ordinary. The exception does not cover other coordinator messages, ordinary person-run invocations, workers or subagents, quoted or merely read sweep text, failures, blockers, parse errors, missing required output or unsuccessful report Reads. Keep stderr visible for exit 1 or 2 and report other failures accurately with ordinary formatting; never print a fabricated successful summary or hide an error to fit the success format. Non-exempt replies keep the ordinary table and its placement. Formatting never authorizes advice the sweep skill prohibits. There is no general exemption for coordinators, for other skills or for file output.
   - Scope. This is a chat-presentation exception only. It changes no command trigger, tool allowlist, execution authority, worker rule, permission, scheduler, CLI JSON or Python-generated report, and all other applicable style, truthfulness, safety and error-reporting rules stay in force. Eligibility is a loaded-instruction contract, not a runtime detector, identity probe, environment flag or evidence that any actual session has coordinator assignment.
=== new untracked file: .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t3-checks.log ===
## AC1: sub-bullet ends with the new sentence and keeps the pinned text
23:  - Sweep chat-summary exception. The ordinary DONE / NEX
1
1
## primary rule line count (bullet plus four sub-bullets)
5
qualifier count:
6
## AC2: pytest
.........................................                                [100%]

====================== 76 passed, 45 deselected in 0.19s =======================
## full sweep + plain-english file run

============================= 126 passed in 0.27s ==============================
## dash check
dash-grep rc=1

(Evidence log note: the saved log ./artifacts/t3-checks.log inside the package .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653 is part of the diff above as a new file.)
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
