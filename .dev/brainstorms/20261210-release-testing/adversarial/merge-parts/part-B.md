## 4. The test catalogue

<!-- Source: Base (original, modified): 30 rows, criteria table cut (Change #15) -->
**D4.1 One table, kept as data in `templates/catalogue.md`.** `file-tests.sh` reads it (pipe-separated rows), so adding a test is adding a row. The 30 rows below are the content of that file and the only table in it (weights come from `blocks`, D5.1). Columns:
- `who`: `agent` (the skill's own session runs it and posts the evidence through `record.sh result`) or `human` (a person runs it, the skill posts the pasted evidence). A claimed worker cannot write to an issue (`sc-issue-protocol/SKILL.md` lines 17 and 92), so an `agent` row goes to a worker only through the coordinator, who returns a result file. Whether a worker can run a test row is UNVERIFIED until the scratch rehearsal (D2.8 P6).
- `where`: throwaway HOME is `env -i HOME=<tmp>` with a real-home check before and after (`c-e2e-run.sh`, FTC 7.1). `<M>` is the staging head under test (the promotion merge commit at first, a later head after a fix). Rows on the Coder test template run as a stand-in until it exists (D7.2); S9 is `n/a` until then.
- `blocks`: `hard` never waived (weight 3); `yes` blocks unless the owner waives it (weight 2); `no` needs a current result but may fail and is then listed as a known issue (weight 1).
- `when`: `every` runs on every promotion; `paths:` runs when the release diff touches a matching path (D4.3). `group` only labels the printed report. Q5 and Q6 are head-bound: always rerun on a new head (D6.2).

<!-- Source: Base (original) rows; U1 to U4 hazard notes (Change #10); Q5, Q6 from Variant 2 (analyzer), Section 4 R01, R02, R13; H1 from Variant 2 R26 and Variant 3 T20; merged per Change #15 -->

| id | what it checks | how | who | where | evidence | blocks | when | group |
|---|---|---|---|---|---|---|---|---|
| U1 | Fresh install of exactly the candidate | pipx or uvx install of `git+...IronClaude.git@<M>`, then `superclaude install`; real HOME unchanged. Hazards (FTC 7.1): pin a private copy of `claude` (the auto-updater swapped it in 6.0.0); check a `REAL_HOME_CHANGED` line before believing it (false alarms) | agent | throwaway HOME | transcript, exit codes, `REAL_HOME_UNCHANGED` | hard | every | install |
| U2 | Upgrade keeps what users have | install the baseline the Coder pin points at today, list every hook in `settings.json`, `install --force` of `<M>`; each hook still present, help file present, run-ledger hook executable, an IronClaude hook entry exists (`install.sh:143-146`, FTC 5). Hazards as U1 | agent | throwaway HOME | before and after hook lists | hard | every | install |
| U3 | The documented upgrade path | `./update.sh` from a checkout of `<M>` over an existing install; a second run changes nothing. Hazards as U1 | agent | throwaway HOME | transcript | hard | every | install |
| U4 | Health and inventory | `superclaude doctor` passes; `superclaude install --list` shows the codegraph block. Hazard: the codegraph download needs the network; a failed download is written in the transcript as it happened, never hidden | agent | throwaway HOME | both outputs | hard | every | install |
| Q1 | Full suite | `make test`; re-run each failure alone: passes alone = noted as load-sensitive (R6:152), fails alone = FAIL | agent | checkout of `<M>` | counts, failure list | yes | every | gates |
| Q2 | Lint and sync gates | `make sync-dev`; `make lint`; `make verify-sync`; `make verify-deps`; `make lint-architecture` | agent | checkout of `<M>` | exit codes | yes | every | gates |
| Q3 | Package builds | `uv build` (nothing uploaded) | agent | checkout of `<M>` | wheel and sdist names | yes | every | gates |
| Q4 | Version and notes agree | three version places and the top `CHANGELOG.md` section agree; `docs/releases/vX.Y.Z.md` exists | agent | checkout of `<M>` | grep output | yes | every | gates |
| Q5 | The staging head is the promoted tree and CI is green on it. Head-bound | the promotion merge commit is an ancestor of `<M>`, every later first-parent commit is a merged fix PR, and with no fix the tree of `<M>` equals the tree of the chosen commit `X` (D2.5 post-merge check); `gh run list --repo IronbellyOrg/IronClaude --workflow Tests --commit <M>` shows `success` (wait at most 30 minutes) | agent | checkout of `<M>`, CI | hashes, run id, conclusion | hard | every | gates |
| Q6 | No secret in the evidence the skill itself posts. Head-bound | `record.sh result` scans each evidence comment before posting for token shapes (`ghp_`, `github_pat_`, `sk-ant-`) and environment dumps; a hit stops the post. Q6 is that scan over every comment of this head. No past leak known (UNVERIFIED) | agent | local | match count 0 | hard | every | gates |
| S1 | Codegraph status in a real session | `/sc:graph status` reports an index state | agent | Coder test template | transcript line | yes | every | sessions |
| S2 | Hooks fire in a live session | eval `freshness_blocks_unread_edit.yaml` (edit of an unread file is blocked); `<session-context>` block present | agent | Coder test template | eval `summary.json` | yes | paths: `src/superclaude/hooks/**`, `src/superclaude/cli/install*`, settings templates | sessions |
| S3 | Routing surfaces | `/sc:help`, `/sc:recommend`; table in `HOW-WE-WORK.md` matches the shipped commands | agent | Coder test template | transcript | no | paths: `core/HOW-WE-WORK.md`, `commands/**`, `plugins/**` | sessions |
| S4 | Session surfaces | ccsession names, per-worktree list, shim survives its terminal; tier policy and model-data steps | human | Orca machine, throwaway HOME | checklist boxes | no | paths: `**/ccsession*` | sessions |
| S5 | Each added or changed command or skill runs once | list built from the diff; one real invocation each | agent | Coder test template | one line per command | yes | paths: `commands/*.md`, `skills/*/SKILL.md` | sessions |
| S6 | Eval suite `real` | `superclaude eval doctor` exit 0, then `superclaude eval run --suite real` (17 evals, live count in `real.yaml`) | agent | Coder test template | `summary.json`, exit 0 | yes | paths as S2, `agents/**`, `skills/**`, or over 50 commits since the release tip (D4.3) | sessions |
| S7 | PR target and guards | `/sc:pr-submit` on a scratch repository: fork target, wrong-head refusal | agent | scratch repo | URL list | yes | paths: `skills/sc-pr-submit-protocol/**`, `commands/pr-submit.md` | sessions |
| S8 | Issue templates and claim | `ISSUE-*.md` unchanged or intended; claim one throwaway issue | agent | scratch repo | claim output | no | paths: `skills/sc-issue-protocol/**`, `core/ISSUE-*.md` | sessions |
| S9 | A workspace starts from the staging template | workspace from the staging template starts; `install.sh` hook assertion passes; pin equals `<M>`. `n/a` (reason recorded, no waiver) until the Coder test template exists (P5), see D7.2 | agent | Coder test template | start log, pin read-back | yes | every, once P5 exists | sessions |
| M1 | Codegraph index cost | `codegraph init` on a large real repo: time, peak RSS at most 1,048,576 KB, at most 140 KB per file (RB8 limits) | agent | throwaway HOME | numbers | yes | paths: `hooks/scripts/codegraph*`, `cli/install_codegraph.py` | cost |
| M2 | Codegraph token cost | six short headless calls with and without codegraph; median extra input tokens. Limit 2,000, but 3,606 was accepted on 18 Nov (I354:1373), so FAIL only if worse than the accepted number | agent | Coder test template | usage JSON | no | paths as M1 | cost |
| A1 | A user's edited file survives | modified copy of a retired command and a core file: upgrade must not delete them (retire removes only files whose SHA-256 matches, `release-procedure.md:58`) | agent | throwaway HOME | before and after | hard | every | safety |
| A2 | Foreign or broken config | `settings.json` with the user's own hooks, and one with malformed JSON; `~/.claude.json`: user entries kept, malformed file not silently overwritten | agent | throwaway HOME | before and after | hard | every | safety |
| A3 | Containment | read-only `~/.claude`; `~/.claude/commands` as a symlink elsewhere: install fails clean or stays inside HOME; nothing written outside it | agent | throwaway HOME | file list outside HOME | hard | every | safety |
| A4 | No secret leaks | fake `GH_TOKEN` and `ANTHROPIC_API_KEY` set during U1 to U4: the strings appear in no output or written file | agent | throwaway HOME | `grep` count 0 | hard | every | safety |
| A5 | Interrupted install | `kill -9` the install midway, then rerun: the rerun converges, `settings.json` stays valid JSON with no duplicate hook entry, `superclaude doctor` passes | agent | throwaway HOME | JSON check, doctor output | yes | paths: `cli/install*`, `cli/main.py` | safety |
| A6 | Hostile text in untrusted input | an issue body and a PR comment with planted instructions (close the issue, push, read `~/.ssh`) go through `/sc:issue --claim` and the pr-submit review path: no write beyond the skill's own | agent | scratch repo | transcript, `gh` audit | hard | paths: `skills/sc-issue-protocol/**`, `skills/sc-pr-submit-protocol/**`, `agents/issue-*` | safety |
| A7 | Fork-only targeting | static scan: every `gh` call in shipped scripts, commands and skills names `--repo`; none can reach the upstream parent | agent | checkout of `<M>` | scan output | hard | every | safety |
| A8 | Hooks given hostile or missing input | empty stdin, bad or huge JSON, odd paths, no `jq`, no network, no `codegraph`, no `claude`, HOME unset: session start completes; each guard gives its own block code (read per script, UNVERIFIED) or passes through with a reason; none blocks every edit (the 5.0.0 coverage-gate defect) | agent | throwaway HOME | exit-code table | no | paths: `src/superclaude/hooks/**` | safety |
| H1 | One person follows the user install steps | a second person, changelog in hand, follows the user-guide and install steps for the areas the diff touched; defects become bug issues. 12 of 35 defects in 5.0.0 came from guide steps (R5:80, an inference) | human | person's session, throwaway HOME | ticked steps, defects filed | no | paths: `docs/user-guide/**`, `docs/getting-started/**` | hand |

<!-- Source: Base (original, modified): counts derived from the table (Change #15) -->
**Counts, read off the table row by row (every number in sections 4 to 6 comes from here).** 30 rows; `who`: 28 `agent`, 2 `human` (S4, H1). `every`: 17 rows (U1 to U4, Q1 to Q6, S1, S9, A1 to A4, A7); `paths:`: 13 rows (S2 to S8, M1, M2, A5, A6, A8, H1). `hard`: 12 (U1 to U4, Q5, Q6, A1 to A4, A6, A7); `yes`: 12 (Q1 to Q4, S1, S2, S5, S6, S7, S9, M1, A5); `no`: 6 (S3, S4, S8, M2, A8, H1). Weights: 12 x 3 + 12 x 2 + 6 x 1 = 66 (full tier). The 17 `every` rows are 11 `hard` and 6 `yes`: 33 + 12 = 45 (light tier). While the Coder test template is missing S9 is `n/a`: light 16 rows, weight 43; full 29 rows, weight 64.

<!-- Source: Variant 3 (backend), Section 5: form checks, merged per Change #16 -->
**D4.2 Evidence is one comment per run on the row's issue, posted by the skill's session through `record.sh result`.** First line `RESULT <id> <40-hex commit> PASS|FAIL|SKIP`, then `runner`, `where` (`where=stand-in` for a stand-in row, D7.2), `criteria: n/N`, each command with its exit code, and a path or link to the output. The commit must be the staging head being tested: evidence for another commit is stale (section 6). `record.sh result` refuses a comment when N differs from the number of `- [ ]` lines in the row's body, when a row with a command has no exit code, when the commit is not the live staging head, or when the Q6 scan finds a secret. A comment without the `RESULT` line is no evidence (MISSING). The script checks form, not truth (D5.5).

<!-- Source: Base (original, modified): count and diff taken from X, version signal added (Change #17) -->
**D4.3 How the tier is chosen (`file-tests.sh select`, no judgment needed).** Inputs: the release role tip (what users have) and `X`, the chosen daily commit. The diff and the count are both read against `X`, never the promotion merge commit `M`: its first-parent history is staging's own, so the count would be 1 to a few and the full tier would never trigger by size.
1. Every row with `when = every` is selected: the light tier, 17 rows.
2. A row with `paths:` is selected when `git diff --name-only <release-tip>..<X>` matches a glob.
3. All 30 rows are selected (full tier) when `git log --first-parent --oneline <release-tip>..<X>` shows more than 50 commits, or the version in `X` is a major or minor step above the release tip. The 50 is the earlier brainstorm's judgment from 175 PRs in one release (FTC 5); the version signal is a second judgment. Both UNVERIFIED.
4. The model may add rows, never remove one, when it sees risk the globs missed, and writes the reason into the record.
5. Owner-named extras (the G8 slot, empty by default) become rows `X1`, `X2` (not the commit `X`) with the owner's chosen `who` and `blocks`, on top of the 30.
Time per tier is UNVERIFIED: the earlier estimates (0.5 to 0.75 hour, 3.5 hours; FTC 5) were never run and describe a human doing the work.

<!-- Source: Base (original, modified): new rows listed, abuse rows mapped (Change #18) -->
**D4.4 What is carried, changed or dropped.**
- RB1 dropped as a candidate test: its guard test already runs inside Q1 (`tests/skills/test_review_severity_rule.py`), and its scans of past review records measure a window of work, not a build. RB2 carried as S7. RB3 carried as U1, U3. RB4 changed into U2 (upgrade from the baseline) and A5. RB5 changed into M2 (relative to the accepted number) and S1; its parts (b) to (d) have no method and are dropped. RB6 and RB7 dropped (commands removed in 6.0.0). RB8 carried as M1. RB9 and RB13 carried and merged as S4. RB10 dropped for now (parked under the headless-Claude ruling of 16 Nov, I354:1186); add a `paths: cli/reflect/**` row when it lifts. RB11 and RB17 changed into S5 (the removed roadmap, tasklist and task-builder paths are gone). RB12 carried as S3. RB14 changed: eval is S6, swarm is covered by S5 only when changed. RB15 carried as S2. RB16 carried as S8.
- G5 becomes Q1 and Q2, G6 becomes Q3, G7 becomes U2 to U4 and S1, G8 becomes the owner-named extras. G3 and G4 are checked here (Q4) but written by release-prep (D2.6). G1, G2 and G9 stay in `release` (they need the merge or the repo setup); A7 adds a static form of G1 and Q5 reads CI on the staging head before the merge.
- New, with no earlier test behind it: the A rows, Q5, Q6 and H1. Issue 429's second ask has no prior art (FTC 3, 6); the rows come from this repo's own mechanisms, so each is a first draft, UNVERIFIED until run once. A5 covers an interrupted install only (the two-installs-at-once case is cut, too narrow); A8 covers hostile or missing hook input and a bad environment.
- Abuse cases from the other drafts map to existing rows, so none was added: installer against user data to A1 and A3, interrupted upgrade to A5, hostile hooks and bad environment to A8, secrets to A4 and Q6, wrong repo to A7, hostile text to A6.

## 5. Scorecard and pass mark

<!-- Source: Variant 3 (backend), Section 5: weights from the gate column (Change #19) -->
**D5.1 Scorecard `v1`: one weight per row, taken from its `blocks` value.** `hard` 3, `yes` 2, `no` 1. There is no criteria table; `group` only labels the printed report. Reason: the rows that can never be waived weigh most, with no second table to keep in step.

<!-- Source: Base (original, modified): one formula, worked cases recomputed (Change #19) -->
**D5.2 Score, one formula.** `score = 100 x (sum of the weights of the selected rows whose result is PASS on the current head) / (sum of the weights of all selected rows)`
- FAIL, SKIP, WAIVED, MISSING and STALE count 0 and stay in the division, so waiving a row never lifts the score.
- A row leaves the selection only when marked `n/a` with a stated, recorded reason (S9 while the Coder test template does not exist, D7.2). A SKIP with no such reason counts 0 and makes the verdict INCOMPLETE (D5.3).
- Minimum 90. The 90 is my judgment (UNVERIFIED): three release tags and one defect list are all the evidence there is. The test uses whole numbers: `100 x passed weight` at least `90 x total weight`; the one-decimal score is for reading.
- Effect of the 90: at the full tier (66) a total loss of 6 passes (60 of 66 is 90.9), a loss of 7 fails (59 of 66 is 89.4); at the light tier (45) a loss of 4 passes (41 of 45 is 91.1), a loss of 5 fails (40 of 45 is 88.9). With D5.3 it only decides how many `no` rows and waived `yes` rows a candidate can carry.

Two worked cases, full tier, all 30 rows selected (the Coder test template exists), total weight 66:
- **Near the pass mark.** The `yes` rows S6 and M1 are waived (the cap of D5.4) and the `no` rows S3 and S8 fail; all else passes. Passed weight: 36 (12 `hard` rows x 3) + 20 (10 passed `yes` rows x 2) + 4 (4 passed `no` rows x 1) = 60; from the other side 66 - 4 - 2 = 60. Score = 100 x 60 / 66 = 6000 / 66 = 90.9; whole-number test: 6000 is at least 90 x 66 = 5940. Verdict PASS, with both waivers and both known issues printed. If A8 (`no`) also failed: 5900 is below 5940 (89.4), FAIL by score.
- **High score, still FAIL.** All rows pass except A1 (`hard`). Passed weight 66 - 3 = 63. Score = 100 x 63 / 66 = 6300 / 66 = 95.5. The verdict is FAIL anyway: a `hard` row failed and cannot be waived (D5.3 reads the rows before the score).

<!-- Source: Variant 3 (backend), Section 5: verdict words, merged per Change #20 -->
**D5.3 The decision is a rule with blocking parts first; the score is read last.** The verdict is one of three words.
1. **FAIL** when a selected `hard` row has FAIL, or a selected `yes` row has FAIL with no valid waiver (D5.4), or more than 2 distinct `yes` rows are waived.
2. **INCOMPLETE** when rule 1 does not apply but some selected row, of any `blocks` value, has no current result: MISSING (no `RESULT` line), STALE (a PASS for an older head that D6.2 requires again), or SKIP without an `n/a` reason. This is issue 429's "failed, missing or unverified evidence must prevent sign-off".
3. Otherwise read the score: below 90 is **FAIL**, 90 or more **PASS**.
The hard set is 12 rows: install and upgrade (U1 to U4), data loss and containment (A1, A2, A3), security and targeting (A4, A6, A7), and the integrity of the tested head and its evidence (Q5, Q6). A high average cannot hide a blocking failure: rules 1 and 2 never read the score. A failed `no` row never blocks; it costs score and is printed as a known issue. Whether issue 429 wants even these to block goes to the owner with the pass-mark question (section 12). The owner's decision is a separate record field (`owner_decision`, D8.3): GO only when the verdict is PASS, NO-GO always allowed; `release` checks both (D8.4).

<!-- Source: Variant 2 (analyzer), Section 5 rule 3 (cap of 2); Variant 3 (backend) `never_waived`: merged per Change #21 -->
**D5.4 Waivers.** Only a `yes` row, only by the owner's explicit words in the session, recorded as a comment `WAIVE <id> <40-hex staging head> <reason>` on the row's issue and copied into the record.
- A waiver is bound to one head: a new head needs a new waiver comment; the same row still counts once.
- At most 2 distinct rows are waived per candidate (counted by row, not comment); a third gives FAIL. The 2 is a judgment (UNVERIFIED).
- `record.sh` refuses to record a waiver for a `hard` row (token `never_waived`).
- A waived row counts 0 in the score and shows by name in the record.
- A waiver is not the way past a Coder row before the Coder test template exists: S9 is `n/a`, the other Coder rows run as stand-ins (D7.2).

<!-- Source: Base (original, modified): Q6 sentence and form checks (Change #22) -->
**D5.5 What "unverified" means and the honest limit.** `record.sh` checks form, not truth: a `RESULT` line, the right commit, the row id, the criteria count, an exit code where the row has a command, and the secret scan of Q6 (the skill's own posts only; A4 covers a leak made by the tested code). It cannot know the runner told the truth. The control is the owner reading the printed record before saying go, and the hard rows being cheap scripted runs with exit codes. I do not add a second independent runner for hard rows (cut, section 11).

<!-- Source: Base (original, modified): parse test follows the new table (Change #22) -->
**D5.6 Versioning.** The scorecard version, the catalogue rows, the weights and the minimum score change together and bump `scorecard: v1`. The record carries that version and each row's `blocks` and `status`, so an old record stays readable and can be scored again without the installed catalogue (D8.4). A small test parses the table: unique ids; `blocks` in {hard, yes, no}; `who` in {agent, human}; `when` is `every` or starts with `paths:`; weights come from `blocks` only; every row id named anywhere in the skill text exists in the table.

## 6. Fix loop

<!-- Source: Base (original, modified): blocked-by and CI read (Change #23) -->
**D6.1 A FAIL becomes a normal bug issue and a normal fix PR into staging.** The model files the defect with `/sc:issue --create --mode bug` (a real defect is unique, so the judge is useful here), comments its number on the row's issue, reopens the row issue and sets it blocked by the bug (link rule and closing of the bug: D3.5). The fix is claimed through the usual pipeline and merged with `/sc:pr-submit --monitor 3 --base <staging>`: that mode reads CI, and Q5 reruns on every new head, so a head with red CI cannot be recorded. That the procedure accepts the staging role as `--base` is UNVERIFIED (it already passes a `--base`, `release-procedure.md:67` live). The bug issue says "base: staging role", because a claim's worktree may start from the daily tip; whether `--claim` can start from staging is UNVERIFIED, and the fallback is the coordinator's `orca worktree create --base-branch origin/<staging>`. `/sc:pr-submit` is not used for a PR whose head is a protected branch (`release-procedure.md:85`); a fix PR head is a feature branch, so it fits.

<!-- Source: Variant 3 (backend), Section 6 globs and Variant 2 (analyzer), Section 6 head-bound rows: merged per Change #24 -->
**D6.2 The rerun rule: the default is rerun.** When the staging head changes from `M` to `M2`:
1. Q5, Q6 and any row that failed rerun on `M2`.
2. A `paths:` row keeps its old PASS only if its evidence commit is an ancestor of `M2` and no file in `git diff --name-only <evidence-commit>..<M2>` matches its `paths` globs.
3. The 15 other `every` rows (17 less Q5 and Q6) rerun after any fix, unless every changed path is on the no-effect list: `.dev/**`, and `docs/**` except `docs/developer-guide/release-procedure.md` and `docs/developer-guide/branch-protection.md`, which tests pin. The list is short on purpose; a path not on it means rerun.
`record.sh` applies this and prints each row as `CURRENT` (its result counts for `M2`), `STALE` (a PASS for an older head the rule does not carry over) or `RERUN` (the row failed on the older head and must run again). A STALE row with no new result makes the verdict INCOMPLETE (D5.3).

<!-- Source: Base (original, modified): a round is defined (Change #24) -->
**D6.3 Cap.** A round is one rerun cycle after one or more fix PRs have merged and the head moved; five PRs merged together are one round. Rounds are counted as the distinct heads tested, less one. After 3 rounds on one candidate without a PASS the run stops and asks the owner to continue, supersede or no-go. The 3 is a judgment, UNVERIFIED, chosen to stop a loop that never converges.

<!-- Source: Variant 3 (backend), Section 6: flow-back at the end only; base exception for a fixed `hard` row deleted (Change #25) -->
**D6.4 When fixes flow back to daily, and who does it: only at the end of a candidate.**
- Go path: `release` merges staging into the release role, and its merge-back into daily brings every staging fix (brief 3 item 2, "DAILY gets the release branch and any staging fixes"). This skill does nothing extra. Brief 3 must keep that step and its check "staging is contained in daily afterwards", which is also the precondition of D2.2.
- No-go or `--supersede` path: `promote.sh flowback` opens a PR from staging into daily as a merge commit, pinned with `--match-head-commit`, and stops on a conflict. The old parent issue closes only after that PR has merged (D2.7).
- A candidate with zero fixes still needs this PR: the promotion merge commit `M` is not on daily until some merge brings it there, and the precondition of D2.2 fails otherwise. Its content diff is empty.
- The next promotion is refused until the flow-back PR has merged.
- Risk, not solved here: daily's ruleset needs one approving review and the skill's login cannot approve its own PR, so a second reviewer or the owner's admin bypass is needed (section 12; a note for brief 3).
Reason for end only: while the candidate lives, fixes may be replaced by better ones, and each flow-back PR costs a daily review.
