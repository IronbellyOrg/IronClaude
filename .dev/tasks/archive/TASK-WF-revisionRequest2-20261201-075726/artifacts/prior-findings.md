# Reflect report (UC-1, pre-execution): delta plan TASK-WF-revisionRequest2-20261201-072623

- Mode: pre. Tier reached: 2 (heterogeneous reviewers: opus analyzer, haiku qa; per-card blind calibration by a sonnet-class calibrator; adversarial merge, Mode A, depth quick, convergence 0.93).
- Verdict: **FAIL** (3 blocking findings). Status: partial.
- Calibrated confidence: reviewer 1 card 0.80, reviewer 2 card 0.75, mean 0.775; the Tier 1 card was 0.30 strict and 0.67 on a fair reading (no claim class declared).
- coverage_degraded: parsed-sparse (parsed 0, inferred 17), so a Tier 1 stop was forbidden.
- Evidence validator: 69 citations checked by Read, 64 correct, 5 corrected (all line or text slips, now fixed in the merged card), 0 sub-claims dropped, 3 claims marked not checkable by Read (the `git diff -U0` of the test file, the 07:35Z `git fetch`, the draft's real sha256).
- Degraded components: single vendor (Anthropic aliases), executor class (sonnet slot) equals the calibrator class, codegraph index covers the checkout at `44e877319` only, reviewers had no git access, the adversarial merge ran inline with the reviewers as advocates (no debate-orchestrator agent), Round 2 and the invariant probe skipped by depth quick.
- One plan fix was made before review (a "Label map for the carried tasks" Constraints bullet): the input tree was recomputed afterwards (`e028bae3...`), and it was unchanged at the Wave 5 drift guard.
- Counts: blocking 3, label_high 0, medium 7, note 5.
- Citation keys. P = `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-072623/TASK-WF-revisionRequest2-20261201-072623.md` (the plan, after the label-map bullet was added); O = `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md` (the old plan); D = `.dev/issues/761/gap-coverage-761.draft.md`; T15 = `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/t15-stop-cited-paths-moved.md`. The spec is `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-072623/source.md`.

## Blocking

- id: MC-01
  grade: Blocking (Missing)
  sources: R1-01, R2-01 (both reviewers), calibrated 0.87 and 0.88
  where: Writes lists of Tasks 3 to 6 and Task 10 (P:66, P:80, P:95, P:109, P:163); draft sections `gap-2` and `gap-16`
  claim: Gap 2 and gap 16 cite paths that changed between the two pins, but no task lists either section in its Writes, and the hash rule stops a task that edits a section outside its Writes list.
  evidence: T15:29 `tests/issue_pipeline/test_brief.py | c19649a42 | gap-2,gap-9,register`. D:452 "the all-stage pin at `tests/issue_pipeline/test_brief.py:279-288` (S-92) confirmed". `git diff -U0` between the pins changes that test file near lines 228 to 240 and adds about 60 lines. D:523 "`WORKER-CONTRACT.md:59`, the same text at the pin, S-253". D:1781 gives #949 as "OPEN" and T15:37 shows PR 968 for #949 merged after pin 1. D:1783 cites `WORKER-CONTRACT.md:71`. P:24 "a section outside the task's `Writes` list must be equal ... any other difference ... stops the run". P:97 "the rows of gaps 2 and 3 are left as they are" (this is about the `simplification` rows, not the sections). Only two conditional catch-alls could reach an unowned gap section: P:163 "every `gap-N` section a recount corrects" and P:178 "any draft section a final check corrects"; both are late and for other reasons.
  consequence: Missing: source item (2), "updating only the draft sections that cite them", is not done for these two sections. Pin 1 statements about the brief, the test and the contract stay in gap 2, and the "OPEN" state of #949 stays in gap 16. Fix: give gap 2 to Task 4 (it owns the brief and test text) and gap 16 to Task 5 (it owns #949), and let Task 10 correct any other section that Task 2's table names and no earlier task owns.
  confidence: 0.90

- id: MC-02
  grade: Blocking (Decision)
  sources: R1-03, R2-02 (both reviewers), calibrated 0.55 and 0.40
  where: Constraints change-feed bullet (P:26), Task 9 Writes (P:151), Task 11 and the old Task 19 text it carries (P:178, O:305, O:309)
  claim: The rule "every task that changes the draft appends one record per changed block, written last from a diff" has no exemption for the generated change-log block of the `end` section, so the one-to-one check between log lines and feed records cannot settle.
  evidence: P:26 "Feed records are written last, after the last draft edit of the task, generated from a diff of a start copy of the draft against the final draft". O:305 tells Task 19 to rewrite the log block. O:309 requires "its lines are in one-to-one correspondence with the `change` and `fast-forward` records now in `./artifacts/change-feed.md`". P:151 gives Task 9 Writes of `end` and the hash file only.
  consequence: Decision: Task 11's acceptance check and the final G2 print rest on it. A literal executor records the log rewrite after the log is written and the check fails; an exempting executor breaks P:26. Fix: state that the change-log block of `end` is generated from the feed and never fed, that other edits to `end` (the not-fully-re-read list) are recorded before the log is rebuilt, and that Task 9 does not append feed records for the log.
  confidence: 0.70

- id: MC-03
  grade: Blocking (Missing)
  sources: R1-02 (variant 1 at Blocking; lowered to Medium in debate), R2 steelman; judged Blocking by the orchestrator, calibrated 0.55
  where: Task 1 (P:39 "every backticked repo-relative path with a slash"), Task 2 (P:53 "`grep -n` of the path in the draft", acceptance P:56)
  claim: The method that maps moved paths to the draft lines that cite them matches the path with a slash only, so lines that cite the same file by bare name are missed and the table can pass its acceptance check without them.
  evidence: T15:21 lists `WORKER-CONTRACT.md` as cited only in conflicts, gap-11, gap-12, gap-18, gap-3, gap-4, gap-5, gap-6, gap-7, gap-9, register. Bare-name citations also sit in gap-2 (D:523, D:535), gap-8 (D:1007), gap-10 (D:1175, D:1199, D:1230, D:1233), gap-16 (D:1783), the summary (D:348) and search-scope (D:2226, D:2227, D:2342, D:2372, D:2383), and on conflicts lines such as D:2163. The orchestrator's own check of MC-01 (which sections cite a moved path, from T15) missed gap 16 for the same reason.
  consequence: Missing: the correction scope of Tasks 3 to 8 is the gap-by-sub-claim table of Task 2, so bare-name citations stay at pin 1 unchecked. Fix: Tasks 1 and 2 also match the basename of every moved path (with the folder rule of defect check (d)) when they list the citing sections and lines.
  confidence: 0.60

## Medium (recorded, not repaired)

- MC-04 (R2-03, 0.65): P:24 lets a section differ after a crashed attempt and P:26 builds records from a scratch start copy that is deleted before the hash line; nothing keeps or names the start copy for a retry. Under /sc:implement a retry restores the draft first (old retries/T1/revert-2.log:7), so the loss shows only on a resume outside that runner.
- MC-05 (R1-05, 0.65): Task 10 (P:165, P:168) checks an "owner-decision list" in the summary that neither the summary section nor old Task 18 (O:289) defines.
- MC-06 (R1-06, 0.65): the label map (P:30) leaves old-only facts unresolved: "Tasks 3 to 6" (O:261), the "112 issue rows ... board count 332" paragraph (O:275) and the heading `Re-check of 2026-11-30` (O:275, O:309).
- MC-07 (R1-07, 0.65): O:275 says to keep the first plan's log lines unchanged and to update the "Not fully re-read" list, which begins inside one of those lines (D:2403).
- MC-08 (R1-08, 0.50): Task 8 cannot write `register` (P:138, P:145), so a new source it finds gets no row and a read time it cites fails defect check (c) (P:27).
- MC-09 (R1-09, 0.65): the allowed-commands bullet (P:23) is a closed list; Task 1 (P:39) uses `cp`, `cmp`, `bash` and `git rev-list`, and the scratch-folder rule in the same bullet (P:23) uses `mktemp`.
- MC-10 (R1-10, 0.60): Task 8's work list (P:140) leaves out Task 2's queue records (P:53); its acceptance criterion keys on section names that several old feed records (old feed lines 631, 685, 717 and 718) do not contain; line 431 says only "gap-10 conflicts" (the conflicts field of gap 10, not the section).

## Notes

- MC-11 (R1-04): P:26 says the old feed has "717 lines"; it has 719.
- MC-12 (R1-11): the label map pairs "the `T16` line" with `D7`; old `T16` is written after old Task 16, so its counterpart is `D8` (the check stays satisfiable).
- MC-13 (R1-12): Task 1's Writes (P:37) names 3 of the 11 files it copies; Task 11's Writes (P:178) leaves out `header` and `end`, which it can edit.
- MC-14 (R1-13): Task 4's body lists #943, #944 and #946 while its criteria check #442 and #825.
- MC-15 (R1-14): O:305 says to append "a hash line for each correction", while P:24 allows one line per task.

## Checked and found sound

Both reviewers and the orchestrator: the draft has 26 marker pairs and 2404 lines; the start hash equals the `T14` whole value in the old hash file; the register runs S-01 to S-254; old Tasks 16 to 19 start at O:255, O:269, O:283 and O:299; the old constraints are at O:17 to O:28; pin 1 and pin 2 are `02076ed80ce47ac078d15bfacec47827b6722953` and `a84c7af6f6fe8a329fb7b73c002e93ccd903abe4` (`git fetch` at 07:35Z shows pin 2 is still the tip); the 11 files Task 1 copies exist; the plan has no checkbox lines and every task has acceptance criteria; `gh` repository forms are allowed, no `gh api graphql`, no GitHub write; the `summary` is not in the Writes of Tasks 3 to 6 and Task 10 rebuilds it in full; the final release path does not exist.
