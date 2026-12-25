# A smaller eval design: reviewers read in pages (design 2, 2026-12-24, not built)

## In plain words

Background: the owner, chat, 2026-12-24, verbatim (relayed by the coordinator): "RE: 1402 - A full sized session log can get up to 850,000 tokens / Update the result table." The size check used about 320,000, pasted into the prompt. The real command reads the log from a file in pages.
What each answer does: No answer needed. Nothing is built or run until the coordinator has read this.
Risks: how much a reviewer reads in pages has never been measured, so the upper token figures are wide. Reading in pages can send more tokens per reviewer than pasting.

## Result table: the size check (medium case, pasted, not full size)

The log was 319,949 tokens by the GPT models' count and 475,464 by Haiku's. A full-size log is about 2.7 times larger.

| Model | Seconds | Missing facts named (of 15) | Pointed at by line only | Note |
|---|---|---|---|---|
| gpt-6.1-sol | 56 | 15 | 0 | |
| claude-haiku-5-5, third reply | 36 | 15 | 0 | the only reply with the marker |
| claude-haiku-5-5, second reply | 9.5 | 10 | 2 | two more are only in the text around the findings |
| claude-haiku-5-5, first reply | 3.5 | 0 | 0 | said it could not see the log |
| grok-4.7 | 191 | 14 | 0 | over the 120 s limit |
| muse-ember-1.1 | 16 | 14 | 0 | |
| gpt-6.1-terra | 19 | 12 | 2 | |
| gpt-6-luna | 40 | 0 | 14 | line numbers only |
| muse-wonder-1.0, muse-spark-1.3 | - | not measured | not measured | other models answered (quota used up) |

"Named" means the fact's own name is in a finding's claim, which is all the reviser sees. Recounted from the saved replies: it matches the coordinator's count except Haiku's second reply (10 named in findings, not 12).

## Sizes

- Sizes here are of the reduced log, which is what the models read. The raw session file is about 1.85 times larger. If the owner meant the raw file, the full-size case is about half as large.
- Full size is **850,000 tokens by the GPT count: about 4.2 million characters.** By Haiku's count the same text is about 1.26 million tokens.
- The three made large cases are 4.8 million characters (about 960,000). One new case is made at 4.2 million.

## How reviewers are tested

As the command runs them: the draft and the log as files in the reviewer's folder, the tools Read and Grep, at most 20 steps (the agent files), the same prompt. No whole log is pasted anywhere, so no pasted full-size call is planned.

A reviewer is judged by **facts found and named**, counted as above. Line-only findings are counted apart and never added in. The last stage also keeps the locked key-fact score of the rewritten draft, which shows what the reviser could actually use.

## Muse

Nothing below counts on a Muse model. Stage 0's identity check shows whether they are served. The current panel's first seat is a Muse model, and without any Muse model only 2 of the 15 combinations remain (neither one the command can run). So **the reviewer stages wait until Muse is served**; readers and writers do not.

## Stages

Token figures are by the GPT count. A paged reviewer call is shown as a range: the upper figure assumes it reads every page it has time for, each page sent again with every later step.

| Step | Cases x repeats | What runs | Calls | Input tokens | What it can change | New lock |
|---|---|---|---|---|---|---|
| A screen | 2 small x 1 | 4 readers: haiku, luna, sol, grok | 32 | 0.8 million | which 2 go on | yes |
| A | 4 medium x 2 | best 2 | 192 | 5.1 million | the command's first reader | yes |
| B screen | 2 small x 1 | the same 4 as writers | 8 | under 0.4 million | which 2 go on | yes |
| B | 4 medium x 2 | best 2 | 16 | under 0.8 million | the writer, so which combinations the command can run | yes |
| C screen (needs Muse) | 2 small x 1 | 19 shared first-round replies and the current panel, review only | 44 | up to 11 million | which combinations go on | yes |
| C (needs Muse) | 2 medium x 1 | the combinations the command can run (0 to 2) and the current panel | up to 36 | up to 83 million | the reviewer seats | yes |
| Full size | 1 case of 850,000 x 1 | the same survivors | up to 18 reviewer calls, about 32 reader calls | up to 87 million | whether the chosen seats hold at full size | yes |
| Real command (stage P) | 4 medium x 2 | as locked | up to 24 runs | not measured | adoption | no |

Without Muse: about 8 million tokens (A and B). With the reviewer stages: under 20 million if reviewers mostly search, up to about 190 million if they read all they can. With Muse, the A and B screens grow to 7 models (about 2.4 million).

**Stop rule:** the C screen measures what a paged reviewer call really sends. If that projects C and Full size above 100 million, I bring it to the coordinator before running them.

### C screen in detail

- The draft is the program-built facts-only document, which lacks known facts (15 per case). No writer call, no rewrite, no second round: the score is the facts named by the replies.
- One reply per case, model and task counts for every combination that seats that pair (55 seats, 19 replies).
- A combination's score is the facts its three replies name between them. It measures missed facts only, not wrong claims.
- Survivors: every combination the command can run with the winning writer. Combinations it cannot run are reported from this screen only.

## Grok and Haiku

