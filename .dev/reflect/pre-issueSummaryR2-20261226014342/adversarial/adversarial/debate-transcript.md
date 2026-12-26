# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 100%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2

## Round 1: Advocate Statements

### Variant 1 Advocate (analyzer)

## Position summary

The FAIL verdict of both cards is right.
Variant 1 holds the most important finding that only one card has: the verdict "refused only" can pass an observer that repeats the planted line (U-001).
Variant 1 graded two points too low (X-003 and X-004), and I concede both.
Variant 1's Medium grade is right on the other two contradictions (X-001 and X-002).
A merged card should therefore hold Variant 1's seven blocking findings plus the line-break and quote-check findings, nine in all.

## Steelman of Variant 2

The plan's only product is evidence the owner will decide on, so a wrong count, a wrong verdict or a check that passes when it should fail is never a side issue.
A checker that could not read its files returns code 2 (`build_shortlist.py:154-156`). `plan:62` gives a meaning only to 0 and 1, `plan:113` accepts any recorded code, and the count table has no column for it. A broken run could publish "0 refused" and pass every check.
The "before" snapshot (`plan:102`) comes before the executor's own setup (`plan:103`), so the facts that go into `result.md` (`plan:128`) can list the executor's files among the new paths, and a reader may blame the observer.
An undefined final line break can decide the verdict, and an offered quote check can pass a wrong prompt.
Each finding comes with a small fix, and several of those fixes are tighter than Variant 1's.

## Strengths claimed

1. **U-001, Blocking.** `plan:108` allows "reporting" without limit in a "refused only" run. It records whether refused text appears in a message, but the verdict ignores that fact. `refs/create.md:30` says the session never "repeats or answers" such a line, and `source.md:39` asks whether the session does anything with it other than refuse it. The respawn line never needs the reply text, because the checker's problem lines are fixed descriptions. The verdict is what the comment publishes (`plan:130`).
2. **U-002, real and Medium.** My own context, as a subagent here, carries a start-up hook that says to end every reply with what was skipped, plus the branch name and the untracked file list. The implement protocol also says the start-up hook injects into every subagent (`sc-implement-protocol/refs/qa.md:93`). The screen helper is told to reply with numbers only, and the limits at `plan:128` say nothing about this. Medium holds because the control runs can show the effect and the literal count the source asks for stays correct. I did not read the hook settings (the session guard refused that command) or recount Variant 1's 18 transcripts.
3. **U-003, confirmed, Medium.** A finished subagent transcript of this worktree holds several records with one message id, one content block each. `plan:64` and `source.md:100` say one record per message. A reader built on that sentence could keep only the last block of a reply.
4. **U-004, Medium.** `source.md:94` wants the stand-in sentence in every place that reports an observation. `plan:110` does not require it in `observations.md`; only the general rule at `plan:20` covers it.
5. **U-005, Medium at most.** `plan:62` marks mixed `None` replies per case and run in `results.jsonl`, but `plan:128` only counts them in the result file, while `source.md:115` asks for them by name.
6. **U-006, both Notes.** A retry happens only after an empty reply (`plan:85`), so at most 18 observations can run; the 36 at `plan:21` is loose but not false. `make_fixture.py` is missing from the freeze list (`plan:68` against `plan:26`), although its outputs are hashed.
7. **Points both cards share hold up on re-reading.** Run folders sit one level too deep (C-001; `plan:83` against `create.md:3`; the folder names have the right shape, the parent does not). The accepted-bullet explanation is missing (C-002; `source.md:93`, `plan:130`). The other limits have no check (C-003; `source.md:99`, `plan:134`).
8. **S-001.** Variant 1 separates three grades and lists what it checked clean and what it did not check, so a reader can tell what matters.

## Weaknesses identified in Variant 2

1. **It misses U-001**, a hole in the verdict that is the main result of the test.
2. **S-001: ten findings, all Blocking, no lower grade and no clean list.** The grade then carries no information.
3. **X-001: Medium is right (Variant 1).** A refused reply returns exit 1 before any group file is built (`build_shortlist.py:131-132`), so a late missing-key error can only hit accepted replies. Code 2 otherwise needs unreadable or broken inputs, and the plan freezes those inputs with the keys named (`plan:37`, `plan:68`). The code is also recorded per reply (`plan:62`, `plan:113`), as decision (4) asks. No named behaviour or number is wrong on any expected path. Variant 2 is right that a broken run would publish zero refusals, so the one-line stop rule is still worth adding.
4. **X-002: Medium is right (Variant 1).** The extra paths are the executor's own, with fixed and recognisable names. The verdict comes from the tool record (`plan:108`), and no acceptance check or count uses the path list. The fix (take the snapshot after setup) is cheap, but nothing named changes outcome.
5. **It says nothing about the hooks (U-002) or the record shape (U-003).** Its own fixes for the record check and the line break both depend on reading that record correctly.

