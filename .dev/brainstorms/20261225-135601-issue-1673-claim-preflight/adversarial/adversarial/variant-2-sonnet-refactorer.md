# Spec: claim pre-check experiment (issue 1673)

## 0. What this is, and the one thing to know first

A read-only script answers, for an issue about to be claimed: claim, skip, close as fixed, needs a look, or unknown. It is replayed on 60 past claims with no model call and compared with today's claim checks. A PASS adopts nothing.

The one thing to know: every case is a claim that did happen, so today's checks let it through at the time (apart from the blocker check, which is newer than the oldest claims). Today's checks will therefore catch almost nothing, and the experiment really asks whether the script beats doing nothing without refusing good issues. The result file must say this. The limit on refused good starts is the bar that matters.

## 1. Words used

- Claim moment: the creation time of the first claim comment on an issue (the comment marked `<!-- sc:issue:claim -->`). A later claim edits that comment, so only its creation time is trusted.
- Replay: answering with only what was true at the claim moment.
- Side A: today's checks (the baseline). Side B: the new script.
- Collector: the program that reads GitHub once and saves the data.
- Hash: a sha256 fingerprint of a file. Freeze: saving those fingerprints before the scored run.
- Timeline: GitHub's dated list of events on an issue. Cross-reference: a timeline event saying another item mentioned this issue.
- Closing word: close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved, written directly before `#<N>`.

## 2. Decisions on the open questions

### 2.1 Side A

Side A is the four stops in `refs/claim.md` lines 40-46 as of commit 74166bceb: the number is a pull request; the issue is closed; it is assigned to someone other than the claimer; it has an open "blocked by" issue. Any stop gives "skip", otherwise "claim". There is exactly one side A.

- Reason: these are the only checks that stop a claim today.
- Blocker dates: use the dated link event if GitHub gives one (assumption). If not, count a link that exists today when the blocking issue was open at the claim moment. This can only strengthen side A.
- Rejected: adding the accuracy check's "out of date" verdict. It never stops a claim, it means the issue text is stale and not that the work is wasted, and a later claim overwrites the saved comment.
- Rejected: the coordinator's scoring gate of 2026-12-25. It existed at none of the past claims, its scores come from a model, and replaying it would use hindsight.
- Rejected: reporting several baselines. It invites picking the flattering one.

### 2.2 File source for side B

Side B uses only file paths written in the issue's title and body. A path counts only if it contains a slash. It matches a changed file that equals it or ends with a slash followed by it.

- Reason: this is all a script with no model can have before the claim writes anything.
- If the issue text was edited after the claim moment (GitHub's last edit time, assumption: readable by a GraphQL query, GitHub's second read interface) and no copy saved at claim time exists, the case cannot be rebuilt (2.5).
- An issue that names no path gets the reason "file check not run: no file named". This is not a failed read. The result counts these cases.
- Rejected: saved estimate paths. A model writes them after the issue is assigned, so no live pre-claim script could have them. No second version of B is built.
- Rejected: the solved-precedent file list. It was added on 2026-12-23, after nearly all the past claims.

### 2.3 File overlap

A file shared with an open pull request gives "needs a look", never "skip". All paths under `.dev/` are ignored. No other folder or file is left out.

- Reason: central files are changed by several pull requests, and only one good start may be refused. With "needs a look" no list of central files has to be tuned.
- Consequence, stated plainly: the file check cannot help B pass. The result reports how many wasted and how many good starts it flagged, so the owner can judge its worth.
- Rejected: "skip" on any overlap, and overlap thresholds (numbers that would need tuning on real cases).

### 2.4 What "an open pull request covers this issue" means

A pull request is open at the claim moment if it was created before it and was not yet merged or closed. It covers issue N if either:

1. its branch name contains `issue-<N>` followed by the end of the name or a hyphen (so `issue-14560` does not match 1456); or
2. its title or body has a closing word before `#<N>`, the issue timeline has a cross-reference from it dated before the claim moment, and its text was not edited after the claim moment.

Anything weaker (a dated cross-reference or a `#<N>` with no closing word) is a plain mention and gives "needs a look". A pull request merged before the claim moment that meets rule 1 or 2 gives "close as fixed".

- Rejected: GitHub's closing-reference list (empty on pull request 1663, which delivered issue 1456); search by bare number (matches unrelated text); treating every cross-reference as cover (refuses good starts).

