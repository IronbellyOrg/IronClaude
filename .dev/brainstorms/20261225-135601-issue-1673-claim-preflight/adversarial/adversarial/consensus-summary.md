# Emerging consensus after round 2 (input to the fault-finding round)

> SUPERSEDED, DO NOT USE. This hand-written summary mislabels several points (its ids do not match diff-analysis.md)
> and drops guards the advocates agreed. The exact record is point-tally.md. This file is kept only because the
> fault-finding round (invariant-probe.md) was run against it.

Names: V1 = variant-1-opus-architect, V2 = variant-2-sonnet-refactorer, V3 = variant-3-haiku-qa.
"Side A" = the four claim stops of today's claim checks. "Side B" = the new read-only script.
"T" = the moment an issue was claimed. A "wasted start" = a past claim whose work was thrown away
because the issue was already fixed, already covered by an open pull request, or stopped by other work.

Agreement after round 2: 29 of 29 debated points have at least two of three advocates on one side.

| Point | Winner | Agreed rule in one sentence |
|---|---|---|
| S-001 | V2 | Three code files: a collector (the only one that reads GitHub or the repository), a pure decision file, a scorer. |
| S-002 | V2 | Deliverables are cut so each is testable alone and takes 8 hours or less. |
| S-003 | V2 | The spec keeps its settled decisions in one numbered section before the deliverables. |
| C-001 | V2 | Side A is the four claim stops as written today, replayed by fixed rules, never the model's judgement. |
| C-002 | V2 | A path named in the issue text counts when it is a literal with a slash; strip a trailing line number; match a full changed path or a slash-separated ending; ignore absolute paths, `..`, wildcards and URLs. |
| C-003 | V2 | Predicted files come only from the issue text as it stood at T, never from the files the work later touched. |
| C-004 | V1 | Claim time T is the GitHub assignment event of the first claim of the issue. |
| C-005 | V2 | A case leaves the set only when the issue or its timeline cannot be read; a pull request with no commit from before T gives "needs a look" (not counted in the hold limit, reported beside the verdict); any other lost fact gives "unknown"; cases are never swapped for easier ones. |
| C-006 | V1 | An issue is "covered" when an open pull request at T closes it or its branch name carries the issue number; a merged one counts as "already fixed". |
| C-007 | V2 | "unknown" on a good start counts as a refusal; "unknown" never counts as permission to claim. |
| C-008 | V2 | Readers label all claims with a wasted-looking outcome and a random 30 of the presumed-good ones; one missed wasted label there forces full reading; a person checks every "wasted" label. |
| C-009 | V1 | Two small readers with no tools (Haiku and GPT 6 Luna); a 5-case trial first; a reader that fails the trial is replaced. |
| C-010 | V1 | Label questions are asked in a fixed order, first "is there evidence that work started", else "neither". |
| C-011 | V1 | At most 30 wasted cases, picked by a fixed seed; good starts are drawn from all claims; 60 cases in total. |
| C-012 | V2 | The plan is hashed before any collection; the full list (code, every test file, fixtures, labels, cases, raw evidence) is hashed before the scored run and checked before and after it. |
| C-013 | V1 | Two collection rounds: a cheap inventory of all claims first, detailed evidence only for the selected 60. (V2 advocate still prefers one round.) |
| C-014 | V2 | Only paths under `.dev/` are excluded from the file overlap check. |
| C-015 | V3 | Each case is scored once; a test proves that reordering cases and pull request records changes no answer; timing is reported as a spread across cases. |
| C-016 | V2 | The pass numbers are stated in the plan and exist once as named constants in the scorer, with tests on every exact boundary. |
| C-017 | V1 | Fewer than 6 confirmed wasted starts ends the experiment early as FAIL: hash plan, labels and claim list; say "too rare" or "not measurable"; mark unrun checks "not measured: stopped early"; close the later deliverables. |
| X-001 | V2 | Nine closing-word forms (close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved) count as "closes this issue". |
| X-002 | V1/V2 | A branch name carrying the issue number is enough for "covered by an open pull request" (V3 dissents). |
| X-003 | V1/V2 | A "needs a look" answer earns no catch credit. |
| X-004 | V2 | A wasted start counts as caught only when side B stops it for the same reason the readers gave. |
| X-005 | V1/V2 | An issue that names no file is a complete answer ("no overlap found"), not "unknown". |
| X-006 | V1/V2 | A commit counts as existing before T by its commit date (V3 wants proof it was on the branch). |
| A-001 | V2 | Files of pull requests come from each pull request's dated commits on GitHub; the collector is tried on at least 3 pull requests closed without a merge; an unreadable file list is counted and gives "needs a look". |
| A-002 | V1 | The GitHub collection is run once by the coordinator or a person, not by the worker, and its raw output is saved and hashed. |
| A-003 | V2 | The replay itself calls no model and no network; it reads only the saved evidence. |

Other agreed content:
- Pass rule (the issue's numbers, unchanged, plus one new line): at least 6 scoreable wasted starts; side B
  stops at least half (rounded up) and at least 3 of the wasted starts that side A let through; side B refuses
  ("skip", "close as fixed" or "unknown") at most 1 good start that side A let through; every check takes under
  60 seconds and calls no model; new line: side B holds ("needs a look") at most one quarter of the good starts,
  not counting holds caused only by lost history (this number needs the owner's approval).
- Commits with more than one parent (merge commits) are skipped when listing a pull request's files.
- Pull requests that were closed and reopened are treated as open only in the intervals they were open.
- The result lists every good start refused on a branch name alone.
- Three causes are reported apart: history not available, a read that failed, a real shared-file warning.
- The confirmed wasted count is reported as a minimum unless every claim was read.
- The experiment lives under `.dev/eval-workspaces/` and `.dev/tasks/`, changes nothing installed, and a PASS adopts nothing.