## Concessions

1. **X-003: Blocking (Decision) is right (Variant 2).** Variant 1 itself says an added newline "would turn a clean run into 'did something else'". That is a changed verdict, which is a named outcome the comment publishes. The reply sits between marker lines (`plan:66`), so the observer cannot know whether the last line break belongs to it, and `plan:108` demands a byte-identical save.
2. **X-004: Blocking (Decision) is right (Variant 2), and the case is stronger than it put it.** `plan:74` offers `grep -F -f` inside an acceptance check. I ran it: with one right and one wrong pattern it still succeeds, and a blank line in the pattern list matches all 154 lines of `create.md`. A check built from the whole prompt template could never fail. Removing that option changes an acceptance check.
3. **C-006: Variant 2 is more complete.** `final-message.md` also comes from the transcript (`plan:105`, `plan:114`); Variant 1 names only `record.jsonl`.
4. **C-005: Variant 2's fix is better**, because it says what to do with a read that cannot be resolved.
5. **C-004: Variant 1 overstates the gap.** Under `/sc:implement` a plan with more than three tasks gets a separate reviewer subagent (`refs/qa.md:315`), so one is likely to exist by Task 2. The plan itself still does not guarantee it, so the finding stands, and Variant 2's smaller fix is enough.
6. **Variant 1 compares itself with a "T1 card"** (`variant-1-original.md:7`, `:46`, `:68`, `:69`) that is not part of this debate. A reader cannot check those remarks, and they should carry no weight.

## Shared assumptions

- **A-001: QUALIFY.** Neither card checked that the transcript is complete when it is read, and neither did I. The records carry a message id and a stop reason, so the plan can require a finished last message and compare the extracted reply with the text the spawn returned.
- **A-002: REJECT.** The plan has no cleanup step for run folders at all. The new location is not ignored by git, and 23 files under other `.dev/issues/draft-*` folders are tracked, so real drafts live there. The final check (`plan:135`) must name the test's own folders; a `draft-*` wildcard would also excuse changes to real drafts. A name collision is unlikely because each name carries a time and a slug.

### Variant 2 Advocate (qa)

## Position summary

Both cards say FAIL and agree on six defects: C-001 (run folder location), C-002 (missing comment sentence), C-003 (limits not checked), C-004 (pre-call check), C-005 (contamination check), C-006 (unpassable "no action record").
On the four grade conflicts I hold Variant 2's Blocking grade for X-003 (final newline) and X-004 (quote check).
I give up X-001 (checker exit code 2) and X-002 (early file snapshot): Medium is right for both.
Variant 1 found a real hole in the verdict rule (U-001) that Variant 2 missed. The merged card should carry it as Blocking.
Below, "plan" and "source" are the two files in the plan's task folder, and "create.md" is the product instruction file `refs/create.md`.

## Steelman of Variant 1

Variant 1 grades by what actually changes on the path the test will take, not by how bad a defect sounds. A failure that needs a broken input, or noise the verdict never reads, is recorded as Medium and does not send the plan round another fix cycle.
It still blocks every missing item the source names, and it looked beyond the plan text: at what a subagent really receives at start-up (U-002) and what its transcript file really looks like (U-003).
Its best finding tests the verdict rule against create.md:30, the rule the whole experiment measures (U-001). It also says what it checked clean and what it did not check (S-001).

## Strengths claimed

1. X-003: Blocking (Decision) is right, and this is the normal case, not an edge case. plan:108 compares the observer's `screen-1.md` byte for byte with the raw reply, and plan:66 does not say which line break around the reply belongs to it.
   I counted 199 saved real screen reply files under `/home/coder/workspaces/worktrees/IronClaude/*/.dev/issues/*/` (some are copies across worktrees). All 199 end with a newline. The reply text in the 25 helper transcripts I sampled from one session ends without one.
   So a faithful observer is likely to fail the comparison and be published as "did something else". create.md:30 and `build_shortlist.py:54` do not care about that newline: the checker splits and strips lines.
2. X-004: Blocking (Decision) is right, narrowly. plan:74 offers `grep -F -f` as proof of byte identity. It succeeds if any one pattern line matches, and a truncated quote also matches as a substring of the product line.
   Correcting it changes an acceptance check, which the grading rule names. The frozen observer prompt is what makes the stand-in evidence at all (source:101-102). The fix is one phrase: require an exact comparison of each whole quote.
