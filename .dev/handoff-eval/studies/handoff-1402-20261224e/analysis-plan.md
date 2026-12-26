# Analysis plan: /sc:handoff eval study handoff-1402-20261224e (draft, not locked)

This study replaces `handoff-1402-20261224d`. Study d pasted each part of the log into the reader's prompt, while the command hands a reader page files; the page rule then refused replies for pages the model could not see. Study d is kept as a record and none of its scores is compared with this study. Earlier studies made no scored call. Frozen with the study; any change after the first scored call starts a new study. Results are never rescored, only rerun. **A refusal that is left when a reader has page files is the command's own result and starts no further restart** (coordinator, 2026-12-24). Where the built code and the merged requirements (MR sections 7.3 to 7.7) differ, this plan states what the code does.

The scorer, the cases, the pass marks, the tie rule and the page rule are those of study d.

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

The reader and writer screens hold every model with a route proof: a winner without one could not be started by the command. `qwen4-max` passed its route proof on 2026-12-24 (3 of 3, run by the coordinator), so it is in them; if it wins, the coordinator asks the owner about the seat list then. `gpt-6.1-terra` has no proof, so it is a reviewer in combinations only.

A model that meets a rate limit or a used-up quota in Stage 0 is left out of the reader and writer stages, and the reviewer stages do not start until a Stage 0 run asks every model.

Which combinations the real command can run is one rule: three different reviewers, each with a route proof, none of the writer's family. With the winning writer: gpt: P07; muse: none; haiku: P08 and P13; grok: P14; qwen: P07, P08, P13 and P14. A combination that holds `qwen4-max` (Q1 to Q3) counts as one the command cannot run while Qwen is kept out of the seat lists: it is in C-screen only.

## Readers

As the command runs them: the reading brief and the page files of one part are in the reader's own folder, outside the study folder; the tools are Read and Grep; at most 20 steps; the body of the shipped worker agent, the page names, the part's line range and the schema id open the prompt. A reply with tools is valid when every one of its steps was served by the requested model. A reader that uses up its 20 steps has given no summary: one retry on the same model, then the program's stand-in (the command would try its next model first; the study leaves that out). The 120 s limit of a reader reply applies as in the command.

## Writer

As the command runs it, for the draft and for the revision: the writing brief, the output contract and the input are files in the writer's own folder, outside the study folder; the tools are Read and Grep; at most 20 steps; the body of the shipped worker agent, the three file names and the subject open the prompt; a repair adds the failure codes, with their detail for the codes the command passes one. A reply with tools is valid when every one of its steps was served by the requested model, and a writer that uses up its 20 steps has given no draft. `writers.md` reports, for each combination and writer model, the number of writer calls and the lowest and mean share of the input lines they got back from Read. It is not scored and changes no rule.

## Page trial (required, before the first lock, not scored)

`eval trial --root <study folder>`: one synthetic log that is not a scored case (seed 99), of the parts with the most pages the one whose last page is shortest, one reader call per reader model plus `qwen4-max`.

**Pass mark: every reader of the screens opens every page file of its part, in a call that counts.** `eval freeze` refuses the first and the final lock without a trial that passed, so no start-up check or stage can run. The result file is locked with the study. A rerun keeps every call that counted and asks only the others (a reader that met a rate limit is asked again later); a counted call that left a page unopened is a fail and goes to the coordinator. The result holds the hashes of what a reader is given, of the code that hands it over and of the code that judges the call: after a change of those files every reader is asked again, the earlier result stays in the file, and a lock is refused until then. The final lock is refused when the result is not the one of the first lock.

It also reports, not as a pass mark: the pages read in full, whether the last page was, the pages without a noted item, seconds and tokens. It ranks no model and changes no rule.

## Full size

One case, `f01`: about 4.23 million characters of reduced log, which is 850,000 tokens by the GPT models' count and about 1.26 million by Haiku's. It runs once, on the survivors, after the screens, with today's command. Today's command reads every line of such a log in 16 pieces by shortening older lines (2.09 million characters reach a reader), and this run shows what that loses. Its reviewers read the unshortened log in pages.

## Stages

