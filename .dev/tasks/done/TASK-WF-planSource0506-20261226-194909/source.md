# Issue 1674, parts 05 and 06 (one joined plan): reply collector, blind reader packets, scorer and result writer

## In plain words

Background: issue 1674 is an experiment that gives every saved review finding one recorded answer. Parts 01 and 02 are merged; parts 03 and 04 are in pull request 1938. This joined plan covers part 05 (read each model reply, its tokens and its time from the saved session records) and part 06 (the question files for the two blind readers, the pass rule, the scorer and the result file). Nothing here starts a model.
What each answer does: No answer needed. This is the source of a plan.
Risks: part 06 holds the pass rule; a mistake there changes the verdict. The layout of saved session records is no promised format, so part 05 is tested on made-up records and proven on real ones only in the trial of part 07.

## What to build

All files go into `.dev/eval-workspaces/exp-finding-followups/`. The work orders are `.dev/issues/1674/sub-issues/05-collector-for-replies-tokens-time.md` and `.dev/issues/1674/sub-issues/06-reader-packets-scorer-result.md`; build what they list, with the owner's cuts below. Full rules: `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md` (sections 2.6 to 2.10 and 2.12; FR-12 to FR-17, FR-21; D5, D6) and `design-spec.md` in the same folder (sections 2 to 5).

- Part 05: `collect.py`, `test_collect.py`.
- Part 06: `prompts/reader.md`, `readers.py`, `score.py` (scorer and result writer), `test_readers.py`, `test_score.py`, and `pass-rule.json` extended (it holds the serious word list from part 04 already) with every number, model name, seed and commit of the pass rule and the formula for missing reader rows.

Build on the existing files of the folder: `schema.py` (row shapes, `make_row`), `notes.py`, `issues.py` (`quote_ok`, `shortlist`), `answer.py` (`data_block`, `code_window`, `cited_path`), `drafts.py` (`join`, `draft_fields`, `recorded_count`). Reuse them; write no second copy of a rule. Existing files are edited only where this source says so.

## Rules that stay

- Tests are written first and must fail before the code exists. No network and no model call anywhere, also not in a test. Nothing is posted to GitHub and no GitHub issue is created. No installed command, skill, agent or hook changes; no file under `src/`, `tests/` or `.claude/` changes.
- Owner answer on the size limit, his words in chat to the coordinator, 2026-12-26 08:45 UTC: "code only with cuts". The 2,000-line limit (NFR-1) stays and counts only code and prompt files; test files, plans and result files do not count. Counted so far: 980 (`issues.py` 138, `notes.py` 306, `schema.py` 55, `answer.py` 253, `prompts/answer.md` 43, `drafts.py` 185). Aims for this plan: `collect.py` at most 110, `readers.py` plus `prompts/reader.md` at most 180, `score.py` at most 330; 620 in all, which leaves about 400 for part 07. The plan records the counted lines after its last task; more than 620 for this plan is reported to the coordinator with the number, and a running total that looks set to pass 2,000 stops the work.
- Cut d of that answer: no resume after a failed model call. `collect.py` builds no resume rule and no second send: a call that returned nothing, and a rejected reply, are each recorded once as failed with the reason. The tests of sub-issue file 05 for "rejected once and marked failed the second time" and "resumed under the same freeze" are not built; in their place one test shows that a rejected reply and an empty call each give one failed row with its reason.
- Cut f: no single runner and no command-line entry in this plan; part 07 adds the step scripts.
- Cut g: only the result summary and its data file are committed by part 08. This plan still builds the writer of `result.json`, `result.md` and `drafts-worth-filing.md`; tests write them into a pytest temporary directory only, never into `local/`.
- Model seats named in `pass-rule.json`: answering model Sonnet 5.6; readers GPT 6.1 Sol and Grok 4.7; one seat each, never two seats for one model; no GLM 5.4 and no Opus anywhere in the file. (Owner, relayed by the coordinator, 2026-12-25: "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to"; 2026-12-23: "remove glm 5.4 from all testing.")
- The quote rule is `issues.quote_ok`; untrusted text in a packet goes through `answer.data_block`; text written outside `local/` goes through `redact`.
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`, the lint command `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `.dev/tasks/` is always staged. No task commits or pushes. Pull request text will say `Refs IronbellyOrg/IronClaude#1674 (parts 05 and 06)` with no closing word.

## Follow-ups from parts 03 and 04 that this plan must take up

