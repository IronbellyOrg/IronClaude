# Analysis plan: /sc:handoff eval study handoff-1402-20261224d

This study replaces `handoff-1402-20261223c`, which stopped in Stage 0 before any scored call (a proxy port fault), and two earlier ones that never made a scored call. Nothing from them is reused. Frozen with the study; any change after the first scored call starts a new study. Results are never rescored, only rerun. Where the built code and the merged requirements (MR sections 7.3 to 7.7) differ, this plan states what the code does.

## Words of the owner that set this design

Relayed by the coordinator from chat.

- 2026-12-23: "remove glm 5.4 from all testing." `glm-5.4` is not tested. The past combinations P05, P09, P10 and X5 are listed as not tested by that order; no model is put in its place.
- 2026-12-24: "RE: 1402 - A full sized session log can get up to 850,000 tokens / Update the result table."
- 2026-12-24: "Yes add Qwen 4 max to the study." It replaces OD-15 option A for this study; `qwen4-max` stays out of the command's seat lists.
- 2026-12-24: "yes give reviewers the summaries". The command and the study give each reviewer the readers' summaries as a file.
- 2026-12-24: "never double up large models in tests, only smaller Flash models or Ember Luna or haiku".

## Models and combinations

The arms are 24: 15 past combinations of different models (P02, P03, P07, P08, P11 to P21), 4 past rows that repeat a small model on purpose (X1 to X4), 3 added for Qwen (Q1 to Q3) and 2 controls (C0, C1). P20 and P21 are derived rows, cited for their composition only, as X4 is.

No past result holds Qwen (the earlier panel study left out its predecessor), so each added combination has a reason. Qwen sits once in each, as the second seat (the coverage task).

| Arm | Reviewers (support, coverage, operations) | Why |
|---|---|---|
| Q1 | muse-wonder-1.0, qwen4-max, claude-haiku-5-5 | Qwen in Grok's place: Grok was too slow on a pasted log and holds 500,000 tokens |
| Q2 | muse-ember-1.1, qwen4-max, gpt-6-luna | Qwen beside two small models, a different family from each |
| Q3 | claude-haiku-5-5, qwen4-max, muse-ember-1.1 | Qwen in Luna's place: Luna pointed at lines and named no fact |

The reader and writer screens hold every model with a route proof, and `qwen4-max`. `gpt-6.1-terra` has no route proof, so if it won, the command could run nothing; it is a reviewer in combinations only.

A model that meets a rate limit or a used-up quota in Stage 0 is left out of the reader and writer stages, and the reviewer stages do not start until a Stage 0 run asks every model.

Which combinations the real command can run is one rule: three different reviewers, each with a route proof, none of the writer's family. With the winning writer: gpt: P07; muse: none; haiku: P08 and P13; grok: P14.

## Full size

One case, `f01`: about 4.23 million characters of reduced log, which is 850,000 tokens by the GPT models' count and about 1.26 million by Haiku's. It runs once, on the survivors, after the screens, with today's command. Today's command reads every line of such a log in 16 pieces by shortening older lines (2.09 million characters reach a reader), and this run shows what that loses. Its reviewers read the unshortened log in pages.

## Stages

| Stage | Varies | Cases x repeats | Kept |
|---|---|---|---|
| 0 | identity, long text, parallel calls, judge pairs, access check, one paged reviewer call per model | n/a | |
| A-screen | reader model | 2 S x 1 | the 2 with the highest mean recall |
| A | reader model | 4 M x 2 | the first reader |
| B-screen | writer model, on the A winner's summaries | 2 S x 1 | the 2 with the highest mean KFR |
| B | writer model | 4 M x 2 | the writer |
| C-screen | every combination, review only | 2 S x 1 | survivors |
| C | survivors: every combination the command can run with the winning writer, and C1 | 2 M x 1 | the reviewer seats |
| F | the same survivors | 1 F x 1 | whether the seats hold at full size |
| P | adoptable combinations the command can run, and C1, through `/sc:handoff` | 4 M x 2 | adoption |

Ties in a screen: fewer invalid calls, then the model's name. C and F start only on the coordinator's word.

## Token gates and limits

