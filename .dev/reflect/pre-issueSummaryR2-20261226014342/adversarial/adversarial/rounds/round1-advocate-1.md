# Round 1: advocate for Variant 1 (review card of reviewer 1)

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
