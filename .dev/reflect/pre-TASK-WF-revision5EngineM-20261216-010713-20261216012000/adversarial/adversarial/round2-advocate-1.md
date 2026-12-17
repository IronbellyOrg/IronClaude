# Round 2 rebuttal, advocate for Variant 1 (reviewer card 1, analyzer)

Re-read for this round (paths relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1399/`): the plan and `source.md` in full; `tests/skills/test_worker_contract.py:2080-2091` and `:7153-7171`; `docs/testing/release/G08-coordination.md:34-53`; `src/superclaude/cli/asks/net.py:91-114`; `src/superclaude/cli/asks/commands.py:140-162`; `docs/developer-guide/coordinator-standing-interface.md` (search "cannot be combined"); `docs/developer-guide/orchestration-cli-internals.md:39,41,49`; `docs/user-guide/cli-groups.md:22,115`; `CHANGELOG.md:5,65`; `src/superclaude/skills/sc-implement-protocol/SKILL.md:98-157`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:39`; a search of `src/` and `tests/` for `net.NET_NAME`, `net.STALE_AFTER_S`, `net.TRIGGER`, `net.PRECHECK`; searches of G11 and the catalogue template. Nothing was run; no git call.

## Response to criticisms

1. **"F6 graded non-blocking is inconsistent with F1." Conceded (already in Round 1).** F1 is blocking because a stated check cannot pass against correct work. `G08-coordination.md:49` is the same kind of check: its "**Expected result:**" names the key `installed`, which the specified `net_status` (`net.py:97-103`) never prints, and says "1 means no automation or a lapse", while under `commands.py:159-162` no old job with a recent scan exits 0. A release runner who follows the line records FAIL against correct code. The card's `blocking:false` on F6 was wrong.

2. **"F6 bundles a blocking half with a wording half." Conceded; I withdraw the Round 1 merge of the whole of F6 into one blocking finding.** The two halves have different effects:
   - G08 line 49 (the stale `installed` key and the reversed exit meaning) breaks a pass/fail line. This half is Blocking, and it is the same defect as R2-F1, so it merges into R2-F1.
   - Plan line 179 says "G11 names the same leaves", and plan line 177 points at "the `cli: asks` step" of the catalogue. Neither exists: G11 has no match for `asks`, `install-net`, `net-status` or `retire-net`, and the catalogue's only `asks` text is line 12 (the coverage key `cli:asks` and a path glob). Fixing those references changes no acceptance check: plan line 183 searches for `install-net`, `--reuse-session` and `session_model`, and both files already pass that search. The worst outcome is a wasted search, or an executor adding leaf names to G11 because plan line 179 reads like an order. That half is a Note.

   R1-F6 is therefore split in the final table. Variant 1 still deserves credit for finding the exit-meaning clause and the two false references; Variant 2's card has neither.

3. **"F2 overgraded." Conceded (already in Round 1).** Plan line 49 states both required tests exactly, and `source.md:47` names their home ("in `tests/asks/test_asks.py` if the module tests do not reach them"). The check can be met at Task 2. The only defect is that Task 2's `Files:` line (plan line 43) leaves the test file out. Medium.

4. **"F11 asks for an edit that `source.md:27` forbids, so it is rejected as a plan defect." Conceded; my verdict changes from "confirmed with narrower scope" to "rejected as a plan defect".** `source.md:27` says: "Edit `src/superclaude/`, `tests/` and the documents named below only". `CHANGELOG.md` is not named, and plan line 21 repeats the rule. A plan that added a CHANGELOG entry would break its own source. The fact itself is true: `CHANGELOG.md:5` `## [Unreleased]` is empty and `:65` lists `asks install-net`. It stays as a Note for whoever opens the PR, not as a defect of this plan.

5. **"F10 reports the spec's design." Conceded, and for the same reason as F11 I now reject it as a plan defect.** `source.md:34` says "an ask skipped for time stays pending", and `:36` says "otherwise success". Adding a reason token for a skip would change named decision 3 (`source.md:36`), so it is not a correction the plan could make on its own. The code fact is true (`module.py` sets no reason for a skip), and the card itself said "matches the spec". It stays a Note for the owner about the design.

6. **"No deviation-taxonomy labels, and F5, F7 and the G08 gap are inherited from the source rather than plan drift." Partly conceded, partly answered.**
   - Conceded: Variant 1 gives no labels, and the debate's focus names deviation classification. For F5, F7 and the G08 gap the root is in the source. `source.md:39` sets the exit rule as "exits 0 only when no enabled old job is listed" and says nothing about a list that cannot be read. `source.md:49` names only the internals section around lines 63 to 68, the cli-groups rows around 120 to 123, and, for G08, only "leaves are now `relay`, `retire-net`, `net-status`". The plan copied this faithfully. My final table labels these three as coverage gaps inherited from the source.
   - Answered, point (a): inherited does not mean the plan is clear of them. Plan line 15 widens the source's goal. The source's goal (`source.md:22`) lists "the worker contract, the interface document, the guides and the tests"; the plan's adds "release-testing documents" and says they "all say the same". Task 12 does not deliver that. The plan made the promise, so the gap is the plan's to close as well as the source's.
   - Answered, point (b): not every Variant 1 finding is inherited. R1-F4 is plan drift. `source.md:48` tells the work to find tests by searching for the strings `ask-net-reuse-session` and `ask-net-no-model-loud`, and that search hits `_RESTART_RULES` at `tests/skills/test_worker_contract.py:7160-7161`. The plan's Task 8 (plan line 126) replaced the search with two named entries plus "any other test that pins the old wording". `_RESTART_RULES` pins no wording; it indexes the keys, and line 7167 reads them while pytest collects the file. So the plan's narrowing drops exactly the hit that the source's search would have found. R1-F1, R1-F2, R1-F3, R1-F8 and R1-F9 also start in the plan, not the source.
   - Answered, point (c): labels matter less for a pre-execution review than the criticism implies. The reflect skill's pre-execution mode (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:39`, UC-1) asks for "a coverage matrix, a best-practice compliance grade, and a gap registry". The four-label deviation taxonomy is the instrument of its post-execution mode (UC-2), as the skill's own description says. Variant 2's one label was also the wrong one: both advocates now call the G08 gap an inherited coverage gap, not Drift. So Variant 2's edge on S-002 is about practice, not accuracy.

**A-001 ("order masks gaps, so 'never bites' is too strong"). Conceded; I move A-001 from ACCEPT to QUALIFY and raise R1-F9 from Note to Medium.** My Round 1 claim that "no task's AC runs `tests/skills` between Task 1 and Task 8, so it bites no check" was wrong:
- Task 1's acceptance (plan line 39) requires that "the callers of `net.STALE_AFTER_S` and `net.NET_NAME` still import and run".
- A search of `src/` and `tests/` finds six test files that read `net.NET_NAME` or `net.STALE_AFTER_S`. One of them is `tests/skills/test_worker_contract.py:2085` and `:2090`, the same test that reads `net.TRIGGER` (`:2086`) and `net.PRECHECK` (`:2087`), which Task 1 removes. So a reviewer checking plan line 39 literally finds a caller that fails with an `AttributeError`.
- `/sc:implement`'s per-task review runs a dependents step: "Q2b DEPENDENTS ... Grep `\b<symbol>\b` over the repo and Read the hits" (`sc-implement-protocol/SKILL.md:148`). Each acceptance line is graded "met | unmet + citation" (`:150`).
- The plan handles the same interim failure for `tests/asks` explicitly (plan line 36: "passes once Task 5 has updated them") but has no such clause at plan line 39.

It stays non-blocking. The check can be passed by moving Task 8's rewrite of this one test forward, or by reading "run" as "loads". It never certifies a wrong result. A halt would need the fix pass and the repair round to fail as well (`SKILL.md:154`). One fact narrows the risk further: the draft removed `TRIGGER` before Task 1's start snapshot, so Task 1's own changes may not touch that name, and step Q2b may not list it. The caller wording of plan line 39 still leads a reviewer to the test.

## Updated assessment of Variant 2

- **Its one finding is correct and correctly graded blocking.** `G08-coordination.md:49` expects `installed` and "1 means no automation or a lapse". The specified status has no `installed` (`net.py:97-103`), and no old job with a recent scan exits 0 (`commands.py:159-162`). Task 12 scopes the edit to the leaves (plan line 179) and searches only for `install-net`, `--reuse-session` and `session_model` (plan line 183), so line 49 survives the plan. Variant 2 beat Variant 1 on this grade.
- **Its label was wrong.** "Drift" should be "coverage gap inherited from `source.md:49`", which its own advocate conceded. The plan's widened goal (plan line 15) makes it the plan's defect too.
- **Its finding is narrower than the gap.** It names the stale key but not the exit-meaning clause in the same sentence of line 49. The merged finding must carry both.
- **Its coverage claim does not hold, and its advocate withdrew it.** "The source changes, the new module tests and the replacement tests are covered" is contradicted by:
  - R1-F1, a second blocking finding Variant 2 missed (plan line 145 against interface document lines 38 and 163);
  - R1-F2 (no home for the relay tests);
  - R1-F3 (Task 5 reads `LEGACY_NET_CREATE`, which Task 7 owns, and runs before it);
  - R1-F4 (`_RESTART_RULES` raises `KeyError` when pytest collects the file);
  - R1-F7 (stale guide lines outside the named sections);
  - R1-F8 (a tick check that, without a stub, starts a real worker);
  - R1-F9 (a red caller under Task 1's own check).
- **Its provenance is weak.** The card's header says `model_class: haiku`, but the reviewer reports GPT-5.5 (card line 23). Its findings row has `refs: []`.
- **Net:** Variant 2 is right on one grade and short on coverage. Variant 1 is the better base. Its F6 grade, its F2 grade and its missing labels are the corrections to take from Variant 2 and from this debate.

## New evidence

1. **R1-F9 reaches Task 1's own check.** The plan says, at line 39: "the callers of `net.STALE_AFTER_S` and `net.NET_NAME` still import and run". A search for `net\.(NET_NAME|STALE_AFTER_S|TRIGGER|PRECHECK)` finds:
   - `tests/asks/test_asks.py:567,597`
   - `tests/asks/test_sentinel_pins.py:24,26`
   - `tests/engine/test_callsite_inventory.py:338-339`
   - `tests/paid/harness.py:599`
   - `tests/skills/test_worker_contract.py:2085-2090`, the only reader of `net.TRIGGER` and `net.PRECHECK`, and a reader of `net.NET_NAME` and `net.STALE_AFTER_S` too.

   The per-task dependents step is at `sc-implement-protocol/SKILL.md:148`. Plan line 36 shows the plan knows the "passes once Task N has updated them" pattern, but it did not apply it at line 39.
2. **R1-F4 is drift from the source, not an inherited gap.** `source.md:48` says: "Tests that name the old wording ... are found by search (... `ask-net-reuse-session`, `ask-net-no-model-loud`, ...) and updated." That search hits `tests/skills/test_worker_contract.py:7160-7161` (`_RESTART_RULES`), and line 7167 (`[(r, p) for r in _RESTART_RULES for p in RULE_PHRASES[r][1]]`) runs while pytest collects the file. Plan line 126 replaced the search with named entries plus "any other test that pins the old wording". The tuple indexes keys and pins no wording. It stays Medium, because Task 8's acceptance (plan line 131, `pytest tests/skills/test_worker_contract.py` passes) would catch the `KeyError`.
3. **The plan's goal is wider than the source's.** Plan line 15 says "the worker contract, interface document, guides, release-testing documents and tests all say the same". `source.md:22` says "The worker contract, the interface document, the guides and the tests say the same", with no release-testing documents. So the G08 gap is inherited in its cause (`source.md:49`), but the plan's own goal is left unmet by its own Task 12.
4. **The taxonomy belongs to post-execution review.** `sc-reflect-protocol/SKILL.md:39` defines the pre-execution output (UC-1) as "a coverage matrix, a best-practice compliance grade, and a gap registry". The four-category taxonomy is the post-execution (UC-2) instrument. This is why I use "inherited-from-source coverage gap" and "Drift" below only to say where a gap started: in the source, or in the plan itself.
5. **Re-confirmed citations.**
   - `coordinator-standing-interface.md` holds "cannot be combined" at line 38 (the `--worktree-missing` row: "cannot be combined with `--worktree-id`") and line 163.
   - `orchestration-cli-internals.md:39` says "installs a timer that keeps doing that"; `:41` gives the send argv without `--from`; `:49` says "`--check` is the precheck of the timer".
   - `cli-groups.md:22` says "keep the ask safety net installed"; `:115` says "keeps the recurring job that does the relaying in place".
   - `net.py:104-110`: when the list cannot be read, `legacy_job` stays null and a `problem` is set. `commands.py:159-161`: `healthy = (legacy_job != "present" or enabled is False) and lapsed is False`, so an unreadable list with a recent scan exits 0.

## Final per-finding table

Label key:
- **Drift**: the defect starts in the plan itself, not in the source.
- **inherited-from-source coverage gap**: the plan faithfully copies a gap that is already in `source.md`.
- **unpassable check**: a stated check cannot pass against correct work.
- **Note**: true, but not a plan defect.

"CHANGED" marks a row whose verdict, blocking flag or severity differs from my Round 1 table. Round 1 had no label column, so every label is new.

| id | verdict | blocking | severity | deviation label | evidence |
|---|---|---|---|---|---|
| R1-F1 | confirmed | yes | Blocking | unpassable check | plan:145 bans "cannot be combined"; `coordinator-standing-interface.md:38` (correct `--worktree-missing` row) and `:163`; `tests/cli/test_coordinator_standing_interface_doc.py:125` pins the longer "cannot be combined with --reuse-session". |
| R1-F2 | confirmed with narrower scope (the check is passable; only Task 2's `Files:` line omits the test file) | no | Medium | Drift (the plan dropped the test home that `source.md:47` names) | plan:43, :49; `source.md:47`; `tests/asks` has no `relay.send(` with `run_id=` or `ready=`. |
| R1-F3 | confirmed | no | Medium | Drift (the plan's own `Depends on:` lines) | plan:83, :96; `tests/asks/test_sentinel_pins.py:56` reads `harness.LEGACY_NET_CREATE` (`tests/paid/harness.py:66`, Task 7); `tests/engine/test_callsite_inventory.py:338-339,349` (Task 1 names); `sc-implement-protocol/SKILL.md:100` (ignores `depends-on`), `:118` (runs in source order). |
| R1-F4 | confirmed with narrower scope (only `_RESTART_RULES` is unflagged; the `ask-safety-net` pin and contract line 165 are covered by Task 8's catch-alls) | no | Medium | Drift (plan:126 narrowed the search of `source.md:48`, which would hit `:7160-7161`) | `tests/skills/test_worker_contract.py:7153-7167`; `source.md:48`; plan:126, :131. |
| R1-F5 | confirmed with narrower scope (the draft follows plan and spec; the unreadable-list case is unpinned) | no | Medium | inherited-from-source coverage gap (`source.md:39`) | `net.py:104-110`; `commands.py:159-162`; plan:33, :90. |
| R1-F6 **CHANGED** (split; Round 1 merged all of it as Blocking) | confirmed, split: (a) the G08:49 half (stale `installed` key and exit meaning) merges into R2-F1; (b) the half with the false references to G11 and a catalogue `cli: asks` step stands alone | yes for (a); no for (b) | Blocking (a, carried by R2-F1); Note (b) | (a) inherited-from-source coverage gap; (b) Note | plan:177-179, :183; `G08-coordination.md:49`; G11 has no `asks`, `install-net`, `net-status` or `retire-net`; the catalogue's only `asks` text is line 12 (coverage key and path glob). |
| R1-F7 | confirmed | no | Medium | inherited-from-source coverage gap (`source.md:49` names only lines 63-68 and 120-123) | `orchestration-cli-internals.md:39,41,49`; `cli-groups.md:22,115`; plan:15, :153, :165. |
| R1-F8 | confirmed with narrower scope (the stub pattern exists nearby; the acceptance check does not require it, and plan:22 forbids a live Orca call) | no | Medium | Drift (the plan added the tick check at plan:64 with no stub condition) | plan:22, :64; `engine/worker.py:562-579` (`subprocess.Popen`); `tests/engine/test_cli.py:195` (stub of `worker.run_tick`). |
| R1-F9 **CHANGED** (Note to Medium) | confirmed; the test reads `net.NET_NAME` and `net.STALE_AFTER_S`, so it falls under Task 1's dependents check (plan:39) and is red there until Task 8 | no (passable by moving Task 8's rewrite of one test forward; never certifies a wrong result) | Medium | Drift (plan:36 has the "once Task N has updated them" clause; plan:39 lacks it) | `tests/skills/test_worker_contract.py:2085-2090`; plan:36, :39; `sc-implement-protocol/SKILL.md:148,150,154`. |
| R1-F10 **CHANGED** (was confirmed with narrower scope) | rejected as a plan defect (true of the code, but it is the spec's named design; adding a token would change decision 3) | no | Note | Note | `module.py` (a skip sets no reason, `ok=True`); `source.md:34,36`. |
| R1-F11 **CHANGED** (was confirmed with narrower scope) | rejected as a plan defect (the fact is true; the source's edit scope forbids the change; follow-up for the PR) | no | Note | Note | `CHANGELOG.md:5` (empty `[Unreleased]`), `:65` (`asks install-net`); `source.md:27`; plan:21. |
| R2-F1 **CHANGED** (label: Variant 2 said Drift; Round 1 gave none) | confirmed; merged with R1-F6(a): it must cover the `installed` key and the exit meaning "1 means no automation or a lapse" | yes | Blocking | inherited-from-source coverage gap (`source.md:49` names leaves only; plan:15 widened the goal to release documents and Task 12 does not meet it) | `G08-coordination.md:45,49`; `net.py:97-103`; `commands.py:159-162`; `source.md:22,39,49`; plan:15, :179, :183. |

Totals: 2 Blocking (R1-F1 and the merged G08 finding R2-F1 with R1-F6(a)), 7 Medium (R1-F2, F3, F4, F5, F7, F8, F9), 3 Note (R1-F6(b), R1-F10, R1-F11).

## Final diff-point table

| point | superior | reason |
|---|---|---|
| S-001 | V1 | Citations per finding plus the "What matches" list make both positive and negative claims checkable. V2's adherence summary made a coverage claim that its own advocate withdrew. |
| S-002 | V2 | The debate's focus asks for deviation labels; V2 gave one and V1 none. The edge is narrow: V2's label was wrong (inherited gap, not Drift), and the four-label taxonomy is the post-execution (UC-2) instrument (`sc-reflect-protocol/SKILL.md:39`). |
| S-003 | V2 | Counting spec units against `source.md:46-50` is the right method for a coverage claim, although V2's count (4 of 5) was wrong: groups B, C and D all have gaps. |
| C-001 | V2 | V2's blocking grade on G08 is right. The merged finding takes V1's extra facts: the exit-meaning clause of line 49. V1's false-reference half is a separate Note. |
| C-002 | V1 | V1's corrected set holds both real blocking findings (R1-F1 and the G08 finding); V2 found one. |
| C-003 | V1 | The test groups are not fully covered: R1-F2, F3, F4, F8 and F9 are on disk. V2's "covered" claim is withdrawn. |
| X-001 | V2 | A release-test expected result that the specified product cannot meet is an unpassable acceptance check, so it is blocking. |
| X-002 | V1 | Coverage is incomplete (R1-F2 is real), even though R1-F2 itself is Medium, not blocking. |
| X-003 | V1 | Task 9's check (R1-F1) and the stale guide lines (R1-F7) are causes independent of G08. |

## Shared assumptions

- **A-001: QUALIFY (changed from ACCEPT in Round 1).**
  - Order is real. `/sc:implement` ignores `depends-on` and runs tasks in source order (`sc-implement-protocol/SKILL.md:100,118`), and the draft already supplies `LEGACY_NET_CREATE` and `retire_net`. So R1-F3 does not stop the run and stays Medium.
  - But "never bites" is false for R1-F9. Task 1's own acceptance line (plan:39) covers the callers of `net.NET_NAME` and `net.STALE_AFTER_S`, and `tests/skills/test_worker_contract.py:2085-2090` is such a caller that also reads `net.TRIGGER` and `net.PRECHECK`. The per-task review collects dependents by search (`SKILL.md:148`) and grades each acceptance line met or unmet (`:150`).
  - Order masks the dependency gaps; it does not remove them.
- **A-002: QUALIFY (unchanged).**
  - The caller's rule governs every flag. "Correcting it would change an acceptance check" is read as: the check as written is wrong (it cannot pass against correct work, or it would pass a wrong result).
  - Not every rewording of a check counts. R1-F1 is blocking: passing needs correct text deleted. The G08 finding is blocking: a correct product records FAIL.
  - R1-F2 is not blocking: its check is unchanged and only a file name moves. R1-F9 is not blocking: it can be passed by moving one test rewrite forward, and nothing wrong is certified.
- **A-003: ACCEPT (unchanged).** `G08-coordination.md:49` is labelled "**Expected result:**". Line 51 states the FAIL conditions, and line 53 is the runner's "**Result:**" slot. The runner grades the step against that text, so it is an acceptance check of the product. Task 12 names G08 among its files (plan:177), which puts it inside the plan's scope.