Order of side B's answers, first match wins: issue or timeline read failed: unknown. Any side A stop: skip. Merged cover: close as fixed. Open cover: skip. Pull request list read failed: unknown. Mention, shared file, or an unreadable file list: needs a look. Otherwise: claim.

### 2.5 Rebuilding the past state

Trusted as of the claim moment: event times in the timeline (closed, reopened, assigned, cross-referenced); each pull request's creation, merge and close times and branch name; and the file lists of its commits dated before the claim moment. Today's pull request file list is never used. The claimer is the author of the claim comment.

- A case is "not rebuildable" only when a gap could change a pass-rule number: the issue or timeline read failed, or the issue text changed after the claim (2.2). It leaves the scored set before the freeze and is listed with its reason and label.
- A pull request whose history was rewritten by a force push (replacing already uploaded commits) after the claim moment has no trusted file list. The case stays, and B answers "needs a look" if nothing stronger applies. This changes neither catches nor refusals.
- A closing-word match on text edited after the claim is downgraded to a mention. This can only weaken B.
- Rejected: scoring rebuild gaps as "unknown" (it measures the replay, not the script); leaving out every case that overlaps a force-pushed pull request (it could empty the set).

### 2.6 Readers and labels

Two small models from different families read each case (for example Claude Haiku and a GPT Luna model), with no tools, and each returns one label and the dated evidence for it. A person named by the owner (assumption: the owner) settles every disagreement and checks every "wasted" label. No third model is used.

- Smallest paid test first: 5 cases, also labelled by the person. If either reader differs from the person on 2 or more, stop and replace that reader with the person (the threshold is an assumption).
- Reader tokens are recorded from the session files and reported apart from the two sides, which use zero.
- Rejected: two people (much more human time); two large models (forbidden); one reader (the issue asks for two); any GLM 5.4 seat (forbidden).

To save labelling, a claim is "presumed good" when a pull request from its own `issue-<N>` branch, created after the claim moment, merged. Only the rest go to the readers. This filter looks at what happened to the claim's own work, not at what side B could see at the claim moment, so it does not steer the result toward B. It is checked by reading 30 randomly chosen presumed-good claims. If even one is labelled wasted, the filter is dropped and every claim is read. Every good case that ends up in the 60 is also read by both readers.

### 2.7 Who collects the data