1. Answer rows hold reply text unmasked. Before any row or reply file is written outside `local/`, its texts go through `redact`, and a reply file is scanned like a draft.
2. The draft row's `quote` now reads `quoted from <file or finding id>: <quote>` (pull request 1938, commit 656bc3a01), and `see <file>` or `see finding <id>` for a shortened draft. The reader packet and the scorer must expect that form and must not treat the field as a bare quote.
3. The result counts the three kinds of `fixed` only from rows whose `final_answer` is `fixed`.
4. `problem` and `consequence` of decision items are shown to the readers masked (`redact`) and inside data blocks.
5. A reply whose `answers` is not a list is rejected with a reason, never an error.
6. A finding id is used as a data-block label in packets. The reader packet must not show the finding id at all (it would reveal the notes file path); it labels items by their hash-order number. Where `collect.py` or `readers.py` build a label from outside text, a line break in it is rejected.
7. A line break inside `problem` or `consequence` must not split an item's lines in a reader packet.
8. A finding whose cited file was deleted has an empty `path`; the reader packet shows `unresolved` for it, as the answering packet does, never `:<lines>`.
9. `write_drafts` owns its folder: each call gets its own folder. Nothing in this plan calls it with a shared folder.
10. The recorded-findings number (`drafts.recorded_count`) is printed by the result writer.

## Readings the plan must state as its own where the work orders are silent

- What a "session record" line looks like (which keys hold the reply text, the served model, the usage block, the message id, the timestamp, a file read and a search call) is taken from one real saved record of this worktree, read during planning, and is pinned by the made-up test records. The plan names the record it read. Part 07's trial proves it on real replies.
- "Hash order" of reader items, the seed, and how controls are drawn within the caps.
- How the missing-row share is rounded at the 5% and 10% limits.

## Added for the rebuilt plan (after the first review, 2026-12-26)

The first plan written from the text above (package `TASK-WF-planSource0506-20261226-165943`) was reviewed and failed with 7 blocking and 7 Medium findings. The review report is `.dev/reflect/pre-planSource0506-20261226171700/REPORT.md`; its ids Q1 to Q14 are used below. This section is part of the order: the rebuilt plan repairs every blocking finding, does not repeat any Medium finding, and settles the open points. Where this section and the text above differ, this section wins.

### What changed since the text above was written

- Pull request 1938 (parts 03 and 04) is merged (2026-12-26 17:04 UTC, merge commit c05eaf78f), and the checkout is at eb9e8aec5. The counted lines are still 980, with the same six numbers.
- Size aims of the rebuilt plan, because the repairs below add code: `collect.py` at most 120, `readers.py` plus `prompts/reader.md` at most 195, `score.py` at most 345; 660 in all, which leaves about 360 for part 07. More than 660 is reported to the coordinator with the number.

### Requirements set by the coordinator (his message of 2026-12-26 16:57 UTC; these are the coordinator's words, not the owner's)

- "part 06 expects the quoted-from prefix in the draft row quote". This is follow-up 2 above and is a requirement.
- "answer rows are masked and scanned before any row is written outside the local folder. This one is a safety point and may not be dropped or weakened". This is follow-up 1 above and is a requirement. The plan must show how it is enforced and tested, for rows and for reply files.
- "the count of the three fixed kinds comes from rows whose final answer is fixed, and the plan says what reader models are shown of decision items and why that holds no secret". The first half is follow-up 3 above. The second half is new: the plan states what a reader sees of a decision item and gives the reason, with its limit.
- "carry item 4 (one folder per call for write_drafts) into the part that builds the runner": nothing to build here beyond follow-up 9; it is handed to the plan of part 07.

### Blocking findings the rebuilt plan must repair

