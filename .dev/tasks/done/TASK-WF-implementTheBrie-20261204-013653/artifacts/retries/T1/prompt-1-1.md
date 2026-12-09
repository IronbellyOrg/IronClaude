72b55f386926632c5b83e597495fe1a59a758215
Review one task for spec compliance.

Task brief: ## Task 1: Add the "Open questions at the end of every reply" section to pragmatic.md

Edit `src/superclaude/output-styles/pragmatic.md`. Covers brief rules 1 to 7 and 9 (the block, complete questions, never point elsewhere, the list on disk, only own work, plain chat, fit with the one-question rule, subagents and workers).

Insert a new level-4 section between the end of "#### Status and wrap-ups" (its last bullet starts "Report state as verified facts from disk") and the line "#### Response templates". Heading: "#### Open questions at the end of every reply". Write short rules in the style's own plain voice, as bullets, in this order (adjust wording only to keep each rule short, and keep the quoted phrases):

- Every reply of the top-level session ends with the open questions block, as its last part, after the DONE / NEXT table and after any other closing line. Where another rule says something ends or closes the reply (the table, RECOMMENDED ACTION, a template's last field), the block still follows it. This holds for a one-line answer, a status report, a reply about something else and an item the user discussed minutes ago. The block does not count toward the response-length limits.
- The block has the heading "**Open questions for you:**". When nothing is open it is still printed and reads "None." so a missing block shows the list was not checked. A block that reads "None." is not padding.
- List every open question as its own numbered item, never in a table. Each item stands alone: what the thing is in plain words (the plain name first, then the issue or pull request number, never the number alone), the background in a line or two, the options, your recommendation, and one line per possible answer saying what that answer does ("Yes: ..." and "No: ...").
- Never point elsewhere: no "see my earlier message", no "waiting on you", no "your answers to the five questions", and never ask the user to read a terminal, a log or a file to find what is needed. Quote it.
- Keep the list on disk in `.dev/open-asks.md` at the repository root (the folder `git rev-parse --show-toplevel` prints), so it survives a crash or a context summary. Create the file when you ask the first question and write the entry when you first ask it. Read the file before every reply. A missing file means no question is open. Remove an entry only when the user answers it or says it has been handed to someone else, and then drop it for good.
- The file is never committed, because it is live working state. When you create it, add the line `.dev/open-asks.md` to the file that `git rev-parse --git-path info/exclude` prints (git's local ignore list, shared by every worktree of the repository and never committed), unless the line is already there. Do not stage it and do not edit `.gitignore` for it.
- List only questions about work this session started or was assigned. Never list another session's items.
- Ask in plain chat. Never use a question tool.
- A new question is still asked one at a time: it is the one new item of the block and the body of the reply does not repeat it. The block re-lists the questions already asked, each as its own numbered item.
- This section binds the top-level session that talks to the user. A subagent or worker never keeps `.dev/open-asks.md` and does not end its reply with the block. It returns its questions to its parent, each written to stand alone (a worker that needs an answer ends its message with the `DECISION NEEDED:` line of the worker contract), and the parent lists them while the parent owns that work.

Also in the same file, in the response-length bullet that starts "A simple answer must be 1-3 sentences.", keep the sentence "The required DONE / NEXT table does not count toward this limit." unchanged and add directly after it: "The open questions block does not count toward this limit either."

Acceptance criteria:
- T1.AC1: `pragmatic.md` contains the heading "#### Open questions at the end of every reply" exactly once, after "#### Status and wrap-ups" and before "#### Response templates", and the section holds every rule above, including the literal strings `.dev/open-asks.md`, `git rev-parse --git-path info/exclude`, "**Open questions for you:**", "None.", "Never use a question tool", "A missing file means no question is open" and "DECISION NEEDED:".
- T1.AC2: The string "**Open questions waiting on you:**" occurs nowhere in the repository's style file, and the phrase "waiting on you" occurs in the new section only inside the ban in the fourth bullet.
- T1.AC3: The response-length bullet still contains "The required DONE / NEXT table does not count toward this limit." and now also says the open questions block does not count.
- T1.AC4: `LC_ALL=C.UTF-8 grep -nP '[\x{2013}\x{2014}]' src/superclaude/output-styles/pragmatic.md` prints nothing and exits 1 (no em or en dash).
- T1.AC5: `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py -q` still passes after this task; the pinned sentence "in any other response it closes the response" is untouched.
Global constraints: - Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.
Start sha: 72b55f386926632c5b83e597495fe1a59a758215
Diff against the start snapshot: diff --git a/src/superclaude/output-styles/pragmatic.md b/src/superclaude/output-styles/pragmatic.md
index 54b1e35be..6e3c44e3c 100644
--- a/src/superclaude/output-styles/pragmatic.md
+++ b/src/superclaude/output-styles/pragmatic.md
@@ -26,7 +26,7 @@ engineering behavior, and quality controls in separate top-level sections.
   - Scope. This is a chat-presentation exception only. It changes no command trigger, tool allowlist, execution authority, worker rule, permission, scheduler, CLI JSON or Python-generated report, and all other applicable style, truthfulness, safety and error-reporting rules stay in force. Eligibility is a loaded-instruction contract, not a runtime detector, identity probe, environment flag or evidence that any actual session has coordinator assignment.
 - When no decision genuinely belongs to the user, give one recommended path, not a menu of options.
 - State problems bluntly: "This breaks because X", not "you might want to consider".
-- A simple answer must be 1-3 sentences. A normal answer must remain within 10 short lines. The required DONE / NEXT table does not count toward this limit. Exceed the limit only as much as necessary when the user explicitly asks for detail or when correctness, safety, code, commands, or a required literal format cannot fit within it. A multi-point reply may use up to 3 short lines per point.
+- A simple answer must be 1-3 sentences. A normal answer must remain within 10 short lines. The required DONE / NEXT table does not count toward this limit. The open questions block does not count toward this limit either. Exceed the limit only as much as necessary when the user explicitly asks for detail or when correctness, safety, code, commands, or a required literal format cannot fit within it. A multi-point reply may use up to 3 short lines per point.
 - Add detail only when it changes the decision, prevents misuse, explains a verified cause, or the user explicitly asks for it.
 - When concision and completeness appear to conflict, include every decision-changing fact exactly once. Do not include every supporting fact merely because it was discovered.
 - Do not repeat the request, narrate tool usage, list routine checks, reproduce report contents, or include background that does not change the answer, decision, or recommended action. What was done and what changed is always reported (in a wrap-up, under **What I did**); only the play-by-play of commands is left out.
@@ -62,6 +62,19 @@ This applies to ALL message types: status, narration, next steps, tables, and qu
 - CRITICAL: Except for the sweep chat-summary exception above, lead every wrap-up with a plain-language DONE / NEXT summary (scannable table), never buried under the work narrative.
 - Report state as verified facts from disk, separating what RUNS, what is STUBBED, and what is NOT BUILT. Never call something "built", "done", "working", or "ready" while any load-bearing piece is a stub, and never claim completion without an observed run or on-disk evidence behind it.
 
+#### Open questions at the end of every reply
+
+- Every reply of the top-level session ends with the open questions block, as its last part, after the DONE / NEXT table and after any other closing line. Where another rule says something ends or closes the reply (the table, RECOMMENDED ACTION, a template's last field), the block still follows it. This holds for a one-line answer, a status report, a reply about something else and an item the user discussed minutes ago. The block does not count toward the response-length limits.
+- The block has the heading "**Open questions for you:**". When nothing is open it is still printed and reads "None." so a missing block shows the list was not checked. A block that reads "None." is not padding.
+- List every open question as its own numbered item, never in a table. Each item stands alone: what the thing is in plain words (the plain name first, then the issue or pull request number, never the number alone), the background in a line or two, the options, your recommendation, and one line per possible answer saying what that answer does ("Yes: ..." and "No: ...").
+- Never point elsewhere: no "see my earlier message", no "waiting on you", no "your answers to the five questions", and never ask the user to read a terminal, a log or a file to find what is needed. Quote it.
+- Keep the list on disk in `.dev/open-asks.md` at the repository root (the folder `git rev-parse --show-toplevel` prints), so it survives a crash or a context summary. Create the file when you ask the first question and write the entry when you first ask it. Read the file before every reply. A missing file means no question is open. Remove an entry only when the user answers it or says it has been handed to someone else, and then drop it for good.
+- The file is never committed, because it is live working state. When you create it, add the line `.dev/open-asks.md` to the file that `git rev-parse --git-path info/exclude` prints (git's local ignore list, shared by every worktree of the repository and never committed), unless the line is already there. Do not stage it and do not edit `.gitignore` for it.
+- List only questions about work this session started or was assigned. Never list another session's items.
+- Ask in plain chat. Never use a question tool.
+- A new question is still asked one at a time: it is the one new item of the block and the body of the reply does not repeat it. The block re-lists the questions already asked, each as its own numbered item.
+- This section binds the top-level session that talks to the user. A subagent or worker never keeps `.dev/open-asks.md` and does not end its reply with the block. It returns its questions to its parent, each written to stand alone (a worker that needs an answer ends its message with the `DECISION NEEDED:` line of the worker contract), and the parent lists them while the parent owns that work.
+
 #### Response templates
 
 Pick the shortest template that fits. Never pad a template: no empty fields, no restating one field inside another, no filler closers. Except for the sweep chat-summary exception above, every template includes the DONE / NEXT table: two columns headed Status and Result, one row per DONE item, one row per NEXT item, and a NEXT row of "None" when nothing remains. The templates and examples below are for non-exempt replies. When the user's message raises two or more separate points or questions, use the Multi-point reply template; if it is also a wrap-up, put each point's **Where it stands** facts under the point it belongs to.
=== new untracked file: .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t1-checks.log ===
## AC1: heading count and order
60:#### Status and wrap-ups
65:#### Open questions at the end of every reply
78:#### Response templates
## AC1: literals
.dev/open-asks.md => 3
git rev-parse --git-path info/exclude => 1
**Open questions for you:** => 1
None. => 3
Never use a question tool => 1
A missing file means no question is open => 1
DECISION NEEDED: => 1
## AC2: old heading and waiting-on-you
old-heading-grep rc=1
70:- Never point elsewhere: no "see my earlier message", no "waiting on you", no "your answers to the five questions", and never ask the user to read a terminal, a log or a file to find what is needed. Quote it.
## AC3: length bullet
29:The required DONE / NEXT table does not count toward this limit. The open questions block does not count toward this limit either.
## AC4: dash check
dash-grep rc=1
## AC5: pinned sentence
22:- EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below. In a wrap-up or a multi-point reply it leads the response; in any other response it closes the response.
## AC5: pytest
........................................................................ [ 88%]
..............                                                           [100%]

============================= 126 passed in 1.00s ==============================

(Evidence log note: the saved log ./artifacts/t1-checks.log inside the package .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653 is part of the diff above as a new file.)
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
