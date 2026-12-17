model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Marked met (review-2.md:3). Still, one sentence in the evidence file describes a `git grep` result that the command, run as written, does not print (review-2.md:9, F2.2). The S-242 note repeats the same conclusion (attempt-2.diff:11). | Rebuild the evidence file from fresh reads. Every sentence that reports a grep, log or diff result must copy the command and what it actually printed: the line numbers and the matched words, or "no output". The conclusion goes in a separate sentence. |
| T4.AC2 | Marked met (review-2.md:4). The rows were extended and added correctly (attempt-2.diff:11, :12, :15, :23, :24). | Same register work as before: extend S-242, S-243 and S-245, and add one row for the pin reads and one for the field list only if no row for them exists yet. Nothing else changes. |
| T4.AC3 | The feed was written from the evidence file's E-list, and gaps were added only when a review pointed at them. The first fix covered gap 5 only for G5.c3 and left out G5.c1 and G5.c2, which the coordinator duties added by PR 944 change (review-2.md:5, :8). The gap-9 record left out the state, conflicts and re-check lines (review-2.md:10, F2.3). | Build the T4 feed from a list made by grep: every gap section, every sub-claim ID in it, and every line in it that cites #891, #943, #944 or #946, their register rows, or a path changed by a PR 944 or 946 commit. Then decide each pair explicitly as `queue` or `no change`. |
| T4.AC4 | Marked met (review-2.md:6). The draft diff touches only register hunks (attempt-2.diff:5, :19). | Keep it that way: edit the `register` section only, and take the hash line last. |

differs-by: build the T4 feed records from a grep-made list of every (gap section, sub-claim ID) pair, using both the #891/#943/#944/#946 citations and the changed-file map rows whose commits belong to PR 944 or 946, and decide every pair explicitly. Earlier attempts wrote queue records only for gaps the evidence prose happened to name, then patched gaps one by one after each review.

steps:
1. Follow /tmp/impl761/exec-preamble.md. Read PLAN lines 18 to 29 and 74 to 86, `A/change-feed.md` (format and the T1 to T3 records), and `A/changed-cited-files.tsv`. Run the start check against the last line of `A/draft-hashes.txt`. Do not read `A/retries/`.
2. Do the reads Task 4 lists and log each read time with `date -u`:
   - the GETs of #944, #946, #943, #891 and its comments, and #772 and its comments;
   - `gh project field-list 2 --owner IronbellyOrg --format json --limit 100`;
   - `git merge-base --is-ancestor` for `ab94754f3`, `92337992f`, `a7697c957`, `8a4d6046f`, `aa48fb18e` and `d50de8e6e` against the pin;
   - the Task 4 `git diff 44e877319 <pin> -- ...` path set;
   - `git show <pin>:<path>` for the cited lines.
3. Write `A/evidence-891.md`: the nine criteria verbatim with a status and `path:line` at the pin, Q1 to Q7, and an E-list with one numbered line per gap claim the evidence changes.
   - Grep rule: every sentence that reports a `git grep`, `git log` or `git diff` result quotes the full command, then exactly what it printed (each line number and the matched words, or "no output"), then the conclusion as a separate sentence.
   - For #943 run `git grep -n -i closed 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/core/WORKER-CONTRACT.md`. List every hit inside the coordinator duties with its phrase (for example "closed word", "closed instruction"). Then say whether any of them states that the coordinator sends nothing for a closed issue.
   - Re-read every other "finds none", "no other caller" or "no change" sentence against its command output before you save the file.
4. Gap 5 lines for the E-list, written only from reads at the pin:
   - Run `git show <pin>:src/superclaude/core/WORKER-CONTRACT.md` and read lines 313 to 325, using `git show 92337992f -- src/superclaude/core/WORKER-CONTRACT.md` to separate the PR 944 hunk from the PR 933 hunk (`c48c786af`). Record what each coordinator duty now says about wake-time reads (`claim-status`, `stage.md`, `advance`, `complete`, `result.md`).
   - Run `git grep -n 'command(' <pin> -- src/superclaude/cli/issue_pipeline/cli.py`. Record the verb count and names against the draft's "11 verbs", and say whether any verb lists claims.
   - Run `git grep -n -E 'result\.md|stage\.md' <pin> -- src/superclaude/cli/sweep src/superclaude/skills/sc-sweep-protocol` and copy its output exactly.
   - From these reads, write one E line for G5.c1 and one for G5.c2, including how the coordinator learns of `stage.md` and `result.md` at the pin.
