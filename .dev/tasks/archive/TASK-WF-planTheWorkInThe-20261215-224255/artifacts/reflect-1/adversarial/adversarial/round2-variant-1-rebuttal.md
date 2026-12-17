## Variant 1 Rebuttal

### Response to criticisms

Paths: `PF` is `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/`, `H` is the published handoff `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/iterations/iteration-4/`, "plan" is the plan file. Everything I ran this round was read-only.

**1. F6 (Coder reason): conceded. It stays Medium (weak), not Note.**
- Variant 2 is right that the false reason lands in two planning files, not one. `scripts/mapinputs.sh:11` copies the whole SPLIT-ALL row, rule column included, into `plan/min50/SPLIT-S.tsv`. I confirmed the copy (`head -2 plan/min50/SPLIT-S.tsv` shows the 6 Dec rule text in column 4).
- It still reaches no published file. The old rule of #10505 ("needs host investigation") is in 0 files of `H`, and I found no script that prints that column into a report (`plan/min50/EXPANDED-PROPOSAL.md` does not exist in the planning folder, so I could not check it).
- Under the grading rule, a false statement that nothing named rests on is Medium, and a wrong label on a true statement is Note. A reason that says "William's work was reassigned" about two stories that were Clay's is a false statement. So I withdraw my downgrade. The cost to repair is one reworded string (plan line 45).

**2. F8 (stories with no new owner): conceded to Note, not Drop.**
- Variant 2 is right on the text. `xlink/XLINK-05.md:44` ("William writes the check so it scans the live folder ...") is a recommended action about #878 and #877, not history. Plan line 140 only lets "a mention that is only history" stay. My Round 1 claim that the kept-history clause "already covers" it was too generous.
- The facts that keep it small: #857 and #878 are CLOSED with no assignee (live `gh issue view`), are not in `key-map.tsv`, and the sentence is in 0 files of `H` and 0 rows of `plan/work-map/connected.tsv` and `questions.tsv`. So no agent reads it. What is missing is a rule for a mention that is neither history nor about a story with a new owner. The executor must edit it or list it as kept with a reason. Note.

**3. F2 evidence: Variant 2's own grep settles which instance to cite. The merged finding should cite `XLINK-21.md:629` and its published copies, and list the other eight as planning-folder text only.**
- I extracted the exact sentence from `H` with `grep -rhoi`. The only "different owners" sentence that names William is "Different owners (Clay holds #975, William holds #1082)", six matching lines in seven files: `stories/975.md:36`, `stories/1082.md:36`, `epics/E2-clayphi.md:1168`, `epics/E4-swill-ib.md:174`, `WORK-MAP.md`, `stories.json`, `work-map.json`. Variant 2's list matches mine, with `work-map.json` and `stories.json` added.
- `XLINK-21.md:428` ("Different owners (William holds #1082, Clay holds #1086)") is a "Direction and reason" line. `grep -c` finds it 0 times in `connected.tsv` and 0 files of `H`. The same is true of the sentences at `XLINK-21.md:276, 532, 644`, `XLINK-22.md:124, 148`, `XLINK-19.md:348` and `XLINK-08.md:308`: I searched for each sentence's distinctive text in `H` and in `connected.tsv`, and found none (checked for `:276, 532, 124, 148, 348`; `:644` and `:308` follow the same field type but I did not search their text separately, so label them unchecked).
- Variant 2's list of nine (and my list of seven) therefore mixes one handoff-reaching sentence with eight that only live in the planning folder. Task 10 still edits those eight, so they matter for planning-file quality, but the Medium grade rests on the one that reaches agents. Recommended citation: `XLINK-21.md:629`; `stories/975.md:36`; `stories/1082.md:36`; `scripts/apply-xlink.sh:84-94`; `scripts/check-workmap.py:244-245`; plan 140 and 144.