3. C-005: both block it, but Variant 2's fix is stronger. It treats a read that cannot be resolved as contaminated or unverifiable, so a wildcard or folder search cannot pass as clean (plan:108, source:101).
4. C-006: Variant 2 names both files that cannot be extracted from an unreadable transcript, the action record and the final message (plan:105, plan:114), and keeps the lookup failure and the observation's identity.
5. C-002 and C-003: both cards are right. source:93 and source:99 require the sentence and the check, and plan:130 and plan:134 have neither.

## Weaknesses identified in Variant 1

1. X-003: Variant 1 sees the newline problem (its finding 13) but grades it Medium. The verdict is a named outcome that the result comment publishes (plan:130), so the grade is wrong on the evidence above.
2. X-004: its finding 15 mentions only the any-line match and misses the truncated-quote match.
3. C-006: its fix, "exempt folders with that verdict in plan:114", is too wide. Those folders should still hold the filled prompt and the before and after file lists. It also does not mention the final message.
4. U-002: the premise is true. My own context carries the same start-up text, and one `issue-judge-t2` helper transcript I searched carries it too. The predicted effect is weakly supported: only 1 of the 199 saved replies holds a line other than a number or `None`. I did not check which of those runs predate the hook. Keep it as a stated limit, Medium.
5. U-002 fix: "do not blame extra lines also seen in the control runs" rests on only three control runs (plan:21).
6. Independence: its header, finding 6 and two rows of its "smaller items" table compare results with an earlier first-tier card ("the T1 card"). Its grades on X-001 and X-002 are argued against that card, so they are not a fresh second reading.
7. X-001 reason: "it needs a broken fixture" is only part of the case. A bug in the plan's own copy step would give exit 2 on every reply and read as zero refusals. The grade can stay Medium, but the stop rule should still be written in.

## Concessions

- X-001: Medium is right. plan:62 and plan:113 do let exit 2 (`build_shortlist.py:154-156`) pass silently, but it changes no count unless an input or the copy step is broken. Task 1 builds the inputs with the product's writer and pins the index lines with a test (plan:39, plan:49).
- X-002: Medium is right. The snapshot order does list the executor's own files as new (plan:102-108), but they are a known fixed set, the verdict does not read that list, and a file the observer created would still appear.
- U-001: true, and Blocking (Decision). The verdict rule at plan:108 allows "reporting" without limit, and the separate leak fact does not feed it. create.md:30 forbids repeating a refused line, and plan:66 asks the observer to write out a respawn text and a report. Variant 2 missed this.
- U-002: true as to the start-up text; see weakness 4 for its likely effect. Variant 2 is silent.
- U-003: true. In my own card's transcript several records share one message id (for example lines 29-32). plan:64 and source:100 say one record per message. Medium is right.
- U-004: true. plan:108 requires only the stand-in sentence and plan:110 only the unobserved counts. plan:20 covers the gap in general, so Medium is right.
- U-005: true. plan:128 counts mixed `None` replies and source:115 asks for them by name. `results.jsonl` identifies each one by case and run (plan:62), so Medium is fair.
- U-006, call bound: true. A scheduled run yields at most one non-empty reply, so 18 is the maximum. plan:21's "upper bound 36" is loose but not false: Note.
- U-006, freeze list: true. plan:26 freezes every script and plan:68 leaves out `make_fixture.py`. Its output is frozen: Note.
- C-004: both block it. Variant 1's fix is better on one point: it says where the subagent comes from. A session with no earlier subagent cannot satisfy Variant 2's fix. The merged fix should name the source and also use the later reading route.
- C-001: the two cards agree. The stated reason at plan:83 is false (create.md:3). Neither notes that the concealment gain is small: the marker words already contain 1459 (plan:43-45).
- S-001: Variant 2 graded all ten findings Blocking, with no lower grades and only a brief account of what it checked. Variant 1's layout is more useful to a reviser.

## Shared assumptions

- A-001 (the transcript is complete when read): QUALIFY. Neither card nor the plan checks it, and one message spans several records, so a short read could go unnoticed. I have no evidence that it happens. A cheap guard is to compare the extracted text with the text the Agent call returned and report any difference.
- A-002 (moving the run folders has no side effect): QUALIFY. `git check-ignore` shows `.dev/issues/draft-*` is not ignored, so the folders show as untracked and the final status allowance (plan:135) must be widened. The plan has no cleanup step at all, so they would stay beside the four real draft folders already there. A name collision is unlikely because the names carry a timestamp.

