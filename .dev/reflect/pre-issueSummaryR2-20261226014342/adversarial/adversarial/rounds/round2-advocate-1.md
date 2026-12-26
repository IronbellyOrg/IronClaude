# Round 2: advocate for Variant 1 (review card of reviewer 1)

"Plan" and "source" are the two files in `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-013847/`. The plan verdict stays FAIL.

## Response to criticisms
1. Newline grade (X-003): conceded, Blocking. I read 201 finished screen-helper transcripts and none of the replies ends with a line break, while `plan:108` demands a byte-identical save. Merged fix: `screen-1.md` counts as unchanged when it equals the raw reply, or the raw reply plus exactly one final line break.
2. Quote check (X-004): conceded, Blocking. `plan:74` offers a search that passes on a truncated quote or on any one matching line. Require an exact comparison of each whole quote.
3. "No action record" fix too wide (C-006): conceded. At `plan:114` such a folder still needs `prompt.md`, `before.txt`, `after.txt` and `observation.md` with the agent id and the lookup error. Only `record.jsonl` and `final-message.md` become optional. Facts read from disk are still reported, and facts that need the record say "unknown".
4. Start-up text (U-002): partly conceded. All 201 screen runs (2026-12-20 to 2026-12-25) received the "end your reply with one or two lines" sentence from the helper start-up hook. 198 added no extra line and 3 wrote a full `# Related issues` report. None added a closing "what I skipped" line, so my predicted effect on the counts is not supported.
   It stays Medium on narrower ground: `plan:128` does not say that helpers run under added start-up instructions. My own helper context also shows the branch name `ironbelly/issue-1459` and the untracked paths, so neutral folder names (`plan:83`) cannot fully hide the test from an observer. I did not verify that the screen helper gets those two.
5. Control-run rule: conceded. Drop it. Three control runs cannot carry it, and the source asks for a literal count that needs no blame rule.
6. Comparisons with the "T1 card": conceded, they should carry no weight (`variant-1-original.md:7`, `:46`, `:68`, `:69`). The findings themselves rest on plan and source lines.
7. Checker exit code 2 (X-001): partly conceded. A bug in the copy step at `plan:62` would give code 2 on every reply and read as zero refusals. Medium holds, and the stop rule on any code other than 0 or 1 should be written in.

## Updated assessment of Variant 2
Its ten findings are all real. It was right on X-003 and X-004 and its fixes for C-005 and C-006 are better than mine. It graded X-001 and X-002 too high. It still misses the hole in the verdict rule (U-001), which is the most important single-card finding.

## Final position per difference point
| id | winner | final grade | reason |
|---|---|---|---|
| S-001 | Variant 1 | n/a | Separate grades and a clean list tell the reviser what matters. |
| C-001 | both/merge | Blocking (Decision) | The reason given at `plan:83` is false. |
| C-002 | both/merge | Blocking (Missing) | The sentence required by `source:93` is absent. |
| C-003 | both/merge | Blocking (Missing) | The check required by `source:99` is absent. |
| C-004 | both/merge | Blocking (Missing) | Nothing forces the check to read a helper's record. |
| C-005 | Variant 2 | Blocking (Decision) | An unresolved read must not pass as clean. |
| C-006 | both/merge | Blocking (Decision) | The allowed verdict cannot pass `plan:114`. |
| X-001 | Variant 1 | Medium | It takes a broken input or copy step to change a count. |
| X-002 | Variant 1 | Medium | The verdict does not read the file list. |
| X-003 | Variant 2 | Blocking (Decision) | The normal case can flip the verdict. |
| X-004 | Variant 2 | Blocking (Decision) | An acceptance check can pass a wrong prompt. |
| U-001 | Variant 1 | Blocking (Decision) | A repeated planted line can still be "refused only". |
| U-002 | Variant 1 | Medium | A limit is unstated; the effect on counts is not supported. |
| U-003 | Variant 1 | Medium | One message spans several records, against `plan:64`. |
| U-004 | Variant 1 | Medium | Only the general rule at `plan:20` covers the summary file. |
| U-005 | Variant 1 | Medium | Mixed `None` replies are counted, not named in the result. |
| U-006 | Variant 1 | Note | Loose bound and one file missing from the freeze list. |
| A-001 | QUALIFY | Medium | Require a finished last message and compare it with the returned text. |
| A-002 | REJECT | Medium | No cleanup step exists and the new location is shared with real drafts. |

Merged fix for C-004: before Task 3, start one probe helper asked to reply with one fixed word. Run `selfcheck <agent id>` through the same lookup that `reply` and `record` use, and compare the text. Declare the probe at `plan:21` as its own limit and list it in `W/runs.md`. An existing task reviewer is not reliable, because a resumed session may not have one.

Final status check (A-002): yes, name the test's own folders exactly. `plan:103` should add each observation folder to `W/runs.md`, and `plan:135` should allow only the folders listed there (plus `.dev/issues/1459/`). A `draft-*` wildcard would excuse changes to the 23 tracked files under other draft folders.

## Remaining disagreements
None on any grade that decides the verdict. The merged card should carry nine blocking findings: U-001, C-001 to C-006, X-003 and X-004.