5. Edit the `register` section only: extend S-242, S-243 and S-245 with the Task 4 reads, and add rows from the next free `S-nn` for the pin reads and the field list if none exists. After that edit, take draft line numbers from `grep -n` of the edited draft, never from memory.
6. Build the list (read-only greps, kept in your notes, not in a new file):
   - (a) The line range of each `<!-- section:gap-N -->` to `<!-- /section:gap-N -->` pair, for N = 1 to 18.
   - (b) For each gap, its sub-claim IDs: `grep -o -E 'G<N>\.c[0-9]+[a-z]?'` inside the range, unique, with the line of the claim bullet and the claim-table row.
   - (c) For each gap, every line in its range that matches `#891|#943|#944|#946|S-43\b|S-242|S-243|S-245`. Include lines outside the claim rows: cover rows, `state`, `remaining`, `conflicts` and `re-check when`.
   - (d) For each gap, every line in its range that cites a path whose `changed-cited-files.tsv` row lists commit `92337992f`, `a7697c957`, `8a4d6046f` or `d50de8e6e`. Check each cited baseline line with `git diff 44e877319 <pin> -- <path>`, and use `git show <commit> -- <path>` to tell whose hunk it is (PR 944 or 946 against #933 or #938).
7. For every (gap, sub-claim) pair from step 6, append exactly one feed record in the preamble format, with source `./artifacts/evidence-891.md line <n> (E-k)` or the git command.
   - `queue`: when a step-6 hit changes what the sub-claim, its table row, or the entry's state, remaining, conflicts or re-check text says. Name the gap, the sub-claim ID(s), every affected draft line (after the register edit), and the evidence line.
   - `no change`: name the gap, the sub-claim ID, the paths and sources it was checked against, and the one-line reason, for example "cited baseline text unchanged by 92337992f, renumbered only" or "the cited hunk is #933's, left to Task 6".
   - A gap with no sub-claim hit and no other hit still gets one `no change: gap-N` record listing what was checked.
   - Gap 5 must have one record each for G5.c1, G5.c2 and G5.c3. Gap 9 must name the #891 row, state, remaining, conflicts and re-check lines. Gap 17 (the E line on the mover check) and the K-3 row of `conflicts` get their queue records too.
8. Self-check before the hash line:
   - every gap 1 to 18 has at least one T4 record;
   - every (gap, sub-claim) pair from step 6(b) whose gap has a hit in 6(c) or 6(d) appears in exactly one T4 `queue` or `no change` record;
   - every draft line from 6(c) and 6(d) appears in some T4 record;
   - every evidence line a record cites exists in `A/evidence-891.md` and says what the record claims.
   Fix any gap in the records, then re-check.
9. Run `bash A/section-hashes.sh D`. Every `gap-N` value must equal the `T1` line. Then, as the very last write, append the `T4` hash line as the preamble says, and confirm there is exactly one `T4` line.
10. Report: register rows changed or added, record counts by type, the sub-claim pairs counted in step 8, and every UNVERIFIED item (live run, test run).

I did not read anything at the pin myself (no git), so I could not check the reviewer's claims about WORKER-CONTRACT.md:321 and :322, the grep hits at 319 and 322 to 324, or the 13-verb count directly. I accepted them because the live evidence file contradicts itself: evidence-891.md:52 quotes "one closed instruction" at WORKER-CONTRACT.md:323, while :88 says the grep finds no "closed" in the duties. The draft's gap 5 cites "11 verbs" (draft line 725), while evidence-891.md places two new verbs, `advance` and `claim-status`, at cli.py:287 and :574. Steps 3 and 4 make the executor confirm all of these before relying on them.

Relevant paths:
- /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T4/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T4/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/changed-cited-files.tsv (the input for step 6(d))
- /tmp/impl761/exec-preamble.md
