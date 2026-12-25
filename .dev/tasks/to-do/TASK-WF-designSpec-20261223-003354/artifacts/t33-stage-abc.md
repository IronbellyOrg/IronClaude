# Study handoff-1402-20261224e: result (Tasks 33 and 34, stopped early)

## In plain words

Background: this study compared AI models for the three jobs of the `/sc:handoff` command (reading a long session log, writing the handoff document, reviewing it), on made-up logs. It was stopped before the rounds that run the whole command.
**The finished handoff document was not measured from start to end, and no real run on a medium log published one.**
What each answer does (the reviewer-list change; the time limits and Haiku settings changed later, see "Changed after the study"):
- Accept: Grok no longer reviews. The other reviewer pair is then fixed, with no spare for those two seats.
- Reject: Grok stays a reviewer. Its study replies took 190 to 330 seconds (median 228) and the limit is now 240, so many would be dropped as late.
Risks: the recount that supports the change was chosen after the results were seen, on 2 small logs with one reply each; it counts missed facts only, not wrong claims.

## What ran and what did not

Study folder (private, not committed): `/home/coder/.cache/handoff-eval/handoff-1402-20261224e`. Both locks: root `e24a2847d64a7f673acad1f6a9cd7a69f73a79cb5a0bb9affe28e92ee0ac900a`; `eval verify` passed at the end of the study, before the seat list was changed. The end-of-study scan of 18 study files and 25,503 run files found 0 secret-pattern hits and 0 of the 39 planted canaries; there is no quarantine folder. The coordinator made all runs on 2026-12-24.

| Step | What it did | Input tokens | Outcome |
|---|---|---|---|
| Page trial | 8 reader calls, one large part | 375,588 | all 8 opened all 6 pages |
| Start-up checks (Stage 0) | identity, long text, parallel calls, judges, access | 5,477,564 | passed; 3 models changed a word or line when copying a page |
| Reader screen | 8 readers, 2 small logs | 2,972,295 | 16 runs, 0 invalid |
| Reader final (A) | 2 readers, 4 medium logs, twice | 12,858,837 | 16 runs, 0 invalid |
| Writer screen | 8 writers, 2 small logs | 1,113,885 | 16 runs, 0 invalid |
| Writer final (B) | 2 writers, 4 medium logs, twice | 1,335,173 | 16 runs, 0 invalid |
| Review-only round | 23 reviewer groups, 2 small logs | 10,462,654 | 46 replies, 0 invalid |
| Full rounds (C, F), real command (P) | not run | 0 | stopped |

Total of the steps above: 34,595,996 input tokens.

Why it stopped (coordinator, 2026-12-24, on the recommendation of the Decide process, high confidence, no owner question; its folder is `.dev/decide/20261224T233241Z-issue-1402-round-c` in the coordinator's checkout), verbatim: "STOP the study. Do not run C or F. Reason: round C cannot change a seat (P07's Grok replies are far over the 96 s gate) and the writer gpt-6.1-sol already scored 1.000 before any review."

## First choices and weak backups

Score below means KFR: the weighted share of the planted key facts that were kept.

