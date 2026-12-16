# Round 1 advocate statement for variant-1 (reviewer 1, analyzer persona)

Verification note: I re-read the plan (TASK-WF-planSource-20261215-171338.md, lines 20-260), the spec (source.md:60-99, :335-358), net.py:25-114, tests/engine/callsites.py:175-203, tests/engine/test_callsite_inventory.py:480-502, tests/asks/test_sentinel_pins.py (harness argv helper), tests/engine/test_allowlist_asks.py:123, and the reviewer-1 calibration notes. Anything I did not open myself is marked [UNVERIFIED].

## Position summary

Variant-1 is the broader and better-grounded card: it finds the same two serious contradictions as variant-2 (Task 12 versus spec repairs F2 and F4) and adds seven real plan defects that variant-2 never looked at (a missing task dependency, a missing fallback in Task 11, an exit-code conflict, and others). Variant-2 is sharper on three things (the job being recreated switched on after a failed recreate, the write-before-read order, and the harness shape check), and I concede those.

## Steelman of variant-2

The strongest version of variant-2's case: a review's job is to stop the plan from doing damage, and variant-2 spends all its effort on the three places where the plan can do damage or break a stated order, each with a concrete input.

- F1 is the best finding in either card. Variant-2 does not just say "remove then create can lose the job". It follows the failure forward: the plan says the next `install-net` run "defines the job again" (plan line 196). That run goes through `create_args(workspace)` at net.py:89, which after Task 11 defaults to enabled. So a job that was switched off before the migration comes back switched on. I checked this: net.py:87-89 only skips creation when a job exists, and spec line 183 says "the migration never switches a job on". That is a data-safety break that variant-1 missed (its own calibrator says so).
- F3 is a real ordering gap. Task 4 writes the first-seen record (plan line 73). Task 6's alert step is the only reader of the waiting-state file (plan lines 106, 115). Spec line 85 lists "state files" as unreadable input that must give `unknown`. So a connected, matched terminal plus a corrupt state file produces: record written, then `unknown`. No acceptance check combines these (Task 4's test at plan line 86 lists terminal list, tab-records directory and record, not the state file; Task 6's test at line 115 covers only a missing state directory).
- It is short, each finding names one input and one broken rule, and its per-finding confidence (0.88, 0.90) was rated higher by the blind calibrator than most of variant-1's findings.
- It correctly declined to claim that Orca has no create-disabled option (it says no capture exists), which is more disciplined than guessing.

What variant-2 gets right is therefore: the highest-harm path (F1), one genuine unpinned order (F3), and a quiet standard of evidence.

## Strengths claimed (variant-1)

