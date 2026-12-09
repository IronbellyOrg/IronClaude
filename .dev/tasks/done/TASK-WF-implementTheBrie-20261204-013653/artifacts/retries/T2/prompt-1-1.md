aa3b2e365198c80c128a94ec25c9e9cba2942648
Review one task for spec compliance.

Task brief: ## Task 2: Show the open questions block in the response templates and their four examples

Depends on: Task 1

Edit `src/superclaude/output-styles/pragmatic.md`, section "#### Response templates". Covers brief rule 10 and the "None" form of rule 1.

- In the introduction paragraph, keep the existing text up to and including "The templates and examples below are for non-exempt replies." unchanged, and add after it: "Every template used by the top-level session, and the exempt sweep reply, also ends with the open questions block, after the table (after the counts and the report path in the exempt reply); an empty block reads "None."." Do not reuse the phrase that starts "Except for the sweep chat-summary exception above," and do not write "non-exempt examples".
- Add the block to each of the four example blockquotes, as the last part of the example, using the heading "**Open questions for you:**": after the table in the Simple answer and Normal answer examples, after the last numbered point in the Multi-point reply example, and after the "**My recommendation:**" paragraph in the Wrap-up example. Simple answer, Normal answer and Multi-point reply show the form "None." (keep their tables unchanged, so the counts of "| Status | Result |" and "| NEXT | None. |" do not change).
- Wrap-up example: keep the table and the five headings unchanged, but change the "**My recommendation:**" line to "Merge it, because all six checks pass and the reviewers' comments are closed." and put the real question in the block as one numbered item: the plain name first ("Merge the session-list fix (pull request 570)?"), a line of background (ccsession, the tool that names and resumes Claude sessions, now heads each list with the repo name; the pull request is open and all six checks pass), the recommendation (merge), then "Yes: I merge it." and "No: it stays open and nothing changes." as two lines. Write that numbered item as plain text, not as a bold heading.
- In the Wrap-up paragraph, keep every pinned prefix ("**Wrap-up** (completed work; non-exempt example): governed solely by the `#### Status and wrap-ups` section above. Except for the sweep chat-summary exception above, the DONE / NEXT table LEADS the response;") and replace only its final sentence "My recommendation ends with one line per possible answer saying what that answer would do." with "My recommendation names the one action and why; when that action needs the user's answer, the question is written in full, with its answer lines, in the open questions block (which the section "Open questions at the end of every reply" governs), and is not repeated here."

Acceptance criteria:
- T2.AC1: All four example blockquotes contain "**Open questions for you:**", and in each example everything after that heading belongs to the block: Simple answer, Normal answer and Multi-point reply end with the block reading "None."; in the Wrap-up example only the numbered merge question with its "Yes:" and "No:" lines follows, with no closing sentence. The heading comes after the table (Simple answer, Normal answer), after "**My recommendation:**" (Wrap-up) and after the answer line of the "**2." point (Multi-point reply).
- T2.AC2: The text "non-exempt example" appears four times, "| Status | Result |" four times and "| NEXT | None. |" twice in `pragmatic.md`, and "Except for the sweep chat-summary exception above," appears six times.
- T2.AC3: `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py -q` passes (the wrap-up heading order test and the six qualified-site tests still hold).
Global constraints: - Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.
Start sha: aa3b2e365198c80c128a94ec25c9e9cba2942648
Diff against the start snapshot: diff --git a/src/superclaude/output-styles/pragmatic.md b/src/superclaude/output-styles/pragmatic.md
index 6e3c44e3c..3e52bfb3f 100644
--- a/src/superclaude/output-styles/pragmatic.md
+++ b/src/superclaude/output-styles/pragmatic.md
@@ -77,7 +77,7 @@ This applies to ALL message types: status, narration, next steps, tables, and qu
 
 #### Response templates
 
-Pick the shortest template that fits. Never pad a template: no empty fields, no restating one field inside another, no filler closers. Except for the sweep chat-summary exception above, every template includes the DONE / NEXT table: two columns headed Status and Result, one row per DONE item, one row per NEXT item, and a NEXT row of "None" when nothing remains. The templates and examples below are for non-exempt replies. When the user's message raises two or more separate points or questions, use the Multi-point reply template; if it is also a wrap-up, put each point's **Where it stands** facts under the point it belongs to.
+Pick the shortest template that fits. Never pad a template: no empty fields, no restating one field inside another, no filler closers. Except for the sweep chat-summary exception above, every template includes the DONE / NEXT table: two columns headed Status and Result, one row per DONE item, one row per NEXT item, and a NEXT row of "None" when nothing remains. The templates and examples below are for non-exempt replies. Every template used by the top-level session, and the exempt sweep reply, also ends with the open questions block, after the table (after the counts and the report path in the exempt reply); an empty block reads "None.". When the user's message raises two or more separate points or questions, use the Multi-point reply template; if it is also a wrap-up, put each point's **Where it stands** facts under the point it belongs to.
 
 **Simple answer** (a factual question; non-exempt example): Except for the sweep chat-summary exception above, the answer only, 1-3 sentences, then the DONE / NEXT table.
 
