# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe; Round 3 skipped: depth=standard)
- Convergence achieved: 100%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1 advocate: current model, analyzer persona; Variant 2 advocate: current model, qa persona)
- Agent failures: none (both advocates and the fault-finder returned complete files)
- Shared-assumption responses: both advocates answered A-001, A-002 and A-003; no omission

## Round 1: Advocate Statements

Both advocates ran in parallel and wrote their statements to disk. The verbatim statements are kept beside this transcript: `round1-variant-1-advocate.md` and `round1-variant-2-advocate.md`. The summaries below follow the advocate output format.

### Variant 1 Advocate (current model:analyzer)
**Position**: F1 holds and is wider than the card said; it is Blocking (Decision) because Task 15's acceptance (plan line 206) has no escape clause, while Task 12 survives through its "investigated" clause (line 165). The other card's F1 is a real gap but Medium. F2 to F5 stay Medium, F6 drops to Note, F8 to Drop, the rest stay Notes.

**Steelman of Variant 2**: The brief says to read the facts "from the live state" (`source.md:11`); the plan states the board move as fact (plan line 68), reads only state and assignees (lines 57-62), and check 11 reads the stale local file, so no step compares a live value with what the plan asserts. If the board had been reverted, five stories would be dropped and nothing would fail.

**Key strengths claimed**:
1. A read-only recomputation of `scripts/work-map.sh:60-83` on the real inputs reproduces all 27 published feature subjects and 125 of 129 story ids; after the rebuild Clay has 15 Iteration 4 features (two added: subjects 12 and 9) and many same-owner story files change order number or id (`templates/STORY-FILE-TEMPLATE-4.md:6` prints both).
2. F2 has a handoff-reaching instance not in the card: `xlink/XLINK-21.md:629` reaches `stories/975.md:36` and `stories/1082.md:36`; check 15 (`scripts/check-workmap.py:244-245`) cannot match "Clay holds #975,".
3. F4 checked against data: #313 and #618 are William in the 6 Dec snapshot, so `by-owner-table.py:46-47` would print "moved to Clay 6 Dec".
4. Live read (read-only GraphQL): the five stories are at Iteration 5 and `clayphi`; #376 and #1261 are `clayphi`; `apply-log.md:718-724` logs the same.

**Weaknesses identified in Variant 2**: its Blocking grade rests on a gap that changes no output; it misreads plan line 68 (no script models membership from the board; the five leave through a new input file); rows 376 and 1261 change nothing; its Checked and holds endorses lines 165-185 and 203-209, which include the step that cannot pass; its F2 is about a review input, not the plan.

