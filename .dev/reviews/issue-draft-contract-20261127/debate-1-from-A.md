# Debate 1 from A: critique of drafts B and C

Commands I ran for this round (all read-only, 2026-11-27 about 15:25 UTC): `git show origin/master:` for `cycle.py` 975-1000, `predicates.py` 10-18, `github.py` (MARKER_JQ), the contract (grep "unknown"), `claim.md` (grep "ship gate"), `tests/skills/test_worker_contract.py` and `tests/issue_watch/test_cli.py` (grep test names); `gh api repos/IronbellyOrg/IronClaude/issues/534/comments` filtered on the claim marker; `jq` counts over `audit.jsonl` and `audit.jsonl.1`; `crontab -l`; `ls -la` of the git hooks folder; `git log origin/integration..origin/master`; `sed` of `.dev/issues/517/next-steps.md`.

## 1. Critique of draft B

### 1.1 Real strengths versus A
1. **B found a fact A got wrong.** A says (twice, in "Already made" and via the preamble) that the watcher "never retries" an `unknown` entry. B 1.5 is right: `cycle.py:983-994` on origin/master sends an entry in state `launched` or `unknown` to a marker check; if a comment containing `<!-- sc:issue:claim -->` (`predicates.py:14`) was posted after `pending_at`, the entry becomes `claimed` (transition T-10); otherwise it ends `already_dispatched`. I confirmed the code. I also confirmed 534 has 0 marker comments (`gh api ... | length` printed 0). So `unknown` is "not relaunched, but self-heals if the claim finishes". A's contract wording (point 6, "the watcher will not retry it") would tell the owner something half false. This is B's most valuable addition.
2. **B pins the Part B tests.** B names `test_status_json_has_exactly_the_design_fields` (master `tests/issue_watch/test_cli.py:893`) and `test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015` (`:1036`); I confirmed both lines on master. A said only "UNVERIFIED how strict that shape is". B is right that Part B changes pinned behaviour on purpose.
3. **B pins the contract test more exactly.** It notes the negative test replaces the phrase `writes no worktree record`, so that phrase must stay in the bullet. A missed that. Master's helper is at `test_worker_contract.py:3295` and `:3303` (B says "about 3290-3302", fine; A cited 3239-3265, which is the older checkout and is wrong for master, which is the base A told the agent to use).
4. **B checked the L2 hooks on disk.** `ls -la` shows `pre-push` and `pre-push.launch-level` both exist, dated Nov 17. A left that UNVERIFIED.
5. **B has a "Step 0" (owner decision before any diff) and a "re-check these first" command list.** A has neither; A's Done-when starts at the edit.
6. **B notes the stale-window mechanics** (`STALE_AGE_S = 86400`, `cycle.py:46`; I confirmed line 46 on master), so `status` will list 534 under `stale` around 2026-11-28T03:26Z. A said `stale` was empty but not why or until when.
7. B explains #816 (alert after three bad cycles) would not catch this because every cycle exits 0. A did not relate #816.

### 1.2 Weaknesses in B
1. **Length and bloat.** About 205 lines. Rows such as #733, #450, #442, #678 and the "Hazards" list repeat each other or add little. A blind agent has to read a lot before it reaches the three decisions. Section "What was tried" holds an 8-item corrections list that belongs to the coordinator's briefing, not to the issue body a stranger reads (the issue should state the corrected facts, not the history of the errors).
2. **"About 12 hours of cycles" does not fit its own numbers.** B 1.5 says 356 `already_dispatched` lines "fits about 12 hours of cycles". The cron line is `* * * * *` (every minute; I ran `crontab -l`) and the last six `cycle` audit lines are one minute apart, so 12 hours is about 720 cycles. My own count of 534 lines today is 359 `already_dispatched`. The number may be right for another reason (not every cycle writes a decision line for every issue) but B asserts a fit it did not check. Minor, but it is exactly the kind of "plausible number" a blind agent will repeat.
3. **B claims the terminal's session "has since been used for other work" and "is alive" as one VERIFIED line.** VERIFIED is only: terminal connected, title, last output, unrelated screen. "A lost reply" and "the same session has since been used" are inferences (B tags the first INFERRED, the second not). Weak tagging.
4. **Part A item 2 forbids reading Project fields "as if they were launch values" but still allows them "as evidence to show the owner".** That is sensible, but the item mixes a rule and a permission in one sentence; a blind agent could read the permission as an instruction to read them every time. Needs one explicit sentence: "read them only to show the owner, label them live".
5. **Decision 3 ("where Part B lives") is a menu with weak grounding.** B says #819 is a poor home because it needs an operation id (INFERRED), but #816 is also a poor home by B's own finding (534 exits 0 every cycle). The recommendation to put B "inside #816 or #819" contradicts B's own 1.5/RC3 reasoning; the better recommendation is "own PR".
6. B states "Issue 772's text 'every level above None is switched off' is also stale" and "`first-run.txt` ... INFERRED: written by the first run only". The second is fine; I did not check the first quote in 772.
7. B puts a 5-point "checks a human can use" list that includes "(a) it cites `launch-prompts.json` as the first source" but nowhere says what the agent should do if the file is missing for a project other than IronClaude (each project has its own state folder). Not stated whether `state_dir` comes from the config (B Part A item 1 does say "in the `state_dir` of that project's watcher config", good).