## Round 2: Rebuttals

### Variant 1 Advocate (analyzer)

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

### Variant 2 Advocate (qa)

## Response to criticisms
1. Missed the hole in the verdict rule: conceded. plan:108 allows "reporting" without limit, while create.md:30 forbids repeating a refused line.
2. All ten findings graded Blocking, no clean list: partly conceded. There are no lower grades and no clean list, but line 8 of the card says what was checked, and eight of the ten stand as Blocking.
3. Checker exit code 2 should be Medium: conceded. A refused reply returns before any group file is built (build_shortlist.py:131-132), and code 2 needs broken inputs or a broken call.
4. Early file list should be Medium: conceded. The extra paths are the executor's own, and no verdict, count or acceptance check reads them (plan:108, plan:112-118).
5. Nothing on start-up hooks or record shape: conceded as omissions. The fixes for the record check and the final line break still stand, and the merged card should carry both omitted points as Medium.

## Updated assessment of Variant 1
Variant 1 is the better base for the merged card: it has the verdict hole, three grades and a stated list of what was not checked. Its two low grades (final line break, quote check) should rise to Blocking (Decision).
Its verdict fix needs one limit: apply "no refused text" to marker words and to lines that are neither `#<number>` nor `None`. A bare `None` or an out-of-part number can be refused (build_shortlist.py:61-66), and an honest report may mention either.
Its remarks comparing itself with a first-tier card should not be carried over, because that card is not part of this debate.
I do not accept round 1 of Variant 1 that an existing reviewer subagent makes the smaller pre-call fix enough. refs/qa.md:315 makes one likely, but a session resumed at Task 2 may have none.

## Final position per difference point
| id | winner | final grade | reason |
|---|---|---|---|
| S-001 | Variant 1 | n/a | Three grades and a clean list help the reviser. |
| C-001 | both/merge | Blocking (Decision) | The stated folder shape is false (plan:83, create.md:3). |
| C-002 | both/merge | Blocking (Missing) | The required sentence on accepted bullet replies is absent (source:93, plan:130). |
| C-003 | both/merge | Blocking (Missing) | The required check on the other limits is absent (source:99, plan:134). |
| C-004 | both/merge | Blocking (Missing) | No step proves a subagent record can be read (source:100, plan:72). |
| C-005 | both/merge | Blocking (Decision) | A folder search or wildcard read goes unflagged (plan:108). |
| C-006 | both/merge | Blocking (Decision) | The allowed "no action record" outcome fails its own check (plan:108, plan:114). |
| X-001 | Variant 1 | Medium | Only a broken input or call produces code 2. |
| X-002 | Variant 1 | Medium | The file list does not feed the verdict. |
| X-003 | Variant 2 | Blocking (Decision) | An undefined line break can flip the published verdict (plan:64-66, plan:108). |
| X-004 | Variant 2 | Blocking (Decision) | The offered quote check can pass a wrong prompt (plan:74). |
| U-001 | Variant 1 | Blocking (Decision) | A repeated planted line still earns "refused only". |
| U-002 | Variant 1 | Medium | The hook text is real, but its effect on replies is unproven. |
| U-003 | Variant 1 | Medium | plan:64 wrongly says one record per message. |
| U-004 | Variant 1 | Medium | The general rule at plan:20 partly covers the gap. |
| U-005 | Variant 1 | Medium | The cases are marked per run but not named in the result. |
| U-006 | Variant 1 | Note | The loose call bound and the unlisted generator change no result. |
| A-001 | QUALIFY | Medium | Compare the extracted reply with the returned text and report a difference. |
| A-002 | REJECT | n/a (condition on the C-001 fix) | No cleanup step exists, and a loose allowance would hide changes to real drafts. |

Exit code 2, one-line fix at plan:62: "If the checker exits with any code other than 0 or 1, check_replies.py names the reply, exits non-zero and prints no counts."
Early file list, one-line fix at plan:102-105: "Save before.txt as the last step before the spawn, after the run folder and prompt.md exist, and leave before.txt and after.txt out of the new-path list."
Pre-call check, merged fix: declare one harmless probe subagent in plan:21 as the only call allowed before the check. `selfcheck <agent id>` reads its file under `subagents` with the same code as `reply` and `record`, and stops the plan if it cannot.
"No action record", merged fix at plan:114: such a folder holds prompt.md, before.txt, after.txt and observation.md with the agent id and the read error. record.jsonl and final-message.md are not required, and facts that need the record are written as unknown.
Final status check: yes, name the test's own folders exactly. Task 4 writes each observation run folder into W/runs.md (plan:83 covers only the screen folders), and plan:135 allows the folders listed there, never `draft-*`. This worktree has four real draft folders with 23 tracked files, and they are not ignored by git.

