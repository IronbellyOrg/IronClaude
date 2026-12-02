# Round 1 advocate statement: Variant 2 (sonnet:analyzer)

Files read this round: the three variants, `diff-analysis.md`, and, for X-001 and X-002, `src/superclaude/core/WORKER-CONTRACT.md:326-366`, `src/superclaude/cli/issue_watch/cycle.py:1091-1122`, `src/superclaude/cli/issue_pipeline/cli.py:185-232`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:928-963`, and `refs/claim.md` (grep of Wave 5 lines 103-153).

## Position summary

Variant 2 is the best grounded on root causes (why four or five copies of Full, why the relaunch sentence is wrong, why the stage check is only prose) and puts the check at the one choke point that already hashes `next-steps.md` (`handoff-create`). It is wrong on one fact: it says a person's move back to Research, Spec, Plan or Debug "does not start a new run; start a new claim by hand". That is true of the watcher only. At levels worktree and full the coordinator continues the stage in the existing session (`WORKER-CONTRACT.md:364`). I concede that point to Variant 1 and revise my B-wording accordingly.

## Steelman

### Variant 1 (opus:architect)

Strongest version: one machine-readable `STAGE_CHAINS` table next to `STAGES` and `LEVEL_BLOCKS` in `orca_worktree.py`, held equal to `chains.md` by a coupling test (R-A2, R-A3). That turns "add a stage" from five prose edits into one row and one test. It gives exact replacement text for the relaunch line (R-T1) and the Worktree-with-Plan clash (R-W1), plus closed failure reasons (R-C4). Its per-Status table (section 6) is the only one that matches the contract: no watcher relaunch (`cycle.py:1101-1112`), coordinator continuation at worktree and full (`WORKER-CONTRACT.md:364`), and it limits the claim for level none because it marks that case UNVERIFIED. It also puts the check in `cmd_prompt`, so a bad chain stops the prompt being written.

### Variant 3 (haiku:backend)

Strongest version: the safety view. It states the store contract (pending, launched, unknown, abandoned, claimed) and the real reason broader re-arm is unsafe: adoption is keyed by issue and stage, and result comments suppress repeats of the same approval and stage (`WORKER-CONTRACT.md:341,354`). It runs the check also on a kept prompt and at adoption (U-011), and covers level none with a standalone call. It lists operational limits (10 candidates, 50 launches a day, non-atomic completion) and warns that fixture tests are not live-claim evidence. Its canonical Full wording admits that Research ends with a report and Debug with a package, which is true to the chain table.

## Strengths claimed

1. **Root-cause section (U-006).** Section 2 traces each defect to its origin: the design's "one local commit" is the oldest text and no test pins the commit rule (`test_issue_protocol.py:1365-1386` pins only the chain sentence); the relaunch sentence predates issue 891 and two tests froze it (`test_brief.py:313-318`, `test_worker_contract.py:3992`). The others state the defect but not why it survived, so they offer no reason to expect the fix to hold. D3 and B3 (absence tests) are the matching prevention.
2. **Fact table with verdicts, including a correction of the input.** Row 4 finds the sentence still at `WORKER-CONTRACT.md:331`. Verified this round: line 331 ends with "a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check". All three variants agree (X-003).
3. **The check sits where the bytes are frozen.** `handoff-create` takes `--next-steps` (`cli.py:189`, 227-229) and hashes it into the record. The coordinator's H2 step compares that hash with the file on disk (`WORKER-CONTRACT.md:337`). A check run at creation checks exactly the bytes the coordinator later validates. `cmd_prompt` (`orca_worktree.py:931-960`) has no `next-steps` argument at all and runs earlier, so the file can change between the check and the hash.
4. **A refusal path already exists.** `handoff-create` already raises `HandoffError` (`ready-fields-missing`, `bad-level`, `cli.py:218-223`) and ends with a non-ready outcome; the coordinator already refuses non-ready handoffs at H2. A new reason code fits an existing, tested channel. `cmd_prompt` only returns `failed`/`written`/`kept`.
5. **Narrow, honest requirements.** C1 compares command names and order only, not flags, and names the false-reject risk (section 4). B1 limits the level-none brief to what a none row can say, which matches `WORKER-CONTRACT.md:331` (no Implement row).
6. **Scope discipline.** No change to `cycle.py`, `record.py` or the ship gate, and the A5 limit on full-submit (`WORKER-CONTRACT.md:338`) is called out as a risk (C-014).

## Weaknesses identified in the others

1. **V1 puts the check in `cmd_prompt` (X-002, C-003).** `cmd_prompt` returns `kept` early when a record exists with a launch and the output file exists (`orca_worktree.py:937-944`), so a re-claim skips the check. V1 admits it (R-C5, "a kept prompt is not re-checked"). It must also gain a new input (the file path) or infer it from `--source`, and it widens a script whose docstring says it only renders. It also adds a second copy of stage knowledge in code (`STAGE_CHAINS` next to `LEVEL_BLOCKS`) beside the `chains.md` table, which is the kind of duplication V1 says it removes (C-011); V2's check reads the table by value in tests instead.
2. **V1 R-C6 leaves the failure handling open.** It says UNVERIFIED how a claim treats a failed prompt today. V2's refusal reuses the H2 `outcome != ready` path that already exists (C-013).
3. **V3 has no concrete check.** C1 and C2 name "one structural checker" in the existing script and call it from Wave 5, but give no signature, no failure vocabulary beyond "a fixed reason", and no named test fixtures beyond a line range (C-011, C-013). Three call sites (Wave 5, governed rendering, adoption) mean three places a model can skip; V3 does not say which is authoritative (X-002, A-002).
4. **V3 proposes a large test expansion for (a)** (all six destinations, repeated cycles, day cap, marker refusal in `test_cycle.py`) when its own recommendation changes no watcher code (C-001). That is cost without a code change to justify it.
5. **V3 omits the stale `commands/issue.md:49`** (C-008) and gives no exact wording for the Worktree-with-Plan fix (C-009), and does not define Full Submit (C-004).
6. **V1 and V3 both state the coordinator continuation without level qualification in places** (A-003). V1 hedges it correctly (section 9); V3's table row "From recorded In review, eligible idle agent receives Research instruction" has no level condition.

## Concessions

- **X-001: V2 is wrong as written.** `WORKER-CONTRACT.md:364` makes the coordinator send the agent a closed instruction for a person's move out of In review to Research, Spec, Plan or Debug, once `claim-status` is read and the idle-prompt probe shows an empty prompt. The watcher skip is real (`cycle.py:1101-1112` raises `already_dispatched` for any claimed entry whose live Status is not Implement), but "start a new claim by hand" misleads at worktree and full. V1's wording is the right base. At level none, line 364 names "the agent", and whether a none worker is still alive is unverified; line 366 forbids relaunching a dead worker. The honest sentence for none is "the watcher starts nothing; the coordinator continues only a live agent".
- V1's `STAGE_CHAINS` coupling test (U-001) is a real maintenance gain; V2's C4 builds fixtures from the chain table but does not couple the table to code.
- V1's exact replacement sentences (U-002, U-003) are better than V2's; V2 gave wording only for the relaunch line and none for the plan clash (C-009). V2 left the clash UNVERIFIED.
- V3 is right that level none needs a call; V2's "covered by fixtures only" leaves it unchecked (C-012). Level none writes no handoff (`WORKER-CONTRACT.md:330`), so `handoff-create` never sees it.
- V3's store and adoption-key facts (U-009) should go in V2's risk section.

## Shared assumptions

- **A-001: ACCEPT.** All three keep the issue 891 behavior; the code at `cycle.py:1101-1114` matches. It is the owner's decision, and each spec says so. If the owner wants re-arm for the other four Statuses, V3's identity limits (`WORKER-CONTRACT.md:341,354`) become the first work item, not a one-line change.
- **A-002: QUALIFY.** It holds only for `handoff-create` at worktree, full and full-submit (`WORKER-CONTRACT.md:335`). It fails for level none (no handoff, line 330), for manual claims without `--stage` (V1 R-C5), and for a kept prompt in V1's placement. V2's placement closes the kept-prompt bypass and the hash gap but not none; the safe design is a pure function used by `handoff-create` and called once more in the none path of Wave 5.
- **A-003: QUALIFY.** `WORKER-CONTRACT.md:364` does reach a live, idle agent at worktree and full, but only after the `claim-status` read and an idle-prompt probe; a busy or dead agent gets nothing, and line 366 forbids relaunching a dead worker. For level none it is UNVERIFIED. The relaunch wording must say "continues a live, idle agent", not "continues".

## Per-diff-id verdicts

- **C-003 (where the check lives):** V2 for the governed levels, because `handoff-create` checks the same bytes the coordinator later hashes and reuses an existing refusal path; the none gap should be closed by reusing the pure function in Wave 5.
- **C-005 (relaunch wording, Research/Spec/Plan/Debug):** V1, because it is the only one that matches both `cycle.py:1101-1112` and `WORKER-CONTRACT.md:364` and limits the claim to worktree and full; V2's "start a new claim by hand" is wrong there.
- **X-001:** V1 (with V3's idle-and-live condition); V2 wrong at worktree and full, right that the watcher relaunches nothing.
- **X-002:** V2 for the three governed levels, with the check as a pure function also callable from the none path; V1's `cmd_prompt` is skipped on `kept` and has no `next-steps` input today, and V3's three call sites have no single authority.