1. Same two blocking findings, independently, with the same exact spec citations. V1-F1 (plan lines 194, 201 versus source.md:347) and V1-F2 (plan lines 196, 203 versus source.md:349). V1-F1 adds something variant-2's F2 does not: the plan's own first sentence says `install_net` should "report the existing job's `reuseSession` value" (plan line 194), yet the `exists` reply stays `{"status": "exists", "enabled": ...}` (plan line 201; net.py:88 returns only status and enabled). The plan promises a report it never delivers on the exact path it cares about.
2. A real task-graph defect. Task 9 declares `Depends on: Task 7` (plan line 150) but its acceptance says `--help` lists `record` and `clear` (plan line 155), which Task 8 adds. Task 10 declares `Depends on: Task 7, Task 9` (plan line 163) but its acceptance at line 174 expects all five commands including `record` and `clear`. A task order built from the `Depends on` lines can run Task 9 or 10 without Task 8. Variant-2 did not look at dependencies. (V1 was wrong that Task 16 inherits the hole; see Concessions.)
3. A missing fallback that the plan itself shows is needed. Task 12 says "if no verb exists, stop at the `needs-migration` report ... do not invent a verb" (plan line 194). Task 11 has no such stop clause: it says "read `orca automations create --help` once to find it ... use exactly that; do not invent one" (plan line 180), yet its acceptance (line 186) requires the disabled option to exist. If it does not exist, Task 11 cannot be finished and Task 12's "a disabled job stays disabled" cannot be met. V1-F4 is correct; variant-2 explicitly did not go there.
4. A real exit-code conflict. Task 1's acceptance (plan line 38) says an unreadable state directory raises the typed error that maps to `unknown`; Task 7 (plan line 123) says "a state directory that cannot be written exits 3 with no answer", and its test asserts exit 3 (line 128). A directory with no permissions is both, and the plan says which wins nowhere. Task 6 also never says what happens when the waiting-state write fails. This overlaps with variant-2's F3 theme (state-file failures in the alert step) and shows variant-1 was looking at the same seam from the exit-code side.
5. Repo-grounded evidence. Variant-1 opened net.py, state.py, the test files and the harness, and lists what held and what it did not read (the card's "Not Read, so [INFERRED]" paragraph). The blind calibrator confirmed all plan citations in the card held. Variant-2's own notes (line 34) say it read only the brief, plan, spec and matrix and ran nothing.
6. Calibrated severity: two blocking, four non-blocking MAJOR, five MINOR, in one consistent label set. The findings block and the prose agree. Variant-2's table and block disagree (see Weaknesses 1).
7. Test-mechanics findings that save implementer time: F8 (Task 5 "the function writes no file" versus Task 4 writing the first-seen record; plan lines 100 and 73), F10 (Task 14 "compare with a run on the branch point" with no method; plan line 229), F11 (fake-Orca test for `bind_run` and `discover_project_run` needs a stated monkeypatch). All low stakes, all true to the plan text I read.
8. Gate-rule check was done and disclosed (no checkbox or numbered task lines, REQ ids only on `Covers:` lines). I read the plan and it holds; variant-2 reached the same conclusion.

## Weaknesses identified in variant-2

1. Severity is inconsistent inside the card. The table says F1 HIGH, F2 MEDIUM, F3 HIGH, F4 MEDIUM; the findings block says CRITICAL, MAJOR, MAJOR, MAJOR (variant-2 lines 18-23 versus 44-47). A reader cannot tell what the reviewer meant. Also, CRITICAL for F1 is above the spec's own label: source.md:349 calls the same repair "F4 (Medium)".
2. F3's "blocking" label is overstated. The plan follows spec repair F5 almost word for word (source.md:350: the answer function is write-free except the first-seen record, and the waiting state is written "by a separate step after the answer is computed"). The tension is between spec line 85 and spec repair F5, so the plan did not depart from the spec, and the first-seen write is a correct write (a connected, matched, identity-passing terminal) that fails closed (nothing launches). It deserves a MAJOR "pin this order" finding, not a blocker.
3. Narrow coverage. Four findings across a 16-task plan. It found none of the dependency, fallback, exit-code, test-mechanics or Task 14 problems, and it did not check any repo citation (its Notes line 34 lists only the brief, plan, spec and matrix).
4. F4 audits the orchestrator's coverage matrix rather than the plan, and contradicts itself: it says four rows are missing, then says "the latter two are covered by the plan" (variant-2 line 23). I searched the matrix for `reuseSession`, `catalogue` and `routing` and found no matches, so its observation about the matrix is accurate, but it is not a plan defect and it is rated MAJOR in the block.
5. Identity mismatch. Variant-2 reports itself as GPT-5.5 against a claude-haiku-5-5 pin (variant-2 header, lines 7 and 49). That is a reliability flag on the whole card and weakens the "heterogeneous reviewer" assumption behind the review.
6. The "48 spec units, 44 fully adherent" summary (variant-2 line 31) is a precise-looking number with no per-unit evidence in the card, and it was produced without reading repo code or running anything. [UNVERIFIED how it was counted.]
7. Its F2 repeats V1-F1 but is less complete: it never notes that the plan's first sentence promises a `reuseSession` report that the unchanged `exists` dict cannot carry.

## Concessions (weaknesses in variant-1)

1. F3's mechanism is wrong. I read `shape_ok` (tests/engine/callsites.py:183-202): only an unknown word (`None`) matches any placeholder (:192-193). A literal word is fully matched against the placeholder's pattern (:196-197). The harness helper stands in the literal text `<arg>` (tests/asks/test_sentinel_pins.py:94-100). So a removal pattern whose id rule rejects `<arg>` would not admit the harness argv, and test_callsite_inventory.py:498-502 would still pass. The plan (line 196) also already says "use a different argv shape or update that test's expectation, whichever the test's own text allows". What is still true: ASK_CONTROL's existing placeholder pattern is loose (`[^-].*` at policy.py:31 admits `<arg>`), so a careless copy of that pattern for the removal template would trip the test. That is a risk note, not "cannot be done as written". The calibrator's 0.30 is fair. F3 also cited harness.py:618 as showing `--json`; [UNVERIFIED by me], but the calibrator says it does not.
2. F5's claim that Task 16 inherits the dependency hole is wrong: plan line 250 gives Task 16 `Depends on: Task 7, Task 8, Task 10, Task 15`. Only Task 9 and Task 10 have the hole (lines 150, 163).
3. F6 cites plan line 32 for "unreadable state directory"; line 32 says "marker directory", and the state-directory wording is at line 38. The finding still stands on lines 38 and 123.
4. F7 is rated MAJOR but neither `wait` nor `unknown` launches anything, so MINOR is fairer. Task 3's acceptance (plan line 66) already flags a handle-less terminal, and Task 4's acceptance (line 84) gives `unknown` for a connected terminal with no tab record when no record exists. The gap is narrower than F7 says.
5. F9 is weak: Task 16 does not explicitly demand the script or lock paths be quoted, so the "contradiction" is thin. Calibrated 0.40.
6. Variant-1 missed three things. (a) The job comes back switched on after a failed recreate (variant-2 F1; I verified the path in net.py:87-89 and plan line 196). (b) The write-before-read order (variant-2 F3). (c) Per the calibrator, that Task 10 says every Orca call goes through its own policy while it reuses `bind_run` and `discover_project_run`, which run under other policies [UNVERIFIED by me]. Also the card's "No gate-rule violation found" is not backed by a check of spec repair F8; I saw that Tasks 2, 9 and 14 have no `Covers:` line, though whether that breaks F8 ("none left on a task that does not touch it") is [UNVERIFIED].
7. Three files were not Read (test_cli_registration.py, the catalogue line, and a few ccsession/ledger lines) and the card says so; those items are INFERRED.
8. The card header says plan line numbers are "the brief's hunk lines minus 36". That is confusing, but I checked lines 32, 38, 150, 155, 163, 174, 180, 194, 196, 201, 203, 229, 250 against the plan file and they match.

## Shared assumptions

- A-001: ACCEPT, with one qualification on severity. Source.md:344 introduces the F1-F10 repairs as items "each settled inside the task it names", so a plan line that contradicts one is a defect. But the spec's own labels differ by item: F2 is "(blocking)", F4 is "(Medium)". So the F2 contradiction is a blocker by the spec's own word, while the F4 contradiction is a Medium that both cards promoted. I accept that the plan must settle each repair; I do not accept that every departure is blocking.
- A-002: ACCEPT. The cited plan lines match the file I read (Task 12 text at 194, 196, 201, 203; Task 9 at 150, 155; Task 1 at 32, 38; Task 7 at 123, 128). The "minus 36" note in variant-1's header explains how the brief numbered hunks, not a numbering error in the citations.
- A-003: QUALIFY. The claim that "create before remove" needs a verify or rename step is plausible but unchecked: neither card verified whether Orca allows two jobs with one name, and net.py:73-74 `find_net` returns the first row with the name, so two same-name jobs would confuse the installer (an inference from that code, not an Orca fact). It does not matter for the defect, though, because source.md:349 gives three acceptable settlements ("create or verify the new job before the old one is removed, or stop with the old job intact"), and Task 12 already uses a stop-and-report pattern for the no-verb case (plan line 194). The plan chose the one option the spec forbids when two safe ones were open. Variant-1's F2 quotes the full spec sentence; variant-2 F1 does not claim create-first is impossible either.

## Per-point positions

| Point | Superior variant | Confidence | Note |
|---|---|---|---|
| S-001 | Tie | 0.50 | Prose plus block versus table plus block; both readable |
| S-002 | Variant-1 | 0.70 | Explicit read and not-read lists let a reader judge the evidence |
| S-003 | Variant-1 | 0.85 | One label set; variant-2's table and block disagree |
| C-001 | Variant-2 | 0.65 | The enabled-flip add-on is real and verified; V2's CRITICAL label is above spec's Medium |
| C-002 | Variant-1 | 0.55 | Both correct; V1 adds the "report the reuseSession value" gap |
| C-003 | Variant-1 | 0.50 | Raising it was right (loose pattern at policy.py:31 is a real trap), but the mechanism claim is wrong |
| C-004 | Variant-1 | 0.75 | Plan line 180 has no stop clause, unlike plan line 194 |
| C-005 | Variant-1 | 0.80 | Verified at plan lines 150, 155, 163, 174 |
| C-006 | Variant-1 | 0.60 | Lines 38 and 123 conflict; Task 6 silent on write failure |
| C-007 | Variant-1 | 0.50 | Real but narrower than MAJOR; V2 skipped it |
| C-008 | Tie | 0.50 | V1 MINOR, V2 read it as scoped; same outcome |
| C-009 | Variant-1 | 0.40 | Weak finding; V2 correctly stayed out |
| C-010 | Variant-1 | 0.55 | Real gap in method, low stakes |
| C-011 | Variant-1 | 0.65 | Real; the bigger Task 10 policy issue was missed by both |
| C-012 | Variant-2 | 0.65 | Real unpinned order; blocking is overstated (plan follows spec repair F5) |
| C-013 | Variant-2 | 0.55 | Matrix has no such rows (I searched), but it is an artifact gap, not a plan defect |
| C-014 | Variant-1 | 0.65 | Evidence-based scope disclosure; V2's 44 of 48 is unverifiable |
| C-015 | Tie | 0.50 | Both say no violation; neither checked spec repair F8 |
| X-001 | Split: variant-2 on existence, variant-1 on blocking | 0.60 | Gap is real (plan lines 73, 115 versus spec line 85); the plan follows spec repair F5, so not a plan-vs-spec contradiction |
| X-002 | Variant-2 | 0.90 | callsites.py:190-197 only lets `None` match any placeholder |
| X-003 | Variant-2 | 0.90 | Plan line 250 lists Task 8; the hole is Task 9 and Task 10 only |
| X-004 | Variant-1 | 0.90 | V2's table and block disagree |
| X-005 | Variant-1 | 0.70 | V2's identity mismatch undermines its pin; V1 is consistent |