**4. Class labels: my Round 1 concession on F10 (and on `missing`) is withdrawn.**
- I read `artifacts/reflect-1/reviewer-briefs/reviewer-1.md` line 12. It defines Regression as "plan contradicts the source or a real file", and it lists "missing" as an allowed class ("a source requirement the plan does not cover"). It also lists Drift, Necessary and Authorized.
- F10 says the plan states `check-workmap.py` runs `apply-xlink.sh` twice while the real file runs it once (`scripts/check-workmap.py:294`; docstring at `:6`). That is a plan statement contradicting a real file, so Regression fits the brief that the card was written under. `missing` on F5 and F8 also fits that brief. My Round 1 text and the diff analysis (S-003) judged the labels against a different taxonomy. The post-execution taxonomy in the sc-reflect skill (not read by me this round: unchecked) may call Regression a post-execution class. If the merge uses that taxonomy, the label would change but not the grade. Labels never set the grade.
- Remaining real inconsistency: F6 has Grade Medium, Label LOW and block severity MAJOR. I keep that concession.

**5. Variant 2's rows 376 and 1261: drop them, and do not keep them inside the Medium.**
- I agree with Variant 2's own reading. Both are OPEN and `clayphi` (my live read and theirs). #376 is Clay in `plan/SPLIT-ALL.tsv:1`; #1261 is in neither SPLIT-ALL nor `key-map.tsv`. The raw snapshot gives #376 an empty assignee list, and check 11 only fails when a raw assignee maps to a different person, so an empty list cannot fail it (`scripts/check-workmap.py:223-232`). The facts are logged with read-back at `apply-log.md:718-719`.
- Keeping them in the finding would put a part into the Medium that changes no output. The merged Medium should be about the board value alone, with this fix: one read-only query for the five stories (the shape at `scripts/apply-iter4.sh:71`) saved to `./artifacts/`, or a reworded "What I could not verify" line.

### Updated assessment of Variant 2

Variant 2's Round 1 moved a long way toward the evidence, and I credit it for that:
- It lowers its own F1 to Medium and drops the rows 376 and 1261 part. That matches what the files and the live board show.
- It independently confirms my F1. Its replay of the ordering rules gives Clay two new published feature files and 40 of Clay's 71 Iteration 4 stories under a new feature id, and Ryan with unchanged feature ids but shifted story ids. This agrees with my recomputation (Clay features 13 to 15, only F1 to F4 keep ids, Ryan feature ids unchanged) and with my Round 1 concession on Ryan. Our per-story counts differ (its 40 of 71 counts all Clay stories by feature id; my 51 counts same-owner stories by feature or story id and my 85 by order number), because we count different sets. Both are simulations of the awk rules, not runs of the real scripts, so the real run should set the exact numbers.
- It also grades F1 Blocking (Decision) and names the same narrowing I did: Task 12 survives through its "investigated" clause, Task 15 line 206 does not.

One new point of its own is correct and I accept it. Plan line 203 tells the executor to list, under "What I could not verify", "the live board read only through the checks". I searched the rebuild chain and both checks and found no script that reads the board Iteration field, so that wording is wrong as written. It also shows the plan knows the board is unread, which is why this stays Medium: the gap is disclosed, only worded badly.

Where Variant 2 is still weaker:
- Its "Card 1 has three wrong citations" is fair, and I conceded them. Its own F8 row leaves `XLINK-05.md:44` unchecked, which I checked above.
- Its Round 1 says the plan fails on my F1 alone, and its own card still has only two findings across 2 of 15 tasks. It confirmed my findings F2, F3, F4, F7, F10, F12 and F13 without adding any in Tasks 1 to 12 of its own.
- Its F2 (the supervision row) remains a finding about a review input, not about the plan. Note at most.

### New evidence