**Concessions**: three wrong citations (`by-owner-table.py:503-504` and `:485` are lines 46-47 and 28; `work-map.sh:47` is line 60; `split4.sh:1` is line 2); "Ryan shifts the same way" is overstated (Ryan's feature numbers do not change); Task 12 itself can proceed; F2's seven cited lines are not shown to reach the handoff; F5 is conditional (no `progress` path on origin/integration today); F6 was graded three ways; the card never read the board.

**Shared assumptions**: A-001 QUALIFY (true today, unguarded later); A-002 QUALIFY (no outside drift today: #963 still OPEN, no input newer than the 7 Dec build; but the plan's own edits already produce differences outside the classes); A-003 ACCEPT (`gh auth status` shows the `project` scope; a read-only query returned the Iteration values).

### Variant 2 Advocate (current model:qa)
**Position**: Its own card is narrow and its Blocking grade on F1 is too high; the omission is real but Medium, and the rows 376 and 1261 part changes nothing and is dropped. Variant 1's F1 is right and Blocking (Decision) because Task 15 has no escape.

**Steelman of Variant 1**: The two acceptance walls (Task 12 and Task 15) assume the rebuild differs only by owner text, E4 removal, five moved stories, one README sentence, lanes or counts and stamps, but `work-map.sh` numbers features by position, so ids move for people whose owner did not change; Variant 1 also found text defects no check can see (F2, F4) and read twelve of fifteen tasks.

**Key strengths claimed**:
1. No step reads the board: `check-workmap.py:51` takes membership from the note prefix; `mapinputs.sh:14-17, 24-25` use the card fit text. Plan line 203's "the live board read only through the checks" is unsupported, a point neither card made.
2. The fix is cheap: a read-only `gh project item-list 2 --owner IronbellyOrg --format json` returned "Iteration 5" for the five stories.
3. Its citations all hold; it states its review limits.
4. Its own replay of the ordering rule matches the published feature counts and, after the rebuild, gives Clay 15 published features with 40 of 71 Clay stories under a new feature id; Ryan's feature ids stay but story ids in E1-F3 and E1-F7 shift.

**Weaknesses identified in Variant 1**: three wrong citations; F1 overstated for Task 12 and for Ryan's features; grade inconsistency on F6; F5 speculative; never tested the live-state claim; F6's "does not reach the handoff" asserted without evidence (true when checked).

**Concessions**: F1 over-graded; the rows 376 and 1261 half dropped; missed the blocking defect and endorsed lines 165-185; narrow coverage; the card's header and its self-report name different model families.

**Shared assumptions**: A-001 QUALIFY (true today, weakly guarded; the guard at line 206 is the very check Variant 1 F1 shows is broken); A-002 QUALIFY (no outside drift seen, but the plan's own edits cause differences outside the classes); A-003 ACCEPT (read-only `gh project item-list` returned the Iteration values).

### Round 1 positions per contested point
| Point | Variant 1 advocate | Variant 2 advocate | Agreement after Round 1 |
|---|---|---|---|
| Card 1 F1 | Blocking (Decision), Task 15 line 206 | Blocking (Decision), Task 15 line 206 | Agreed |
| Card 2 F1 | Medium; rows 376 and 1261 as a Note sub-part | Medium; rows 376 and 1261 dropped | Agreed on Medium; sub-part open |
| Card 1 F2 | Medium, evidence `XLINK-21.md:629` | Medium, nine sentences | Agreed on grade; evidence open |
| Card 1 F6 | Note | Medium (weak) | Open |
| Card 1 F8 | Drop | Note | Open |
| Class labels (F5, F8 missing; F10 Regression) | conceded as wrong | wrong | Open (the reviewer brief allows them) |
| All other findings | as in the statements | same grades | Agreed |

## Round 2: Rebuttals

Sequential, in input order. Each advocate received all Round 1 statements and the criticisms of its own variant. Verbatim rebuttals: `round2-variant-1-rebuttal.md` and `round2-variant-2-rebuttal.md`.

### Variant 1 Rebuttal
1. F6: conceded to Medium (weak). The false reason lands in `plan/SPLIT-ALL.tsv` and, through `scripts/mapinputs.sh:11`, in `plan/min50/SPLIT-S.tsv`; it reaches no published file.
2. F8: conceded to Note. `xlink/XLINK-05.md:44` is a recommended action, not history, so plan line 140's kept-history clause does not cover it; it is in 0 handoff files and 0 rows of `connected.tsv` and `questions.tsv`.
3. F2 evidence: the merged finding should cite `xlink/XLINK-21.md:629` and its published copies (`stories/975.md:36`, `stories/1082.md:36`, `epics/E2-clayphi.md:1168`, `epics/E4-swill-ib.md:174`, `WORK-MAP.md`, `stories.json`, `work-map.json`). The other eight sentences (XLINK-21 lines 276, 428, 532, 644; XLINK-22 lines 124, 148; XLINK-19 line 348; XLINK-08 line 308) stay in the planning folder. The plan's own neutral-wording spots (XLINK-21 about line 524, XLINK-22 lines 52 and 60) hold no "different owners" phrase, so Task 10 points at the wrong lines.
4. Class labels: the Round 1 concession is withdrawn. `artifacts/reflect-1/reviewer-briefs/reviewer-1.md:12` defines Regression as "plan contradicts the source or a real file" and allows "missing", so F10 (Regression) and F5 and F8 (missing) were legal. The F6 three-way grade remains a real slip.
5. Card 2 F1 rows 376 and 1261: drop them; they change no output (`apply-log.md:718-719` logs both as read back OK).
Updated assessment: accepts Variant 2's new point that plan line 203 is false as written; keeps card 2 F1 at Medium because the plan discloses the board as unread, only in wrong words.

### Variant 2 Rebuttal
1. Card 2 F1: agrees the merged Medium is "no step reads the board value" plus "plan line 203 is false"; withdraws the line 68 contradiction reading (the five leave through `plan/moved-later.tsv`; the board move is only the stated reason). Proposes the fix: one read-only board read in Task 4 or a citation of `apply-log.md:720-724`, a reworded line 203, and "record not readable" when the login lacks the `project` scope.
2. Confirms it endorsed plan lines 165-185 and 203-209 wrongly; withdraws that part of Checked and holds.
3. Card 2 F2: Note; Drop acceptable for a plan-only list.
4. Card 1 F2: agrees `XLINK-21.md:629` and its published copies are the reaching evidence; its Round 1 "nine sentences reach story files" was wrong. Adds that Task 10's acceptance should grep the rebuilt folder for owner-difference sentences that name two stories of one owner.
5. Withdraws the Round 1 remarks on F10 (Regression) and "missing"; keeps that its own F1's class would fit "missing" better than Drift.
New evidence: `apply-log.md:720-724` quoted for the five board moves; lines 718-719 for #376 and #1261.

### Positions after Round 2
Every contested point is now agreed: card 1 F1 Blocking (Decision, narrowed to Task 15 line 206 and Task 12's "classified" criterion at line 171); card 2 F1 Medium without the rows 376 and 1261; card 1 F2 Medium on the `XLINK-21.md:629` evidence; card 1 F3, F4, F5 and F6 Medium; card 1 F7 to F14 and card 2 F2 Notes; the class labels stand under the reviewer brief.

## Round 2.5: Invariant Probe

An independent fault-finder probed the emerging consensus in six categories. Full findings: `round25-fault-finder.md`; assembled table: `invariant-probe.md`.

- 11 findings: 5 ADDRESSED (all LOW), 6 UNADDRESSED (MEDIUM: INV-001, INV-002, INV-003, INV-004; LOW: INV-005, INV-006). No HIGH item.
- Sufficiency answer: one added class fixes the main reason plan line 206 cannot pass, but not alone. The E2 epic goal names William (`plan/work-map/epics.tsv`, "stay with William"), Task 10 rewords it, and `scripts/epic-files4.py:100` and `:212-213` print the goal on line 5 of every story file, so every Clay story file differs on line 5 (INV-001). The real safety net should be a key-level comparison with pinned numbers: 5 removed, 21 owner changes, 103 unchanged, 124 total (INV-004).
- Invariant gate: not blocked (0 HIGH and UNADDRESSED). MEDIUM warning: INV-001, INV-002, INV-003, INV-004.

## Orchestrator evidence check (files read to settle contested points)

The orchestrator does not argue for either card. It read these files so that each contested point is decided by what the files say. Planning-folder paths are relative to /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/.

E1. Feature and story numbering (reviewer-1 F1).
- `scripts/work-map.sh:56-66`: features are ordered by `plan/work-map/feature-order.tsv` when it lists them, else by their best story key; line 60 builds the key with `ii=0` for an Iteration 4 story, so Iteration 4 stories and features sort first. `plan/work-map/feature-order.tsv` is empty (0 lines), so every feature is ordered by its best story key.
- `scripts/work-map.sh:76-83`: the feature number is the feature's position in the person's ordered list and the story id is `E?-F<f>-S<i>` by position in the feature.
- `scripts/epic-files4.py:82-86`: `order` counts the Iteration 4 stories of an epic in that order; lines 99, 212-214 put `STORY_ID`, `ORDER` and `FEATURE` into each story file, which is named by issue number (line 99); line 258 writes one feature file per feature id that holds an Iteration 4 story.
- `plan/work-map/work-map.json` today: Clay (E2) has 15 features, of which 13 hold an Iteration 4 story; E2-F14 is subject 12 with no Iteration 4 story; Clay has no subject 9 feature. William (E4) holds subject 12 (#618, #313, #869) and subject 9 (#1157, #920). The published `features/` folder holds E2-F1 to E2-F13, E1-F1 to E1-F11 and E4-F1 to E4-F9 plus the three index files.
- A read-only `jq` replay of the ordering rule of `work-map.sh:60-83` on `work-map.json` reproduces 125 of the 129 published Iteration 4 story ids (the 4 misses are inside E2-F9, where the same-feature prerequisite rule of line 73 reorders). Applied to the planned owner moves (24 William stories, 2 Coder stories, the 14 Later William stories) and the five Later moves, it gives Clay 15 Iteration 4 features instead of 13 (subject 12 becomes E2-F5, subject 9 becomes E2-F8) and changes the story id of 51 of the 103 Iteration 4 stories whose owner does not change (105 non-William Iteration 4 stories minus the two Coder stories that move to Ryan) (for example #991 E2-F5-S1 to E2-F6-S1, #10583 E2-F7-S3 to E2-F14-S1, #1209 E1-F7-S2 to E1-F7-S5).
- Finding: the claim of reviewer-1 F1 holds and is wider than the card says (Ryan's stories renumber too). Plan line 206 lists only deleted E4 files, five deleted story files, owner text, the README sentence and stamps, so it cannot pass on a correct rebuild. The card's line `work-map.sh:47` is wrong; the rule is at line 60.

E2. Live reads (reviewer-2 F1).
- `source.md:11` reads "Facts already true (read them from the live state, do not redo the writes)"; line 12 lists the owner facts and line 13 the five Iteration 5 moves.
- Plan Task 3 (`plan line 57`) reads `gh issue view ... --json state,assignees` only for entries of Task 2's keys, the five swill-ib issues and Coder #569 and #505. Plan Task 4 (`line 68`) takes the Iteration 5 move as given ("because Clay moved them to Iteration 5 on the board").
- No step of the plan reads the board's Iteration field. `scripts/check-workmap.py:63-83` (check 2) reads issue state and milestone with `gh issue list`, not the board; `scripts/mapinputs.sh:31-36` reads only the state of prerequisites outside the set. So plan line 203's "the live board read only through the checks" is not accurate: no check reads the board.
- A read-only board read exists in the folder: `scripts/pull.sh:47` runs `gh project item-list 2 --owner IronbellyOrg --limit 600 --format json`, and `scripts/prepare.sh:26` extracts `.iteration` from that output.
- `apply-log.md:720-724` records the five board moves ("board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' ... 15 Dec 2026"). The plan does not cite this log.
- `william-removal/reassign-rows.tsv:17-18` are #376 and #1261 (swill-ib to clayphi). `open-issues-raw.json` holds #376 with an empty assignee list and has no #1261; `plan/SPLIT-ALL.tsv` has #376 as Clay (in Iteration 4) and no #1261. Check 11 (`scripts/check-workmap.py:214-233`) does not fail on an empty assignee list. So reading these two live changes nothing the plan builds; it only confirms a source fact.
- Finding: the omission is real (the source asks for a live read; the plan reads no board value and not rows 376 and 1261). It does not make any acceptance check unpassable and does not change what is built when the brief's facts are true; `apply-log.md` corroborates them on disk.

E3. Other contested citations and facts.
- `scripts/by-owner-table.py` has 53 lines; the 6 Dec overwrite is lines 46-47, the legend line 28, the docstring line 6, the 6 Dec snapshot read line 14. In `snapshots/before-refresh-6dec/iteration-4-files/stories.json`, #313, #465, #603, #618, #920, #955, #956, #958, #961 and #973 are William's, so after the rebuild they differ from that snapshot and the 6 Dec label would win if it runs last.
- `scripts/split4.sh:2` ("among Ryan, Clay and William") and `:3` (Leandro history sentence naming William) both name William; line 1 is the shebang.
- `scripts/check-workmap.py:294` is the only `apply-xlink.sh` run in the script; the docstring at line 6 says twice. `scripts/apply-xlink.sh:46-50` can rewrite `cards/` through `scripts/card-set.sh`.
- The published folder and `origin/integration` (local ref) hold only generated files (README.md, RYAN-BOARD-ACTIONS.md, WORK-MAP.md, epics, features, stories, stories.json, work-map.json); the last commit touching it on both is c7b3d235b. `templates/EPIC-FILE-TEMPLATE-4.md:10` tells each lead to keep progress in `.dev/iterations/iteration-4/progress/{{EPIC_ID}}.md`.
- `plan/SPLIT-ALL.tsv` has no row for #857 or #878. `xlink/XLINK-21.md:276` and `:532`, `xlink/XLINK-22.md:124` and `:148`, `xlink/XLINK-19.md:348` and `xlink/XLINK-08.md:308` hold "Different owners" or "Owners differ" sentences; `plan/work-map/connected.tsv` holds 5 such sentences, and 2 published story files carry one that names William. Check 15's regex (`scripts/check-workmap.py:244-245`) needs a name directly followed by a comma or "and", so "(Clay holds #733, ...)" is never matched, and "(#1115 Clay, #1152 Clay)" passes as a set.
- `plan/work-map/ext-open.tsv` holds one live-read prerequisite (#963); it is still OPEN today (read-only `gh issue view`), so no Starts line drift is expected from it now.
- The reviewer briefs (`artifacts/reflect-1/reviewer-briefs/reviewer-1.md:12`) allow the class "missing" and define Regression as "plan contradicts the source or a real file", so reviewer-1's "missing" (F5, F8) and its Regression label on F10 are inside the allowed set.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | Variant 2 | 70% | Both advocates credit Variant 2 for stating its limits; the shapes are otherwise equivalent. |
| S-002 | L2 | Variant 2 | 80% | Variant 2's Review limits section says what was not read or run; Variant 1 names one limit inline (F5). Variant 1's advocate conceded the point in its steelman. |
| S-003 | L1 | Tie (agreed) | 50% | Both advocates agree the classes used were legal under `reviewer-briefs/reviewer-1.md:12`; each card keeps one label slip (Variant 1 F6 graded three ways; Variant 2 F1 Drift where "missing" fits). |
| C-001 | L2 | Variant 1 | 95% | 14 findings over 13 tasks against 2 findings over 2 tasks; Variant 2's advocate conceded narrow coverage. |
| C-002 | L3 | Variant 1 | 95% | Variant 1 F1 is the only Blocking defect; both advocates and the orchestrator replay confirm it; Variant 2 F1 conceded to Medium. |
| C-003 | L3 | Variant 2 | 90% | No step reads the board Iteration value and plan line 203 is false; Variant 1's advocate conceded its card missed this. |
| C-004 | L3 | Variant 1 | 90% | Rows 376 and 1261 change no output (`apply-log.md:718-719`, check 11 passes on an empty list); Variant 2 dropped them. |
| C-005 | L3 | Variant 1 | 85% | Variant 2 endorsed plan lines 203-209 and 165-185; Variant 1 F1 and F5 show the publish acceptance and delete-copy gaps. Variant 2 withdrew its endorsement. |
| C-006 | L2 | Variant 2 | 60% | Variant 2 states the rows it reviewed (67 plus 9) and found one matrix gap; Variant 1 gives one summary sentence. Both agree the gap found (F2) is only a Note. |
| C-007 | L3 | Variant 1 | 90% | F2 holds on corrected evidence (`XLINK-21.md:629` reaching `stories/975.md:36` and `stories/1082.md:36`); Variant 2 did not examine Task 10. |
| C-008 | L3 | Variant 1 | 90% | F3 and F4 verified by both advocates; F12 is a Note. |
| X-001 | L3 | Variant 1 | 95% | Plan line 206 cannot pass on a correct rebuild; Variant 2 withdrew its "holds". |
| X-002 | L3 | Variant 2 | 80% | The live-read gap is real; graded Medium by both advocates. |
| X-003 | L3 | Variant 1 | 75% | The delete-copy has no guard (Medium, consumer-unknown); no `progress/` path exists today. |
| X-004 | L2 | Variant 1 | 80% | `scripts/mapinputs.sh:48, 57, 58, 62` still sequence staying stories with #869 (Note). |
| A-001 | L3 | Agreed: QUALIFY | 85% | True today (HEAD equals origin/integration, folder identical), unguarded later; carried as INV-002. |
| A-002 | L3 | Agreed: QUALIFY | 85% | No outside drift today (#963 still OPEN; no input newer than the 7 Dec build), but the plan's own edits produce differences outside the six classes, which supports Variant 1 F1. |
| A-003 | L2 | Agreed: ACCEPT | 90% | `gh auth status` shows the `project` scope; read-only board reads returned "Iteration 5" for the five stories. |

Points won: Variant 1 9 (C-001, C-002, C-004, C-005, C-007, C-008, X-001, X-003, X-004), Variant 2 5 (S-001, S-002, C-003, C-006, X-002), tie 1 (S-003), shared assumptions agreed 3 (A-001 to A-003, no winner).

## Convergence Assessment
- Points resolved: 18 of 18 (S 3, C 8, X 4, A 3)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 2 points, L2 5 points, L3 11 points; all levels covered
- Invariant gate: 0 HIGH and UNADDRESSED items; MEDIUM warnings INV-001, INV-002, INV-003, INV-004
- Status: CONVERGED (stable after Round 2; Round 3 skipped because depth is standard)
- Unresolved points: none
