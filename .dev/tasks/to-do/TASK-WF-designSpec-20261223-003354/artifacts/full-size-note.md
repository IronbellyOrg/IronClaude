# Reading a full-size log: one page (2026-12-24)

## In plain words

Background: a session log can reach 850,000 tokens (about 4.2 million characters after the command's trimming, by the GPT models' count). This page is the smallest change that would let the command read all of it.
What each answer does: change nothing (older lines stay shortened); or make one of the changes below, which alters what the command does and needs the owner's say.
Risks: none of the changes has been run. Sizes are measured on a made log without any model call.

## A correction first

I said a full-size log splits into about 32 pieces while a run has time for 24, so part is only outlined. **That was wrong.** Cut with today's settings, the first 4.23 million characters of the large case give **16 pieces and every line reaches a reader**, because the command shortens older lines: 2.09 million characters are read. Unshortened it would be 31 pieces. Older lines are cut to 1,500 characters of message text (the oldest to 500), 200 (80) of tool output and 300 (120) of tool input, keeping start and end.

So a full-size run of today's command can show what this shortening loses. Whether to run it is your call.

## Readers: only if every character must be read

| Change | Pieces | Run time | Risk |
|---|---|---|---|
| None | 16, older lines shortened | 30 minute limit | facts inside cut text are missed |
| 4 at once instead of 3 (and allow 32 pieces) | 31 fit, 1 to spare | 30 minute limit | more rate-limit errors; a longer log is shortened again |
| Longer run: 37 minutes, 33 pieces | 31 fit | 37 minute limit | the user waits longer |

Readers would take about 850,000 tokens instead of about 420,000. The writer's input still fits (31 summaries of at most 4,000 characters). Each change is two numbers in the code, plus one sentence in the skill for the first.

## Reviewers: they cannot read it whole

Reviewers check against the trimmed log, which is **not** shortened: about 850,000 tokens (about 1.26 million by Haiku's count). That is more than Grok holds (500,000) and Haiku (900,000), and all of Sol (850,000). With one read of 25,000 tokens per step, 20 steps cover about 500,000. Today they read what they choose and search.

| Change | What a reviewer gets | Size | Risk |
|---|---|---|---|
| None | the log, read and searched as it likes | unknown | what it does not open it cannot check |
| **Summaries to check against (recommended)** | the readers' summaries, plus the log for looking up lines | about 25,000 tokens of summaries | what a reader missed, a reviewer finds only by searching |
| The readers' shortened view | 2.1 million characters in pages | about 420,000 tokens, about 17 reads | close to the step limit and to Grok's size; old text already cut |
| A third of the log each | each reviewer reads one part | about 280,000 tokens each | changes what each reviewer's task is |

The reviewer time limit is 120 seconds. Reading hundreds of thousands of tokens in that time is doubtful (Grok took 191 seconds on a pasted medium log).

**Recommendation:** leave the readers as they are and give reviewers the summaries. It adds one file to the reviewer's prompt and one sentence to its instructions.