1. **Exact reach of the owner-difference sentences (all read-only).** In `H`, the only "different owners" sentence naming William is "Different owners (Clay holds #975, William holds #1082)" (seven files, listed above). Eight other XLINK sentences with the same wording are not in `H` or in `plan/work-map/connected.tsv` (see response 3 for which I searched). This narrows my F2 to one reaching sentence plus a planning-file clean-up, and it shows the plan's Task 10 neutral-wording spots (XLINK-21 about line 524, XLINK-22 lines 52 and 60) contain no "different owners" phrase (grep count 0 on each line), so they point at the wrong lines.
2. **The rebuilt epic file will not carry the E4 copy.** The same sentence sits in `epics/E4-swill-ib.md:174`, which the rebuild deletes, and in `epics/E2-clayphi.md:1168`, which stays. After the rename the E2 copy is the one that becomes false. Task 15's acceptance sees only the deleted file.
3. **Reviewer brief definitions.** `artifacts/reflect-1/reviewer-briefs/reviewer-1.md` line 12 defines the allowed classes (Regression, Drift, Necessary, Authorized, "missing") and the grades (Blocking, Medium, Note). My F10 "Regression" and F5 and F8 "missing" were within that brief.
4. **Plan line 203 wording.** "the live board read only through the checks" (Task 15, "What I could not verify") is not supported: no check or script in the chain reads the board Iteration field (grep over `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py`, `check-workmap.py`, `check-handoff-regressions.py` for `board.tsv`, `board-items`, `"Iteration"` and `projectItems`: no hit). Credit to Variant 2.
5. **Live board and owners, unchanged from Round 1.** #869, #971, #993, #994 and #995: Project 2 Iteration "Iteration 5", assignee `clayphi`, OPEN. #376: `clayphi`, Iteration 4. #1261: `clayphi`, no Project 2 item. Both cards' live reads agree, so the plan's facts are true today.

### Final grade per finding

| Card | Id | Grade | One line |
|---|---|---|---|
| 1 | F1 | Blocking (Decision) | Task 15 line 206 (and the "classified" criterion at line 171) cannot hold: Clay gains two feature files, features renumber, many same-owner story files change order number or id. Both advocates agree; Task 12 itself survives via its "investigated" clause. |
| 1 | F2 | Medium | The rename makes "Different owners (Clay holds #975, William holds #1082)" false in seven handoff files; cite `XLINK-21.md:629`, `H/stories/975.md:36`, `H/stories/1082.md:36`; the other eight sentences stay in the planning folder. |
| 1 | F3 | Medium | Check 21 is built on a sentence only Task 9 gives; no dependency edge; surfaces at Task 12 (weakest Medium). |
| 1 | F4 | Medium | The kept 6 Dec comparison can overwrite the 15 Dec label (#313, #618); citations `by-owner-table.py:14, 28, 46-47`. |
| 1 | F5 | Medium (consumer-unknown) | Delete-copy has no guard for files the generator does not write; no `progress` path on `origin/integration` today. |
| 1 | F6 | Medium (weak) | Conceded: the false Coder reason sits in `plan/SPLIT-ALL.tsv` and `plan/min50/SPLIT-S.tsv`, not in the handoff. |
| 1 | F7 | Note | `split4.sh` line 3 (not line 1) names William and is not in the reword list; the executor fixes it at the grep check. |
| 1 | F8 | Note | Conceded from Drop: `XLINK-05.md:44` is an obsolete recommendation, not history, about closed stories; in 0 handoff files. |
| 1 | F9 | Note | Plan key `number` versus repository `origNumber` for the Coder entries; assignee shape; pinned author lines. |
| 1 | F10 | Note | Plan says `apply-xlink.sh` runs twice; code runs it once. Class Regression stands under the review brief. |
| 1 | F11 | Note | Distinct epics versus distinct owners; equal today. |
| 1 | F12 | Note | `templates/QA-CHECKS-WORKMAP.txt` edit is outside the brief; acceptance covers only two of its William rules. |
| 1 | F13 | Note | Cross-notes still tell staying stories to run in sequence with #869, now Later. |
| 1 | F14 | Note | Task 14 fixes the entry date as "Tue 15 Dec 2026". |
| 2 | F1 | Medium | The plan states the board move as fact and never reads it, and plan line 203 says the board is read "through the checks" when no check reads it. The facts are true today. Rows 376 and 1261 are dropped from this finding. |
| 2 | F2 | Note | Traceability row in a review input, not a plan defect; plan line 180 keeps the coordinator escalation. |
