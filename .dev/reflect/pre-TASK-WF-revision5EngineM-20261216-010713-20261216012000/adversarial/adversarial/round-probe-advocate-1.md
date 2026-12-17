# Post-probe round (Round 2.5 follow-up), advocate for Variant 1 (reviewer card 1, analyzer)

Re-read for this round (paths relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1399/`): the plan and `source.md` in full; `src/superclaude/core/WORKER-CONTRACT.md:152-167`; `tests/skills/test_worker_contract.py:366-399`, `:1428-1439`, `:1882-1889`, `:2258-2268`, `:7153-7168`; `src/superclaude/cli/asks/net.py` (whole file); `src/superclaude/cli/asks/commands.py:135-162`; `src/superclaude/cli/asks/module.py:60-139`; `src/superclaude/cli/asks/relay.py:415-464`; `src/superclaude/cli/coord_watch/target.py` (whole file); `src/superclaude/cli/engine/registry.py`; `src/superclaude/cli/engine/cli.py:46-137`; `src/superclaude/cli/engine/worker.py:145-158`; `src/superclaude/cli/sweep/ledger.py:414-420,505-522`; `src/superclaude/cli/sweep/report.py:100-109`; `docs/testing/release/G08-coordination.md:30-94`; `docs/developer-guide/sweep-engine-runbook.md:15-28`; `tests/asks/test_asks.py` (search for `net_status`, `net-status`). Read-only git: `git diff HEAD` of G08 and the registry, `git show HEAD:` and `git show 0d1727401:` of `asks/module.py`, `git log -S` of G08. Nothing was run otherwise.

## Answer table

| item | verdict | blocking | severity | placement | evidence |
|---|---|---|---|---|---|
| 1. INV-014 + INV-022 (contract lapse sentence and its pin) | confirmed. The consensus narrowing of R1-F4 ("only `_RESTART_RULES` is unflagged") is false. | yes, for the lapse sentence; no, for the tuple and the `ask-safety-net` phrases | Blocking (R1-F4(b)); Medium stays for R1-F4(a) | inside R1-F4, re-widened and split: (a) `_RESTART_RULES` tuple, the `ask-safety-net` phrases and the ident rule, all of which fail loudly: Medium; (b) contract line 165's lapse meaning and its pin `net-status-reads` (`:397`): Blocking | `WORKER-CONTRACT.md:165` ("reports the job missing, disabled or the last scan older than 10 minutes ... runs `install-net`"); `test_worker_contract.py:389-398` (phrase `:397`), `:2258-2268` (key must stay); `commands.py:159-162` (absent job counts as healthy); plan:126 (named entries and search terms), plan:128 ("the delivery limit of 10 minutes and `superclaude asks net-status` stay"), plan:131-133 (checks); `test_worker_contract.py:1428-1439`, `:1882-1889`, `:7153-7168`; card `variant-1-original.md:18` (F4 already named line 165) |
| 2. INV-007 (G08:90 expects two module lines, three print) | confirmed with narrower scope: true, but it was there before this branch and the branch does not change the module count | no | Note (for this plan); fold-in recommended | new finding, P-3 | `G08-coordination.md:90`; `registry.py:13-17` (three modules); `engine/cli.py:125-137` (one line per spec, every trigger); `git diff HEAD` of G08 touches only lines 1-3 and adds a section after line 93; `HEAD:registry.py` already lists `coord_watch`; the line came in with `69c712054` (14 Dec); plan:177-179 and `source.md:49` scope Task 12 to the `cli: asks` step |
| 3. INV-006 (first-match `find_net` hides an enabled second job) | confirmed: the draft breaks plan:33 for a disabled job listed before an enabled one | no | Medium | inside R1-F5 (the unpinned edge cases of the `net-status` exit rule), as a second case labelled Drift (the draft breaks a rule the plan states correctly), unlike the unreadable-list case, which is inherited from the source | `net.py:42-43` (`next(...)`), `:105`, `:110`; `commands.py:159-162`; plan:33 ("exits 0 only when no enabled old job is listed"); plan:90 (no two-job row for `net-status`; two jobs are tested only for `retire_net`); `test_asks.py:641-671` (no two-job status row) |
| 4. INV-015 (G08, Task 10 and Task 11 give different key lists and exit rules) | confirmed with narrower scope: the statements are incomplete, not contradictory. Task 11 does not say "only", and Task 10 gives no wording for the exit rule. | no | Medium | new finding, P-1, cross-referenced to R2-F1: the G08 fix should define one statement that Tasks 10 and 11 copy | plan:155 (five keys, "its exit rule" with no wording); plan:167 ("exits 1 when an enabled old job is listed or the last scan is older than 10 minutes": the no-scan case is missing); `net.py:106-107` (optional `problem`), `:111-113`; `commands.py:159-162` (`lapsed` None exits 1); plan:15 ("all say the same"); plan:158, :170 (word searches only) |
| 5. INV-004 (`retire-net` run while the frozen engine build still has the old asks spec) | confirmed: the gap is real and no text in the plan states the order | no | Medium | new finding, P-2 | `sweep-engine-runbook.md:22-23` (frozen build of `integration` at `0d1727401` in `/home/coder/.aidev/engine-venv`, replaced by hand); `git show 0d1727401:src/superclaude/cli/asks/module.py` line 101 `trigger="orca-automation"` (not run by the tick); plan:128 (contract tells the reader to remove a leftover job with `retire-net`), plan:155 ("cutover step 2 ... is done by this branch for the ask side"; X-006 named as a precondition, the build swap not named) |
| 6. INV-008 (45 s budget, 30 s send margin, lookup before the sends) | confirmed with narrower scope: the mechanism is real; no measured case | no | Medium (raised from Note) | inside R1-F10. Its verdict changes from "rejected as a plan defect" to "confirmed with narrower scope: a design risk the plan inherits; the remedy is the owner's call" | `target.py:39-42`, `:68-76` (the lookup needs 30 s left before git and again before `run-list`); `module.py:108`, `:117` (`ready` needs 30 s left), `:121-139` (a skip sets no reason, `ok=True`); `relay.py:437-438` (`last_scan_at` written before any send), `:453-455`; `worker.py:150` (deadline = start + `timeout_s`); runbook:23 (lookup measured at 0.18 s) |
| 7a. INV-002 (scan time writer and reader) | confirmed with narrower scope: the failure is visible, not silent | no | Note | new finding, P-4 | `worker.py:156` (`params={}`); `ledger.py:414-420` (path from env, else `HOME`), `:514-519` (`record_scan` never creates a ledger); `relay.py:438` (result kept, never checked); runbook:26 (the cron ledger line uses the same `HOME`-based path) |
| 7b. INV-016 (`NO_SCAN_LINE` "it is not installed") | confirmed | no | Medium (unchanged for R1-F7) | inside R1-F7 (stale text outside the named sections) | `sweep/report.py:106-109`; plan:21 (edits under `src/superclaude/` are allowed) |
| 7c. INV-021 (`-k "send or relay"` filter) | confirmed, minor | no | Note | inside R1-F2 | plan:48-49 |
| 7d. INV-023 (a stubbed tick cannot show that the sweep ran) | confirmed, minor | no | Note | inside R1-F8 | plan:64; `engine/cli.py:57` (passes only `only=`) |
| 7e. INV-024 (no test reads the edited guides) | confirmed | no | Note (strengthens R1-F7) | inside R1-F7 | plan:159 ("the tests that read these guides"); a search of `tests/` for the four guide names finds only `tests/skills/test_worker_contract.py` (another file) and `tests/skills/test_implement_unattended.py` (the inactive guard of INV-018) |

## Item paragraphs

**1. INV-014 and INV-022: Blocking, as R1-F4(b).** Line 165 of the contract says the coordinator reports a lapse "when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes", and then runs `install-net`. After this branch a missing old job is the normal, healthy state: `commands.py:159-162` counts `legacy_job != "present"` as healthy. The phrase up to "older than 10 minutes" is pinned word for word by `RULE_PHRASES["net-status-reads"]` (`test_worker_contract.py:397`), and `:2266-2268` requires that key to stay. So the pin has to be rewritten; deleting it is not an option.

Task 8 does not require the new lapse meaning. Its file list names only `ask-net-reuse-session`, `ask-net-no-model-loud` and one test (plan:126). Its search terms reach line 165 only through the token `install-net`. Its description says "the delivery limit of 10 minutes and `superclaude asks net-status` stay" (plan:128), which reads naturally as "keep the sentence". Its checks (plan:131-133) are: the tests pass, a test bans `--reuse-session`, `--migrate` and `session_model`, and the contract names `retire-net`, the tick, `--from ask-relay`, 5 minutes and 10 minutes.

So the following change passes every Task 8 check: replace `install-net` with `retire-net` and keep the pinned phrase. The resulting contract tells the coordinator to report a lapse to the person on every start, wake and wait timeout once the job is gone. It also offers `retire-net` as the cure for a stale scan, which `retire-net` cannot fix. That is a check that "would pass a wrong result", the agreed blocking test, in the coordinator's binding rule text. The fix changes a required behaviour and a check. Task 8 must:
- state the new lapse: an enabled old job listed, a last complete scan older than 10 minutes, or no complete scan recorded;
- state what follows each case: `retire-net` for a leftover job, and a check of the engine tick for a stale or missing scan;
- name the `net-status-reads` phrase in its file list.

This is inside R1-F4's original scope: the card named line 165 ("`WORKER-CONTRACT.md` line 165 ('runs `install-net`') must be rewritten", `variant-1-original.md:18`). I conceded too much in Round 2 when I agreed that the catch-alls cover it. They cover the token, not the meaning.

Following the R1-F6 precedent, R1-F4 splits:
- **(a) stays Medium.** The `_RESTART_RULES` `KeyError`, the three `ask-safety-net` phrases (`:375`, `:377`, `:378`) and the ident rule of `_check_rule` (`:1436-1439`, the ident and the first phrase on one line) all fail loudly under Task 8's own test run. Plan:128 also explicitly removes "recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes", so the `ask-safety-net` entry cannot survive unedited.
- **(b) is Blocking.** This is the lapse sentence and its pin.

The claim "only the tuple is unflagged" is withdrawn.

**2. INV-007: Note, new finding P-3. It existed before this branch and is outside the plan's change.** `G08-coordination.md:90` expects "one line per module (`sweep`, `asks`)". The registry holds three modules (`registry.py:13-17`), and `engine/cli.py:125-137` prints one line per spec, whatever its trigger. So a strict runner sees three lines.

The defect predates this branch. The working-tree diff of G08 touches only the `covers:` line and a new section after line 93. The `HEAD` registry already lists `coord_watch`. The sentence came in with `69c712054` (14 Dec). This branch changes neither the count nor the `status exit=0` result: `status_command` always exits 0.

A-003 made G08:49 blocking because the plan's own change makes that line impossible to pass: the specified `net_status` cannot print `installed`. G08:90 fails with or without this plan, so correcting the plan changes no behaviour, check or decision the plan owns. The caller's rule grades the plan, not the file.

It is still a real defect in a file Task 12 already edits. The cheap fix is to fold one sentence into Task 12 ("one line per module: `sweep`, `asks`, `coord_watch`") or to log a follow-up. If the merger prefers Medium because the fix costs one line in a file the plan already touches, I would not contest it. Blocking is wrong.

**3. INV-006: Medium, inside R1-F5.** `find_net` returns the first row with the name (`net.py:42-43`), and `net_status` uses it for `enabled` (`:110`). Take a disabled job listed before an enabled one: `enabled` is False, and `commands.py:159-162` exits 0 while an enabled old job is listed. That breaks plan:33 and `source.md:39`. Plan:90 tests two jobs only for `retire_net`; the `net-status` rows (`test_asks.py:656-665`) have no two-job case.

This half of R1-F5 is Drift: the draft breaks a rule the plan states correctly. The unreadable-list half is inherited from the source. Both are the same function and the same missing rows, so both belong in one finding with one fix:
- compute `enabled` over every named row (any enabled row counts);
- add a two-job row and an unreadable-list row to plan:90.

It is not blocking, for the same reasons R1-F5 is Medium. The rule is stated correctly. The Task 1 reviewer reads `net.py` in full against plan:33 (plan:20). The case needs two jobs of the name with mixed states, which only a failed `--migrate` could have left. Nothing is lost: at worst a leftover job keeps relaying beside the module, and the ask id is the dedupe key.

**4. INV-015: Medium, new finding P-1.** Once the R2-F1 fix is applied, there are three statements:
- G08 lists five keys plus the optional `problem`, and says exit 1 for an enabled old job, a lapse or no scan.
- Task 10 dictates the five keys and "its exit rule" with no wording (plan:155).
- Task 11 dictates "exits 1 when an enabled old job is listed or the last scan is older than 10 minutes" (plan:167). That omits the no-scan exit 1 (`lapsed` None fails `is False`), and the code does exit 1 there.

None of them is false. Task 11 does not say "only", and no pass/fail check depends on the guides: the checks are word searches (plan:158, :170), and no test reads the guides (INV-024). So it is not blocking. It does leave plan:15 ("all say the same") unmet. The fix is to write the statement once, in the R2-F1 fix, and have Tasks 10 and 11 copy it. The statement covers: keys with `problem` optional; exit 1 for an enabled old job, a stale scan or no scan; and whatever R1-F5 settles for an unreadable list.

**5. INV-004: Medium, new finding P-2.** The host tick runs a frozen build of `integration` at `0d1727401` (`sweep-engine-runbook.md:23`). At that commit the asks spec is `trigger="orca-automation"` (read-only `git show`, line 101), so the tick never runs it. The coordinator's own `superclaude` is a different install (runbook:22: `/usr/local/bin/superclaude` was not touched).

Suppose the rewritten contract (plan:128) is installed and someone runs `retire-net` before the engine build is replaced. Then nothing relays. Plan:155 even calls cutover step 2 "done by this branch for the ask side", and it names X-006 as a precondition but not the build swap.

It is not blocking. The gap shows within 10 minutes: no scan is recorded, so `net-status` reports `lapsed` true or exits 1 on no scan, provided item 1 is fixed. Asks stay pending in the transcripts and are relayed once the tick has the module. No data is lost, and no check is wrong. It is a missing order, so it is Medium. Tasks 8 and 10 should say: remove the old job only after the engine build that holds the asks tick module is installed and `engine status` shows `asks` with trigger `engine-tick` and a recent complete scan.

**6. INV-008: Medium, inside R1-F10. The R1-F10 verdict changes.** In Round 2 both advocates rested the Note grade on "the next tick retries". The probe shows a mechanism that can repeat:
- The lookup goes first: it needs 30 s left before git and before `run-list` (`target.py:39-42`, `:68-76`).
- Each send also needs 30 s left (`module.py:108`, `:117`) inside a 45 s budget (`worker.py:150`).
- So a `run-list` slower than about 15 s skips every send in that tick.
- `relay.send` writes `last_scan_at` before the sends (`relay.py:437-438`), and a skip sets no reason (`module.py:121-139`).
- Result: the record says `success` and `net-status` reads healthy while asks wait.
- If Orca is slow tick after tick, the 10-minute limit passes with no signal. The old precheck even states the opposite design goal: "so the safety net never looks healthy before a send" (`relay.py:407-408`).

R1-F10 moves from "rejected as a plan defect" to "confirmed with narrower scope", Medium. It is not blocking. The one measured lookup took 0.18 s (runbook:23), so no case is shown. The ask is not lost. And the remedies touch named design: a reason token changes decision 3 (`source.md:36`), and recording the scan only after the sends changes Design 1's order. That makes it an owner question, not a defect the reviser can correct alone. The plan could still add a Task 4 test that a tick with every ask skipped is visible somewhere, for example in the `skipped` count, which `engine status` text does not print.

**7. Other entries.**
- **INV-002: Note, new P-4.** The mechanism is real: `params={}`, and `record_scan` returns False with no ledger, which the module never checks. But it fails visible: `net-status` reports the lapse. On this host the cron ledger line resolves the same `HOME`-based path as the tick (runbook:26). Whether the coordinator's session sets `SUPERCLAUDE_RUN_LEDGER` or `XDG_STATE_HOME` is unchecked [INFERRED].
- **INV-016** adds one stale product string to R1-F7: `sweep/report.py:106-109`, "it is not installed". Editing it is within plan:21. R1-F7 stays Medium.
- **INV-021** (R1-F2): new test names must match `-k "send or relay"`. Any natural name does, so it is a Note.
- **INV-023** (R1-F8): "(it also runs `sweep`, its need)" at plan:64 needs a check on the need closure or on the stub's arguments. Note.
- **INV-024** (R1-F7): plan:159's "the tests that read these guides" is a false premise of the same kind as R1-F6(b). It confirms that nothing automated backs R1-F7. Note, and R1-F7 stays Medium.

No other probe entry changes a merged verdict.

## Revised totals

- **3 Blocking:**
  - R1-F1
  - R2-F1 with R1-F6(a)
  - R1-F4(b), new this round: the contract's lapse sentence and its `net-status-reads` pin
- **10 Medium:**
  - R1-F2
  - R1-F3
  - R1-F4(a)
  - R1-F5, widened by INV-006
  - R1-F7, widened by INV-016
  - R1-F8
  - R1-F9
  - R1-F10, raised by INV-008
  - P-1 (INV-015)
  - P-2 (INV-004)
- **4 Note:**
  - R1-F6(b)
  - R1-F11
  - P-3 (INV-007, pre-existing; fold into Task 12 recommended)
  - P-4 (INV-002)

INV-021, INV-023 and INV-024 are Notes recorded inside R1-F2, R1-F8 and R1-F7; they add no rows.
