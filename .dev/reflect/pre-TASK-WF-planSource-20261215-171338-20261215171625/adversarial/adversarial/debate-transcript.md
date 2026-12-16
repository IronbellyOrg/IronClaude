# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 96%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (variant-1 advocate and variant-2 advocate, both sonnet class)

## Round 1: Advocate Statements

### Variant 1 Advocate

# Round 1 advocate statement for variant-1 (reviewer 1, analyzer persona)

Verification note: I re-read the plan (TASK-WF-planSource-20261215-171338.md, lines 20-260), the spec (source.md:60-99, :335-358), net.py:25-114, tests/engine/callsites.py:175-203, tests/engine/test_callsite_inventory.py:480-502, tests/asks/test_sentinel_pins.py (harness argv helper), tests/engine/test_allowlist_asks.py:123, and the reviewer-1 calibration notes. Anything I did not open myself is marked [UNVERIFIED].

#### Position summary

Variant-1 is the broader and better-grounded card: it finds the same two serious contradictions as variant-2 (Task 12 versus spec repairs F2 and F4) and adds seven real plan defects that variant-2 never looked at (a missing task dependency, a missing fallback in Task 11, an exit-code conflict, and others). Variant-2 is sharper on three things (the job being recreated switched on after a failed recreate, the write-before-read order, and the harness shape check), and I concede those.

#### Steelman of variant-2

The strongest version of variant-2's case: a review's job is to stop the plan from doing damage, and variant-2 spends all its effort on the three places where the plan can do damage or break a stated order, each with a concrete input.

- F1 is the best finding in either card. Variant-2 does not just say "remove then create can lose the job". It follows the failure forward: the plan says the next `install-net` run "defines the job again" (plan line 196). That run goes through `create_args(workspace)` at net.py:89, which after Task 11 defaults to enabled. So a job that was switched off before the migration comes back switched on. I checked this: net.py:87-89 only skips creation when a job exists, and spec line 183 says "the migration never switches a job on". That is a data-safety break that variant-1 missed (its own calibrator says so).
- F3 is a real ordering gap. Task 4 writes the first-seen record (plan line 73). Task 6's alert step is the only reader of the waiting-state file (plan lines 106, 115). Spec line 85 lists "state files" as unreadable input that must give `unknown`. So a connected, matched terminal plus a corrupt state file produces: record written, then `unknown`. No acceptance check combines these (Task 4's test at plan line 86 lists terminal list, tab-records directory and record, not the state file; Task 6's test at line 115 covers only a missing state directory).
- It is short, each finding names one input and one broken rule, and its per-finding confidence (0.88, 0.90) was rated higher by the blind calibrator than most of variant-1's findings.
- It correctly declined to claim that Orca has no create-disabled option (it says no capture exists), which is more disciplined than guessing.

What variant-2 gets right is therefore: the highest-harm path (F1), one genuine unpinned order (F3), and a quiet standard of evidence.

#### Strengths claimed (variant-1)

