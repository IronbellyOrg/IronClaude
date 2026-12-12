review: 2 of 3

(Re-review report of the `reflect-reviewer` agent for the placed plan `TASK-WF-designSpec-20261211-130110`, saved verbatim by the orchestrator; the reviewer has no write tool. The reviewer's `refs` were absolute paths; kept as returned. Baseline: the archived original `TASK-WF-designSpec-20261211-040555`.)

## Step 1: Evidence block

Inputs read: the diff file `.dev/reflect/pre-designSpec-20261211122037/rereview-1/diff-w.txt`, the candidate, the prior report, `source.md` (lines 104-125, 173) and the merged requirements (lines 108-118, 194-198, 226, 267). I could not recompute the two sha256 values because I have no command tool. I take the diff and the "source.md is identical" statement from the coordinator as given.

Changed hunks in `diff -w`: slug at line 6, then lines 34, 76, 80, 90, 94 and 104. Nothing else differs from the baseline.

BEFORE (baseline), start of each changed line:
- `slug: TASK-WF-designSpec-20261211-040555`
- 34: `- The six files exist under docs/designs/ ... each starting with an H1 and holding every skeleton heading of merged requirements section 4 (checked by reading the files).`
- 76: `... Run a retrospective search with the Grep tool for cross-session-message and Cross-session idle notice under .dev/, excluding .dev/brainstorms/20261211-peer-coordinator-checks/ and .dev/issues/1091/ (they quote the phrases; ADJ-2) and recording the roots and exclusions; ...`
- 80: `- The retrospective search roots and the two exclusions are recorded, and no hit from the excluded folders is cited.`
- 90: `... Run the same retrospective search as Task 4, with the same exclusions, for Cross-session delivery notice, held and expire. ...`
- 94: `- The matrix has no empty cell, ... and no expiry duration appears without a source.`
- 104: `... if the lookup fails, H2 is unverified and the sender-side verdict is inconclusive. ...`

AFTER (candidate), start of each changed line:
- `slug: TASK-WF-designSpec-20261211-130110`
- 34: `- The six files exist under docs/designs/ ... each starting with an H1; each of the five check files holds every skeleton heading of merged requirements section 4; the index holds the five parts of 2.4 (checked by reading the files).`
- 76: `... Run a retrospective search with the Grep tool (glob !**/transcripts/**) for cross-session-message and Cross-session idle notice under .dev/, excluding .dev/brainstorms/..., .dev/issues/1091/, .dev/reflect/pre-designSpec-20261211122037/ and this plan package and its superseded original (any TASK-WF-designSpec-20261211-* folder under .dev/tasks/to-do/, .dev/tasks/done/ and .dev/tasks/archive/; M1) ..., and recording the roots, glob, exclusions and hit counts; a hit that only quotes a tool description or rule text is counted, not cited; ...`
- 80: `- The retrospective search roots, the exclusions and the glob are recorded, and no hit from the excluded folders is cited.`
- 90: `... Run the same retrospective search as Task 4, with the same roots, glob and exclusions, for Cross-session delivery notice, held and expire (held and expire only inside files the envelope-phrase search returned). ...`
- 94: `... and no expiry duration appears without a source. Roots, glob, exclusions and hit counts per term recorded; no excluded or transcript hit cited.`
- 104: `... if the documentation lookup fails or is silent, H2 is unverified, the verdict of each dependent point is unknown with the lookup recorded, an unknown without a cited source is class unverified, and Status is inconclusive. ...`

## Prior blocking findings

- **M2: resolved.** Line 34 now asks the five check files for the section 4 headings and the index for the five parts of 2.4. I checked this against merged requirements lines 112-118. The Task 1 body (line 31) and Constraints (line 21, "Every evidence file") already agree with it.
- **M3: resolved.** Failed or silent lookup now gives H2 `unverified`, dependent verdicts `unknown` with the lookup recorded, and `Status` `inconclusive`. `unknown` is one of the three verdict words, so acceptance line 107 can pass in that branch. Line 109 (`unverified`, `inconclusive`) agrees. It also agrees with merged requirements line 267. I found no real contradiction with the sentence `unknown counts only with a cited source stating the point is not defined`; it only needs "counts" read as "counts toward `answered`" (see F4).
- **M1: open.** The glob, the extra exclusions, "counted, not cited" and the Task 5 recording line are all present. But a transcript-derived file still comes back from the search as written (F1).

## Findings

**F1 (Blocking, Decision; origin=changed; M1 residual).** The glob keeps out transcripts only by folder name, and one transcript dump still gets through.
- I ran the Grep tool as the plan words it, under `.dev/` with glob `!**/transcripts/**`. Without the glob, `cross-session-message` or `Cross-session idle notice` gave 191 hits in 111 files. With the glob, it gave 43 hits in 33 files, and every `.jsonl` hit was gone. So the glob is workable and does what it says.
- Most of the remaining 33 files are in the named exclusions. Two sets are not: `.dev/experiments/346-validation/phase1/scratch/p1_txt.tsv`, and the older research files under `.dev/tasks/to-do/TASK-RESEARCH-sub-orchestrator-mode-20261108-181115/` (documentation summaries, covered by the quote-only rule).
- `p1_txt.tsv` is a role and timestamp dump of an earlier session's turns, not a tool description. Lines 2015 and 2465 hold real `cross-session-message` envelopes. At line 2015 a message arrives at 17:00:47 after the assistant's turn at 16:55:41, and the assistant acts at line 2016. Line 2464 holds the `Cross-session delivery notice` text that Task 5 searches for.
- The `p1_txt.tsv` hits are not quote-only, so the plan lets an executor enter them in the event table as a retrospective observation. That could support a W3 "observed" and a claim in Task 5, drawn from another session's transcript text. Merged requirements line 197 says "no other session's transcript". Constraints line 25 says no transcript text is copied. Task 4's acceptance line 80 only bars hits from the excluded folders. Only Task 5's acceptance has "no excluded or transcript hit cited". Task 4 is where the wake-up findings are decided.
- Affected action: the Task 4 retrospective search and its W2/W3 classification.
- Repair, one or two sentences: make a transcript hit content-based in the Task 4 body and in Task 4's acceptance: any file that records another session's turns (role or timestamp rows, session dumps) is counted, never cited. Name `.dev/experiments/` or the `p1_txt.tsv` path. Add "hit counts" to Task 4's acceptance, to match the body.
- Anchor text: `no hit from the excluded folders is cited`.

**F2 (Medium; origin=changed).** Task 5's new limit is narrower than the spec and is ambiguous. Line 90 limits `held` and `expire` to files "the envelope-phrase search returned". Merged requirements line 226 and `source.md` line 116 set no such limit. "The envelope-phrase search" can mean Task 4's two phrases or all three phrases, and files before or after exclusion. A file that holds only `Cross-session delivery notice` could be skipped for `held` and `expire`. Name the search and say that excluded and transcript files are removed first.

**F3 (Note; origin=changed).** The tag `; M1)` at the end of the Task 4 exclusion list is a review-finding id. Task 5 uses M1 to M4 for its own findings, so the tag reads as a reference to the wrong thing. Delete the tag. A second wording point sits in the same sentence: the pattern `TASK-WF-designSpec-20261211-*` also excludes any other plan package of that date. That is harmless.

**F4 (Note; origin=changed).** "Counts" in `unknown counts only with a cited source` has no object. Reading it as "counts toward `answered`" removes any clash with the new line-104 text. Line 109 says "failed" lookup, while line 104 also covers "silent".

**F5 (Note; origin=changed).** The Grep tool takes one `glob` string. The plan's glob covers transcripts only; the folder exclusions have to be dropped by path, or folded into one braced negative glob. This is workable and my run shows the glob form works. The plan does not say whether the "hit counts" include the dropped hits, so say that.

## What I covered

All six changed hunks; the three prior blocking findings, M1 to M3; the lines that rely on them: Task 4 and Task 5 acceptance, the Constraints, Task 9's acceptance, and the `Covers:` and `Depends on:` lines (unchanged and consistent; Task 9 reads statuses and dispositions only). I did not review the rest of the plan.

## Findings block

```findings-v1
{"prior": "M1", "status": "open"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "scope-boundary", "anchor": "no hit from the excluded folders is cited", "refs": ["TASK-WF-designSpec-20261211-130110.md:76", "TASK-WF-designSpec-20261211-130110.md:80", ".dev/experiments/346-validation/phase1/scratch/p1_txt.tsv:2015", "merged-requirements.md:197"], "claim": "origin=changed (M1 residual). The glob !**/transcripts/** keeps out .jsonl dumps by folder name only. The search still returns p1_txt.tsv, a dump of an earlier session's turns with real cross-session-message envelopes, and it is not in any named exclusion or quote-only. Task 4 acceptance bars only excluded-folder hits, so an executor may enter these hits in the W2/W3 event table, against merged requirements 3.2 step 2 (no other session's transcript) and the no-transcript-text constraint. Repair: content-based rule that a file recording another session's turns is counted, never cited, with .dev/experiments/ or the path named, in the Task 4 body and acceptance, plus hit counts in Task 4 acceptance."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "ambiguity", "anchor": "`held` and `expire` only inside files the envelope-phrase search returned", "refs": ["TASK-WF-designSpec-20261211-130110.md:90", "merged-requirements.md:226"], "claim": "origin=changed. New narrowing of the held/expire search is not in the spec; 'the envelope-phrase search' does not say whether it means Task 4's two phrases or all three, or whether excluded and transcript files are removed first. Medium, follow-up candidate."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "wording", "anchor": "`.dev/tasks/archive/`; M1)", "refs": ["TASK-WF-designSpec-20261211-130110.md:76"], "claim": "origin=changed. The review-finding tag M1 in the Task 4 exclusion list collides with Task 5's own findings M1 to M4. Note."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "wording", "anchor": "`unknown` counts only with a cited source stating the point is not defined", "refs": ["TASK-WF-designSpec-20261211-130110.md:104", "TASK-WF-designSpec-20261211-130110.md:109"], "claim": "origin=changed. No real contradiction with the new failed-or-silent branch (merged requirements line 267 reads 'counts' as counts toward answered), but 'counts' has no object, and acceptance line 109 says 'failed' where line 104 says 'fails or is silent'. Note."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "workability", "anchor": "Run a retrospective search with the Grep tool (glob `!**/transcripts/**`)", "refs": ["TASK-WF-designSpec-20261211-130110.md:76"], "claim": "origin=changed. The glob works with the Grep tool (191 hits dropped to 43). The tool takes one glob string, so the folder exclusions must be dropped by path or folded into one braced negative glob, and the plan does not say whether recorded hit counts include dropped hits. Note."}
```

verdict: FAIL