### 1.3 Where B and A disagree, and who is right
| Point | A | B | Evidence and verdict |
|---|---|---|---|
| Does the watcher ever retry an `unknown` entry? | "never retries" | Clears itself if the claim marker comment appears | B is right (`cycle.py:983-994`, T-10; 534 has no marker). A must be corrected |
| Is the session for 534 alive? | Terminal exists, shows unrelated work; "alive, idle or dead" unknown, then INFERRED "not working on 534" | "alive" and reused | Same observation. A's wording is more careful; B's "alive" is true only for the terminal process, not for the claim |
| Test line numbers for the contract pin | 3239-3265 (older checkout) | about 3290-3302 (master) | B is right for the base branch (master `:3295`, `:3303`) |
| Part B and pinned tests | "UNVERIFIED how strict" | names the two pinned tests | B is right (lines confirmed on master) |
| Where to put the Part B work | separate second PR after A | inside #816 or #819 | A is right: B's own facts (exit 0 every cycle; no operation id) make both homes poor |
| 703 hook files | not checked | exist, Nov 17 | B right (`ls -la`) |
| Cycle cadence | "every two minutes" (from the preamble) | "every minute" | B is right: crontab `* * * * *`, last cycle lines one minute apart. A's statement is wrong |
| Project Status unreliable as stage source | yes (live Status Backlog) | yes (1.4) | Agree |
| Ship gate open | yes | yes (adds PR 851 and 856 dates) | Agree |

## 2. Critique of draft C

### 2.1 Real strengths versus A
1. **C has the tightest "how a human validates" list** (five read-only checks including "no second session for 534 in `orca terminal list`") and a Done-when item 3 that demands showing the new test fails when the wording is removed. A's blind-reader check is looser.
2. **C raises the base-branch question (O4).** Repo `CLAUDE.md` says branch from `integration`; the owner's memory rule says rebase on `origin/master`. I resolved it: `git log origin/integration..origin/master` has 8 commits and `origin/master..origin/integration` has 0, so `integration` is a strict ancestor of master and master is the right base. C could have answered this; A and B simply chose master without explaining.
3. **C verified 517 and the other completed claims write `Stage:`/`Level:` at lines 6-7 of `next-steps.md`** (I confirmed 517: lines 6-7 read `Stage: debug`, `Level: none`). That proves the contract's source works for finished claims and only fails for early stops. A did not say this, and it sharpens RC1.
4. **C quotes master `claim.md:137` "Ship gate: open ... ran and passed on 2026-11-25"** (confirmed by grep). A and B did not cite it.
5. C lists the cron line and log path (`/home/coder/.aidev/logs/issue-watch.log`) and flags the log as the cheap next place to look for why Orca's reply was unreadable. Good pointer; A has nothing similar.
6. C's "Do NOT" list adds "do not type into or close the 534 terminal" and "do not create a worktree for yourself", both sensible. (A omitted the terminal.)

