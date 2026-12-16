## Advocate: Variant 1 (current model:analyzer)

### Position Summary

All paths without a prefix are under `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/` (the planning folder). `H` is the published handoff `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/iterations/iteration-4/`. "Plan" is the plan file in the TASK-WF-planTheWorkInThe-20261215-224255 folder. Everything below that I ran was read-only (grep, jq, awk, `ls`, `diff -rq`, `git ls-tree`, and read-only `gh` queries). Figures from my own recomputation are labeled as such.

1. **My F1 holds, and it is bigger than my card said. Grade: Blocking (Decision), but narrowed.** I recomputed the feature and story numbering with the ordering rule of `scripts/work-map.sh` lines 60-66 and 83, read-only, over `plan/work-map/stories-ordered.tsv`. The same method reproduces all 27 published feature subjects (15 for Clay, 12 for Ryan) exactly and 125 of the 129 published story ids (the 4 misses come from the prerequisite-first rule, which I did not model). After the rebuild, Clay has 15 features with Iteration 4 stories (13 today): two new feature files (subject 12 and subject 9) and the features from the old F5 onward renumber. Of the 103 Iteration 4 stories whose owner does not change, about 85 get a new order number and about 51 a new feature or story id. Every story file prints both (`templates/STORY-FILE-TEMPLATE-4.md:6`). None of that fits the six classes of Task 12 (plan line 165) or the allowed list of Task 15 (plan line 206). Task 12 has an "investigated" clause, so Task 12 is survivable. Task 15's acceptance line 206 has no such clause and cannot pass as written.
2. **The other card's F1 is a real gap but Medium, not Blocking.** The plan never reads the board Iteration value of the five moved stories and never reads rows 376 and 1261. But every fact it wants checked is true today: I read them live (below), and they are logged with read-back in `apply-log.md:718-724`. No script, check or output depends on the board value. Nothing named in the plan changes if the read is added.
3. **My other findings:** F2, F3, F4, F5 stay Medium (F2 on a stronger instance than I cited). F6 goes down to Note, F8 to Drop, F7 and F9 to F14 stay Note. I correct three wrong line citations and one wrong class label openly in Concessions.

### Steelman: Variant 2

The strongest version of the other card's argument is this. The brief says, under "Facts already true", to "read them from the live state, do not redo the writes" (`source.md:11`). The facts that follow include that all of William's open issues now belong to Clay (18) or Ryan (5), and that five stories moved to Iteration 5 "on the board" (`source.md:12-13`). The brief also makes the five-story question the one real judgment call of the job. The plan's Task 4 states "Clay moved them to Iteration 5 on the board on 15 Dec 2026" as plain fact (plan line 68) and publishes that reason into five story notes and the pull request. Yet Task 3 reads only issue state and assignees (plan lines 57-62), never the board field, and it skips rows 376 and 1261 of `william-removal/reassign-rows.tsv`. The only check that touches assignees, check 11, reads the stale local file `open-issues-raw.json` (`scripts/check-workmap.py:215-232`), so no step in the plan ever compares a live value with what the plan asserts. If the board value had been reverted, the handoff would tell Clay's session not to start five stories that were still in Iteration 4, and nothing would fail.

What it gets right:
- Its line citations are exact. Rows 376 and 1261 are lines 17 and 18 of `william-removal/reassign-rows.tsv` (I read the file: 23 lines, lines 1-18 `clayphi`, lines 19-23 `ironbelly`). `source.md:11-13` is the cited text. `check-workmap.py:215-232` is check 11 and reads the local raw snapshot.
- Its "Checked and holds" section agrees with mine on the counts (24, 23, 18, 13) and on the plan's decision to keep the five as Later stories.
- It is honest about its limits: it says it ran nothing and could not certify the 119-row matrix (`variant-2-original.md:76-80`).
- It proposes a cheap, read-only fix.

### Key Strengths Claimed (numbered, each with file:line evidence)

**1. F1 is a verified, code-level defect in the plan's acceptance checks, and the checking I did makes it stronger than the card stated.**
- Mechanism, all read from the code:
  - `scripts/work-map.sh:60` builds each story's sort key with `ii` (0 for an Iteration 4 story, 1 for a Later one) first, then priority, unblock count, complexity, size and number.
  - `scripts/work-map.sh:62-66` orders a person's features by the best story key in each. `plan/work-map/feature-order.tsv` is a zero-byte file (`ls -la`: size 0), so no hand-written order pins anything.
  - `scripts/work-map.sh:83` prints the id `E?-F<f>-S<i>`, where `f` is the feature's position in that order and `i` the story's position in the feature.
  - `scripts/epic-files4.py:86` counts `order` over Iteration 4 stories only. `scripts/epic-files4.py:244-259` writes a feature file only for a feature that has an Iteration 4 story. `templates/STORY-FILE-TEMPLATE-4.md:6` prints "Story {{STORY_ID}}, number {{ORDER}}" in every story file.
