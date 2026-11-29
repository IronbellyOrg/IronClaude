# Managed FINAL review (archive gate)

- Package: .dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956
- Plan: ./TASK-WF-issueSummary-20261129-023956.md (PLAN sha256 per ledger line 2)
- Ledger: ./progress.md
- Helper state before review (from coordinator): 01fe8477345e2ff9c0e08d6f512484dda9c9f0264b0e82b61b083383e3a314e5
- Reviewer: fresh subagent, did not produce the deliveries. Do not trust the implementer's report.
- Governing rules: ~/.claude/skills/sc-implement-protocol/refs/qa.md (Severity model, Finding origin, FINAL derived test, Managed FINAL review) and refs/managed-workspace.md
- Codegraph run state: index_state: fresh; checked_at: 2026-11-29T02:51:47Z; worktree_root/projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-915

## Per-task AC marks

Package-relative `./artifacts/...` paths resolve under the package root. Every mark below was checked against the current file, not copied from the ledger. Run start = T1 start `4ef265d446948819b615cca81c23656ff62526d5`. `git diff --stat 4ef265d -- src tests docs plugins pyproject.toml Makefile` lists exactly five product files: `docs/reference/model-aliases.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `tests/review/fixtures/panel-golden-packaged-tiers.json` and `tests/skills/test_model_alias_policy.py`.

### Task 1

- **T1.AC1: met.** Schema exclusion is at `./artifacts/t1-probe.md:18` and `./artifacts/t1-agent-schema.json:4-6` ("excluded by enum; no invalid-schema request sent"). Documentation is at `./artifacts/t1-probe.md:19` and `./artifacts/t1-official-docs.txt:4-15`. Actual attempted launches are at `./artifacts/t1-probe.md:21-23` and `./artifacts/t1-run-records.json:9-35,71-75`. Unobserved served identity is at `./artifacts/t1-probe.md:26-27,34` and `./artifacts/t1-run-records.json:16-18,30-32`. Cross-checks: this reviewer's own Agent tool schema exposes the same `model` enum (sonnet/opus/haiku/fable). The main session transcript holds the two historical `Agent` calls `call_9e7bf089...` (`issue-worker-t3`) and `call_2cf8cbe3...` (`issue-worker-t1`).
- **T1.AC2: met.** `./artifacts/t1-probe.md:32` selects literal maintained IDs in frontmatter plus `Agent(subagent_type)` with no override, for people, skills and agents. Published at `docs/reference/model-aliases.md:51-55`. The product diff (five files above) holds no dispatcher, generator, remap or headless runner. Alias calls are unchanged.
- **T1.AC3: met, as a precise evidence-backed inability.** The no-tier question and its answer are at `./artifacts/t1-probe.md:25,27` and `./artifacts/t1-run-records.json:57-69` (`request_sent: false`, null requested/resolved/served, `scoring: INVALID`). Local membership versus bad settings is at `./artifacts/t1-run-records.json:37-55`. "Local forwarding is not downstream acceptance" is at `./artifacts/t1-probe.md:25`, consistent with `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706-711`. Task 3 reuses the record at `./artifacts/t3-pilot.md:17-18,36`. Nothing is scored.
- **T1.AC4: met.** Active scratch paths are at `./artifacts/t1-probe.md:35` and `./artifacts/t1-run-records.json:11,24`. Preserved content is at `./artifacts/scratch/issue915-probe-tier.md:5` and `./artifacts/scratch/issue915-probe-sol.md:5`; their sha256 values match `./artifacts/t3-cleanup.log:1-2`, recomputed by this reviewer. There is no `issue915*` file in `/home/coder/.claude/agents`. `git diff --stat 4ef265d -- src/superclaude/agents src/superclaude/skills/sc-issue-protocol` is empty. Pins are at `src/superclaude/agents/issue-worker-t1.md:6`, `issue-worker-t2.md:6` and `issue-worker-t3.md:6`. Discovery and served-metadata limits are at `./artifacts/t1-probe.md:33-34`.

### Task 2

- **T2.AC1: met.** `tests/skills/test_model_alias_policy.py:109-118` (`_model_allowed`: pins, then aliases, then agent-only tier/named IDs with an optional `[1m]`). `:53-70` derives `NAMED_IDS` through `models.py` `assign_aliases`. Fixtures: `:296-301` accepts aliases/inherit, tier and named IDs; `:304-321` rejects unknown tier/name and raw native IDs; `:324-335` rejects IDs in skill/command frontmatter; `:338-344` fails exact-pin mismatches.
- **T2.AC2: met.** `OWNER_MODEL_PINS` is at `tests/skills/test_model_alias_policy.py:34-37`. It is checked at `:112-113`, right after the issue-worker pins `:110-111` and before the generic allowance `:114-118`. The existence test is at `:290-293` and the exact-value test at `:338-344`. `ISSUE_WORKER_PINS` (`:27-31`) and its entry test (`:284-287`) are unchanged: `git grep` on T2 start `df693f4` shows the same three entries at `:29-32` and the same test at `:246-247`, and `git diff df693f4` touches them only as context.
- **T2.AC3: met.** `tests/skills/test_model_alias_policy.py:39-44` (with the UNVERIFIED reserve at `:42-43`) and `:347-384`. Accepted: agents, review data, the reserved slots, and the launcher/protocol exceptions (`:46-49`, `:353-354`). Rejected: `agents-extra`, `agents.md`, `database`, `data.json`, `slots-extra`, `slots.yaml` and the `-extra` skill folders. `git grep 'eval/slots' -- tests` finds only `:43,352,359,360`, so no test asserts that the folder exists.
- **T2.AC4: met.** `./artifacts/t2-tests-fixed.log:7,19` (439 collected, 439 passed) ran the three named files after the final test-file edit (test 03:27:41, log 03:31:01). The existing guards at `tests/skills/test_model_alias_policy.py:177-244` are untouched in the T2 diff. At the end state, none of the three failures in `./artifacts/t3-full-pytest.log:27120-27122` is in these files, and `./artifacts/t3-focused-final.log:16-20` re-runs the policy file after all Task 3 edits.

### Task 3

- **T3.AC1: met.** `docs/reference/model-aliases.md:9` (alias-only skills/commands), `:18-21` (issue-worker pins, `E-TIER-UNAVAILABLE`, owner pins, `sc-bare-review` sonnet), `:49` and `:51-57` (alias-only call enum and the documented, unproved route), `:63` ("named ID is not a pin"; matches `local-gateway-alias-proxy.py:440-457`), `:65` (outside allowed tiers goes to ordinary forwarding; matches `:706-711` and the allowed-tier filter at `:232-233`), `:67` (scoring stops, INVALID) and `:69` (REQUEST/RESPONSE lines unpaired; matches `:697` and `:1033-1048`). The same rules are at `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:26-50` and `src/superclaude/cli/review/data/review-tiers.default.json:31`. The doc's statements about the policy test (`:10-14`) match `tests/skills/test_model_alias_policy.py:39-70,109-122,142-157`.
- **T3.AC2: met.** `./artifacts/t3-pilot.md:24` (one configuration) and `:26-30` (three models, with requested/expected/resolved/served/source/effort-context/outcome fields, all INVALID and unscored). `:32-34`: calls without a model argument. `:36`: tier attempt and no-tier reuse. `:38`: Ember omitted; glm-5.4/qwen4-max honestly unsent. `:46`: Decide matrix, runner and framework not built. This reviewer found the actual `tool_result` entries "Agent type 'issue915-probe-terra' not found" and "...'issue915-probe-wonder' not found" in the main session transcript. Served identity stays unknown and unscored.
- **T3.AC3: met.** `./artifacts/t3-cleanup.log:1-10`. Its four sha256 values equal this reviewer's `sha256sum` of `./artifacts/scratch/*`, and all four copies are staged (`A` in `git status`). No `issue915-probe*` file remains in `.claude/agents` or `/home/coder/.claude/agents`. File times put cleanup (03:37:20) before sync-dev (03:38:46), verify-sync (03:38:47), lint (03:38:49) and the end of full pytest (04:06:17). Recorded outcomes: `./artifacts/t3-check-status.txt:1-5`, `t3-sync-dev.log:2`, `t3-verify-sync.log:203`, `t3-lint.log:144-149`, `t3-full-pytest.log:27120-27123` ("3 failed, 26956 passed..."), `t3-env-failures.log:25-27` and `t3-focused-final.log:20`. `t3-verification.txt:1-4` states "not a pass" and claims no full-suite green.
- **T3.AC4: met.** `git diff c45e913` of the review-tier file changes only `environments.gateway.note` (`src/superclaude/cli/review/data/review-tiers.default.json:31`); the aliases and lists at `:5-13` are unchanged. The fixture `tests/review/fixtures/panel-golden-packaged-tiers.json:2-4` changes only `tiers_sha256`. The four consumer files pass at `./artifacts/t3-focused-final.log:10-15`, run after the last data/fixture edit (03:35:56/03:36:16). `git diff --stat 4ef265d` is empty for agents, the proxy, `models.py`, `ccsession-models.json`, `ccsession`, `cli/reflect` and `sc-bare-review`. The reserve is qualified at `tests/skills/test_model_alias_policy.py:42-43` and `docs/reference/model-aliases.md:12`, and the cited design layout exists at `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:358-363`.

## Findings

Each finding has four answers in the order amiss, false, harm, constraint. A `yes` counts only if its anchor passes the read-back and the inherited cap does not apply. None of the findings below is blocking.

- **FF.1 note (inherited cap).** `at=docs/reference/model-aliases.md:73`, chk=n,y,n,n. The false-claim anchor is `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:67-68`, re-read now: the Tier 1a and Tier 1b rows listing Claude Sonnet 5.5 are at 67-68, but the doc points to "lines 38-39". The read-back passes, but the cap applies, worked out mechanically. `git grep -n -F 'lines 38-39' c45e913 -- docs/reference/model-aliases.md` returns the byte-identical sentence at start line 60. The line lies outside both hunks of `git diff c45e913 -- docs/reference/model-aliases.md`, whose last hunk ends at the `## Known consequences` context line. T1 and T2 did not touch the doc (`git diff --stat df693f4 c45e913` lists only the test file). So origin is `inherited`, and the line-drift test does not apply because the citation is present in `$start`. Nothing lifts the cap: the reviewer's covers is `none`, and no sentence this task added depends on the pointer. Severity: note. This is the same item as `retries/T3/notes.md:2`. Follow-up belongs to issue 922.
- **FF.2 note (full-suite log shows failures; the AC requires recording them).** The T3 `complete` line names `./artifacts/t3-full-pytest.log`, whose outcome line `:27123` reads "3 failed, 26956 passed, 83 skipped, 2 xfailed", and `./artifacts/t3-env-failures.log`, whose outcome line `:27` reads "2 failed". chk=n,n,n,n:
  - amiss=n: T3.AC3 requires "uv run pytest; record actual outcomes and unrelated failures without claiming a pass" (plan line 70). The outcomes are recorded at `./artifacts/t3-verification.txt:1-4` and `t3-check-status.txt:5`, and the ledger says `test:unrelated-red`, not pass.
  - false=n, verified:
    - The one caused failure (`tests/skills/test_implement_launch_alias.py:200-204` needs exactly one doc line containing "takes the aliases") is fixed: `docs/reference/model-aliases.md:49` holds it.
    - That test file passes at `./artifacts/t3-focused-final.log:9` (log 04:07:42, after the doc edit at 04:07:02).
    - The two remaining failures fail with "No module named ruff" (`t3-env-failures.log:17,21`).
    - `git diff --stat 4ef265d -- tests/cli/eval/test_claude_process_adapter.py src/superclaude/cli/eval/claude_process.py pyproject.toml` is empty, so those failures are not task-caused.
    - `make lint` ran ruff through `uv run ruff check .` and passed (`t3-lint.log:148-149`).
  - harm=n, constraint=n.

  The managed FINAL list in `refs/qa.md` names "a log cited on a task's latest complete line shows a failure at its outcome line" as an `issues` condition. The FINAL derived test is "the single statement for both FINALs" and returns `issues` "only for a blocking defect". Here the failure is the outcome the AC told the task to record, and no line claims a pass, so no checklist answer is `yes`. This reviewer therefore records it as a note, not `issues`. Residual: the full suite was not re-run after the 04:07 phrase fix. The only tests that read that doc (`tests/skills/test_implement_launch_alias.py:27`, `tests/skills/test_model_alias_policy.py:271`) were re-run at 04:07:42 and passed.
- **FF.3 note (saved-prompt whitespace).** On the empty-slot lines of the saved prompts, the template's `: {slot}` leaves a trailing space: `retries/T1/prompt-1-1.md:19-21`, `retries/T2/prompt-1-1.md:24-26`, `retries/T2/prompt-1-2.md:24-26` and `retries/T3/prompt-1-1.md:26-28`. Under the FINAL derived test a trailing-whitespace-only difference is a note. chk=n,n,n,n.
- **FF.4 note (cancelled T2 invocation input).** `./artifacts/t2-cancelled-actual-prompt.txt:34` adds "it does" to fixed criterion 2. The saved `retries/T2/prompt-1-1.md:34` does not have it. So `prompt-1-1.md` is not the exact text of that cancelled invocation, which returned no result and graded nothing. The reviews that graded T2 used `prompt-1-2.md` (byte-identical to `prompt-1-1.md` by `diff`) and `prompt-1-3.md`, both template-exact (see the prompt checks below). The gap is disclosed at `./artifacts/t2-qa.md:5`. It is paperwork and no AC or verdict rests on it. chk=n,n,n,n.
- **FF.5 note (doc intro line).** `docs/reference/model-aliases.md:3` changed the page lead, which sits outside the named route/policy/failover headings. The new text states the policy and labels the mapping "dated history, not current export evidence". That carries out the Task 3 instruction "do not restate stale exports as current evidence" (plan line 61), so it is not edited content outside scope. chk=n,n,n,n. The same scope point is `retries/T3/notes.md:5`.

## Notes, history and saved-prompt checks

**Ledger integrity.**
- The current plan sha256 `99c3707e...5178` and source sha256 `ac124dc5...429c` equal `progress.md:2`.
- Every task has `start` followed by `complete verdict=compliant` (`progress.md:3-8`).
- There are no `Ruling:`, `blocked`, `retry ... step=revert` or earlier `FINAL:` lines, so there are no revert briefs to read.
- The story file `.dev/iterations/iteration-3/stories/915.md` is unchanged since the run start (`git diff --stat 4ef265d` is empty).
- Package files are staged with index equal to the working tree (`A ` rows). `.dev/issues/915/` is untracked and nothing under `.claude/` is staged.

**Notes files.**
- `retries/T1/notes.md`: line 1 holds the start sha. Lines 2-4 (F1.1 minor, F1.2 note, F1.3 note) all have chk=n,n,n,n, and their flagged text is still present (`./artifacts/t1-official-docs.txt:18,20`, `./artifacts/t1-probe.md:24`). All three are noted, not unmet. This matches the ledger token `notes@...:1-4`.
- `retries/T3/notes.md`: line 1 holds the start sha.
  - Line 2 (F1.1, chk=n,y,n,n) is capped at note by the inherited rule, re-derived mechanically above (FF.1).
  - Lines 3-5 (F1.2-F1.4) have chk=n,n,n,n and are noted. For F1.2 this reviewer also confirmed the Terra/Wonder lookup tool results in the session transcript.
  - This matches the ledger token `notes@...:1-5`.
- T2 has no notes file. Consistent: its first graded review raised only blockers and its correction review raised no findings, so the ledger line correctly carries no `notes@` token.

**Review history.** `retries/T2/review-1.md:11,13` (F1.1, F1.2, blocking, B1, origin new) are history: the status lines `review-1.md:20-21` and `./artifacts/t2-qa.md:25-26` mark both `resolved`. The current code confirms the fix. `tests/skills/test_model_alias_policy.py:377` still asserts the location helper on every row. `:378-379` skips only the scanner assertion for rows outside `TIER_TEXT_DIRS` (`:76`), and `:380-384` keeps the scanner for every in-root row. The corrected run is `./artifacts/t2-tests-fixed.log:19` (439 passed). The failed `./artifacts/t2-tests.log` is kept as negative history and is not on the T2 `complete` line. T1 and T3 have no `review-*.md` (no blocking finding was raised), which is consistent with their QA files `./artifacts/t1-qa.md:29-31` and `./artifacts/t3-qa.md:21-24`.

**Citation corrections.** The T3 reviewer's first AC1/AC4 pointers were diff line numbers. Its corrected file pointers (`./artifacts/t3-reviewer-raw.txt:19-53`) were checked here against the current files and agree, for example `docs/reference/model-aliases.md:49,57,63,67,69` and `MODEL-TIERS.md:26-50`. The ledger's `evidence=` pointers also resolve to the right current text (for example `T3.AC1@docs/reference/model-aliases.md:63-69` and `T2.AC4@./artifacts/t2-tests-fixed.log:19`).

**Probe.** `retries/T2/probe-1-2.md` line 1 holds the start sha. Its command `git grep -n -E '...' -- tests/skills/test_model_alias_policy.py` uses only allowed options. Re-running it now returns hits at 76,121,145,153,355,356,377,378,383, exactly the after-state recorded at `probe-1-2.md:22`.

**Saved prompts (five files).** Line 1 of each file is its task's start sha: T1 `4ef265d...`, T2 `df693f4...` three times, T3 `c45e913...`.
- Tail check: for each file, the lines from "Do not trust the implementer's report." to the end are byte-identical to the template text `refs/qa.md:332-351`. `diff` output was empty for all five.
- Header check: the fixed header lines ("Review one task for spec compliance.", then the seven `<label>: ` slot openers) appear in template order. The blank lines sit at the template positions: the line after line 2, and the line before "Do not trust...".
- The only difference from the template is the trailing whitespace on empty slots (FF.3, a note). No non-blank fixed line is changed, added, removed or reordered.
- The `superseded-prompts/` folder does not exist, and no prompt was moved, so there is nothing to check there.

**Runtime identity.** Every named and tier scratch launch was FRONTEND_UNDISCOVERED. Served identity is unknown, and no-allowed-tier downstream acceptance is UNVERIFIED (`./artifacts/t1-run-records.json:57-69`, `./artifacts/t3-pilot.md:26-30`). This review treats all of these as unverified and unscored: neither a successful pilot nor a denied gateway request. No identity was scored. This reviewer ran no headless Claude, no direct HTTP request and no Agent probe.

**Not re-verified (inherited, out of scope).** The old text in `## The mapping` and `## Known consequences` (for example the line references at `docs/reference/model-aliases.md:43,45,73-74`) is present in `$start` and owned by issue 922. Apart from FF.1, this reviewer did not check those pointers. Any defect there is inherited and capped at note.

## Final verdict

**pass**

- All 12 acceptance criteria (T1.AC1-AC4, T2.AC1-AC4, T3.AC1-AC4) are met at the end state, with the current `path:line` evidence above.
- No plan `## Constraints` item is violated: skills and commands stay alias-only; no headless run, remap or HTTP probe; proxy, tiers, agents and the reflect default are unchanged; the three issue-worker pins and the owner `opus` pins are exact; `sc-bare-review` keeps sonnet; scratch definitions were project-only, then saved and removed; `.dev/tasks` is staged and `.claude/` and `.dev/issues` are not.
- Every finding (FF.1-FF.5) and every notes entry is a note. Their answers are all `no`, except FF.1 / T3 notes line 2, which the inherited cap holds at note.
- The resolved T2 blockers are history.
- All five saved prompts match the template apart from trailing whitespace.

Not covered: the full suite was not re-run after the 04:07 doc phrase fix (FF.2 residual). This review did not re-check the inherited mapping pointers. Live named-model delivery and no-tier gateway acceptance stay unverified by design.