1. Same two blocking findings, independently, with the same exact spec citations. V1-F1 (plan lines 194, 201 versus source.md:347) and V1-F2 (plan lines 196, 203 versus source.md:349). V1-F1 adds something variant-2's F2 does not: the plan's own first sentence says `install_net` should "report the existing job's `reuseSession` value" (plan line 194), yet the `exists` reply stays `{"status": "exists", "enabled": ...}` (plan line 201; net.py:88 returns only status and enabled). The plan promises a report it never delivers on the exact path it cares about.
2. A real task-graph defect. Task 9 declares `Depends on: Task 7` (plan line 150) but its acceptance says `--help` lists `record` and `clear` (plan line 155), which Task 8 adds. Task 10 declares `Depends on: Task 7, Task 9` (plan line 163) but its acceptance at line 174 expects all five commands including `record` and `clear`. A task order built from the `Depends on` lines can run Task 9 or 10 without Task 8. Variant-2 did not look at dependencies. (V1 was wrong that Task 16 inherits the hole; see Concessions.)
3. A missing fallback that the plan itself shows is needed. Task 12 says "if no verb exists, stop at the `needs-migration` report ... do not invent a verb" (plan line 194). Task 11 has no such stop clause: it says "read `orca automations create --help` once to find it ... use exactly that; do not invent one" (plan line 180), yet its acceptance (line 186) requires the disabled option to exist. If it does not exist, Task 11 cannot be finished and Task 12's "a disabled job stays disabled" cannot be met. V1-F4 is correct; variant-2 explicitly did not go there.
4. A real exit-code conflict. Task 1's acceptance (plan line 38) says an unreadable state directory raises the typed error that maps to `unknown`; Task 7 (plan line 123) says "a state directory that cannot be written exits 3 with no answer", and its test asserts exit 3 (line 128). A directory with no permissions is both, and the plan says which wins nowhere. Task 6 also never says what happens when the waiting-state write fails. This overlaps with variant-2's F3 theme (state-file failures in the alert step) and shows variant-1 was looking at the same seam from the exit-code side.
5. Repo-grounded evidence. Variant-1 opened net.py, state.py, the test files and the harness, and lists what held and what it did not read (the card's "Not Read, so [INFERRED]" paragraph). The blind calibrator confirmed all plan citations in the card held. Variant-2's own notes (line 34) say it read only the brief, plan, spec and matrix and ran nothing.
6. Calibrated severity: two blocking, four non-blocking MAJOR, five MINOR, in one consistent label set. The findings block and the prose agree. Variant-2's table and block disagree (see Weaknesses 1).
7. Test-mechanics findings that save implementer time: F8 (Task 5 "the function writes no file" versus Task 4 writing the first-seen record; plan lines 100 and 73), F10 (Task 14 "compare with a run on the branch point" with no method; plan line 229), F11 (fake-Orca test for `bind_run` and `discover_project_run` needs a stated monkeypatch). All low stakes, all true to the plan text I read.
8. Gate-rule check was done and disclosed (no checkbox or numbered task lines, REQ ids only on `Covers:` lines). I read the plan and it holds; variant-2 reached the same conclusion.

#### Weaknesses identified in variant-2

1. Severity is inconsistent inside the card. The table says F1 HIGH, F2 MEDIUM, F3 HIGH, F4 MEDIUM; the findings block says CRITICAL, MAJOR, MAJOR, MAJOR (variant-2 lines 18-23 versus 44-47). A reader cannot tell what the reviewer meant. Also, CRITICAL for F1 is above the spec's own label: source.md:349 calls the same repair "F4 (Medium)".
2. F3's "blocking" label is overstated. The plan follows spec repair F5 almost word for word (source.md:350: the answer function is write-free except the first-seen record, and the waiting state is written "by a separate step after the answer is computed"). The tension is between spec line 85 and spec repair F5, so the plan did not depart from the spec, and the first-seen write is a correct write (a connected, matched, identity-passing terminal) that fails closed (nothing launches). It deserves a MAJOR "pin this order" finding, not a blocker.
3. Narrow coverage. Four findings across a 16-task plan. It found none of the dependency, fallback, exit-code, test-mechanics or Task 14 problems, and it did not check any repo citation (its Notes line 34 lists only the brief, plan, spec and matrix).
4. F4 audits the orchestrator's coverage matrix rather than the plan, and contradicts itself: it says four rows are missing, then says "the latter two are covered by the plan" (variant-2 line 23). I searched the matrix for `reuseSession`, `catalogue` and `routing` and found no matches, so its observation about the matrix is accurate, but it is not a plan defect and it is rated MAJOR in the block.
5. Identity mismatch. Variant-2 reports itself as GPT-5.5 against a claude-haiku-5-5 pin (variant-2 header, lines 7 and 49). That is a reliability flag on the whole card and weakens the "heterogeneous reviewer" assumption behind the review.
6. The "48 spec units, 44 fully adherent" summary (variant-2 line 31) is a precise-looking number with no per-unit evidence in the card, and it was produced without reading repo code or running anything. [UNVERIFIED how it was counted.]
7. Its F2 repeats V1-F1 but is less complete: it never notes that the plan's first sentence promises a `reuseSession` report that the unchanged `exists` dict cannot carry.

#### Concessions (weaknesses in variant-1)

1. F3's mechanism is wrong. I read `shape_ok` (tests/engine/callsites.py:183-202): only an unknown word (`None`) matches any placeholder (:192-193). A literal word is fully matched against the placeholder's pattern (:196-197). The harness helper stands in the literal text `<arg>` (tests/asks/test_sentinel_pins.py:94-100). So a removal pattern whose id rule rejects `<arg>` would not admit the harness argv, and test_callsite_inventory.py:498-502 would still pass. The plan (line 196) also already says "use a different argv shape or update that test's expectation, whichever the test's own text allows". What is still true: ASK_CONTROL's existing placeholder pattern is loose (`[^-].*` at policy.py:31 admits `<arg>`), so a careless copy of that pattern for the removal template would trip the test. That is a risk note, not "cannot be done as written". The calibrator's 0.30 is fair. F3 also cited harness.py:618 as showing `--json`; [UNVERIFIED by me], but the calibrator says it does not.
2. F5's claim that Task 16 inherits the dependency hole is wrong: plan line 250 gives Task 16 `Depends on: Task 7, Task 8, Task 10, Task 15`. Only Task 9 and Task 10 have the hole (lines 150, 163).
3. F6 cites plan line 32 for "unreadable state directory"; line 32 says "marker directory", and the state-directory wording is at line 38. The finding still stands on lines 38 and 123.
4. F7 is rated MAJOR but neither `wait` nor `unknown` launches anything, so MINOR is fairer. Task 3's acceptance (plan line 66) already flags a handle-less terminal, and Task 4's acceptance (line 84) gives `unknown` for a connected terminal with no tab record when no record exists. The gap is narrower than F7 says.
5. F9 is weak: Task 16 does not explicitly demand the script or lock paths be quoted, so the "contradiction" is thin. Calibrated 0.40.
6. Variant-1 missed three things. (a) The job comes back switched on after a failed recreate (variant-2 F1; I verified the path in net.py:87-89 and plan line 196). (b) The write-before-read order (variant-2 F3). (c) Per the calibrator, that Task 10 says every Orca call goes through its own policy while it reuses `bind_run` and `discover_project_run`, which run under other policies [UNVERIFIED by me]. Also the card's "No gate-rule violation found" is not backed by a check of spec repair F8; I saw that Tasks 2, 9 and 14 have no `Covers:` line, though whether that breaks F8 ("none left on a task that does not touch it") is [UNVERIFIED].
7. Three files were not Read (test_cli_registration.py, the catalogue line, and a few ccsession/ledger lines) and the card says so; those items are INFERRED.
8. The card header says plan line numbers are "the brief's hunk lines minus 36". That is confusing, but I checked lines 32, 38, 150, 155, 163, 174, 180, 194, 196, 201, 203, 229, 250 against the plan file and they match.

#### Shared assumptions

- A-001: ACCEPT, with one qualification on severity. Source.md:344 introduces the F1-F10 repairs as items "each settled inside the task it names", so a plan line that contradicts one is a defect. But the spec's own labels differ by item: F2 is "(blocking)", F4 is "(Medium)". So the F2 contradiction is a blocker by the spec's own word, while the F4 contradiction is a Medium that both cards promoted. I accept that the plan must settle each repair; I do not accept that every departure is blocking.
- A-002: ACCEPT. The cited plan lines match the file I read (Task 12 text at 194, 196, 201, 203; Task 9 at 150, 155; Task 1 at 32, 38; Task 7 at 123, 128). The "minus 36" note in variant-1's header explains how the brief numbered hunks, not a numbering error in the citations.
- A-003: QUALIFY. The claim that "create before remove" needs a verify or rename step is plausible but unchecked: neither card verified whether Orca allows two jobs with one name, and net.py:73-74 `find_net` returns the first row with the name, so two same-name jobs would confuse the installer (an inference from that code, not an Orca fact). It does not matter for the defect, though, because source.md:349 gives three acceptable settlements ("create or verify the new job before the old one is removed, or stop with the old job intact"), and Task 12 already uses a stop-and-report pattern for the no-verb case (plan line 194). The plan chose the one option the spec forbids when two safe ones were open. Variant-1's F2 quotes the full spec sentence; variant-2 F1 does not claim create-first is impossible either.

#### Per-point positions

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

### Variant 2 Advocate

# Round 1 advocate statement: variant-2 (reviewer 2, qa persona)

Plan under review: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md
Spec: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md

Line numbers below were read from the live files in this session. Anything I did not read is marked [UNVERIFIED].

#### Position summary

Variant-2 is a short, high-precision card. Its two strongest findings (F1 job loss on failed recreate, F2 missing `reuseSession` rule) are the same two blockers variant-1 found, and F1 adds a harm variant-1 missed: a failed recovery recreates the job switched on. Variant-1 is broader and better organised, and I concede it wins on breadth, but two of its findings rest on misreadings (the `shape_ok` claim and the Task 16 dependency claim), and its extra length is mostly minor or non-blocking.

#### Steelman of variant-1

The strongest version of variant-1: it reads more of the real code than variant-2 does (net.py, the sentinel pins, the callsite inventory, the harness, the worker contract, install_commands) and it says so, including a list of what it did NOT read. That honesty lets a reader weigh each finding. It finds the same two plan-versus-spec blockers as variant-2 (F1 and F2 there, source.md:347 and :349) and states them cleanly with the right citations. It adds more:

- On the missing-key rule it spots a second fault inside Task 12: the first sentence says `install_net` should "report the existing job's `reuseSession` value" (plan line 194) but the same paragraph keeps the `exists` dict unchanged (`{"status": "exists", "enabled": ...}`), so the value is never reported. Spec line 347 says the whole-dict assertions "must be updated for the new key". Variant-2 only notes the opposite default.
- F4 is real: Task 11 (plan line 180) says "read `orca automations create --help` once ... use exactly that; do not invent one" and gives no outcome if no create-disabled option exists, while its acceptance (line 186) requires one. Task 12 has a stop clause for a missing removal verb; Task 11 has no equivalent.
- F5 is real: Task 9 declares only `Depends on: Task 7` (line 150) but its acceptance (line 155) expects `record` and `clear` in `--help`, which Task 8 adds. Task 10 (line 163, `Depends on: Task 7, Task 9`) has the same hole for its "all five commands" check (line 174).
- F6 and F7 point at genuine seams: an unreadable state directory maps to `unknown` with exit 0 (Task 1, line 32) while an unwritable one exits 3 (Task 7, line 123), and a mode-000 directory is both; and the spec's missing-handle fallback to `unknown` (source.md:72) is flagged in Tasks 2 and 3 but not pinned in Task 4's tests.
- It labels non-blocking items as non-blocking and keeps a consistent single severity vocabulary, which makes the card easy to act on. Its blind calibration (C = 0.73) is slightly above variant-2's (0.70).

All of that is a fair reason to prefer variant-1 on coverage and form. I accept it.

#### Strengths claimed

1. F1 is the sharper statement of the safety defect, and it carries a second harm that variant-1 does not mention. Evidence: Task 12 says "the command reports `failed` with the exact create argv ... and the next `install-net` run defines the job again" (plan line 196). I read `src/superclaude/cli/asks/net.py:83-99`: `install_net` treats an absent job as new and calls `create_args(workspace)` with no `enabled` argument (line 89). Task 11 (plan line 180) keeps the default of `create_args` as enabled, with `"--enabled"` at net.py:52. So after a failed recreate of a job that was disabled, the ordinary next `install-net` run creates it ENABLED. Spec line 183 says "the migration never switches a job on". The calibrator confirms this holds (reviewer-2-calibration.md: "F1 holds ... `create_args(workspace)` whose default is enabled"). One mitigation I should state: `install-net` creation is itself gated on the owner's go in chat, so the re-enable is not silent. It is still a spec breach.

2. F2 is correct and cites the exact opposite rules. Plan line 194: "A listed row without the key is not treated as false: unknown is not false, it returns `exists`", and acceptance line 201 pins `exists` for a row with no key. Spec line 347: "a missing `reuseSession` counts as not reused". These cannot both hold. Calibrated at 0.90, the highest of either card.

3. F3 finds a real ordering gap that variant-1 did not see. Task 4 (plan line 73) fixes the order "unreadable input gives `unknown` first and writes nothing", and the spec lists unreadable "state files" as `unknown` (source.md:85). But the answer step never reads the state file (Task 6 acceptance, line 115: "the alert step is the only reader and writer of the state file"), and Task 7 runs "the answer, then the alert step" (line 123). So one matched, identity-passing terminal plus no record plus a corrupt state file writes the first-seen record, then the alert step finds the corrupt file. No planned test combines these. Variant-1's F6 touches the same state-directory seam but only looks at exit codes, not at the write that has already happened.

4. F4 about the coverage matrix is verified. I searched `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/artifacts/coverage-matrix.json` for `missing`, `lose the job`, `intact`, `catalogue` and `five commands`: no matches. It does have rows for "needs-migration" (line 308) and "the migration never switches a job on" (line 319), which is why the two plan contradictions at spec lines 347 and 349 slipped through as "covered". Explaining why the contradictions hid is useful to the person who must fix the process, even though it is not a plan defect.

5. Restraint. Variant-2 does not raise two variant-1 findings that look like false or weak positives (see Weaknesses 1 and 3 below). A card with 4 findings that has 2 clean blockers and 1 real edge case has a better signal-to-noise ratio than a card where the calibrator scored 4 of 11 findings at or below 0.50.

6. The Notes section states reasoned non-findings, not just silence: the no-Coder-edit rule "is carried by the plan constraints", the spec allows dropping the simulated scheduled-run test, and the Task 4 versus Task 5 "writes no file" assertion "can reasonably be read as applying to that task's branch". That last one is the same issue variant-1 raises as F8 (MINOR); variant-2 resolved it in the note and I think that is the better call (Task 5 line 92 opens with the no-terminal case and its assertion at line 100 sits under that case).

#### Weaknesses identified in variant-1

1. F3 misdescribes `shape_ok`, and the unpassable-check conclusion does not follow. Variant-1 says "`shape_ok` treats any placeholder word as matching". I read `tests/engine/callsites.py:183-202`: a `None` word matches any placeholder, but a literal word is run through `re.fullmatch(pattern, got, re.DOTALL)` against that placeholder's own pattern (lines 191-197). The harness words are not `None`: `harness_orca_argvs` in `tests/asks/test_sentinel_pins.py:94-99` turns every non-literal word into the literal string `"<arg>"`. So a removal template whose id placeholder has a strict pattern (one that does not accept `<arg>`) is not admitted for the harness argv and the test at `tests/engine/test_callsite_inventory.py:498-502` stays green. Whether such a pattern fits real automation ids is [UNVERIFIED] (I did not find the id format). Plan line 196 also offers an exit: "use a different argv shape or update that test's expectation, whichever the test's own text allows". Calling this "cannot be done as written" overstates it. The calibrator scored it 0.30.

2. F5 says Task 16 inherits the missing Task 8 dependency. I read plan line 250: Task 16 says `Depends on: Task 7, Task 8, Task 10, Task 15`. Task 8 is listed. The hole exists for Task 9 and Task 10, but not Task 16. Also the tasks are numbered in order, so an executor walking them runs Task 8 before Task 9 anyway; the practical impact is low. The diff analysis rates it "High" (U-003); I would say Low to Medium.

3. F9 (Task 16 bans absolute paths other than the verb install path while requiring quoted script and lock paths) looks like a false positive. The paths the plan requires the document to quote are written as `${HOME}/.aidev/coordinator-ensure.lock` and `~/.claude/projects`, which are not absolute paths. Calibrator 0.40. [Partly UNVERIFIED: I did not read how the acceptance test would detect "absolute path".]

4. F6 is real in a narrow case (mode-000 directory) but its rule is stated as a MAJOR conflict between "unreadable" and "unwritable". Those are different operations on different code paths (store readers versus the commands layer). The sharper defect on that seam is the write-before-read order that variant-2's F3 names, which variant-1 missed.

5. Variant-1 misses the re-enable harm in F2/F1 (its F2 stops at "accepts a lost job"). It does connect disabled jobs to the create option (its F4), but never says that the recovery path `install_net` -> `create_args(workspace)` defaults to enabled. That is the more serious consequence of the lost job.

6. Eleven findings, six of them MAJOR with non-blocking flags, dilutes the two real blockers in the findings block. An orchestrator that auto-fixes "blockers and mediums" (owner rule in MEMORY: surgical remediation) will spend effort on F3 (shape_ok), F9 and F10 that a calibrator rated at or below 0.50.

#### Concessions

1. Severity labels disagree inside variant-2 (X-004): the table says F1 HIGH, F2 MEDIUM, F3 HIGH, F4 MEDIUM; the findings block says CRITICAL, MAJOR, MAJOR, MAJOR. F2 is "MEDIUM" yet marked blocking. This is a real clarity defect (calibrator: classification clarity 0.60).
2. F3 is overstated as blocking. The calibrator's point holds: the record is written from a matched, identity-passing terminal and would be the correct record anyway, and source.md:350 (F5) itself requires the waiting state to be written in a separate step after the answer. So the spec tension is spec-internal, and the plan resolved it without a stated rule. It deserves a non-blocking MAJOR or Medium, not HIGH. Calibrated 0.45.
3. F4 is a finding about the review artifact, not a plan departure, yet it is tagged "Drift", and the findings block gives the matrix the role `plan`. It also says "the latter two are covered by the plan, the former two are contradicted", which is a statement about plan content mixed into a matrix finding.
4. Coverage is thin. Variant-2 missed: the Task 9/10 dependency hole; the Task 11 missing-option gap; the handle-less terminal pin (spec 72); the exit-code seam on the state directory; the fake-Orca mechanics in Task 10; the second unmapped row INF-031; spec line 222 naming line 5 of the G11 file while the plan names only line 13; and spec line 348 including the contract text in the `--fresh-session` check while plan line 187 limits it to `net.py` and tests (all three from the calibrator notes, reviewer-2-calibration.md).
5. No fix guidance (calibrator: actionability 0.50). In particular no remedy for F3.
6. Self-reported identity "GPT-5.5" against the pinned claude-haiku-5-5 (X-005). The calibrator says it did not affect scores, but it is a provenance question the orchestrator already flagged.
7. Variant-2 does not list what it read, so a reader cannot tell which of its "checked all 16 task bodies" claims are backed by file reads. Variant-1's evidence list is better.

#### Shared assumptions

- A-001: ACCEPT. `source.md:344` heads the section "Plan review findings to settle (advisory review of the earlier plan version; each is settled inside the task it names)". "Settled inside the task it names" makes F1 to F10 requirements on the plan, not advice. F2 (line 347) and F4 (line 349) are written as rules ("must be handled by a stated rule", "must not lose the job"). One qualification worth noting: line 349 is labelled Medium and line 347 blocking by the earlier reviewer, but both cards correctly treat a plan that does the opposite as a blocking departure.
- A-002: ACCEPT. I read the live plan file: line 194 begins the Task 12 migration paragraph, 196 the policy-pin paragraph and the non-atomic sentence, 201 the `exists` acceptance, 203 the failed-create acceptance; line 73 is Task 4's write sentence; 106, 115, 123 are Task 6 and Task 7 as cited. Variant-2's citations match the file as is. Variant-1's header says its numbers are the brief's hunk lines minus 36 and they land on the same lines.
- A-003: QUALIFY. The diff analysis says neither card checked whether Orca allows two jobs with the same name. It is true that neither checked, and I did not check either, so whether duplicates are allowed is [UNVERIFIED]. But "create before remove is not available" is too strong. Spec line 349 gives two options ("create or verify the new job before the old one is removed, or stop with the old job intact"). The harness shows the job name is a parameter of the create argv (`tests/paid/harness.py:572-573` replaces the value after `--name`), and plan line 194 itself allows that an edit verb may exist ("the verb that removes or edits"). So a different-name create, an in-place edit, or a preflight check that stops before removal are all candidate designs. The plan's design (remove, then create) is a choice, not a forced path. Even if create-before-remove were impossible, the spec's "stop with the old job intact" bound means the plan must at least gate the removal on something it can verify first.

#### Per-point positions

| Point | Superior variant | Confidence | Reason |
|---|---|---|---|
| S-001 (form) | variant-2 (slight) | 0.40 | Table with an evidence column is faster to scan; prose is also readable. Low stakes. |
| S-002 (scope disclosure) | variant-1 | 0.75 | Lists what was read and what was not; variant-2 gives a unit count with no file list. |
| S-003 (severity labels) | variant-1 | 0.85 | One label set. Variant-2 has two that disagree. |
| C-001 (job lost on failed create) | variant-2 | 0.70 | Same blocker plus the recreate-enabled harm, with net.py:83-99 evidence. |
| C-002 (missing `reuseSession` key) | variant-1 | 0.60 | Also catches that the `exists` dict never carries the value and the spec's whole-dict update. |
| C-003 (policy pin vs harness test) | variant-2 | 0.55 | Not raising it avoids a mis-stated finding; variant-1 found the seam but described `shape_ok` wrongly. |
| C-004 (no create-disabled option) | variant-1 | 0.75 | Real unpassable-acceptance gap at plan lines 180 and 186. |
| C-005 (Task 9 dependency) | variant-1 | 0.70 | Real, low impact since tasks run in numeric order. |
| C-006 (unreadable vs unwritable state dir) | variant-1 | 0.60 | Real in a narrow case. |
| C-007 (handle-less terminal) | variant-1 | 0.60 | Spec line 72 fallback is not pinned in Task 4's tests. |
| C-008 (Task 4 vs Task 5 write assertion) | variant-2 | 0.55 | Reasoned it away; assertion sits under the no-terminal case. |
| C-009 (Task 16 absolute-path ban) | variant-2 | 0.55 | Variant-1's finding looks like a false positive (`${HOME}` and `~` are not absolute). |
| C-010 (Task 14 baseline method) | variant-1 | 0.55 | Valid but minor. |
| C-011 (Task 10 fake-Orca mechanics) | variant-1 | 0.55 | Plausible; I did not read probes.py:482 or relay.py:244, so [UNVERIFIED]. |
| C-012 (write before corrupt state read) | variant-2 | 0.60 | Real ordering gap that variant-1 missed; blocking label overstated. |
| C-013 (coverage matrix) | variant-2 | 0.60 | Verified by search; low value to plan quality. |
| C-014 (review scope claims) | variant-1 | 0.70 | Evidence list makes claims checkable. |
| C-015 (gate rules) | tie | 0.50 | Both verified, no defect. |
| X-001 (write before corrupt state file) | variant-2 | 0.55 | Defect exists (plan lines 73, 115, 123; spec 85); variant-1 omission is closer on severity. |
| X-002 (`shape_ok` and placeholders) | variant-2 | 0.75 | `callsites.py:190-197` fullmatches literal words; harness words are the literal "<arg>" (`test_sentinel_pins.py:94-99`). |
| X-003 (Task 16 inherits the Task 9 hole) | variant-2 | 0.80 | Plan line 250 lists Task 8. Task 10 (line 163) does lack Task 8, so variant-1 is half right. |
| X-004 (severity labels inside variant-2) | variant-1 | 0.90 | Genuine defect of variant-2. |
| X-005 (reviewer identity) | variant-1 | 0.70 | Consistent self-report; variant-2 mismatch is a provenance flag only. |

## Round 2: Rebuttals

### Variant 1 Advocate

# Round 2 rebuttal, variant-1 advocate (reviewer 1, analyzer persona)

Verification note: in this round I re-read the plan (TASK-WF-planSource-20261215-171338.md, lines 28-261), source.md:66-101 and :340-358, net.py:40-114, policy.py:1-69, tests/engine/callsites.py:170-203, tests/engine/test_callsite_inventory.py:470-503, tests/asks/test_sentinel_pins.py:80-104, tests/paid/harness.py (the `automations remove` call at :618), src/superclaude/skills/sc-implement-protocol/SKILL.md:96-100, the grounding file artifacts/codegraph-grounding.md, and the coverage matrix. Items I did not open are marked [UNVERIFIED].

#### Response to criticisms

Criticisms raised against variant-1 in round1-advocate-2.md, one by one.

1. F3 misdescribes `shape_ok` (advocate-2 weakness 1). CONCEDED on the mechanism, and I now concede more than in Round 1. Verified: `shape_ok` lets only a `None` word stand in for any placeholder (callsites.py:192-193); a literal word is run through `re.fullmatch` against the placeholder's pattern (:196-197); the harness helper turns every non-literal call word into the literal `<arg>` and appends `--json` (test_sentinel_pins.py:94-100). So a removal template with a strict id pattern is not admitted and the test at test_callsite_inventory.py:498-502 stays green. Two further points I checked:
   - The plan already names the trap. Plan line 196 says "the harness removal argv must not become admitted by a policy the harness bypasses on purpose, so use a different argv shape or update that test's expectation". So F3 adds almost no information beyond what the plan states, and "cannot be done as written" is wrong. I withdraw the MAJOR label; the most it deserves is a MINOR note that the existing placeholder in policy.py:31 (`[^-].*`) would admit `<arg>` if copied.
   - My citation of harness.py:618 as showing `--json` was wrong. Line 618 is `self.orca.call("automations", "remove", self.net_id)`; the `--json` comes from the helper at test_sentinel_pins.py:100.
2. F5 claims Task 16 inherits the hole (advocate-2 weakness 2). CONCEDED. Plan line 250 lists Task 8. Only Tasks 9 and 10 have the gap. On practical impact I now agree with advocate-2 and go further: `/sc:implement` ignores dependency fields (SKILL.md:100) and walks `## Task N` headings in document order (SKILL.md:96), so Task 8 always runs before Task 9 in the executor the plan names. The defect is real text, but it is MINOR for this executor. I keep it as a finding (a `Depends on:` line that is wrong misleads anyone who schedules by it), not as MAJOR.
3. F9 looks like a false positive (advocate-2 weakness 3). CONCEDED. The paths the document must quote are `${HOME}/...` and `~/.claude/projects`, which are not absolute. Drop it.
4. F6 conflates two code paths (advocate-2 weakness 4). PARTLY CONCEDED. Reading the plan's own order closes most of the case I made: Task 4 says unreadable input gives `unknown` first and writes nothing (line 73), and Task 6 says an `unknown` answer neither sets nor clears the waiting state (line 106). So a mode-000 directory gives answer `unknown`, no alert-step write, exit 0; it is not "both". What survives is narrower: for a `wait` or `ambiguous` answer on a read-only directory, Task 6 never says whether the alert-step write failure changes the answer or only the exit code (Task 7 says exit 3 with no answer, line 123). That is the same seam as advocate-2's F3 (what the alert step does when the state file misbehaves), and advocate-2 framed it more concretely. I demote F6 to MINOR and credit F3 with the seam.
5. F7 over-rated (advocate-2 did not attack it, but I conceded MINOR in Round 1). Re-checked: Task 3 line 66 makes a handle-less terminal `unmatched` and "flagged"; Task 4 line 84 turns an unmatched terminal into `unknown` with no record. The remaining gap is with a record: the plan gives `wait` (`unmatched-terminals`, line 75) where source.md:72 says `unknown`. Neither answer launches anything. MINOR stands.
6. "Eleven findings dilute the two blockers" (advocate-2 weakness 6). REJECTED as a quality argument, ACCEPTED as a presentation risk. Every finding in the block carries its own `blocking` flag, and the two blockers are F1 and F2 at the top. A consumer that remediates "blockers and mediums" does read the severity field; but I accept that after this round only F1, F2, F4 and (as MINOR items) F5, F7, F8, F10, F11 deserve to survive, with F3, F6 demoted and F9 dropped. Pruning the card to that set is the right fix and I recommend it.
7. Missing the re-enable harm (advocate-2 weakness 5). CONCEDED, with my verification in Round 1 repeated and extended below.
8. Thin points I already conceded in Round 1 (F3 mechanism, F5 Task 16, F6 line cite, F7 severity, F9). No change.

#### Updated assessment

Variant-2, after reading its defense:

- F1 is the best single finding in either card. Verified again: plan line 196 and acceptance line 203 rely on "a following `install_net` call creates the job"; net.py:87-89 shows `install_net` calls `create_args(workspace)` with no `enabled` argument when the job is absent; plan line 180 keeps the default as `--enabled`; plan line 194 leaves the `install_net` signature unchanged. So a job disabled before the migration returns switched on, against source.md:183 ("the migration never switches a job on"). Mitigation: plan line 194 says the creating command waits for the owner's go in chat, so the re-enable is not silent. It still breaks a stated rule. Variant-2 is ahead of variant-1 on C-001. The CRITICAL label sits above the spec's own "(Medium)" at source.md:349, but the added harm justifies at least MAJOR blocking.
- F2 is as correct as my F1, and variant-1 is better only by the extra "reports `reuseSession` but the `exists` dict cannot carry it" point (plan line 194 versus net.py:88).
- F3 exists as a real unpinned order (plan lines 73, 106, 115, 123 against source.md:83 and :85, where "state files" means `standing-<repo>.state.json`, named at :83). It is not a contradiction with the spec, because source.md:350 (repair F5) requires the waiting state to be written by a separate step after the answer. The first-seen write is correct in itself (matched, identity-passing terminal) and fails closed: nothing launches, and the next run finds the record and answers `keep`. I rate it MAJOR non-blocking and I now think the card should have included it (I missed it).
- F4 (matrix) is accurate: I searched the coverage matrix for `reuseSession`, `catalogue`, `routing`, `intact`, `lose`; the only hit is "Nothing is closed." (matrix line 176), so no row exists for the migration repairs or the catalogue update. But it is a finding about a review artifact, labelled Drift, and its own text says two of the four items are covered by the plan, so it gives a remediation worker nothing to fix in the plan.
- Defects of the card itself stand: table and block disagree on severity (X-004), the self-reported identity is GPT-5.5 against a haiku pin (X-005), no fix guidance, no list of what was read.
- Net: variant-2 wins on harm analysis and the F3 seam; variant-1 wins on breadth, evidence disclosure and consistency. After my demotions, variant-1's surviving distinct findings are F4 (real), F5 (real, low impact), F7/F8/F10/F11 (low), plus F1/F2 shared. I still rate variant-1 as the better review overall, but by a smaller margin than in Round 1, and a merge should take variant-2's F1 harm text and F3.

#### New evidence (not presented in Round 1)

1. Task 11's missing fallback is confirmed by the plan's own grounding file: artifacts/codegraph-grounding.md line 44 lists "which option creates one disabled" as an "open lookup left to the implementer". Plan line 180 tells the implementer to read help and "not invent one", and acceptance line 186 requires the option, but no stop clause exists, unlike line 194 for the removal verb. Variant-2 did not read the grounding file. This also removes advocate-2's softer reading that "do not invent" implies "stop": the sibling task spells the stop out because it is needed.
2. Both cards missed a Task 10 policy contradiction, verified in code. Plan line 165 says every Orca call goes through a checked runner with Task 10's own `Policy`, and acceptance line 173 says the command issues only the argv listed in that policy. But `bind_run(budget)` (probes.py:482) calls `_call(budget, "orchestration", "run-current")`, which the sweep's `ALLOWED_ORCA` checks (policy.py:21-23), and `discover_project_run()` (relay.py:244) takes no runner and reads `orchestration run-list --json` through its own `orca_runner`, which `ASK_READ_ORCA` covers. So two of the commands' Orca calls run under other policies, and a policy "listing exactly the argv it uses" cannot be the single gate. This is the real issue behind my F11 (which only noted the call signatures), and it is worth a MAJOR non-blocking finding.
3. `/sc:implement` ignores `depends-on` fields and parses `## Task N` headings in order (SKILL.md:96, :100). This lowers C-005 as above and removes the "wrong build order" worry.
4. Task 9 line 155 already carves out `owned` ("added in Task 10") but not `record` and `clear` (added in Task 8). That shows the author reasoned about order by file position, so the incomplete `Depends on: Task 7` is an omission, not a design choice.
5. The grounding file (line 30) also records that `tests/engine/test_allowlist_asks.py:123` treats the removal argv as refused today. That supports the plan's own choice to settle the pins in Task 12, and it supports demoting F3.

#### Contested points

| Point | Superior variant | Confidence | Basis |
|---|---|---|---|
| C-003 (policy pin versus harness inventory test) | Variant-2 | 0.60 | Variant-1's mechanism is wrong (callsites.py:190-197); the plan already warns about the trap at line 196; at most a MINOR note |
| C-004 (Task 11 no create-disabled fallback) | Variant-1 | 0.80 | Plan lines 180 and 186 have no stop clause; grounding file line 44 lists the lookup as open; line 194 shows the author knew a stop was needed |
| C-005 (Task 9 missing Task 8 dependency) | Variant-1 | 0.60 | Real text defect at plan lines 150, 155, 163, 174, but `/sc:implement` runs in document order (SKILL.md:96, :100), so MINOR; variant-2 did not raise it |
| C-006 (unreadable vs unwritable state directory) | Variant-2 (via its F3) | 0.55 | Task 4 and Task 6 ordering resolves the mode-000 case; the residual gap is the alert step's failure behaviour, which variant-2's F3 states more concretely |
| C-007 (handle-less terminal) | Variant-1 | 0.55 | Task 4 gives `wait` where source.md:72 says `unknown` when a record exists; MINOR; variant-2 conceded it missed this |
| C-012 (first-seen write before a corrupt state-file read) | Variant-2 | 0.70 | Real unpinned order (plan lines 73, 115, 123; source.md:83, :85); blocking is overstated because source.md:350 requires the separate step |
| C-013 (coverage matrix audit) | Variant-2 | 0.55 | Verified: matrix has no rows for the migration repairs or catalogue; low value for the plan, and the finding mixes plan and matrix claims |
| X-001 (write before corrupt state read, blocking or not) | Variant-2 on existence, variant-1 on severity | 0.65 | Gap is real, fails closed, spec-internal tension, so MAJOR non-blocking |
| A-003 (create-before-remove needs verify or rename) | Tie | 0.70 | Not load-bearing: source.md:349 offers "stop with the old job intact" as a second route; neither card checked Orca duplicate-name behaviour [UNVERIFIED]; net.py:73-74 `find_net` returns the first row of that name, which only suggests duplicates would confuse the installer |

Overall: variant-1 remains the broader and better-evidenced card; variant-2 is the sharper on harm and on the F3 seam; the best merged card takes both blockers (with variant-2's re-enable harm), F4, F3-as-MAJOR-non-blocking, the Task 10 policy contradiction (new), and the low-severity items, and drops variant-1's F3 mechanism, F9, and Task 16 claim.

Skipped or not checked: I did not read tests/cli/test_cli_registration.py, the catalogue line, or the ccsession tab-record writer; whether Orca allows two automations of one name is [UNVERIFIED]; the real `automations list` reply shape is [UNVERIFIED].

### Variant 2 Advocate

# Round 2 rebuttal, variant-2 advocate (reviewer 2, qa persona)

Paths: "plan" is /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md and "spec" is source.md in the same folder. Code paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1399/.

Verification note: this round I re-read plan lines 28-261, spec lines 60-104 and 340-358, src/superclaude/cli/asks/net.py:20-120, src/superclaude/cli/asks/policy.py:1-69, src/superclaude/cli/asks/relay.py:236-267, src/superclaude/cli/sweep/probes.py:476-495, src/superclaude/skills/sc-implement-protocol/SKILL.md:92-103, tests/engine/test_allowlist_asks.py:100-135, tests/engine/test_callsite_inventory.py:480-503, and the plan's grounding file artifacts/codegraph-grounding.md (lines 30 and 44). I tried to read `orca automations create --help` to settle the create-disabled question, but the launch guard blocks any Orca call in this session, so whether Orca has a create-disabled option is [UNVERIFIED]. Anything else I did not open is marked [UNVERIFIED].

#### Response to criticisms

Criticisms from round1-advocate-1.md and round2-rebuttal-1.md, one by one.

1. Severity labels disagree inside my card (table says HIGH, MEDIUM, HIGH, MEDIUM; block says CRITICAL, MAJOR, MAJOR, MAJOR). CONCEDED. It is a real clarity defect. I also concede CRITICAL on F1 is too high: spec line 349 labels the same repair "Medium". What survives is that F1 is still blocking, for a reason that does not depend on the label: fixing it changes a named decision (remove, then create) and an acceptance check (plan line 203 accepts a lost job). MAJOR blocking is the right label.

2. F3 (first-seen record written before a corrupt state file is read) is overstated as blocking. CONCEDED. Three facts decide it:
   - Spec line 350 (repair F5) says the answer function is write-free except the first-seen record, and the waiting state is written by a separate step afterwards. The plan follows that (plan lines 73, 106, 115). So the plan did not depart from the spec. The tension is inside the spec (line 85 lists "state files" as unreadable input giving `unknown`, line 350 forbids the answer step from reading them).
   - The record written is correct (matched, identity-passing terminal), and the outcome fails closed: a corrupt state file makes the alert step raise the typed error of Task 1 (plan line 32), so no launch happens.
   - The fix is one stated sentence ("the first-seen record may already exist when the alert step reports `unknown`; that is accepted") plus one test. It changes no decision and no existing acceptance check. By the test I was given (blocking only if the fix changes a named decision, required behaviour, acceptance check, or is a safety risk), that is Medium.
   What I keep: the seam is real and nobody tests it. Task 6 (plan lines 106-115) never says what the alert step does with a corrupt state file or a failed write, and Task 7 says an unwritable state directory exits 3 with no answer (plan line 123). My F3 and variant-1's F6 are two views of that one gap.

3. Narrow coverage (four findings over sixteen tasks, no repo citations checked). CONCEDED. My notes list only the brief, plan, spec and matrix. Variant-1 read the code and says what it did not read; that is the better practice.

4. F4 audits the coverage matrix, not the plan, and contradicts itself (says two of four items are covered by the plan). CONCEDED as a plan finding. Its fact is right (variant-1 searched the matrix and found no rows for the migration repairs or the catalogue update), and it does explain why the two contradictions hid. It belongs in the card as a Note about the review process, not as a MAJOR finding with a plan citation.

5. Identity mismatch (the card calls itself GPT-5.5 against a haiku pin). PARTLY CONTESTED. It is a provenance flag for the orchestrator, and I do not defend it. But it says nothing about whether F1 and F2 are true, and both are checked against files: I verified them in round 1, variant-1's advocate re-verified them in round 2, and variant-1 independently reached the same two. Judge the findings on the files, not on who wrote them.

6. "44 of 48 spec units adherent" is unverifiable. CONCEDED. No per-unit evidence is in the card. Drop the number.

7. My F2 is less complete than variant-1's F1 (the plan says `install_net` should "report the existing job's `reuseSession` value" at line 194, while the `exists` dict stays unchanged at line 201). CONCEDED that variant-1 said more. Verified: net.py:88 returns only `{"status": "exists", "enabled": ...}`, and spec line 347 asks that the whole-dict assertions "be updated for the new key". It is the same contradiction seen from a second side, so the merged finding should carry both.

8. "Eleven findings dilute the two blockers" was variant-1's own concession target against me, not a criticism of me. No reply needed.

9. In round 2 variant-1 says my F1 is the best single finding and that the merge should take its re-enable text and my F3. Accepted for F1. For F3 I accept the inclusion but as Medium (point 2).

#### Updated assessment

Variant-1 (reviewer 1) after its own round 2: it conceded F3's mechanism, the Task 16 claim, F9, and demoted F6 and F7. What is left of it is solid: F1 and F2 (the two blockers, correct), F4 (no outcome when Orca has no create-disabled option), F5 (Task 9 and 10 dependency text), F7, F8, F10, F11, plus the Task 10 policy contradiction that variant-1 found only in round 2. It is the better base card, by about 0.65 to 0.35, because of breadth, an honest read list, one severity vocabulary, and a good track record of conceding errors. Its card still carries three wrong or weak items that a merge must not copy: F3 (mechanism wrong), F5's "Task 16 inherits" (plan line 250 lists Task 8), and F9 (the quoted paths are `${HOME}/...` and `~/...`, not absolute). It also cites harness.py:618 for `--json`, which that line does not show.

Variant-2 (mine) adds two things variant-1 lacked in its card: the recovery path that recreates a job switched on (F1 extra), and the first-seen-write seam (F3, Medium). Everything else in my card duplicates variant-1 or is a process note.

#### New evidence (not in round 1)

1. The re-enable path, restated with the exact code. After a failed recreate the plan says "the next `install-net` run defines the job again" (plan line 196, acceptance line 203). `install_net` creates a missing job with `create_args(workspace)` and no `enabled` argument (net.py:89), and the default argv ends with `--enabled` (net.py:52). Plan line 180 keeps that default. Spec line 183 says "the migration never switches a job on". Mitigation I owe the reader: plan line 194 puts `--migrate` behind the owner's go in chat and says first creation is also gated that way, so the re-enable is not silent. It is still outside the spec's rule, and the printed hand-run argv at plan line 196 does not say which `enabled` value it carries. A compliant fix needs one of: create or verify before removing (spec line 349), stop with the old job intact, or carry the old `enabled` value in the failure report and in the recovery path.

2. I verified variant-1's round 2 Task 10 finding and it is real. Plan line 165 says "Every Orca call goes through a checked runner built with `checked_runner` ... and its own `Policy` listing exactly the argv it uses", and acceptance line 173 says the command "issues only the Orca argv listed in its policy". But `bind_run(budget)` calls `_call(budget, "orchestration", "run-current")` (probes.py:482-485), which the sweep's own allowlist checks, and policy.py:21-24 says outright that `run-current` is not in the ask policies for that reason. `discover_project_run()` takes no runner and reads `orchestration run-list --json` through `read_runner` (relay.py:244-260). So two of the commands' Orca calls run under other policies, and the plan's sentence is false as written. I missed this; it is a Medium finding, not blocking, because an implementer can satisfy the test (an unlisted argv is refused) while documenting which calls the reused helpers make.

3. `/sc:implement` ignores `depends-on` and enumerates `## Task N` headings in document order (SKILL.md:96-100). That settles the Task 9 and Task 10 dependency point (C-005) as a real text defect with no effect in the executor the plan names.

4. The plan's own grounding file lists "which option creates one disabled" as an open lookup left to the implementer (codegraph-grounding.md line 44). So Task 11's missing-option gap is acknowledged as unknown by the plan's author, and Task 12 spells out a stop clause for the removal verb (plan line 194) that Task 11 does not have (plan line 180).

5. The harness-inventory check (tests/engine/test_callsite_inventory.py:498-502) accepts an admitted argv only when the admitted policy is `control` and the argv is exactly `("automations","list","--json")`. That makes variant-1's F3 worry a real trap only if the new removal template's id pattern accepts the literal `<arg>`. The existing create pattern `[^-].*` (policy.py:31) would; a strict id pattern would not. The plan already tells the implementer to use "a different argv shape or update that test's expectation" (plan line 196), and test_allowlist_asks.py:123 shows the refused shape the plan intends to keep refusing. So it is a risk hint, not a defect.

6. A consistency test I used for the blocking line, which also settles my own F3: a finding is blocking when its fix changes an acceptance check or a named decision that already exists in the plan. F1's fix rewrites plan lines 196 and 203. F2's fix rewrites plan lines 194 and 201. The other items need only a new sentence or a new test.

#### Contested points

| Point | Superior variant | Confidence | Reason |
|---|---|---|---|
| C-003 (policy pin versus harness inventory test) | Variant-2 (did not raise it as a defect) | 0.70 | The "cannot be done as written" mechanism is wrong (`shape_ok` only lets an unknown word match any placeholder, callsites.py:190-197); plan line 196 already names the trap. At most a Note about the id pattern. |
| C-004 (Task 11 no outcome without a create-disabled option) | Variant-1 | 0.75 | Plan lines 180 and 186 have no stop clause, line 194 does for the sibling; grounding file line 44 lists it as open. Medium, not blocking: the fix is one clause, I could not check Orca's help [UNVERIFIED]. |
| C-005 (Task 9 lacks Task 8 dependency) | Variant-1 | 0.60 | Real at plan lines 150, 155, 163, 174; executor ignores the field (SKILL.md:100). Task 16 is not affected (plan line 250). Medium at most. |
| C-006 (unreadable versus unwritable state directory) | Merged with C-012; variant-2 slightly | 0.55 | The mode-000 case is closed by Task 4 line 73 and Task 6 line 106; what is left is the alert step's behaviour on a corrupt or unwritable state file, which my F3 states more concretely. |
| C-007 (handle-less terminal) | Variant-1 | 0.55 | Task 3 flags it (line 66) but Task 4 neither consumes the flag nor tests it (lines 77, 84); with a record the plan answers `wait`, spec line 72 says `unknown`. Both safe. Medium-low. |
| C-012 (first-seen write before a corrupt state-file read) | Variant-2 on existence, not on severity | 0.60 | Unpinned order at plan lines 73, 106, 115, 123 against spec line 85. Not blocking (point 2 above). |
| C-013 (coverage matrix has no rows for the migration repairs) | Variant-2 as a Note only | 0.55 | Accurate (variant-1 searched too) but about the review artifact, not the plan; it explains why the contradictions hid. No plan decision depends on it. |
| X-001 (is the write-before-read order blocking?) | Variant-1 (not blocking) | 0.65 | Plan follows spec repair F5 (spec line 350); outcome fails closed; fix is one rule plus one test. |
| A-003 (create before remove needs a verify or rename step) | Tie | 0.70 | Not load-bearing. Spec line 349 also allows "stop with the old job intact", and Task 12 already uses a stop pattern for the missing verb (plan line 194). Whether Orca allows two jobs with one name is [UNVERIFIED]; net.py:73-74 `find_net` returns the first match, which only suggests duplicates would confuse the installer. |

#### Proposed blocking set

My honest view of what the merged card should contain, using the rule: blocking only if the fix changes a named decision, required behaviour, acceptance check or quoted number, or it is a safety or data-loss risk.

Blocking (two):

1. Task 12 recreates the job by remove-then-create and accepts a lost job on a failed create (plan lines 196, 203), against spec repair F4 (source.md:349: create or verify the new job before removal, or stop with the old job intact). The merged text should add the recovery path: the next `install-net` run builds the job through `create_args(workspace)` with the default `--enabled` (net.py:87-89, :52), which can turn on a job that was off, against source.md:183. Why blocking: the fix changes a named decision (the order) and an acceptance check (line 203). Label MAJOR, not CRITICAL.
2. Task 12 treats a listed job with no `reuseSession` key as `exists` and keeps the `exists` dict unchanged, with an acceptance check pinning that (plan lines 194, 201), against spec repair F2 (source.md:347: a missing `reuseSession` counts as not reused; update the whole-dict assertions for the new key). Include variant-1's extra point that the plan promises to "report" the value (line 194) but the `exists` reply cannot carry it (net.py:88). If Orca leaves `reuseSession` out when it is false, the plan's rule makes the migration miss exactly the old jobs it exists for [UNVERIFIED, real reply shape not read]. Why blocking: the fix changes a required behaviour and acceptance check (line 201).

Medium (real, not blocking), in this order:

3. Task 11 gives no outcome when `orca automations create` has no create-disabled option, though Task 11 line 186 and Task 12 line 202 need one (plan lines 180, 186, 194; grounding file line 44).
4. Task 10 says every Orca call goes through its own checked policy (plan lines 165, 173), but `bind_run` and `discover_project_run` call Orca under other policies (probes.py:482, relay.py:244, policy.py:21-24). This also covers variant-1's old F11 about how a fake Orca drives those two helpers.
5. State-file failure behaviour of the alert step is unstated and untested, which includes the first-seen record having been written before a corrupt state file is found, and the exit-3 versus `unknown` seam (plan lines 32, 73, 106, 115, 123).
6. Task 9 and Task 10 omit the Task 8 dependency their `--help` checks need (plan lines 150, 155, 163, 174); low impact because the executor walks tasks in order.
7. A handle-less terminal list: Task 3 flags it, Task 4 neither consumes the flag nor tests `unknown` for it (plan lines 66, 77, 84; spec line 72).

Notes (wording or process):

8. When adding the removal template, its id pattern must reject the literal `<arg>` that the harness helper substitutes; `[^-].*` would not (policy.py:31, test_sentinel_pins.py:94-100, test_callsite_inventory.py:498-502).
9. Task 5 says "the function" writes no file while Task 4 says it writes the first-seen record (plan lines 73, 92, 100); scope the Task 5 sentence to its own branch.
10. Task 14 compares failures "with a run on the branch point" and gives no method (plan line 229).
11. The coverage matrix has no rows for the migration repairs or the catalogue and routing updates, which explains why the two blockers passed the first coverage pass (process note, not a plan defect).

Dropped from the merged card: variant-1's F3 as written, F5's claim that Task 16 inherits the gap, F9, and my own "44 of 48" count. The reviewer-identity mismatch stays as a provenance flag on the card, not as a plan finding.

Not checked: whether Orca has a create-disabled option, whether two Orca automations may share a name, the real shape of an `automations list` reply (whether `reuseSession` is present when false), tests/cli/test_cli_registration.py, and the ccsession tab-record writer. Each is [UNVERIFIED].


## Round 2.5: Invariant Probe

The fault-finder's table is in `invariant-probe.md` (11 findings: 2 ADDRESSED, 9 UNADDRESSED; HIGH 3, MEDIUM 3, LOW 3). The three HIGH UNADDRESSED items (INV-001, INV-002, INV-003) block convergence under the invariant-probe gate. They are resolved by the merge, not by a further advocate round: each is a repair condition of one of the two blocking findings and decides no new question (see `refactor-plan.md`, changes 3 to 5, and `merge-log.md`); the status in the probe file is kept as the fault-finder wrote it, and the resolution is recorded here and in the return contract (`unaddressed_invariants`: empty after the merge, with the three ids listed as folded into the merged blocking findings).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Both valid | 50% | Prose plus block versus table plus block; split between advocates |
| S-002 | Variant 1 | 75% | Read and not-read lists make the evidence checkable (both advocates) |
| S-003 | Variant 1 | 88% | One label set; variant-2's table and block disagree (both advocates) |
| C-001 | Variant 2 | 70% | Same blocker plus the re-enable harm via net.py:87-89, :52 (both advocates) |
| C-002 | Variant 1 | 60% | Same blocker plus the `exists` dict cannot carry the value (both advocates) |
| C-003 | Variant 2 | 65% | Variant-1's `shape_ok` mechanism is wrong; at most a Note on the id pattern |
| C-004 | Variant 1 | 78% | No stop clause at plan lines 180, 186 unlike line 194 |
| C-005 | Variant 1 | 65% | Real text defect, Medium (the executor walks tasks in order) |
| C-006 | Variant 2 | 55% | The residual gap is the alert step's failure behaviour, merged with C-012 |
| C-007 | Variant 1 | 55% | Plan answers `wait` where spec line 72 says `unknown`; Medium-low |
| C-008 | Variant 2 | 55% | Assertion reads as scoped to the no-terminal branch; a Note |
| C-009 | Variant 2 | 55% | `${HOME}` and `~` are not absolute paths; variant-1 conceded |
| C-010 | Variant 1 | 55% | Real method gap, low stakes |
| C-011 | Variant 1 | 65% | Real; the larger Task 10 policy contradiction is the new finding |
| C-012 | Variant 2 | 65% | Real unpinned order; Medium because plan follows spec repair F5 |
| C-013 | Variant 2 | 55% | A Note about the review artifact |
| C-014 | Variant 1 | 68% | Evidence-based scope disclosure |
| C-015 | Both valid | 50% | No gate-rule defect found by either |
| X-001 | Variant 2 on existence, Variant 1 on severity | 62% | Not blocking |
| X-002 | Variant 2 | 82% | callsites.py:190-197 only lets an unknown word match any placeholder |
| X-003 | Variant 2 | 85% | Plan line 250 lists Task 8; the hole is in Tasks 9 and 10 |
| X-004 | Variant 1 | 90% | Genuine inconsistency in variant-2 |
| X-005 | Variant 1 | 70% | Provenance flag only |
| A-001 | Accepted by both | 90% | Spec repairs bind the plan |
| A-002 | Accepted by both | 85% | Line numbers are the tasklist file's own |
| A-003 | Both valid (QUALIFY) | 70% | Not load-bearing: "stop with the old job intact" is also allowed; duplicate-name behaviour unread |

## Convergence Assessment

- Points resolved: 25 of 26 (only S-001, a presentation point, stays split)
- Alignment: 96%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, S-003, X-004, X-005, A-002), L2 (14 points) and L3 (7 points) all debated
- Status: CONVERGED on diff points; the invariant-probe gate flagged 3 HIGH items, resolved by the merge as stated above (BLOCKED_BY_INVARIANTS cleared by folding them into the blocking findings)
- Unresolved points: S-001
- Debate points won (for the record): variant-1 11, variant-2 10, ties and both-valid 5