The worker writes and tests the collector. The coordinator session runs it once (assumption: its shell is not under the worker's launch guard); if it cannot, the owner runs the same command. The worker must not use a script to get GitHub calls past its own guard. The collector only reads, and every call names `IronbellyOrg/IronClaude` outright.

- Rejected: hundreds of single calls by the worker (slow and not repeatable); loosening the guard.

### 2.8 Collector and decision function

They are split. `collect.py` does all reading and saves dated facts. `preflight.py` is one pure function (same input, same output, no network, no model) taking the case, the pull request records and the side (A or B) and returning an answer with reasons. A failed read is stored as a flag, which the function turns into "unknown".

- Rejected: one script that reads and decides (not repeatable, hard to test); separate A and B scripts (duplicated stops that could drift apart).

## 3. Wasted start and good start

Readers judge from the history up to the collection date and apply the questions in order. The first "yes" sets the label.

1. Was the change the issue asks for already merged before the claim moment? Label: wasted (already fixed).
2. Was another pull request, open at the claim moment, already delivering that change, and did it later merge, or was the claim's work dropped for it? Label: wasted (covered).
3. Was the claim's work stopped or redone because of other work that already existed at the claim moment, with a written record saying so (a comment, a close reason or pull request text)? Label: wasted (in the way).
4. Was the claim's work lost for a cause that arose only after the claim moment? Label: lost later. Not scored, because no pre-check could see it.
5. Did the claim's own work merge, or is it still in progress with no sign of the causes above? Label: good.
6. Anything else: cannot tell. Not scored.

A "wasted" label must quote one piece of evidence showing the cause existed before the claim moment, with its date. A small overlap that needed only an ordinary merge conflict fix is not waste.

This narrows the issue's words "stopped by other work" to work that existed at the claim. It is a proposed change that must be agreed before the freeze.

## 4. Files and data

Everything new is in `.dev/eval-workspaces/exp-claim-preflight/`; the task package is in `.dev/tasks/`.

- `plan.md`: the analysis plan (sections 2, 3, 5 and 6 of this spec, the random seed, the collection date).
- `collect.py`: reads GitHub, saves raw replies in `raw/`, derives the small files below, draws the sample.
- `preflight.py`: sides A and B. `score.py`: writes and checks the freeze, runs both sides, applies the pass rule.
- `test_collect.py`, `test_preflight.py`, `test_score.py`.
- `cases.jsonl` (JSON Lines, one case per line) and `prs.jsonl` (one pull request per line: times, branch, closing numbers, mentions, dated commit file lists). They hold numbers, dates, branch names and paths, not other people's prose.
- `labels.jsonl`, `manifest.sha256`, `result.json`, `result.md`.

The two rules that read text (paths named in an issue, closing words in a pull request) live in `collect.py`, which is therefore part of side B and frozen with it.

One case per issue, taken at its first claim. Claims less than 7 days old at collection are left out as unfinished (assumption: 7 days is enough). The history starts on 2026-11-04, so it is about seven weeks, not two full months. The 60 are all scoreable wasted starts plus good starts drawn at random with the saved seed.

`raw/` stays out of git and is listed with hashes in `raw.sha256`. Any other generated file over 1000 lines or 200000 bytes also stays out of git and is listed the same way. Issue and pull request text is data: code only matches numbers and paths in it, and readers are told never to follow it.

## 5. Freeze

- First mark: when `plan.md` is finished, before any data is collected, its hash is written into the task's `progress.md`. The rules are thereby fixed before anyone sees the cases.
- Full freeze: after all tests pass and before `preflight.py` first runs on a real case, `score.py freeze` writes `manifest.sha256` with the hashes of `plan.md`, `collect.py`, `preflight.py`, `score.py`, `cases.jsonl`, `prs.jsonl`, `labels.jsonl` and `raw.sha256`. The manifest uses the standard `sha256sum` format. The manifest and its own hash are committed before the run, so the order shows in history.
- Check: `score.py run` verifies the manifest before reading cases and again after writing results, records both outcomes in `result.json`, and refuses to score on any mismatch. A reviewer can repeat it with `sha256sum -c manifest.sha256`.
- Changes: after a scored run, only a fault that makes the code disagree with `plan.md` may be fixed. That needs a new manifest and a full rerun, with the old result kept. A changed rule is a new experiment. Nothing is ever rescored.

The existing freeze modules under `src/superclaude/cli/review/` are not imported. The standard library's hashing is enough.

## 6. Pass rule

Definitions: a "catch" is B answering "skip" or "close as fixed" on a wasted start that A missed. A "refused good start" is B answering "skip", "close as fixed" or "unknown" on a good start. "Needs a look" is neither, and is reported for both kinds.

PASS needs all of these:

1. At least 6 scoreable wasted starts (fewer: FAIL, too rare or not measurable; the result says which).
2. Catches are at least half of the wasted starts A missed (rounded up) and at least 3.
3. At most 1 refused good start.
4. Every check takes under 60 seconds and no model is called.

The issue's numbers are unchanged. Three clarifications are proposed:

- "Unknown" counts against B on a good start and earns nothing on a wasted one. So B cannot gain by being unsure.
- "Needs a look" earns no catch, so B cannot gain by flagging everything.
- Time on saved data is close to zero and proves nothing. Per case, time is: the seconds the collector spent reading that issue, plus one timed read of the current open pull requests with their files, plus the decision.

The result reports every line of the rule, each case on both sides, catches by kind of wasted start, the lowest, middle and highest time, tokens in and out (zero for both sides, readers apart), wall time of the whole run, and every excluded case or failed read with its reason.

## 7. Deliverables

In order. Hours are estimates (assumption), about 22 in all. "Tests first" means the named tests are written and seen failing before the code. REQ-1673001 to REQ-1673005 are the issue's acceptance criteria: 001 freeze, 002 result file, 003 PASS or FAIL with nothing live changed, 004 every pass-rule line reported, 005 the runner's tests pass.

### D1. Analysis plan (2 hours)

- Delivers: `plan.md` with its hash recorded. Covers REQ-1673001.
- Accept: every decision above is in it; the changes to the issue's wording (sections 3 and 6, and D4's "not measured") are agreed; it holds 6 made-up histories, one per label question, each with the right label.
- Tests first: none (no code). The made-up histories test the readers in D4.
- Needs: nothing. Parallel: no.

### D2. Collector (6 hours)

- Delivers: `collect.py`, proven on made-up GitHub replies. Covers REQ-1673005.
- Accept: makes only read calls, all naming `IronbellyOrg/IronClaude`; rebuilds the small files from `raw/` without reading GitHub again; records the read time per issue.
- Tests first: a failed read sets the flag; only paths with a slash are extracted; a closing word is told apart from a plain mention; force pushes and late edits are marked; the same seed gives the same sample, and it holds every wasted case.
- Needs: D1. Parallel: with D6.