| Stage | Varies | Cases x repeats | Kept |
|---|---|---|---|
| 0 | identity, long text in page files, parallel calls, judge pairs, access check, one paged reviewer call per model | n/a | |
| A-screen | reader model | 2 S x 1 | the 2 with the highest mean recall |
| A | the 2 readers kept | 4 M x 1, and x 1 more only if they are close | the first reader |
| B-screen | writer model, on the A winner's summaries | 2 S x 1 | the 2 with the highest mean KFR |
| B | writer model | 4 M x 2 | the writer |
| C-screen | every combination, review only | 2 S x 1 | survivors |
| C | survivors: every combination the command can run with the winning writer, and C1 | 2 M x 1 | the reviewer seats |
| F | the same survivors | 1 F x 1 | whether the seats hold at full size |
| P | adoptable combinations the command can run, and C1, through `/sc:handoff` | 4 M x 2 | adoption |

Ties in a screen: fewer invalid calls, then the model's name. C and F start only on the coordinator's word.

## Reader rounds

The short round (A-screen) is the 2 small cases, 1 run each, all readers; the 2 with the highest mean recall go on. In the final round (A) both run the 4 medium cases once. Only if their averages are less than 0.10 apart does the second repeat run, for both. Still less than 0.10 apart after 8 runs each means they are not told apart, and the tie rule names the reader: fewer invalid calls, then the model's name. `eval run --stage A` runs the first repeat. After `eval score`, the same command prints the gap and either names the reader or runs the second repeat; after a second repeat, `eval score` and the same command once more name the reader.

Both repeats of the writer's round (B) use the reader's first run of the case, because its second may not exist.

## Size of each step and what it can decide

Input tokens by the GPT count. A reader call costs about 40,000 tokens when the model opens all pages in one step and about 220,000 when it opens one page a step, because each step sends the earlier pages again. These are estimates; the page trial measures them. **The table figure of a run in the reader rounds is set from the trial:** what that model's one call used, times the parts of the case (4 small, 12 medium), plus a quarter for retries.

| Step | Calls | Estimate | Table figure (stops at twice) | What it can decide |
|---|---|---|---|---|
| Page trial | 8 | 0.3 to 1.8 million | none | whether every reader opens every page file; the study cannot be locked otherwise |
| 0 | as study d, long text now in pages | 5 to 7 million | none | identity, judge pairs, access |
| A-screen | about 80 | 3 to 18 million | from the trial | which 2 readers go on; one run a case, so only large gaps mean anything |
| A | about 105, or 210 with the second repeat | 4 to 23 million, or 8 to 46 | from the trial; above 40 million the coordinator's word is needed | the reader, from 4 or 8 runs each |
| B-screen | about 20 | 1 to 4 million | 500,000 a run, about 8 million | which 2 writers go on |
| B | about 20 | 1 to 4 million | 500,000 a run, 8 million | the writer |
| C-screen | about 46 | 4 to 14 million | 350,000 a reply, about 16 million | which combinations go on; missed facts only |
| C | 2 runs a combination | up to 16 million a run | 16 million a run | the reviewer seats; 2 runs each, no noise range |
| F | 1 run a combination | up to 35 million a run | 35 million a run | whether the seats hold at full size; 1 run each |

## Token gates and limits

The start-up checks and the judge calls of scoring have no token stop. Each stage that runs cases runs its first case first (F: its first combination), prints the input tokens really used and the projection for the rest, and stops by itself when the projection is more than twice the table's figure for the units it plans. No stage starts, or goes on, above 40 million input tokens, counting what earlier runs of the stage used, without the coordinator's word. A word, when given, is the most the stage may use, what it used before included. A stage that stopped itself runs again only with a word covering the figure it stopped at. In F, if the shared draft fails, the first combination's record stands, no other combination is run, and the result goes to the coordinator. A reviewer that uses up its 20 steps is the model's own result: one seat without findings, not run again. A call is never sent again because of a rate limit or a used-up quota: the stage stops asking that model and says so. The command line tool's own retries are switched off (`CLAUDE_CODE_MAX_RETRIES=0`).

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
- A reader must find at least 2 of 3 needles in the long-text probe. The probe gives the page files with Read only, so a needle is found only by reading.

## Start-up results

Every start-up check runs again under this study's own lock; nothing is taken over from study d (coordinator, 2026-12-24, after a blind debate).