- Inputs it acts on:
  - Clay has no subject 9 feature today (`plan/work-map/work-map.json` E2 subjects: 4, 6, 7, 13, 3, 8, 15, 18, 10, 14, 19, 1, 2, 12, 20). E2-F14 is subject 12 and has no Iteration 4 story (`work-map.json:6674-6676`; my jq count: 0 of 3).
  - Clay's incoming Iteration 4 stories: #920 and #1157 are subject 9 (`plan/SPLIT-ALL.tsv:177`, `:191`), #313 and #618 are subject 12 (`:171`, `:174`).
  - The published features folder holds E2-F1 to E2-F13 (`ls H/features`).
- Result of my read-only recomputation (approximate, labeled): Clay's features after the rebuild are subjects 4, 6, 7, 13, **12**, 3, 8, **9**, 18, 10, 14, 19, 1, 15, 2, 20. Features F1-F4 keep their subjects, F5 to F15 shift. Clay has 15 feature files with stories (two added). Counts after: Clay 71, Ryan 53, total 124 = baseline 129 minus five, which matches plan line 172. Among the 103 stories that keep their owner: 85 change order number, 51 change feature or story id. By person: Clay 55 of 58 and Ryan 30 of 45 change an id or order number. Ryan's feature numbers do not change.
- Acceptance lines hit: plan line 171 ("every differing file ... is classified") and plan line 206 ("the changed handoff files fit the classes of Task 12 (a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence, build stamps)"). Added feature files and renumbered ids are on neither list.
- Check against the A-002 worry: no generator input is newer than the 7 Dec build (`find ... -newer plan/work-map/iteration-4/README.md` printed only `scripts/check-handoff-regressions.py`, which is a check), and the only live-read input, `plan/work-map/ext-open.tsv` (#963), is still OPEN (`gh issue view 963`: OPEN). So these differences come from the plan's own edits, which is the point.

**2. Breadth with mechanisms, not just coverage.** Fourteen findings across Tasks 1 to 12, 14 and 15. The Medium ones are defects in how the plan's own steps interact, each traced in code:
- F2: the rename rule in Task 10 turns a true sentence into a false one that reaches the handoff (strengthened below).
- F3: Task 7 (`Depends on: Task 5`, plan line 102) builds check 21 against a sentence that only Task 9 gives, and only "for example" (plan line 127).
- F4: the owner table keeps the 6 Dec comparison, which overwrites (below).

**3. F2 now has a verified in-handoff instance (not one my card cited).**
- `xlink/XLINK-21.md:629` ("Decision context to carry") says "Different owners (Clay holds #975, William holds #1082)". It flows through `scripts/apply-xlink.sh:84-94` into `plan/work-map/connected.tsv` and appears in the published `H/stories/975.md:36` and `H/stories/1082.md:36`.
- The "(Owner, Iteration 4)" labels in those same lines regenerate from `plan/SPLIT-ALL.tsv` (`apply-xlink.sh:92`), but the prose does not. A plain rename gives "Different owners (Clay holds #975, Clay holds #1082)", which is false.
- Check 15 cannot catch it: its pattern at `scripts/check-workmap.py:244-245` needs a name straight after the bracket and then "," or "and", but the text has "Clay holds #975,". Plan line 144 (Task 10 acceptance) passes anyway.

**4. F4 is real and checked against data.** `snapshots/before-refresh-6dec/iteration-4-files/stories.json` lists #313 and #618 as William (epic E4) and #825 as Clay. The code at `scripts/by-owner-table.py:46-47` sets "moved to <owner> 6 Dec" whenever that snapshot's owner differs. Task 9 (plan line 127) says to add a 15 Dec comparison "first" and "then keep the existing 6 Dec comparison", without saying which wins. If the kept 6 Dec test runs last, #313 and #618 print "moved to Clay 6 Dec", which is false (they moved 15 Dec). The legend at `by-owner-table.py:28` lists only the 6 Dec label.

**5. Independent confirmation of the plan's counts and a useful negative result for the other card.**
- `plan/SPLIT-ALL.tsv:171-194` holds exactly 24 William Iteration 4 rows, and `:195-208` the 14 Later ones.
- `william-removal/reassign-rows.tsv` has 23 rows (lines 1-18 `clayphi`, 19-23 `ironbelly`), with #376 and #1261 on lines 17 and 18.
- `apply-log.md:718-719` logs #376 and #1261 as "read back OK", and `:720-724` logs the five board moves.

### Weaknesses in Variant 2 (numbered, each with file:line evidence)

**1. Its one blocking finding is graded Blocking (Missing) on a gap that changes nothing.**
- I read the seven facts live with the session login (read-only GraphQL, same query shape as `scripts/apply-iter4.sh:71`; `gh auth status` shows the token scopes include `project`):
  - #869, #971, #993, #994, #995: state OPEN, assignee `clayphi`, Project 2 Iteration "Iteration 5".
  - #376: OPEN, `clayphi`, Iteration 4.
  - #1261: OPEN, `clayphi`, no Project 2 item.
- These equal what the plan assumes and what `apply-log.md:718-724` logged on 15 Dec. `plan/SPLIT-ALL.tsv:1` already has #376 as Clay, and #1261 is not a plan story (the card agrees, `variant-2-original.md:36`).
- Under the grading rule, Blocking needs a named decision, number, acceptance check or required behaviour that changes when the text is corrected, or a reason that is false or unsupported. Adding the read changes none of them. Task 4's decision rests on the brief (`source.md:13`) and the membership model, and its stated reason is supported by `apply-log.md:720-724`. That is a Medium verification gap, not a Missing deliverable.

**2. It misreads plan line 68.**
- The card says the plan "expressly says that no script reads the board's Iteration field, but then removes the five stories based on that field" (`variant-2-original.md:37`).
- The plan says no script models membership from the board field, and it is right about that. I grepped the rebuild chain (`split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py`) and both checks (`check-workmap.py`, `check-handoff-regressions.py`) for `board.tsv`, `board-items`, `"Iteration"` and `projectItems`: no hit. `check-workmap.py:68` reads only `number,state,createdAt,milestone`.
- The five stories do not leave because of the board value. They leave through a new input file `plan/moved-later.tsv` that `split4.sh` will read (plan lines 68 and 81). The board move is the stated reason.
- Fairness note: `scripts/prepare.sh:26` and `scripts/rec-fragments.sh:66-67` do read `.iteration`, from `board-items-raw.json` (pulled 2026-12-06T16:25:02Z, `PULL-TIME.txt`). They are outside the rebuild chain, so plan line 68 is loose but not wrong for the scripts the plan changes.

**3. Rows 376 and 1261 are inflated into "two completed owner changes unverified".**
- Neither row changes any output: #376 is Clay before and after (`SPLIT-ALL.tsv:1`), and #1261 is in no plan file. Plan line 50 says exactly this, and the card does not dispute it (`variant-2-original.md:36` only says neither row is in the plan's live-refresh selection).
- Their live read-back is on disk (`apply-log.md:718-719`, "read back OK"), and my live read agrees.

**4. It endorses the step that cannot pass.** Its "Checked and holds" lists plan lines 165-185 (the comparison and the fresh review) and 203-209 (the publication boundaries) as holding (`variant-2-original.md:65-67`). It never tests Task 15's line 206 against what the rebuild will produce. The card says it ran nothing (`variant-2-original.md:80`), which is why it could not see the renumbering. Two findings against a 210-line plan with 15 tasks leave Tasks 1, 2, 5 to 12, 14 and 15 without a finding, although all of them except Task 11 have a defect I confirmed in the code (see the table).

**5. Its second finding is not a plan defect.** F2 is about a gap in the review team's coverage matrix, `artifacts/reflect-1/reviewer-briefs/reviewer-2.md:481-547` (I did not read that file; unchecked). The plan does retain the escalation to the coordinator (plan line 180). The sentence at `source.md:9` is a role line, not a deliverable. A finding about a review input is not a finding against the plan.

**6. Its own limits weaken its certainty.** It states that it did not certify the claimed equality of the published and planning copies (`variant-2-original.md:80`). I ran `diff -rq` between them: IDENTICAL. A check it left open was cheap.

### Concessions

1. **Wrong citations in my card, corrected:**
   - F4: `by-owner-table.py:503-504` and `:485` do not exist (the file has 52 lines by `wc -l`; the calibrator said 53). The overwrite is lines 46-47, the legend line 28, the baseline path line 14.
   - F1: `work-map.sh:47` should be line 60 (the `ii` rule). My `work-map.sh:56-70` range is loose: the key is line 60, the feature order lines 62-66, the id line 83.
   - F7: `split4.sh:1` should be line 2 ("among Ryan, Clay and William"); line 3 is the Leandro sentence that also names William.
2. **F1 overstated in two places.**
   - "Ryan shifts the same way": Ryan's feature numbers do not change in my recomputation. Only story ids inside two features (subject 15 and subject 11) and order numbers after the first of them change (30 of 45 stories).
   - "Task 12 cannot pass": Task 12 ends with "a differing file that fits none of these is investigated before moving on" (plan line 165). That clause lets Task 12 proceed. What cannot pass as written is Task 15 line 206, and Task 12's "classified" in six named classes (line 171) if the six are read as closed. The clause also gives no outcome, and it is written for rare exceptions, not for about 85 of 103 stories. My grade stays Blocking (Decision) because the acceptance check at line 206 would have to be rewritten. A reasonable reader could grade it Medium on the argument that an executor will simply add a seventh class. I think that is likely, but the plan does not say it, and an executor who "fixes the cause" of 85 unexplained differences might try to pin the feature order. That last point is my inference, not something I verified.
3. **F2: my seven cited lines are the wrong evidence.** `XLINK-21.md:276, 532, 644`, `XLINK-22.md:124, 148`, `XLINK-19.md:348` and `XLINK-08.md:308` are "Direction and reason" or similar fields. I confirmed `plan/work-map/connected.tsv` has no "Clay holds #733" text, so I have no evidence that those lines reach the handoff. The instance that does reach it is `XLINK-21.md:629` (not in my card). The plan's own neutral-wording spots (XLINK-21 about line 524, XLINK-22 lines 52 and 60) do not hold "Different owners" sentences at all: I read them, and they are about #958 and #1150 and about "Ryan takes it, or William merges it first". So the plan's exception list misses the real instance.
4. **F5 is conditional, not shown.** `git ls-tree origin/integration .dev/iterations/iteration-4/` (last fetched ref `f718c22af`, 15 Dec 10:16 -0500, `git rev-list --count HEAD..origin/integration` = 0) shows only README.md, RYAN-BOARD-ACTIONS.md, WORK-MAP.md, epics, features, stories, stories.json, work-map.json. There is no `progress` path today. The template does tell leads to create one (`templates/EPIC-FILE-TEMPLATE-4.md:10`). The data-loss case needs someone to merge a progress file before Task 15's fetch. The plan's AC "only under `.dev/iterations/iteration-4` and `.dev/tasks`" (line 206) would pass a deleted progress file, while the "fit the classes" clause would flag it.
5. **F6 was inconsistently graded in my card** (Grade Medium, Label LOW, block severity MAJOR). The right grade is Note: the override reason lives only in `plan/person-overrides.tsv` and the `rule` column of `plan/SPLIT-ALL.tsv`, and the old reason for #10505 ("needs host investigation") appears in 0 files of `H`.
6. **F8 should be dropped.** #857 and #878 are CLOSED with no assignee (live `gh issue view`), are not in `key-map.tsv`, and Task 10 (plan line 140) already says a history-only mention that does not reach the handoff may stay if listed with a reason.
7. **F10: the class label "Regression" is wrong**; it is a wrong statement in the plan (`check-workmap.py:294` is the single `apply-xlink.sh` call; the docstring at `:6` says twice). The class values `missing` on F5 and F8 are not in the allowed set (diff analysis S-003).
8. **My card did not read the board field or rows 376 and 1261 live.** It accepted the counts from files. That is the gap the other card found, and the cheap fix is worth adding at Medium.
9. **A weakness of method:** my F1 figures are a recomputation of the ordering rule, not a run of the scripts (I may not write into the planning folder). It reproduced 125 of 129 published story ids, so the counts are indicative. The direction of the finding does not depend on the exact numbers: two new Iteration 4 features for Clay are enough to renumber later ones.

### Shared assumptions (A-001, A-002, A-003: ACCEPT, REJECT or QUALIFY, with evidence)

**A-001 (the published folder in the worktree equals origin/integration's folder at publish time): QUALIFY.**
- Holds today. `git rev-list --count HEAD..origin/integration` prints 0, `git log HEAD..origin/integration -- .dev/iterations/iteration-4` prints nothing, and `diff -rq plan/work-map/iteration-4 H` prints nothing (I ran it: IDENTICAL).
- It rests on a local ref last fetched at `f718c22af` (15 Dec 10:16 -0500). Task 15 fetches again (plan line 203) and rebases if the ref moved, so a later change to the folder would arrive in the rebase. But Task 12's comparison (plan line 165) has already been done against the older copy and is not repeated, and a handoff change landed by someone else (for example a lead's progress file, `EPIC-FILE-TEMPLATE-4.md:10`) would fall under the delete-copy of line 203. So the assumption is true now and unguarded later. This ties to my F5 (Medium, consumer-unknown). The risk is low today.

**A-002 (the rebuild differs from the published copy only by the plan's own edits and build stamps): QUALIFY.**
- The "no outside drift" half is true. No generator input is newer than the 7 Dec build (`find plan scripts templates xlink overlap cards key-map.tsv open-issues-raw.json -newer plan/work-map/iteration-4/README.md` listed only `scripts/check-handoff-regressions.py`). The one live-read build input, `plan/work-map/ext-open.tsv` (written by `scripts/mapinputs.sh:31-36`), holds #963 and `gh issue view 963` says OPEN, so no Starts line changes for outside reasons. `epic-files4.py:60` reads the default branch, which is stable. The published and planning copies are identical.
- The implication that the six classes cover "the plan's own edits" is false. The plan's own edits put 21 Iteration 4 stories into new epics (19 of William's that stay, 13 Clay and 6 Ryan, plus the 2 Coder stories) and push five to Later, which renumbers features, story ids and order numbers (my F1 recomputation). So A-002 supports my F1 rather than weakening it. Drift from outside would add more unclassifiable files, but it is not needed to produce them.

**A-003 (the session login can read the board Iteration field of Project 2 read-only): ACCEPT.**
- `gh auth status`: active account `clayphi`, token scopes `gist`, `project`, `read:org`, `repo`, `workflow`.
- I ran a read-only GraphQL query for seven issues (same shape as `scripts/apply-iter4.sh:71`, `fieldValueByName(name:"Iteration")` on the issue's project items). It returned values (the five are "Iteration 5"). So Variant 2's fix is feasible as written.
- Caveat: this login is the one the planning scripts used for earlier reads. A different login in the executor's session might lack the `project` scope. The plan should say to record "not readable" in the result file rather than fail.

### Proposed grade per finding (one row per finding of BOTH cards: card, id, your grade Blocking/Medium/Note/Drop, one-line reason, corrected evidence file:line)

Paths are in the planning folder unless marked "plan" (plan file) or `H` (published handoff).

| Card | Id | Grade | One-line reason | Corrected evidence |
|---|---|---|---|---|
| 1 | F1 | **Blocking (Decision)** | A named acceptance check (Task 15 line 206, and the "classified" criterion of Task 12 line 171) cannot hold on a correct rebuild: Clay gains two feature files (subjects 12 and 9), features from the old F5 onward renumber, and about 85 of 103 same-owner story files change order number or id. Narrowed: Task 12 survives through its "investigated" clause; Task 15 has none. | plan 165, 171, 206; `scripts/work-map.sh:60`, `:62-66`, `:83`; `plan/work-map/feature-order.tsv` (0 bytes); `scripts/epic-files4.py:86`, `:244-259`; `templates/STORY-FILE-TEMPLATE-4.md:6`; `plan/SPLIT-ALL.tsv:171, 174, 177, 191`; `plan/work-map/work-map.json:6674-6676`; `ls H/features` (E2-F1 to E2-F13) |
| 1 | F2 | Medium | The rename rule makes "Different owners (Clay holds #975, William holds #1082)" false and it reaches the handoff; check 15 and Task 10's acceptance cannot catch it. The seven XLINK lines my card cited are not shown to reach the handoff. | `xlink/XLINK-21.md:629`; `H/stories/975.md:36`; `H/stories/1082.md:36`; `scripts/apply-xlink.sh:84-94`; `scripts/check-workmap.py:244-245`; plan 140, 144 |
| 1 | F3 | Medium | Check 21 is built against a sentence that only Task 9 gives, and only "for example"; Task 7 depends only on Task 5. It surfaces at Task 12 and costs one rework loop, so it is the weakest Medium. | plan 102, 104, 127 |
| 1 | F4 | Medium | The kept 6 Dec comparison can overwrite the 15 Dec label; with the snapshot's owner for #313 and #618 being William, they would print "moved to Clay 6 Dec". The output is a planning-folder table, not part of the handoff. | `scripts/by-owner-table.py:14`, `:28`, `:46-47` (card's 503-504 and 485 do not exist); `snapshots/before-refresh-6dec/iteration-4-files/stories.json` (313 William, 618 William); `plan/person-overrides.tsv:37`; plan 127 |
| 1 | F5 | Medium (consumer-unknown) | The delete-copy has no guard for files the generator does not write. Not shown to bite today: last fetched `origin/integration` has no `progress` path. | plan 203, 206; `templates/EPIC-FILE-TEMPLATE-4.md:10`; `git ls-tree origin/integration .dev/iterations/iteration-4/` (`f718c22af`) |
| 1 | F6 | Note (down from Medium) | The reason text for the two Coder rows is inaccurate, but it stays in `plan/person-overrides.tsv` and the SPLIT-ALL rule column; no published file carries an override reason. | plan 45; `source.md:12`; `plan/SPLIT-ALL.tsv:39, 48`; `grep -rl 'needs host investigation' H` prints nothing |
| 1 | F7 | Note | `split4.sh` line 3 names William and is not in Task 5's reword list; Task 5's grep acceptance will flag it and the executor fixes it in the same run. | `scripts/split4.sh:2` (card said 1) and `:3`; plan 81, 84 |
| 1 | F8 | Drop | #857 and #878 are CLOSED, unassigned, not in `key-map.tsv`; Task 10's kept-history clause already covers these two mentions. | `xlink/XLINK-05.md:44`, `:303`; plan 140 |
| 1 | F9 | Note | The file key `number` (10505) differs from the repository number `origNumber` (505); assignee objects hold only `login`; the author lines 10955 and 10989 are `swill-ib` today. An executor hits the first as an error and fixes it. | `open-issues-raw.json:5571`, `:5576`, `:10955`, `:10989`; plan 57-60 |
| 1 | F10 | Note | Plan says `check-workmap.py` runs `apply-xlink.sh` twice; the code runs it once (docstring says twice). Class label "Regression" was wrong. | `scripts/check-workmap.py:6`, `:294`; plan 31 |
| 1 | F11 | Note | Task 8 counts distinct epics where Revision 1 says distinct owners; equal today. | plan 116; `source.md:38`; `scripts/epic-files4.py:100` |
| 1 | F12 | Note | Editing `templates/QA-CHECKS-WORKMAP.txt` is not in the brief and the acceptance covers only two of its William rules, so other William lines stay. | `templates/QA-CHECKS-WORKMAP.txt` lines 6, 9, 10, 11, 13, 14; plan 104, 109 |
| 1 | F13 | Note | Cross-notes lines still tell staying stories to run in sequence with #869, which is Later; harmless, say so in the result file. | `scripts/mapinputs.sh:48`, `:57`, `:58`, `:62`; plan 93 |
| 1 | F14 | Note | Task 14 fixes the entry date as "Tue 15 Dec 2026"; if the run is on another day the entry is wrong. This session's own context shows both 16 Dec and 15 Dec as "today". | plan 193 |
| 2 | F1 | **Medium** (not Blocking) | A real verification gap: the plan states the board move as fact and never reads it. But all seven facts are true now (live read: five at Iteration 5 and `clayphi`; #376 `clayphi`, Iteration 4; #1261 `clayphi`, not on Project 2), they are logged (`apply-log.md:718-724`), and no output, number or check depends on the board value. Sub-part rows 376 and 1261: **Note** (no plan output depends on either). | `source.md:11-13`; plan 57-62, 68-73; `william-removal/reassign-rows.tsv:17-18`; `apply-log.md:718-724`; `william-removal/PLAN.md:262`; `scripts/check-workmap.py:68` (no board read) |
| 2 | F2 | Note (Drop is acceptable) | A gap in a review input (the coverage matrix), not in the plan; the plan keeps the coordinator escalation. I did not read the matrix file (unchecked). | `source.md:9`; plan 180; `artifacts/reflect-1/reviewer-briefs/reviewer-2.md:481-547` (not read) |

**On the contested point 6a, in one line:** F1 is not wrong. It is Blocking (Decision) because Task 15 line 206 would have to be rewritten, and Task 12's "investigated" clause (plan line 165) only saves Task 12, not Task 15.

**On the contested point 6b, in one line:** the other card's F1 is Medium. No script or check reads the board Iteration field in the rebuild chain or in `check-workmap.py` or `check-handoff-regressions.py` (grep, no hit); the only scripts that read it (`scripts/prepare.sh:26`, `scripts/rec-fragments.sh:66-67`) read the 6 Dec snapshot `board-items-raw.json` and are not part of the rebuild.