### 2.2 Weaknesses in C
1. **C's proposed fix reads Project Status as the fallback stage source, and never mentions that 534's live Status is `Backlog`.** C Proposed item 1: "when it is missing, reads the Project fields `Pipeline` and `Status` read-only", plus "never asks the owner for a value a source gives". Done-when 1(b) repeats it as step two of a fixed order. I read the live item (`gh api graphql`): Status `Backlog`, Pipeline `Full Submit`, Approved empty. Following C's order on 534 today gives level `full submit` (right) and stage `Backlog` (no stage at all; `STAGE_OF_STATUS` has no `Backlog`), so a blind agent obeying C would either fail or guess. B and A both caught this; C missed it. This is the largest decision-changing error in C. It also conflicts with C's own rule "never guess".
2. **C says "the claim line is NOT guaranteed to exist" (correct) but then orders the Project-field read second** rather than "ask the owner". The honest fallback, given that fields move after launch, is ask-the-owner with the live fields shown as labelled evidence (A and B).
3. **C misses the self-healing marker path** exactly as A did. C's "INFERRED: it never retries (the code never relaunches `unknown`...)" is partly wrong: the code does leave `unknown` through T-10 when the claim comment appears. C's Done-when 1(f) "never re-claimed, reset or relaunched" is fine, but the explanation will mislead.
4. **C says "`unknown` was a false alarm here"** (section A). Too strong: a session started, yes, but the claim itself did not complete (only `scout.md`; no marker comment; terminal now used for other work). For the watcher's purpose the claim stalled; the launch was "unconfirmed", not "false". The phrase could push a reader to treat 534 as healthy.
5. **O1 offers "let a person continue its claim in the existing terminal"** without evidence the terminal can still run the claim; its screen shows an unrelated brainstorm session. A and B both treat that terminal as owner-owned and do not suggest continuing the claim there.
6. **C's cycle cadence** ("no gap over 10 minutes"; "cron every minute") is fine, but it also says "356 lines (03:28:14Z to 15:18:09Z)", which again does not equal one per minute; not explained.
7. **Test pins are cited at checkout line numbers** (`about lines 3238-3251`) while telling the agent to branch from master; C does add "master changed this test file (72 lines); re-read it", which is honest but leaves the work to the reader. B gave the master numbers.
8. **C's Part B check lists tests that "also mention `status_report`" (`tests/unit/test_ccsession_tiers.py`, `tests/swarm/test_e2e_user_guide.py`) as UNVERIFIED consumers**; I did not check these either. B names the actual pinned tests instead, which is more useful.
9. C does not name the `writes no worktree record` phrase the negative test depends on.
10. Heavy length again (about 165 lines) with some repetition between sections B, C and D.

### 2.3 Where C and A disagree, and who is right
| Point | A | C | Evidence and verdict |
|---|---|---|---|
| Fallback when the claim line is missing | ask the owner; Project fields only as a labelled cross-check; Status never a stage source | read Project fields `Pipeline` and `Status` as the second source | A is right. Live 534 Status is `Backlog` (GraphQL read), not the launched `spec`; `Backlog` maps to no stage |
| Is the `unknown` for 534 a "false alarm"? | session started but claim stalled | "false alarm" | A is closer: no marker comment (count 0), only `scout.md` |
| Does `unknown` ever clear? | said never (wrong) | said never (wrong) | Both wrong; B is right (T-10) |
| Base branch | `origin/master` | open question O4 (integration or master) | Master: `integration` is 8 commits behind and contains nothing master lacks |
| `next-steps.md` works for finished claims | not said | verified (517/703/891) | C adds a useful fact |
| Part B tests to update | UNVERIFIED | UNVERIFIED consumers listed | Neither is as good as B |
| Reading Orca terminal titles to reconcile `unknown` (O2) | not proposed | proposed as open, assigned to #819/#788 | Reasonable; keep out of scope as C says |
| Ship gate | open | open | Agree |

## 3. The three weakest points of draft A that B or C handle better

1. **A states a false fact: "the watcher never retries `unknown`".** It appears in A's "Already made (do not reopen)" list and underlies contract point 6 ("the watcher will not retry it") and the plain-English block. B 1.5 is right: an `unknown` entry becomes `claimed` by itself when the claim posts its marker comment (`cycle.py:983-994`, T-10). A copied the preamble's INFERRED claim and did not read the branch. Fix: say "never relaunched; clears itself only if the claim's marker comment appears (none for 534 today)". Also fix A's "runs every two minutes" (cron is every minute: `crontab -l`, cycle lines one minute apart).
2. **A cites the wrong test line numbers and misses pins.** A's test pin cites `test_worker_contract.py:3239-3265` (the older checkout) while telling the agent to work from `origin/master`, where the helpers are at `:3295`/`:3303`; it also omits that the negative test needs the phrase `writes no worktree record` to stay in the bullet (B) and leaves Part B's pinned status tests as "UNVERIFIED how strict" when B named them (`test_cli.py:893`, `:1036`, and `:1023`). A blind agent following A could break the negative test or be surprised by pinned status keys.
3. **A has no "Step 0: owner decides first" and no "re-check these first" command list, and A leaves the L2 hook files unchecked.** B tells the agent that its first output is a recommendation, not a diff, and gives five read-only commands to re-verify state (the numbers move hourly). C adds the human validation list including "no second session in `orca terminal list`" and the proof-by-temporary-edit that the new test fails. A's hook finding (the files exist, dated Nov 17, B verified) and C's fact that finished claims do write `Stage:`/`Level:` (517 lines 6-7) are both absent from A. A also never resolved the base-branch question that C raised (answer: `origin/master`; `integration` is an ancestor).

Net: the best merged draft is B's structure and checks, C's validation list and finished-claim fact, A's tighter fallback rule (ask the owner; Project Status never a stage source; A and B agree, C is wrong) and A's shorter length, with A's "never retries" corrected to B's marker-comment rule.