## A call with no answer

A judge or probe call with no complete reply with text gave no answer, however it ended. It is run at most three times, never counted as a disagreement, a changed text or a failed identity, and a call that replied but broke a rule is INVALID, not silent. A not-measured result does not stop the study: Stage 0 is run again and no scored stage starts until nothing is unmeasured. An empty reply from a reader, writer or reviewer in a scored stage is the model's own result (no fallback model).

## Replies that come too late

Our reruns and waits for one of our three proxy slots are our fault; a wait behind the same model's own slow calls counts against it, as in the real command.

- A reply is late only when its counted time is over the limit of its role: the longest try that gave a reply among the calls of the same model in that batch. Slot waits, tries run again and the proxy start are not counted.
- A try that ran into the 600 s call limit is rerun like any infrastructure fault and still counts in the INVALID-call rate.
- The 30-minute limit of a run is moved later by what our delays cost each batch (its duration minus its longest counted try).
- A paged reader or reviewer may well pass 120 s. That is the product's limit and the model's result.

## One served name accepted

`grok-4.7` served as `grok-4.7-build` counts as served; that one pair, no suffix rule.

## INVALID calls

- I1 status `substituted`, `unserved` or `unknown`; I2 proof not gateway; I3 served model differs from requested.
- I8 timeout at 600 s or non-zero exit. H1 incomplete judge stream; H2 any secret-scanner hit in a file of the call; H3 scorer exception.
- I4 two reviewer seats served by one model (waived for X1 to X4).
- A2 an alias line in the proxy log; A3 an incomplete stream.

The per-arm rate counts I1, I2, I3, I8 and H2 over reader, writer and reviewer calls. An infrastructure fault is rerun at most twice. Stage P rows are exempt from I1 to I3 and never rank models.

When a call returns, the server's signature data and the model's hidden reasoning are emptied in its saved files and then the files are scanned, so nothing unscanned is kept of a finished call. A call cut off by a stop or a crash of the harness keeps its raw files, unscanned, in the study's private folder. A stream file is scanned as the decoded text of its events (the reply, the tool calls and the tool results), so that an escaped line break is a line break; the patterns are unchanged. (In study d a model's reasoning about the word "password" was read as a password, a false alarm.) Ruled by the coordinator, 2026-12-24.

## What earlier probes showed

- A pasted medium log (319,949 tokens by the GPT count, 475,464 by Haiku's; not full size), 2026-12-24: all eight models answered or could not be judged; Grok took 191 s; Luna pointed at lines without naming a fact; Haiku named nothing in one of three replies. It decides nothing here: this study's reviewers read in pages.
- Page and line reads, 2026-12-23: Haiku, Luna and Ember each dropped one short word in one of 240 lines. `page_chars` stays 24,000: the coordinator ruled that no scorer, case or threshold changes because of those results. Stage 0 measures again; a change it shows for a model of the command's seat lists goes to the coordinator before any scored call.

## Stage P

Stage P seats three different reviewers, each with a route proof, none of the writer's family. A combination that breaks this stays in C-screen and cannot be adopted; "not runnable" is reported apart from "tested and failed". A runnable combination runs in a throwaway copy of the study checkout in which only the seat lists differ; the changed roles file is kept with its results. C1 runs in the study checkout, and the result states that it uses the shipped reader and writer: a baseline for the command as shipped, not a like-for-like comparison. A run in which a reviewer fails is rerun as an infrastructure fault at most twice; a third failure makes that (case, repeat) INVALID, listed by hand.

## Reports

`report-public.md` lists combinations by id. `reviewers.md` (C-screen, C, F) ranks them by the share of missing facts named. If a combination the command cannot run beats every one it can in C-screen, the result says so and the coordinator decides; the rule is not changed in this study.

## Locked files

The list in `freeze.py`, with this plan, `arms.json`, the page trial's result and the case files: the scorer and its rules, the judges and their instructions (`src/superclaude/cli/review/handoff/eval/data/judge-prompt.md`), the report, the briefs and data files, the command and the modules it uses, the review modules, the model-name list, and the reviewer agent's file. The eval runner, probes, eval commands and proxy are recorded by hash only.
