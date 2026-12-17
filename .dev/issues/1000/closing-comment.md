# Closing comment draft for issue 1000 (not posted)

## What changed
Pull request: https://github.com/IronbellyOrg/IronClaude/pull/1064 (merged 2026-12-02T13:08:07Z).
Merge commit: 21a0979908c8595ed359e0c697ba1dceb5c64801.
Files delivered (one): `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md`.

The inventory counts, as the pull request body gives them: 10 counted experiments after commit 6c0984326: proven 0, not proven 9, untested 1. Recipe Ledger and Sweep Sheet are recorded as not adopted. 3 pre-cutoff background rows are listed separately and not counted. 4 lost items from RP-1 and the issue 890 corrected-recall caveat are carried forward.

## What these experiments were and why none gained

Background: the tasklist review panel is a group of cheap AI reviewers that read an implementation plan and report defects; a blind judge scores each run against a hidden list of known defects. The inventory classes each experiment by its own recorded outcome, and RP-3 re-ran nothing. The experiments are new designs or variations, and two were confirming tests on new plans. Full notes with file citations: `.dev/issues/1000/experiment-context.md`.

1. Move Radar (collaboration design 1). A harness watched each reviewer's tool calls and nudged it toward kinds of search it had not done. It hoped to reach defects the cheap panel never found. Early rows looked positive, but a 6-run replicate gave a gap of -0.17, so the gain did not hold. New design.
2. Idle-Shift Sweeper (design 2). The strong reviewer's idle time became a search service that relayed repository facts to the two cheap reviewers. It hoped to give them evidence they missed alone. It found 2, 0 and 1 fewer defects than the baseline on three panels and used up to 46% more tokens. New design.
3. Axis-Flip Challenge (design 3). Reviewers were sent each other's finished anchors with a request to check the same place along a different axis. It hoped to turn half-checked places into findings. It found 2 fewer, 1 more and the same number as the baseline, at up to 127% more tokens. New design.
4. Flag-and-Adjudicate (design 4). One model flagged checkable sentences and a different model had to settle each. It looked best (gap +1.17 at 6 runs) but fell to +0.50 at 12 runs, with a 27% chance of being luck; the results file says "the early gap was luck". New design, with more runs of the same design.
5. Coverage Deflection (design 5). Reviewers that finished first steered the still-running strong reviewer toward plan tasks nobody had covered. It found 0 and 0 on the two panels run, at 32% to 40% more tokens; the sonnet panel it was built for was not run (owner order). New design. The five collaboration designs share one result: no reliable gain, because the baseline moved by more than any gap, and the file recommends stopping that line.
6. Recipe Ledger. Each reviewer ran eight written recipes and kept a one-row-per-step ledger. It scored 2.00 against 0.67 defects per replicate on the three study packages, but that check was exploratory and tuned to those packages. On four new plans under frozen gates it failed time, effect, consistency and non-regression (gain +0.036 against +0.12 needed). Its one steady benefit was fewer wrong blockers. New design; its hold-out re-tested the earlier lead on new plans and it did not reproduce.
7. Sweep Sheet. A script (no model) would pull up to 12 suspect items from a plan and put each to a cheap reviewer as a narrow question. It never ran live: the owner stopped it after its freeze gate failed twice (see the next section). New design.
8. Narrowed severity rule. One sentence in the reviewer brief was changed so a "contradiction" only blocks if it would likely change what ships. It aimed to keep Recipe Ledger's fewer wrong blockers without the extra time. It cut wrong blockers (1.00 against 1.50) and kept real blockers, but found fewer defects overall (0.249 against 0.325), which failed the recall gate. Variation, on the same four plans as row 6.
9. Stronger reviewer panels. Six different reviewer model mixes were compared with the plain panel. It hoped a better set of models would be a stronger lever. One mix (wonsol) met the rule (+0.243), but it was one hit among six, its lead leaned on a plan with only 2 known defects, and it took about 1.8 times as long. Variation, not a re-run.
10. Wonsol confirming test. The wonsol mix was tested again on five new plans, with the rules frozen before any run. It hoped to reproduce the lead. The lead shrank to about +0.10 and its lower bound fell just below zero (-0.004 and -0.006), so it was "not confirmed". Re-test of row 9's wonsol arm on new plans, not a re-run of the old runs.

## Sweep Sheet

- The gate: a script pre-pass had to locate 80% of defects that a second author planted ("seeds", each a class plus an exact quote) in four real plans.
- It failed twice: 7 of 34 gated seeds located (21%) at first, and the same 21% after the test plans were repaired with repository snapshots and more seeds, with no change to the script. Precision was also very low (0 to 3% for most extractors).
- The owner stopped it on 2026-11-16 ("stop sweep sheet"); no live run was ever done (`.dev/eval-workspaces/tasklist-review-panel/20261114-sweep-sheet/OPEN-ITEMS.md`).
- The evidence points to the locating method, not the gate, but the files cannot say how many misses are label or wording mismatches (UNVERIFIED).
- A retry needs, in order: a read-only hand check of the 27 misses; only if most are wording gaps, new script shapes tested on a new author's unseen plans with the 0.8 bar unchanged; then a frozen hold-out of about 60 panel runs. My recommendation is not to restart as designed, and to do only the hand check if the owner wants a decision.

## Done when, item by item

- Every evidence path exists or is marked lost: delivered. Section 5 of the inventory records `test -e` on all 19 paths cited in sections 1 to 4 (all exist) and on the four lost items in section 3 (all absent, marked lost).
- Class counts posted on #1000 and summarized on #992, nothing posted on the forbidden issue: not delivered yet. The pull request body states nothing was posted on the forbidden issue, but the counts are not posted on #1000 or #992 by the pull request. This comment is the #1000 post; the #992 summary is still to be written.
- G-A baseline gate passes: delivered as stated in the pull request body (see Gate output). The pull request body does not mention RP-1's contract test.
- Tests, lint and sync pass, and only the allowed files changed: delivered. The pull request changes one file, the inventory, which is the file the issue allows. Gate numbers are below.
- The last comment on #1000 states what changed, the gate output, old items and later-step changes: this draft is that comment, pending posting.
- The pull request goes through `/sc:pr-submit --monitor 3`: unverified. The pull request is at the required URL prefix; its body does not say which command opened it. All six CI checks show SUCCESS (Test on Python 3.10, Swarm imm acceptance lane, Swarm inv acceptance lane, Lint Plugin Sync and Dependency Checks, SuperClaude Doctor Check, Test Summary).

## Gate output

From the pull request body, integration commit 57f45782d: `make sync-dev`, `make verify-sync` and `make lint` exit 0; 1326 passed, 1 skipped; 38 verdict-mapping tests.

## Old items it closed

none. The issue and the pull request name no old item as closed.

## What changes for later steps

- The inventory has no proven design: proven 0, not proven 9, untested 1. This is the input RP-13 (issue 1010) reads.
- 4 lost items (from RP-1) and the issue 890 corrected-recall caveat are carried forward in the inventory.
- The pull request body says the merge guard release gates G4 and G5 (draft and ready behaviour of the Augment and Codex reviews and CI) are unverified until the owner's run on a disposable pull request.

## Not delivered or unverified

- Counts posted on #1000 and summarized on #992 (pending posting).
- `/sc:pr-submit --monitor 3` use is not stated in the pull request body.