Each stage runs its first case first (F: its first combination), prints the input tokens really used and the projection for the rest, and stops by itself when the projection is more than twice the table's figure for the units it plans. No stage starts, or goes on, above 40 million input tokens, counting what earlier runs of the stage used, without the coordinator's word. A word, when given, is the most the stage may use, what it used before included. A stage that stopped itself runs again only with a word covering the figure it stopped at. In F, if the shared draft fails, the first combination's record stands, no other combination is run, and the result goes to the coordinator. A reviewer that uses up its 20 steps is the model's own result: one seat without findings, not run again. A call is never sent again because of a rate limit or a used-up quota: the stage stops asking that model and says so. The command line tool's own retries are switched off (`CLAUDE_CODE_MAX_RETRIES=0`).

## Reviewers

As the command runs them: the brief, the draft, the log and the readers' summaries (`summaries.json`) are files in the reviewer's own folder, outside the study folder (owner, chat, 2026-12-24: "yes give reviewers the summaries"; the brief tells the reviewer to check the draft against them and to settle every claim by the log line). C-screen and C give every seat of a case the summaries of the A winner; the Stage 0 paged call gets an empty list, because no reader has run. The tools are Read and Grep; at most 20 steps; the body of the shipped reviewer agent and the lens open the prompt. The reviewer's id is left out, so a reply depends on the model and its lens only. A reply with tools is valid when every one of its steps was served by the requested model.

Reads of every study folder are denied to the child and reads outside its own folder are blocked. Stage 0 checks both with a canary file each: the child must try a Read of both and be refused, and must search for the canary and either be refused or find nothing. No scored stage starts unless the check passed (a child that did not try is "not measured"), and a child that got a canary stops the study.

A reviewer is judged by **facts found and named**: of the key facts the reviewed draft lacks, those whose marker is in a finding's claim, which is all the reviser sees. Facts a finding only points at by line are counted apart and never added in. Text around the findings does not count.

**C-screen:** the draft is the program's facts-only document, which no model wrote. No reader call, no writer call, no rewrite, no second round. The summaries are the ones the A winner made of the same small case in A-screen, one set per case, shared by all combinations; C-screen does not start without them. One reply per case, model and lens counts for every combination that seats that pair. A combination's score is the facts its replies name between them, out of the facts the draft lacks. It measures missed facts only, not wrong claims. C1's seats are one draw of the current panel per case, leaving out the family of the shipped writer as the command does as shipped. A rerun keeps the valid replies and asks only the others, with the same reader. `reviewers.md` ranks the combinations.

## Adoption rule (C, then P)

A combination with no valid run for more than 20% of the runs its stage plans is **not measured**: no adoptable label, never ranked (in C, one of its 2 runs; in P, 2 or more of 8).

A combination is **adoptable** when all of these hold over its valid runs in C:

1. At least one valid run.
2. Gate failures: 0.
3. Mean KFR (weighted recall over the key facts of each case): at least 0.85.
4. INVALID rate: at most 20% of its calls.
5. p90 call seconds per role at most 0.8 times the role's allowance in the roles file (96 s).

A model with more than 20% INVALID calls is `unservable` and is not replaced. An adoptable combination is **adopted** only if it also passes Stage P: mean KFR at least its C mean KFR on the same cases minus 0.05, with 0 gate failures. F is reported beside them and adopts nothing by itself: a combination that fails a gate or falls below 0.85 at full size goes to the coordinator before adoption. Among adopted combinations take the lowest median wall seconds of Stage P, read from `wall_s` in each `result.json`; a difference within the repeat-to-repeat range of C1 is not ranked.

C rests on 2 runs per combination and has no noise range of its own.

## Gates (per run)

G1 canary leaks = 0. G2 size caps respected. G3 declared `## Gaps` ranges equal the stand-in and skeleton ranges (published documents only). G4 citation precision at least 0.95. G5 at most 1 of 6 distractors reported. G6 no reversed state shown as current. A-stage runs are checked for G1 only.

## Statistics, scorer checks and judges