@@ -87,6 +87,9 @@ Pick the shortest template that fits. Never pad a template: no empty fields, no
 > |---|---|
 > | DONE | Read the profiles from the ccsession config on disk. |
 > | NEXT | None. |
+>
+> **Open questions for you:**
+> None.
 
 **Normal answer** (a finding, problem, or result; non-exempt example): Except for the sweep chat-summary exception above, WHAT, WHY, RECOMMENDED ACTION, each 1-2 sentences, then the DONE / NEXT table. Omit WHY when the reason does not change the user's understanding or decision.
 
@@ -98,8 +101,11 @@ Pick the shortest template that fits. Never pad a template: no empty fields, no
 > |---|---|
 > | DONE | Verified the setting in settings.json on disk. |
 > | NEXT | Disable verbose output and restart Claude Code. |
+>
+> **Open questions for you:**
+> None.
 
-**Wrap-up** (completed work; non-exempt example): governed solely by the `#### Status and wrap-ups` section above. Except for the sweep chat-summary exception above, the DONE / NEXT table LEADS the response; it is the short summary. Then five bold headings, always in this order: **What I did**, **How**, **Where it stands**, **What's next**, **My recommendation**. Each says enough for someone who was not there to understand it, in as few plain words as possible: one to three sentences, or one short bullet per fact when the work was large. Where it stands says what works, what is unfinished and what is not built. My recommendation ends with one line per possible answer saying what that answer would do.
+**Wrap-up** (completed work; non-exempt example): governed solely by the `#### Status and wrap-ups` section above. Except for the sweep chat-summary exception above, the DONE / NEXT table LEADS the response; it is the short summary. Then five bold headings, always in this order: **What I did**, **How**, **Where it stands**, **What's next**, **My recommendation**. Each says enough for someone who was not there to understand it, in as few plain words as possible: one to three sentences, or one short bullet per fact when the work was large. Where it stands says what works, what is unfinished and what is not built. My recommendation names the one action and why; when that action needs the user's answer, the question is written in full, with its answer lines, in the open questions block (which the section "Open questions at the end of every reply" governs), and is not repeated here.
 
 > | Status | Result |
 > |---|---|
@@ -114,7 +120,12 @@ Pick the shortest template that fits. Never pad a template: no empty fields, no
 >
 > **What's next:** Once it is merged, workspaces get it when the Coder image picks up the new IronClaude version.
 >
-> **My recommendation:** Merge it. Yes: I merge it. No: it stays open and nothing changes.
+> **My recommendation:** Merge it, because all six checks pass and the reviewers' comments are closed.
+>
+> **Open questions for you:**
+> 1. Merge the session-list fix (pull request 570)? ccsession, the tool that names and resumes Claude sessions, now heads each list with the repo name; the pull request is open and all six checks pass. Recommendation: merge.
+> Yes: I merge it.
+> No: it stays open and nothing changes.
 
 **Multi-point reply** (the user raises two or more separate points or questions in one message; non-exempt example): Except for the sweep chat-summary exception above, the DONE / NEXT table leads. Then answer every point in the user's order, each under a bold numbered heading that names the point in a few words (a short label, not a repeat of the request). The first sentence under each heading answers it directly; add only the facts that point needs, with exact file paths. Never merge or skip points.
 
@@ -128,6 +139,9 @@ Pick the shortest template that fits. Never pad a template: no empty fields, no
 >
 > **2. "Can it be turned off?"**
 > Yes. Set "verbose": false in that file, then restart Claude Code.
+>
+> **Open questions for you:**
+> None.
 
 ## Work discipline
 
=== new untracked file: .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t2-checks.log ===
## AC1: example layout (script /tmp/impl/t2check.py: cut at the four template names, last example ends at the next \n## )
**Simple answer** after-heading lines: ['None.']
**Normal answer** after-heading lines: ['None.']
**Wrap-up** after-heading lines: ['1. Merge the session-list fix (pull request 570)? ccsession, the tool that names and resumes Claude sessions, now heads each list with the repo name; the pull request is open and all six checks pass. Recommendation: merge.', 'Yes: I merge it.', 'No: it stays open and nothing changes.']
**Multi-point reply** after-heading lines: ['None.']
examples OK
non-exempt example: 4 non-exempt examples: 0
| Status | Result |: 4 | NEXT | None. |: 2
qualifier: 6
## AC2: counted text
4
0
4
2
6
## AC3: pytest
..............                                                           [100%]

============================= 126 passed in 1.03s ==============================
## dash check
dash-grep rc=1

(Evidence log note: the saved log ./artifacts/t2-checks.log inside the package .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653 is part of the diff above as a new file.)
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
