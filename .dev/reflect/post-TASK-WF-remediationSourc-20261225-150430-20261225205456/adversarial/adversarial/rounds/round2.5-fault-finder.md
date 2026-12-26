ROUND 2.5 INVARIANT PROBE, issue 1853. I read the sources and saved logs with Read and Grep only, and ran nothing.

Short names:
- LG = `src/superclaude/hooks/scripts/launch-level-guard.sh`
- WG = `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
- TG = `tests/hooks/test_launch_level_guard.py`
- TW = `tests/hooks/test_launch_level_guard_worker.py`
- CMP = `artifacts/t5-compare.py` in the task folder

---

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: `LL_PN` (the program name the send check demands) is always set before use, never carries over from an earlier call, and cannot weaken the pattern used before the change.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- LG:584 sets `LL_PN=orca-ide` on the same line as `LL_SA=0`. It is read only at LG:645, inside `if [ "$LL_SA" = 1 ]` (LG:643), so an inherited environment value is overwritten.
- LG:628 can only move it to `orca`, never back. Before the change, `LL_SA=1` required a scanned word whose basename is `orca`. That same word now forces `LL_PN=orca`, so the pattern is identical for every command that reached the check before.
- `[ "$b" = orca ] && ...` returns 1 for `orca-ide`. This is harmless because the script sets only `-u -o pipefail` (LG:14), not `-e`.
- The newly reachable check also writes `LL_SN` (LG:664), which the git scan uses as a segment index. LG:736 resets it to -1 first.

---

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: In the worktree guard, starting a collection for `orca-ide` cannot erase or alter a pending `orca` collection that would have been refused.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- `isorca` is written only at WG:90 (new context, 0), WG:101 (evaluated, 0) and WG:145 (set to 1).
- A pending collection meets a second command word only through the empty `()` path (WG:234), which restores `need` without calling `fin`. There, `!isorca[o]` at WG:145 skips the reset for `orca-ide`, so the words are tracked as before (WG:117).
- A later `orca` or `$` word resets every field exactly as before. `isorca` steers no tokenizer branch other than tracking.
- `tests/hooks/test_require_orca_worktree_agent.py` pins `orca worktree create() orca-ide status` as refused.

---

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: The guard always finishes and returns its decision. Point 2 rests the hard limit on code reading and the compare log, and never states this precondition.
STATUS: UNADDRESSED (Variant 1's card covers it as an inference; the consensus dropped it)
SEVERITY: MEDIUM
EVIDENCE:
- The launch guard is stopped at 5 s (`src/superclaude/hooks/hooks.json:151`) and the worktree guard at 3 s (`hooks.json:111`). The design records "hook killed at timeout: call goes ahead" (`docs/designs/sc-issue-launch-level-hook.md:219`). The technical reference, line 1040, says the same from the vendor documentation, with live host behaviour unverified.
- The change adds work for each `orca-ide` word (LG:600-634). A command refused before for another reason, such as `git push origin x; ` plus thousands of `orca-ide` words, now takes longer to refuse.
- The largest timed row is 3,000 repeats, about 48 KB (TW:100, limit 3 s at TW:109). About 7,279 bare `orca-ide ` words fit under the 65,536-byte cutoff (LG:537).
- Most name-swapped timing rows in the compare run exceed that cutoff: 12,000 x 9, 5,000 x 16 and 3,000 x 23 bytes. They were refused as too long and never reached the new branch.
- Why this is not HIGH: the same branch handles 12,000 `orca` words inside 3 s (TW:95), and its inner loop stops early (LG:610, 619). A real overrun is unlikely, but it is not measured.

---

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: Exit code 2 in the compare run means the live hook would also have refused.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE:
- CMP:125 uses the test helper with a 10 s limit (TG:146), and CMP:140 uses 10 s for the worktree guard. The live limits are 5 s and 3 s.
- CMP:172 counts a result of -1 as newly allowed, but -1 appears only after 10 s. A refusal that took 5 to 10 s (launch guard) or 3 to 10 s (worktree guard) would be logged as "still refused" although the live hook would have been cancelled.
- The log records no durations, so `refused-today-now-allowed=0` proves equal decisions, not decisions in time.

---

ID: INV-005
CATEGORY: count_divergence
ASSUMPTION: The quoted totals agree with each other and with the logs.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- `t5-compare.log:1,311,312,382,383`: 680 x 3 = 2040; 309 + 0 + 69 = 378; newly allowed is 0 in all three modes.
- 5271 passed appears in both `t6-four-files.log:83` and the rerun `verify-logs/pytest-four-files.stdout:81`.
- `diff.patch` has 13 file headers. The supplied git status lists 14 modified files, the extra one being `diagnosability-rounds.json`.
- "The original rows run at four levels" holds for every `orca` row in the list. The turn-route table runs only at W (TG:3742), but its two `orca` rows (TG:3723-3724) also appear at TG:3303-3304, which run at all four levels.

---

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: 2040 runs over 680 "commands" is the size of the evidence for the hard limit.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE:
- The 680 runs with no session record cannot show a lost refusal. With no `sessions` folder the old and new scripts exit 0 at LG:181-186, or at LG:509 if the text holds a launch marker. Only 1360 runs can test the limit.
- The 680 entries are not all commands. CMP:49-59 collects every string containing "orca" from the test constants, including row labels such as `orca-send` (TG:3723) and `NATK-34-orca` (TG:4618).
- The conclusion does not change, but the merged report should say 1360 meaningful runs.

---

ID: INV-007
CATEGORY: collection_boundaries
ASSUMPTION: The de-duplicated row list keeps every refused `orca` row and does not shrink silently.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE:
- TG:184 drops rows the name swap leaves unchanged (`tmux`, `claude`, `ccsession-orca`). That is correct, and order and duplicates are handled by `dict.fromkeys`.
- One refused call of `orca` is left out: the word split by a line continuation (TG:1857 and TG:4618). Its expected message is LL-UNKNOWN, so the filter `ids == ESCAPE` (TG:5113) skips it, and the swap pattern could not match it anyway. Its `orca-ide` form is still refused at every level, because LG:543-544 tests the raw text without reading the name and LG:965 refuses that class.
- TG:5118 has no row-count check. If the source lists stopped matching, pytest would by default skip an empty list rather than fail. The worktree guard's test does check its counts (`len(BLOCKED_IDE) == 2 * len(swapped_keys)`). The list is not empty today.

---

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: A command holding both names is decided safely in either order.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- One send under each name: `LL_PN` ends as `orca` in either order. LG:645 must match the whole raw command from its start as one call, so a `;` outside quotes fails the match and LG:678 refuses. Pinned at TW:755-756.
- `orca-ide` call with `orca` send words in quotes: the pattern demands `orca` at the start, so it is refused (TW:750-754, 799-808).
- `orca` call with `orca-ide` send words in quotes: `LL_PN` is `orca`, so it stays allowed as before (TW:773).
- Worktree guard: see INV-002. The unpinned `()` shapes were allowed before, so they do not touch the hard limit.

---

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: Point 7's first finding (the missed speed test) is only a gap in the pull request notes, unrelated to point 2 (the hard limit holds).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE:
- The two points meet at the time limit. The failed test measures whether the edited guard finishes in time (3.792 s against 3.5 s, `t7-test.log:33-34`), and a guard that overruns 5 s stops refusing (INV-003).
- The miss was still under 5 s and passed in three later runs (`t7-test.log:37-43`). Its input is repeated `git status --short` lines (TG:1319) with no Orca word, so the new branch never runs on it. This change is therefore an unlikely cause.
- The merged report should link the two points and state that reasoning.

---

ID: INV-010
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim (a): the hard limit holds at all four launch levels although the compare run covered one level.
STATUS: ADDRESSED for the decision logic; the time condition is open under INV-003 and INV-004
SEVERITY: LOW
EVIDENCE:
Conditions that would falsify it:
1. A branch after the changed lines that removes a refusal class.
2. A level-dependent branch that reads `LL_PN`, `LL_SA` or the new match.
3. An early `exit 0` reachable from the new code.
4. The hook being cancelled at its time limit.

Launch guard, from the changed lines to the decision:
- LG:587-637, word scan: only appends classes or sets flags. No level read.
- LG:638, 643-679, claude check and send check: only append ESCAPE. No level read.
- LG:683-862, git and gh scan: only appends. No level read. Shared variables are reassigned before use.
- LG:864-885, push check: LG:878 reads the level, but only to add OFFBRANCH at full-submit. It reads no Orca variable.
- LG:921-943, tamper checks: only append, then set a message flag. No level read.
- LG:947-972, refusal table: LG:949 reads the level. Each arm either refuses or does nothing. ESCAPE is refused at W, WA, F and FS (LG:967).
- LG:973 is the only allow exit after the scan, reached only when no present class is refused.
- LG:160-175, exit trap: an internal error in a governed session refuses.
- `LL_CLASSES` is assigned with `=` only at LG:514, before the scan. At any fixed level the new class set contains the old one, so a refused command stays refused, although the message may differ.

Worktree guard: it reads no launch level. The path is WG:145, then WG:117 and 94-98 (tracking), then WG:99-103 (decision), then WG:349 and 358. See INV-002.

Result: conditions 1 to 3 do not occur in the enumerated code. Condition 4 is the only path I found from refusal to allow.

---

ID: INV-011
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim (b): the three missing launch-level runs of the second-name escape test "cannot differ today".
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
Conditions that would falsify it:
1. The `orca-ide` branch reads the level.
2. The ESCAPE row of the table differs by level.
3. A tested row also carries a class that exists at only one level and ranks above ESCAPE, which would change the asserted message.
4. The level record fails to load.

Enumeration:
- All reads of `LL_LEVEL` are at LG:128 (message header), 387 (setup), 467 (prompt branch), 878 (push to another branch) and 949 (table). None lies in LG:584-678.
- LG:967 refuses ESCAPE at all four levels.
- OFFBRANCH is the only class raised at a single level, and it does rank above ESCAPE (LG:947). It needs a `git push`, and no `orca` row in the list has one (TG:3300-3327, 3723-3724, 4633).
- A governed session always has a level (LG:381-390), and an unknown level would refuse through LG:970.

The claim is correct for today's code. The missing runs only lose protection against a later edit that makes the `orca-ide` branch depend on the level. The four-level `orca` rows would not catch that edit.

---

Suggested corrections to the consensus:
- **Point 2:** add "provided the hook finishes inside its time limit; about 7,279 `orca-ide` words fit and only 3,000 were timed; the compare run allowed 10 s against live limits of 5 s and 3 s". Also say 1360 runs, not 2040, can test the limit.
- **Point 7, first finding:** link it to the time limit.

Not checked: real run times, live host behaviour at a hook timeout, and the installed guard copies under the home folder.

HIGH UNADDRESSED findings: none exist (three MEDIUM UNADDRESSED: INV-003, INV-004, INV-009).