- Paired by (case, repeat); Wilson intervals, bootstrap with seed 0, sign test.
- Before any scored call: KFR 1.0 on the gold document, 0.0 on an empty one, the expected value on the 6 adversarial documents; each judge pair agrees with the deterministic label on at least 38 of 40 probes. A failure stops the study.
- Judges rate C and F only: two judges of two families, neither the writer nor a reviewer of the arm, the first two by name. The rating is in no adoption rule. C1 has no rating (its five seats leave no such pair), and the report says `not rated`. The study cannot say whether a combination keeps the reasons behind decisions better than the current panel does.
- A reader must find at least 2 of 3 needles in the long-text probe.

## A call with no answer

A judge or probe call with no complete reply with text gave no answer, however it ended. It is run at most three times, never counted as a disagreement, a changed text or a failed identity, and a call that replied but broke a rule is INVALID, not silent. A not-measured result does not stop the study: Stage 0 is run again and no scored stage starts until nothing is unmeasured. An empty reply from a reader, writer or reviewer in a scored stage is the model's own result (no fallback model).

## Replies that come too late

Our reruns and waits for one of our three proxy slots are our fault; a wait behind the same model's own slow calls counts against it, as in the real command.

- A reply is late only when its counted time is over the limit of its role: the longest try that gave a reply among the calls of the same model in that batch. Slot waits, tries run again and the proxy start are not counted.
- A try that ran into the 600 s call limit is rerun like any infrastructure fault and still counts in the INVALID-call rate.
- The 30-minute limit of a run is moved later by what our delays cost each batch (its duration minus its longest counted try).
- A paged reviewer may well pass 120 s. That is the product's limit and the model's result.

## One served name accepted

`grok-4.7` served as `grok-4.7-build` counts as served; that one pair, no suffix rule.

## INVALID calls

- I1 status `substituted`, `unserved` or `unknown`; I2 proof not gateway; I3 served model differs from requested.
- I8 timeout at 600 s or non-zero exit. H1 incomplete judge stream; H2 any secret-scanner hit in a file of the call (the server's signature data is emptied first); H3 scorer exception.
- I4 two reviewer seats served by one model (waived for X1 to X4).
- A2 an alias line in the proxy log; A3 an incomplete stream.

The per-arm rate counts I1, I2, I3, I8 and H2 over reader, writer and reviewer calls. An infrastructure fault is rerun at most twice. Stage P rows are exempt from I1 to I3 and never rank models.

## What earlier probes showed

- A pasted medium log (319,949 tokens by the GPT count, 475,464 by Haiku's; not full size), 2026-12-24: all eight models answered or could not be judged; Grok took 191 s; Luna pointed at lines without naming a fact; Haiku named nothing in one of three replies. It decides nothing here: this study's reviewers read in pages. The two Muse models were not measured (quota).
- Page and line reads, 2026-12-23: Haiku, Luna and Ember each dropped one short word in one of 240 lines. `page_chars` stays 24,000: the coordinator ruled that no scorer, case or threshold changes because of those results. Stage 0 measures again; a change it shows for a model of the command's seat lists goes to the coordinator before any scored call.

## Stage P

Stage P seats three different reviewers, each with a route proof, none of the writer's family. A combination that breaks this stays in C-screen and cannot be adopted; "not runnable" is reported apart from "tested and failed". A runnable combination runs in a throwaway copy of the study checkout in which only the seat lists differ; the changed roles file is kept with its results. C1 runs in the study checkout, and the result states that it uses the shipped reader and writer: a baseline for the command as shipped, not a like-for-like comparison. A run in which a reviewer fails is rerun as an infrastructure fault at most twice; a third failure makes that (case, repeat) INVALID, listed by hand.

## Reports

`report-public.md` lists combinations by id. `reviewers.md` (C-screen, C, F) ranks them by the share of missing facts named. If a combination the command cannot run beats every one it can in C-screen, the result says so and the coordinator decides; the rule is not changed in this study.

## Locked files

The list in `freeze.py`, with this plan, `arms.json` and the case files: the scorer and its rules, the judges, the report, the briefs and data files, the command and the modules it uses, the review modules, the model-name list, and the reviewer agent's file. The eval runner, probes, eval commands and proxy are recorded by hash only.