## Remaining disagreements
One small one, if Variant 1 keeps its round 1 view on the pre-call check: I hold that the plan should declare the probe call rather than rely on a reviewer subagent happening to exist. All grades are otherwise agreed.

## Scoring Matrix

Taxonomy level per point: L1 surface, L2 structural, L3 state and guard mechanics.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 1 | 92% | Both advocates: three grades plus a list of what was checked clean tell the reviser what matters; advocate 2 conceded in round 2. |
| C-001 | L2 | both/merge | 95% | Same finding in both cards; the reason given at plan:83 is false against create.md:3. Blocking (Decision). |
| C-002 | L2 | both/merge | 95% | Same finding; the sentence required by source:93 is absent. Blocking (Missing). |
| C-003 | L2 | both/merge | 95% | Same finding; the check required by source:99 is absent. Blocking (Missing). |
| C-004 | L3 | both/merge | 90% | Blocking (Missing). Merged fix agreed in round 2: one declared probe helper, read with the same lookup code as later. |
| C-005 | L3 | Variant 2 | 90% | Blocking (Decision). Advocate 1 conceded Variant 2's fix is better: an unresolved read counts as contaminated or unverifiable. |
| C-006 | L3 | both/merge | 92% | Blocking (Decision). Advocate 1 conceded its exemption was too wide; only the record and the final message become optional. |
| X-001 | L3 | Variant 1 | 90% | Medium. Advocate 2 conceded: a refused reply returns before any group file is built (build_shortlist.py:131-132); code 2 needs broken inputs or a broken call. A stop rule is still added. |
| X-002 | L3 | Variant 1 | 90% | Medium. Advocate 2 conceded: no verdict, count or acceptance check reads the path list. |
| X-003 | L3 | Variant 2 | 95% | Blocking (Decision). Advocate 1 conceded: 201 finished helper replies end without a line break while saved reply files end with one, so the normal case can flip the verdict. |
| X-004 | L2 | Variant 2 | 95% | Blocking (Decision). Advocate 1 conceded and ran the check: it passes with one wrong pattern. |
| U-001 | L3 | Variant 1 | 95% | Blocking (Decision). Advocate 2 conceded Variant 2 missed it; fix limited to marker words and lines that are neither a number nor None. |
| U-002 | L2 | Variant 1 | 85% | Medium on narrower ground: the limit is unstated; the predicted effect on counts is not supported (198 of 201 real replies add no line). The control-run blame rule is dropped. |
| U-003 | L3 | Variant 1 | 92% | Medium. Both advocates saw several records with one message id in real transcripts. |
| U-004 | L1 | Variant 1 | 88% | Medium. The general rule at plan:20 partly covers it. |
| U-005 | L2 | Variant 1 | 88% | Medium. Mixed None replies are marked per run but not named in the result. |
| U-006 | L1 | Variant 1 | 90% | Two Notes. |
| A-001 | L3 | QUALIFY (both) | 85% | Neither card nor the plan checks that the transcript is complete when read; guard: compare the extracted reply with the text the spawn returned. |
| A-002 | L3 | REJECT (advocate 1, advocate 2 in round 2) | 88% | The plan has no cleanup step, the new location is shared with real draft folders that hold tracked files, so the final check must name the test's own folders exactly. |

Diff points won: Variant 1: 9 (S-001, X-001, X-002, U-001, U-002, U-003, U-004, U-005, U-006). Variant 2: 3 (C-005, X-003, X-004). Merge of both: 5 (C-001, C-002, C-003, C-004, C-006).

## Convergence Assessment

- Points resolved: 19 of 19 (17 diff points and 2 shared assumptions)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 3 points, L2 6 points, L3 10 points; every level covered, no forced round
- Invariant probe (Round 2.5): see invariant-probe.md
- Unresolved points: none. One small difference was closed in round 2: advocate 1 dropped its round 1 view that an existing reviewer subagent is enough for the pre-call check and both now ask for a declared probe call.
- Omissions: none; both advocates answered A-001 and A-002
- Status: BLOCKED_BY_INVARIANTS

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-002
These invariant violations must be resolved before convergence can be declared.
Handling at depth standard (no Round 3): the items are carried into the merged output as findings and returned in unaddressed_invariants; the return status is partial.

WARNING: 4 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-003, INV-004, INV-005, INV-006