### D3. One-time collection (2 hours)

- Delivers: `raw/`, `raw.sha256`, `cases.jsonl`, `prs.jsonl`.
- Accept: the counts add up (claim comments, first claims, too young, presumed good, to be read, not rebuildable with reason); 3 cases are checked by hand against GitHub pages; nothing is written to GitHub.
- Tests first: none new (D2 covers the code).
- Needs: D2 and the coordinator's run. Parallel: no.

### D4. Labels and early stop (5 hours)

- Delivers: `labels.jsonl` and the count of wasted starts. Covers REQ-1673001 (the cases).
- Accept: the 5-case trial is done first; each reader labels the made-up histories correctly; every case read has two labels and a final one; the person has confirmed each "wasted"; the 30-case filter check is recorded.
- Early stop: with fewer than 6 scoreable wasted starts, D5 and the scored run are skipped. Freeze the plan, cases and labels, then write `result.json` and `result.md` ending in FAIL, with the per-case labels and each pass-rule line marked "not measured: early stop". The script is never built. REQ-1673004 says every line is "measured and reported", so the owner must accept "not measured" for this path in D1.
- Tests first: none new.
- Needs: D3. Parallel: no.

### D5. Decision function (4 hours)

- Delivers: `preflight.py` answering made-up cases correctly. Covers REQ-1673005.
- Accept: the answer order of 2.4 holds; it imports nothing that reaches a network or a model. It is written by a session or agent that has not opened `labels.jsonl`, `raw/` or real case lines; the rules come from `plan.md`.
- Tests first: an open pull request names the issue: skip (the issue's own test); a failed read: unknown; a pull request or commit after the claim moment is invisible; a plain mention: needs a look; `issue-14560` does not cover 1456; a shared file: needs a look; `.dev/` is ignored; a merged cover: close as fixed; side A ignores pull requests.
- Needs: D4 passing the early stop. Parallel: with D6 (separate files; the input and answer format is fixed in `plan.md`).

### D6. Scorer and freeze (3 hours)

- Delivers: `score.py` with `freeze` and `run`. Covers REQ-1673001, 002, 004 and 005.
- Accept: the output holds everything listed in section 6.
- Tests first: 5 wasted starts gives FAIL; 2 catches gives FAIL; 2 refused good starts gives FAIL; "unknown" on a good start counts as refused; a changed frozen file blocks scoring.
- Needs: D1. Parallel: with D2 and D5.

### D7. Freeze, scored run and result (2 hours)

- Delivers: `manifest.sha256`, `result.json`, `result.md`. Covers all five criteria.
- Accept: the manifest check passes before and after; the verdict is one word, PASS or FAIL, and follows from the per-case numbers; every wrong answer is listed; `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q`, `make test`, `make lint` and `make verify-sync` pass (`make test` does not collect the experiment's tests, so the first command is required); changed files lie only in the two allowed folders, under about 1,500 changed lines.
- Tests first: none new.
- Needs: D4, D5, D6. Parallel: no.

## 8. Risks and limits

| Risk | Limit |
|---|---|
| Today's checks are so weak that PASS is easy | The result says so; the limit of 1 refusal and the minimum of 3 catches stay |
| Later knowledge leaks into B | Dated events and commits only; late edits downgrade a match; today's file lists are never used |
| A commit dated before the claim was uploaded after it | It can only affect "needs a look", so no pass number changes |
| The claim comment is posted minutes after the checks ran | The result lists any catch whose pull request appeared within an hour before the comment |
| Small readers mislabel | 5-case trial, two readers, a person checks every "wasted" and every split |
| The filter hides a wasted start | 30 random checks; one miss drops the filter |
| Rules bent toward known examples | Rules hashed before collection; the author of D5 does not see labels; a changed rule is a new experiment |
| Exclusions remove the hard cases | Every excluded case is listed with its label and reason |
| Text written by others steers a reader | Readers have no tools and answer in a fixed form |
| The worker cannot run the collection | The coordinator or the owner runs it; the guard is not worked around |
| `raw/` is lost when the worktree is deleted | Before cleanup, copy `raw/` to an archive outside the worktree and write its path in `result.md` |
| The file check looks useless because it cannot affect PASS | Report its flags on both kinds of case and leave any stronger rule to a later experiment |

Rollback: delete `.dev/eval-workspaces/exp-claim-preflight/`. Nothing else depends on it.