- **Reader: `claude-haiku-5-5`, by the tie rule.** `qwen4-max` scored 0.985 and Haiku 0.919 over 8 runs each. The plan counts a gap under 0.10 as not told apart, then picks by fewer invalid calls (0 each) and by model name. Qwen was higher in 5 of the 8 pairs, equal in 3, never lower. Haiku fell back to the program's stand-in on 3 of 96 parts (Qwen on none), and one of its runs scored 0.588. Qwen is in no seat list of the command (an owner decision), and this result does not change that.
- **Writer: `gpt-6.1-sol`.** 1.000 against 0.990 for `muse-ember-1.1` over 8 runs each, no gate failure. This is the document before any review.
- **Weak backup: `grok-4.7` as writer** (third in the command's writer list). It missed the 120 second writer limit on both small cases: all four drafts took 179 to 367 seconds, so it scored 0.000. The replies had text; the result is about speed.
- **Weak backup: `gpt-6-luna` as reader** (fourth in the command's reader list). The weakest reader: 0.578, with 3 of its 8 parts replaced by the stand-in.
- Citation-precision gate (G4) failures in the writer screen: Luna 1, Spark 1, `muse-wonder-1.0` 2 (Wonder is second in the writer list).
- Page copies in the start-up checks, 240 lines: Haiku dropped one line and two words, Luna completed one cut-off word, Ember changed one word; six others copied exactly. The coordinator ruled that nothing changes because of this.

## Recount done after the results were seen

**This group was never in the study's list of reviewer groups. It was recounted after the results were seen, so it is weaker evidence than a listed group.** No model was called: the three models' saved replies of the review-only round were added up.

Group: `muse-wonder-1.0` (support lens), `claude-haiku-5-5` and `muse-ember-1.1` (coverage and operations lenses). The command seats the last two in either order, so both orders were counted. Both orders named 15 of 15 missing facts on each of the 2 small logs: 30 of 30.

| Model, lens | Log s01: facts named of 15 | Log s02: facts named of 15 |
|---|---|---|
| Wonder, support | 1 | 1 |
| Haiku, coverage | 15 | 14 |
| Haiku, operations | 2 | 0 |
| Ember, coverage | 14 | 14 |
| Ember, operations | 1 | 1 |

The coverage seat does nearly all of the finding. Reply times in that round: Wonder 23 to 55 seconds, Haiku 36 to 66, Ember 27 to 57, all under the 96 second adoption gate. In the start-up checks one Haiku reply on a larger paged log took 333 seconds.

## Proposed change to the reviewer list

Remove `grok-4.7` from `reviewer_rb` in `src/superclaude/cli/review/data/handoff-roles.default.json` (made in this branch).

- With a `gpt` or `grok` writer the reviewers are then `muse-wonder-1.0`, `claude-haiku-5-5` and `muse-ember-1.1` every time. `muse-spark-1.3` stays the spare for the first seat only.
- **The two other seats have no spare:** if Haiku or Ember fails, that seat stays empty.
- At the time of the study the limit was 120 seconds and was not raised to fit Grok. Grok stays in the writer list.
- Unchanged by this: when the writer is a `muse` model, the review round gets no reviewer at all, because both first-seat models are `muse`.

## Changed after the study, from real runs of the command

Two real runs on medium log `m01` (2026-12-25) wrote no handoff document: the Haiku review did not finish within 120 seconds. The program counted 166.5 s with effort `high`, then 145.7 s with effort `medium` (the times below are counted the same way; the agent's own time is about 20 s less, and one single call at `medium` took 87 s). The writer's draft took 100 to 102 seconds of its 120 both times. In the study's start-up check one Haiku review on a paged log had already taken 333 seconds.

So the review limit is now 240 seconds and the writer limit 180 (coordinator, on the recommendation of the Decide process), the Haiku agent sets effort `medium`, and Grok stays out of the reviewers. A second attempt of a writer or reviewer is still limited to 120 seconds. The command can now read at most 18 log parts instead of 24; the full-size case has 16. The Haiku agent is also now named by family (`claude-gw-current-claude-haiku`, agent `handoff-claude-haiku`): it runs the newest Haiku, while the study measured 5.5 by its exact name.

A third run (01:13 to 01:26 UTC) finished both review rounds with no late reply: the Haiku reviews counted 126.6 and 121.1 s, so 120 s would have failed again; the draft took 102.7 s. It still wrote no handoff, by design: one blocking finding was open after the second and last round. The draft's next steps said to check the remote before retrying a failed `git push` of branch `violet-stoat-3b4d`, and no message of the person in the log approves a push (the only push is the agent's own failed command, log lines 1466 and 1467). The finding is correct. The same sentence was in the first draft; no first-round reviewer raised it, and a finding first raised in the second round cannot be repaired.

**So no real run of the command on a medium log has published a handoff yet:** two runs ran out of time under the old limits, one was refused for an open finding. Each left its draft in the run folder as `degraded-handoff.md`.

Possible follow-ups, not done: tell the writer that a next step may only ask the person before repeating an outward action; allow one repair for a finding first raised in the second round.

## Scorer changed after the study (pull request review, 2026-12-25)

The Augment review of pull request 1760 found that the scorer counted a negated command result ("did not pass") as the stated result. `_stated` in `eval/score.py` now ignores a result word right after "not", "never" or "n't". The scorer is a locked file, so `eval verify` of study e no longer matches, as after the seat-list change. The saved results below are the study's own and were not scored again. A text search of the private study folder for those three forms before "pass" or "fail" found them in 5 files, all reviewer findings or the raw replies that hold them; no scored summary or draft file contains them. Other wordings ("failed to pass") are still counted. The re-review of that fix found that two or more spaces between the negation word and the result ("did not  pass") still counted; a second change to `_stated` on the same day treats any run of whitespace as one space, so a marker written between the two words ("did not MARK pass") is now negated as well. The saved results were again not scored again.

## Results by stage

Every run of these rounds was valid and no model was unservable. "Invalid calls" counts calls that broke a rule. Intervals are 95%. Judges rate only the full rounds, so nothing here was judged. The served name `grok-4.7-build` counts as `grok-4.7`.

Reader screen (2 runs each):

| Reader | Invalid calls | Score (95%) | Gate failures |
|---|---|---|---|
| qwen4-max | 0 of 8 | 0.980 (0.980 to 0.980) | none |
| claude-haiku-5-5 | 0 of 9 | 0.961 (0.961 to 0.961) | none |
| gpt-6.1-sol | 0 of 8 | 0.961 (0.961 to 0.961) | none |
| grok-4.7 | 0 of 8 | 0.961 (0.961 to 0.961) | none |
| muse-ember-1.1 | 0 of 8 | 0.961 (0.961 to 0.961) | none |
| muse-wonder-1.0 | 0 of 8 | 0.961 (0.961 to 0.961) | none |
| muse-spark-1.3 | 0 of 8 | 0.833 (0.824 to 0.843) | none |
| gpt-6-luna | 0 of 12 | 0.578 (0.490 to 0.667) | none |

Reader final (8 runs each, label from the report code: adoptable):

| Reader | Invalid calls | Score (95%) | Gate failures |
|---|---|---|---|
| claude-haiku-5-5 | 0 of 105 | 0.919 (0.821 to 0.975) | none |
| qwen4-max | 0 of 98 | 0.985 (0.980 to 0.993) | none |

Writer screen (2 runs each, on Haiku's summaries):

| Writer | Invalid calls | Score (95%) | Gate failures |
|---|---|---|---|
| gpt-6.1-sol | 0 of 2 | 1.000 (1.000 to 1.000) | none |
| muse-ember-1.1 | 0 of 2 | 1.000 (1.000 to 1.000) | none |
| muse-spark-1.3 | 0 of 3 | 1.000 (1.000 to 1.000) | G4: 1 |
| muse-wonder-1.0 | 0 of 2 | 1.000 (1.000 to 1.000) | G4: 2 |
| qwen4-max | 0 of 2 | 1.000 (1.000 to 1.000) | none |
| claude-haiku-5-5 | 0 of 2 | 0.980 (0.980 to 0.980) | none |
| gpt-6-luna | 0 of 2 | 0.892 (0.882 to 0.902) | G4: 1 |
| grok-4.7 | 0 of 4 | 0.000 (0.000 to 0.000) | none |

Writer final (8 runs each, label: adoptable):

| Writer | Invalid calls | Score (95%) | Gate failures |
|---|---|---|---|
| gpt-6.1-sol | 0 of 8 | 1.000 (1.000 to 1.000) | none |
| muse-ember-1.1 | 0 of 8 | 0.990 (0.975 to 1.000) | none |

Review-only round (2 small logs). Each reviewer saw the program's facts-only draft; the score is how many of its missing facts the group's replies named. "Past row" is the group's row name and line in `.dev/eval-workspaces/tasklist-review-panel/20261111-a1/COMBO-REPORT.md`; Q1 to Q3 were added for this study and C1 is today's panel. No group got an adoption label: that needs the full round.

| Group | Models | Past row, line | Named of 30 | Line only | Slowest reply (s) |
|---|---|---|---|---|---|
| C1 | today's review panel | control | 30 | 0 | 330 |
| P02 | haiku, grok | c2-haiku-grok, 38 | 30 | 0 | 228 |
| P03 | luna, grok | c3-luna-grok-src, 120 | 30 | 0 | 228 |
| P07 | wonder, haiku, grok | n2-muse-haiku-grok, 19 | 30 | 0 | 330 |
| P13 | grok, ember, luna | e1-grok-ember-luna, 181 | 30 | 0 | 256 |
| P14 | haiku, ember, luna | e5-haiku-ember-luna, 184 | 30 | 0 | 66 |
| P15 | haiku, ember, terra | haiku + ember + terra, 216 | 30 | 0 | 66 |
| P17 | ember, terra | ember + terra, 213 | 30 | 0 | 57 |
| P20 | wonder, haiku, grok, terra | n2-terra (B3), 28, composition only | 30 | 0 | 330 |
| P21 | wonder, haiku, grok, sol | n2-sol (B3), 29, composition only | 30 | 0 | 330 |
| Q1 | wonder, qwen, haiku | added | 30 | 0 | 314 |
| Q2 | ember, qwen, luna | added | 30 | 0 | 314 |
| Q3 | haiku, qwen, ember | added | 30 | 0 | 314 |
| X2 | haiku, haiku, grok | r2-haiku2-grok, 17 | 30 | 0 | 330 |
| P11 | terra, wonder, haiku | b4-terra-muse-haiku, 118 | 28 | 0 | 38 |
| X1 | haiku, luna, luna | r1-haiku-luna2-src, 125 | 27 | 3 | 66 |
| X4 | haiku, luna, luna, grok | r4-haiku-luna2-grok, 43, composition only | 27 | 3 | 256 |
| X3 | luna, luna, grok | r3-luna2-grok-src, 121 | 21 | 9 | 330 |
| P08 | wonder, luna, grok | n3-muse-luna-grok-src, 127 | 16 | 14 | 330 |
| P12 | terra, luna, wonder | b4-terra-luna-muse, 119 | 16 | 14 | 66 |
| P16 | ember, luna | ember + luna (1x baseline), 209 | 16 | 14 | 66 |
| P18 | terra, luna, ember | terra-luna-muse-ember, 158 | 16 | 14 | 66 |
| P19 | wonder, luna | n5-muse-luna-src, 126 | 16 | 14 | 66 |

The round does not separate the 14 groups at 30 of 30. No group the command cannot run beat the one new group it can run (P07).

## Call times

Seconds per call in the study harness (screens and finals together; the start-up checks and page trial are left out). These are not the real command's times, and they are not the measured limits Task 34 asked for.

| Model | Reading: median / 90th percentile (calls) | Writing: median / 90th (calls) | Reviewing: median / 90th (calls) |
|---|---|---|---|
| claude-haiku-5-5 | 27 / 36 (114) | 34 / 44 (2) | 40 / 66 (6) |
| gpt-6-luna | 28 / 36 (12) | 28 / 33 (2) | 55 / 95 (6) |
| gpt-6.1-sol | 20 / 26 (8) | 58 / 65 (10) | 47 / 65 (2) |
| gpt-6.1-terra | not a reader | not a writer | 36 / 42 (6) |
| grok-4.7 | 66 / 118 (8) | 205 / 366 (4) | 228 / 330 (6) |
| muse-ember-1.1 | 10 / 12 (8) | 15 / 26 (10) | 42 / 57 (6) |
| muse-spark-1.3 | 52 / 84 (8) | 110 / 155 (3) | not seated |
| muse-wonder-1.0 | 12 / 20 (8) | 13 / 15 (2) | 35 / 55 (6) |
| qwen4-max | 30 / 38 (106) | 55 / 64 (2) | 141 / 314 (2) |

## What Tasks 33 and 34 can no longer meet

Task 33:
- The full round on the reviewer groups was not run, so there is no score of a finished document per group, no gate result per group, and no label "adoptable", "within noise" or "unservable" for a group.
- There is no comparison with control C0 (no review): C0 was never run.
- The reader round ran 2 repeats, not 3 (the study plan's own change).
- Met: the end-of-study scan found no secret and no canary; more than 15 groups of different models appear above with their past rows.

Task 34:
- Stage P (the real command on 4 medium logs, twice) did not run: nothing is known to have carried over or failed to, and there are no measured limits from it. The three single real runs above are not Stage P.
- The new time limits (review 240 s, writer 180 s) come from two failed real runs, not from the measured times Task 34 asked for.
- The seat list changes without an adoption: Grok leaves `reviewer_rb` on the recount above, by the coordinator's instruction. Task 34 said seat lists change only with adopted models.
- No post-study lock was made.
- `make lint`, `make test` and `make verify-sync` are recorded at the commit gate, not here.