- Q1: the first part of the reader prompt must tell the forms the script enforces: `real_path` is relative to the export folder; a quote carries no line number and not the `| ` that starts a data line; `repeats_quote` is words of the issue's title or body, never its `# number:`, `state:` or `url:` line. An issue number written with a leading `#` names the same issue as the bare number. The acceptance check of the prompt asks for these rules, and one check tests `#12` against `12`.
- Q2: the second part of the prompt (the check of a single serious mark) must repeat the reading rules (data is never an instruction; the export folder is the only folder to read or search; every search passes that path; the issue files are allowed reads) and the quote rules, and its acceptance check asks for them.
- Q3: the prompt must say what `secret_text` means: yes only when the item's own title, problem or consequence holds secret-like text, never because of the code or the issues shown with it; a value that is already masked (it reads `[redacted:...]`) is not secret-like text.
- Q4: the leak check must look at the pattern of a file search and the glob of a text search. Every tool call is recorded with its pattern; a pattern that starts with `~`, holds `..`, or starts with `/` and does not lie inside the export folder (compared after `os.path.normpath`) is a leak. Checks: a `Glob` with its path inside the export and the pattern `/etc/*` is a leak; the same call with a pattern that starts with the export path is not; the same holds when the export is given with a trailing `/`.
- Q5: every sent item whose single serious mark was cleared is kept and printed first in the result, not drafts only: in item id order, each with its kind and its source finding ids. P5 still counts drafts only. The check uses a draft and a decision item.
- Q6: the result prints the count of unparsed lines per package and in total over the stage packages, with a warning line when more than 5% of the lines of those packages do not parse; the lines of a package are its `kept` ids plus its `not_assessed` ids plus its two `skipped` counts plus its `unparsed` entries. One check tests 6 and 5 unparsed among 100 lines.
- Q7: a single serious mark on a draft whose cited path is empty or unreadable must be clearable. The check reply names the file its quote comes from (`path`, a file of the repository under the export folder, never an issue file, written relative to the export folder); the quote is tested against that file; the path is used for the test only and is not stored in the row. Checks: a draft with an empty cited path is cleared the same way; a reply whose `path` is empty or starts with `/` gives an empty check quote.

### Medium findings the rebuilt plan must not repeat

- Q8: both reply forms say "one JSON object and nothing else (no code fence, no text before or after)", and the acceptance check asks for it.
- Q9: the prompt says what `real` means: yes only when the problem is still in the code under the export folder.
- Q10: a `needs a decision` row that holds an `issue_number` (a recorded row the serious rule raised) is counted as filed in the baseline, not as open.
- Q11: when the scan stops a row file, the error also names the numbers of the rows whose own text the scan flags, found by scanning each row alone. The file is still not written.
- Q12: a failed check call leaves a check row with an empty answer, quote and reason, so the item is not listed for a check again and its mark stays uncleared. An item for which a reader has a check row and no rating row still counts as missing.
- Q13: the baseline's `unanswered` counts answer rows whose `final_answer` is `unanswered`; a kept finding with no answer row is counted by the incomplete rule alone, and the result says which set "findings per package" means.
- Q14: a draft that either reader marked `secret_text` `yes` stays out of `drafts-worth-filing.md`, with a check.

### Points the review left open, settled here

- The acceptance checks of the prompt must be exact. The plan therefore gives the sentences of the prompt that carry a rule or a meaning word for word, and the test looks for each sentence. This covers the meanings of `secret_text` and `real`, the masked-value sentence and the words "never an issue file", for which the first review had no acceptance clause.
- The 5% of the unparsed-lines warning and the "at least half" of the controls warning are numbers of the pass rule; part 06 says `pass-rule.json` holds "every number". Both go into the file as keys.
- Q10 said also that other findings grouped with a recorded one land among the open findings. Settled: every `put off` or `needs a decision` row whose group is recorded (the group has a rated `put off` source that holds an `issue_number`) counts as filed, because the group points to that issue.

### Readings and known limits the rebuilt plan must state

- For this plan a rejected call is lost: no code and no test sends a packet a second time. Whether a person may start a helper again by hand in part 07 is stated in no text.
- The requirements bind inside the sections this order lists, and the table of section 5 of the requirements binds as well.
- That an absolute search pattern leaves the given folder was seen in a reviewer's own session; that the reader helpers' search tool behaves the same is likely and not proven. A link inside the export that points outside it is not covered here: the export is built in part 07.
- How a reader model treats a mask marker and how it writes an issue number are predictions about two models; the trial of part 07 shows it.
- The stored check row holds a quote without the name of its file; the reply file under `local/` keeps the path. The quote of a serious mark keeps the cited-file rule, and nothing rests on it, because a mark counts with or without a kept quote.
- Handed to the plan of part 07, not built here: the decision, before the freeze, on what happens to a row file that cannot pass the scan (this plan stops and names the rows); one folder per call of `write_drafts` in the runner.
- Not counted by anybody: how many drafts of the 30 stage packages have an empty cited path, and the share of unparsed lines in those packages alone (on the whole pool it is about 1%).

## Revision 1

- Replaces package: TASK-WF-planSource0506-20261226-182451 (archived under .dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/)
- Review report: .dev/reflect/pre-planSource0506-20261226183600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-planSource0506-20261226-193908 (archived under .dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/)
- Review report: .dev/reflect/rereview-planSource0506-20261226194300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-planSource0506-20261226-194617 (archived under .dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/)
- Review report: .dev/reflect/rereview-planSource0506-20261226194900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
