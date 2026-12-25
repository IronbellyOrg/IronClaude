---
card: t1
mode: pre
run_id: pre-subIssue1855Part-20261225145915
claim_class: static_defect
evidence_class: source_static
verdict_direction: AFFIRM
spec: .dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/source.md
tasklist: .dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md
coverage_degraded: parsed-sparse
self_reported_confidence: 0.80
---

# Tier 1 reflection card: plan for sub-issue 1855 against its source

Short names used below. PLAN = the tasklist file named in the header. SRC = the spec file named in the header (one line). REQ = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`. SUB = `.dev/issues/1673/sub-issues/01-analysis-plan.md`. REPORT1 = `.dev/issues/1673/part1-report.md`.

## Root cause and deviation section (analyzer lens)

Verdict of this pass: the plan covers every requirement of the source. One declared departure from the source wording and four smaller weaknesses were found. None of them stops an implementer from producing the plan file the source asks for.

### D-1 Declared departure: where the first fingerprint is written

- SRC:1 says: "writing the plan's sha256 hash into progress.md (the first fingerprint)". SUB:16 says: "The plan's sha256 hash written into the task's `progress.md`, before any data is collected."
- PLAN:25 moves the hash line to `./artifacts/plan.sha256` and has the Task 8 record in `progress.md` cite that file, giving as reason that a managed `progress.md` accepts only its own record kinds.
- PLAN:185 and PLAN:191 carry this through (the save step and its acceptance check). PLAN:36 and PLAN:115 make the plan file itself say where the hash lives.
- Class: necessary deviation (the literal instruction would break the ledger the executor reads). It is stated openly in PLAN:25. It needs the approver's yes because it changes the literal delivery of SUB:16.
- Grade: Medium. Nothing downstream is wrong if the approver accepts it; if the approver wants the literal wording, Tasks 1, 5 and 8 change.

### D-2 "In plain words" may repeat a pass number outside section 6

- PLAN:35 tells Task 1 to take the "In plain words" lines "in substance" from the requirements file. REQ:12 reads: "The experiment may stop early with FAIL if fewer than 6 wasted starts are found."
- PLAN:22 says the five pass numbers are given as rules only in section 6, and PLAN:104 checks that a search outside sections 6, 9 and 10 finds none of them. Task 1 has no edit telling the writer to refer to pass line 1 in the Risks line.
- Consequence: an implementer who copies REQ:12 fails the check of PLAN:104 in Task 4, or writes the number twice. SUB:26 asks that "The pass numbers are stated once".
- Class: drift risk inside the plan (two tasks disagree). Grade: Medium.

### D-3 After Task 8 the "In plain words" section still says point 4 is open

- PLAN:35 has Task 1 write that "point 4 is open". PLAN:184 has Task 8 replace only the answer line of point 4 and "Make no other change to `plan.md`".
- Consequence: the frozen plan file would say in its first section that point 4 is open while section 9 names the person. The fingerprint then covers a file that contradicts itself in a summary line. No rule or number rests on that line.
- Class: drift risk. Grade: Medium.

### D-4 "that criterion" loses its referent in section 7

- PLAN:116 replaces the last sentence of the early stop bullet (REQ:292, which names REQ-1673004) with a sentence that says "the literal wording of that criterion". The sentence that named the criterion is the one being replaced.
- Consequence: wording only; PLAN:99 words the same thing in full ("the issue's criterion that every pass line is measured"). Grade: Note.

### D-5 Two occurrences of the early-stop number, one edit instruction

- REQ:292 carries the number twice ("with fewer than 6 wasted starts" and "still under 6"). PLAN:116 says "the number of wasted starts below which the stop fires is replaced by" a reference, in the singular. PLAN:120 (acceptance) words only the second occurrence.
- Consequence: wording; PLAN:121 still checks that section 7 gives none of the pass numbers. Grade: Note.

## Coverage and acceptance section (qa lens)

Pass 1 (labelled ids in SRC): 0 rows. Pass 2 (inferred from the SRC body): 8 rows. Because 8 is more than 0 the run is marked `coverage_degraded: parsed-sparse` and may not stop at Tier 1.

| Row | Verbatim quote (SRC:1) | Covered by | Status |
|---|---|---|---|
| INF-001 | "write the analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md exactly as @.dev/issues/1673/sub-issues/01-analysis-plan.md asks" | Tasks 1 to 7 (PLAN:31-172) | covered |
| INF-002 | "Scope: only plan.md in the new experiment folder plus the task package; no program code, no collection, nothing under src/ or .claude/." | PLAN:19, PLAN:45, PLAN:193 | covered |
| INF-003 | "Record the answers to open points 1, 2, 3 and 6 as 'Decide's answer, not an owner decision; the owner may overrule before the first hash'" | Task 1 (PLAN:38, PLAN:44) | covered |
| INF-004 | "point 5 as the coordinator's answer (the coordinator session runs the two collections)" | Task 1 (PLAN:38), Task 2 (PLAN:58) | covered |
| INF-005 | "Point 4 (the named person who settles reader disagreements) is not answered yet: leave it as the one open field." | Task 1 (PLAN:38, PLAN:44), Task 3 (PLAN:80), Task 7 (PLAN:172) | covered |
| INF-006 | "the last step, writing the plan's sha256 hash into progress.md (the first fingerprint), must be its own final task that is NOT run until the coordinator sends the owner's answer to point 4" | Task 8 (PLAN:176-193), PLAN:24 | covered, with departure D-1 |
| INF-007 | "every task before it must be completable without it." | PLAN:24, Tasks 1 to 7 (point 4 only as a pointer, PLAN:80) | covered |
| INF-008 | "Include the failing-first check of the sub-issue (the hash check fails on a copy with one character changed)." | Task 8 (PLAN:186, PLAN:192) | covered |

Union coverage: 8 of 8. Parsed coverage: not defined (0 parsed rows).

Checks of the sub-issue's seven acceptance checks (SUB:20-26) against the plan:

- SUB:20 (decisions of sections 1, 2, 3, 5, 6, case rules, early stop): Tasks 1 to 5 (PLAN:37, PLAN:53, PLAN:74-76, PLAN:94, PLAN:115-116).
- SUB:21 (six answers quoted with date): Task 1 (PLAN:38) for five; point 4 in Task 8 (PLAN:184). The source replaces "the owner's" answers by Decide's for four points (SRC:1).
- SUB:22 (seed, collection date, reader models, person): Task 3 (PLAN:77-80).
- SUB:23 (layouts and decision function format): Task 6 (PLAN:131-135).
- SUB:24 (six made-up histories): Task 7 (PLAN:153-158). The right labels follow the question order of REQ:161-168.
- SUB:25 (one passing and one failing set per pass line): Task 7 (PLAN:162-166). Arithmetic checked against REQ:224-228 and REQ:233: 3 of 6 and 4 of 7 meet line 2, 2 of 6 and 3 of 7 do not; 10 of 40 and 10 of 43 meet line 5, 11 of either does not; 59.999 s meets line 4 and 60.000 s does not.
- SUB:26 (pass numbers once): PLAN:22, PLAN:96, PLAN:104, with the weakness D-2.

Quote locations: PLAN:38 says the Decide quotes are at REPORT1 lines 77 to 80 and the coordinator quote at line 71. Checked: REPORT1:77-80 hold points 1, 2, 3 and 6, and REPORT1:71 holds the quoted sentence.

## Structural section (refactorer lens)

- Task order is a single chain (each task depends on the one before, PLAN:51, 70, 92, 111, 127, 147, 178). All tasks edit one file, so no parallel work is lost.
- Choices made by the plan author that the source does not give: the random seed 1673 (PLAN:77) and the collection date 2026-12-25 as a cutoff instant with a filter on later history (PLAN:78). SUB:22 asks only that both be named. Both are open to the approver. [INFERRED] A fixed cutoff before the collector exists is safe only if round 1 keeps the filter; the collector is a later sub-issue.
- The reader model ids of PLAN:79 were found in the agent files of the repository; they were not checked against the model gateway.

## Recommendations

- R-1 (D-2): in Task 1, word the Risks line of "In plain words" with "the minimum of pass line 1" instead of a number. Verifier: the search of PLAN:104.
- R-2 (D-3): in Task 1, word the summary so it stays true after Task 8 (for example "point 4 is answered in section 9 before the first fingerprint"), or let Task 8 also update that line. Verifier: no line of plan.md says point 4 is open after Task 8.
- R-3 (D-1): name the departure in the approval request and keep it unless the approver refuses.
- R-4 (D-4, D-5): no change needed.