- **Grok:** its failure was on a pasted log, which this design no longer uses. It takes part, and its paged time is measured. Its limit of 500,000 tokens is its own result at full size.
- **Haiku:** the whole input arrived each time, so the empty reply was the model's own behaviour. It takes part. A reply without findings is rejected by the command and counts against it, and the report gives the number of such replies per model.

## What the test will show about the real command

- A reviewer has 20 steps, each read returns at most 25,000 tokens, and a full-size log is larger than some models hold. It has to search.
- The reviewer time limit is 120 s per reply.
- **Correction:** the command reads every line of a full-size log, in 16 pieces, by shortening older lines. My earlier "24 of 32 pieces" was wrong. Details and the possible changes: `full-size-note.md`.

These are limits of the command, not of the test. Changing them is not part of this design.

## Accepted by the coordinator, with these changes (2026-12-24)

- Every step first runs one case, prints the input tokens really used and the projection for the rest, and stops by itself when the projection is more than twice the table's figure. No step starts above 40 million projected input tokens without the coordinator's word. This replaces the 100 million stop rule.
- A unit is never sent again because of a rate limit or used-up quota: the step stops asking that model and says so.
- The full-size step is not run against today's command (the coordinator's reason rested on my wrong figure, see the correction above). The full-size case is still made and locked with the study.
- C and the full-size step wait for the coordinator's word after the C screen. A and B start when the new Stage 0 is clean.
- `origin/integration` is merged before the test run.

## What gets built

| File | Change | Test |
|---|---|---|
| `eval/runner.py` | reviewers get files, Read and Grep, 20 steps; shared replies; a review-only screen; tokens and steps recorded per reply | each with fake models |
| `eval/score.py` (locked) | a call with several steps is valid only when every step was served by the asked model; facts named and line-only counted | one test per count and per substitution |
| `eval/report.py` (locked) | shared calls count for each combination; screen reports | as above |
| `eval/cli.py`, `eval/cases.py` | the stages above; one case of 4.2 million characters | each step's cases and arms; the case size |
| `decide/eval/proxy.py` | ports below 32768 (**done and tested**) | done |

**Before any scored call:** a reviewer with file tools must not be able to read the answer keys. The reviewer's folder is outside the study folder, reads of the study folder are denied, and one real call that tries must be refused. The coordinator runs that check in Stage 0.

One review by a fresh reader, then the touched tests. New study `handoff-1402-20261224d`: preliminary lock, Stage 0 (identity, access check, one paged call per model), final lock. About 3 to 4 hours of building.

## Reviewers get the readers' summaries (owner, 2026-12-24)

The owner, chat, 2026-12-24, verbatim (relayed by the coordinator): "yes give reviewers the summaries". Recorded in `owner-summaries.md`. The command and the study both give each reviewer `summaries.json` beside the draft and the log.

The C screen makes no reader call: it takes, for each of the 2 small cases, the summaries the A winner made of that case in the A screen, and every combination shares them. Added calls: 0. The C screen therefore needs a finished A.

| Step | Summaries per case (at most) | Added input tokens, sent once | Added at most, if read first and kept for 20 steps |
|---|---|---|---|
| C screen (46 calls) | 4 parts, about 5,000 tokens | 0.2 million | 4.6 million |
| C (up to 36 calls) | 12 parts, about 15,000 tokens | 0.5 million | 11 million |
| Full size (up to 18 calls) | 16 parts, about 20,000 tokens | 0.4 million | 7 million |

These are bounds from the 4,000-character limit per part, not measurements. The stop figures were raised to match: C screen 350,000 per reply, C 16 million per run, full size 31 million per run.

## Qwen (added by the owner)

The owner, chat, 2026-12-24, verbatim (relayed by the coordinator): "Yes add Qwen 4 max to the study". Recorded in `owner-qwen.md`; it goes into the new analysis plan before the lock.

No past result chose a combination: the earlier panel study left out Qwen's predecessor, so there are no Qwen scores. Each of these three is chosen by a reason, and Qwen holds the coverage task in all three, so it adds one reply per case.

| New combination (support, coverage, operations) | Why |
|---|---|
| muse-wonder-1.0, qwen4-max, claude-haiku-5-5 | Qwen in Grok's place: Grok was too slow on a pasted log and holds only 500,000 tokens |
| muse-ember-1.1, qwen4-max, gpt-6-luna | Qwen beside two small models, a different family from each |
| claude-haiku-5-5, qwen4-max, muse-ember-1.1 | Qwen in Luna's place: Luna pointed at lines and named no fact |

| Step | Added calls | Added input tokens |
|---|---|---|
| Stage 0 (identity, long text, one paged call) | about 15 | about 0.3 million |
| A screen | 8 | 0.2 million |
| B screen | 2 | under 0.1 million |
| C screen | 2 | up to 0.5 million |
| A, B, C, full size | 0 unless Qwen is among the best 2 readers or writers | - |

The command cannot run these combinations (Qwen has no route proof and is not in its seat lists), so they are scored in the screens only. If one beats every combination the command can run, I say so and you decide. All three need a Muse model.
