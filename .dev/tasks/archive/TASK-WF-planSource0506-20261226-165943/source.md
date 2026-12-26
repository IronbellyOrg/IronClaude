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
