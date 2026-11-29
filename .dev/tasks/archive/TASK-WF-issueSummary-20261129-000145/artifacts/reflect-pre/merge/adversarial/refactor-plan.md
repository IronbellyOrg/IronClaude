# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (reviewer-2 card, qa persona; requested alias class haiku; served backend unknown), `adversarial/variant-2-original.md`, selected in `adversarial/base-selection.md` (combined 0.8833, margin 14.71%).
- Incorporating strengths from: Variant 1 (reviewer-1, analyzer) and Variant 3 (reviewer-3, refactorer).
- Planned changes: 14 (Change 1 to Change 14 below).
- Risk level: Medium overall (the base card holds one finding; seven findings are inserted and the base finding's correction is rewritten).
- Outputs the merge-executor produces (all under the output root `artifacts/reflect-pre/merge/`):
  1. `merged-output.md`: the merged reviewer card (reflect-reviewer card layout, `~/.claude/agents/reflect-reviewer.md:73-99`, plus the base's Required correction section), with provenance annotations.
  2. `merged-verdict.yaml`: the final unified machine-readable verdict that the reflect consumer reads (schema in Change 14).
  3. `adversarial/merge-log.md`: per-change log (template `refs/artifact-templates.md` Section 5).
- Authority for every merged value: the Round 2 tally (`adversarial/scoring/convergence-round2.md`, 38/38), the debate transcript (`adversarial/debate-transcript.md`), and the invariant re-check (`adversarial/invariant-probe.md`, Post-Resolution Re-check). The merge-executor makes no strategic decision and adds no finding: it applies this plan.
- Path shorthand used ONLY inside this plan (the merged outputs must spell every path in full, repository-relative): PLAN = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md`; SRC = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md`; STORY = `.dev/iterations/iteration-3/stories/915.md`; POLICY = `tests/skills/test_model_alias_policy.py`; PROXY = `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; RT = `src/superclaude/cli/review/data/review-tiers.default.json`; CMJ = `src/superclaude/skills/ccsession-tag/ccsession-models.json`; SPEC = `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`. All cited lines below were re-read by the orchestrator on 2026-11-29 (two bounded read-only batches, recorded in `adversarial/orchestrator-log.md`).

## Merged Finding Specification

This section fixes the content of every merged finding. Changes 3 to 10 insert or rewrite these rows; Change 14 copies the same values into `merged-verdict.yaml`. The merge-executor copies the wording; it may shorten a sentence for table fit only if no path, line number, count, grade, label or condition is lost.

**Path expansion rule (mandatory for both outputs; review finding R-03).** The text below still contains short forms. When writing `merged-output.md` and `merged-verdict.yaml`, expand every one of them to the full repository-relative path, including inside quoted correction text, the Change 11 "Write exactly" text, the Change 12 bullets and the Change 14 `source_cards`:
- "plan :N" or "plan `:N`" -> `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:N`
- `source.md:N` -> `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:N`
- "story :N", "story 915 line N" -> `.dev/iterations/iteration-3/stories/915.md:N`
- `SPEC-AND-CONTEXT.md:N` -> `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:N`
- `local-gateway-alias-proxy.py:N` -> `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:N`
- `ccsession-models.json:N` -> `src/superclaude/skills/ccsession-tag/ccsession-models.json:N`
- `models.py:N` -> `src/superclaude/skills/ccsession-tag/models.py:N`
- `review-tiers.default.json:N` -> `src/superclaude/cli/review/data/review-tiers.default.json:N`
- `coverage.md:N`, `t1-card.md:N`, `codegraph-grounding.md:N`, `reuse-audit.yaml:N` -> `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/<file>:N` (codegraph-grounding.md is at `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md`)
- `reviewer-{n}-calibration.md:N`, `reviewer-{n}.md` -> `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/<file>`
- `variant-{n}-original.md:N`, `transcripts/<file>:N`, `invariant-probe.md`, `debate-rules.md:N` and every other `adversarial/...` artifact -> `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/<file>`
- `i489.txt:N` -> `.dev/issuecleanup/b/7/scratch/i489.txt:N`
- `~/.claude/...` stays as `/home/coder/.claude/...` (absolute; outside the repository).
Never resolve a basename to a copy under `.venv/` (three basenames also match files under `.venv/lib/python3.10/site-packages/superclaude/_src/`).

Label rule (invariant re-check INV-008, 3/3 agreement on the rule): a merged row carries the reviewer label of the card whose treatment the row adopts (the agreed Round 2 winner); other cards' labels are kept as provenance, not counted; `consumer-unknown` (2-of-3 majority) on M5 and M6.

### M1 (topic C-001; debate points C-001, X-001)
- Category: Drift
- Label: HIGH (winner Variant 1 F1; Variant 3 F2 also HIGH)
- Grade: Blocking (Decision). Affected action: the Task 3 acceptance checks `make verify-sync` and `uv run pytest` at `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:60`.
- Criterion note (searchable marker `CRITERION-CONFLICT M1`): the debate settled Decision 3/3 (X-001) under `adversarial/debate-rules.md` grading text, which did not reproduce the reviewer-card "Broken plan check" clause (`~/.claude/agents/reflect-reviewer.md:124`: a plan check that fails because of an omitted step is graded "Blocking (Decision), or Blocking (Missing) when a step the plan leaves out is the cause"). Under that clause Variant 3's original criterion (Missing) is also defensible. Both are Blocking; verdict and counts do not change. Record both readings; do not silently pick.
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:29`, `:55`, `:60`
- What diverged and consequence: Task 1 (plan :29) and Task 3 (plan :55) create scratch project agent definitions and preserve them as evidence, with no location, copy or removal step. `make sync-dev` only copies source agents into `.claude/agents/` and prunes nothing (`Makefile:126-130`); `make verify-sync` flags every `.claude/agents/*.md` with no `src/superclaude/agents/` twin (`Makefile:218-226`) and exits 1 (`Makefile:348-353`); `uv run pytest` reruns `make verify-sync` and asserts exit 0 (`tests/cli/test_verify_sync_hooks.py:58-66`, `:124-141`). So the plan's own scratch files fail both plan :60 checks. Evidence left in `.claude/agents/` is also never staged: `.claude/*` is gitignored except `settings.json` (`.gitignore:127-128`; `CLAUDE.md:16-18`), while plan :22 stages `.dev/tasks` including artifacts. Discovery risk: the project agents directory did not exist at session start (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/t1-card.md:13`).
- Evidence: `Makefile:126-130`, `Makefile:218-226`, `Makefile:348-353`, `tests/cli/test_verify_sync_hooks.py:58-66`, `tests/cli/test_verify_sync_hooks.py:124-141`, `.gitignore:127-128`, `CLAUDE.md:16-18`, plan `:22`, `:29`, `:55`, `:60`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/t1-card.md:13`
- Correction (adopted, invariant re-check INV-017: Advocate 1 text plus Advocate 2's copy-then-confirm clause): "Add one final step to Task 3, after the last scratch smoke attempt (plan :55) and before the plan :60 commands (`make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest`). The step copies every scratch agent definition created in Task 1 (plan :29, including the M3 no-tier probe file) and Task 3 (plan :55) into the package's `./artifacts/` (staged, plan :22), confirms each copy exists, then removes each original from `.claude/agents/`. Add an acceptance bullet to plan :60: before `make verify-sync`, `.claude/agents/` holds no `.md` file without a `src/superclaude/agents/` twin. Never write a scratch definition to `~/.claude/agents/`. If the running session cannot discover a project agent created after startup, record that as a limitation, as plan :29 already allows."
- Success check (narrowed per review R-04 to the gates the debate checked): with the scratch evidence present under `./artifacts/`, the plan :60 `make verify-sync` exits 0 and `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` (`tests/cli/test_verify_sync_hooks.py:124-141`) passes in the plan :60 `uv run pytest` run. Unrelated suite failures are recorded as plan :60 already says and do not decide this check.
- Provenance: Variant 1 F1 (finding, Decision criterion, remedy; `adversarial/variant-1-original.md:15`); Variant 3 F2 (location plan :55, discovery risk, no-global-scratch warning; its Missing criterion not adopted by the debate; `adversarial/variant-3-original.md:16`); deduplicated per lead rule 7; Round 2 C-001 and X-001 3/3; invariant INV-001, INV-016 (addressed), INV-017 (HIGH, resolved).

### M2 (topic C-003; debate points C-003, X-003, X-010)
- Category: Drift
- Label: HIGH (winner Variant 3 F1; Variant 1 F5 MEDIUM kept as provenance)
- Grade: Blocking (Decision): the stated reason for a named destination is unsupported. Affected items: the location-rule acceptance tests at plan `:46` and the required documentation at plan `:55`, which carry the rule that #487/#489 follow (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:17`).
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:42`, `:46`, `:55`
- What diverged and consequence: plan :42 calls `src/superclaude/cli/eval/slots/` "the reserved shipped location for eval slot-map data, since no slot map ships today". The story makes any `src` entry conditional and UNVERIFIED and names the check to run ("if the 487 and 489 slot-policy data ever ships under `src/`, it needs an entry (UNVERIFIED where it will live; check: the 487 spec's `slots/live.yaml` path)", `.dev/iterations/iteration-3/stories/915.md:41`). The plan's grounding searched only current files (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21`). That spec (`.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, identified as the #487 spec by `.dev/issuecleanup/b/7/scratch/i489.txt:4`, `:22`, `:24`) stores campaign slot data under `.dev/evals/<campaign>/ ... slots/{mock,live}.yaml` (`.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:361-363`), outside `src/`. Only "since no slot map ships today" is supported. The plan's acceptance tests and required docs therefore present an unchecked, conditional entry as a settled shipped location. Rejected parts of the source findings: "contradicted by framework design ... cli/lab" (`SPEC-AND-CONTEXT.md:621` concerns the proposed framework code package, not slot data) and "could fail future lab slot maps" (SPECULATIVE: the policy scan reads only folders under `src/superclaude`, `tests/skills/test_model_alias_policy.py:50`), and Variant 1's "harmless". No replacement location is inferred or recommended (lead rule 2).
- Evidence: plan `:42`, `:46`, `:55`; `.dev/iterations/iteration-3/stories/915.md:23`, `:41`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:17`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21`; `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:361-363`, `:621`; `.dev/issuecleanup/b/7/scratch/i489.txt:4`, `:22`, `:24`; `tests/skills/test_model_alias_policy.py:50`, `:115`
- Correction (adopted, INV-012 and INV-015, 3/3): "Keep `src/superclaude/cli/eval/slots/` in the location rule (plan :42) and keep its plan :46 location tests, so the rule still names the three folders the Decided block requires (`.dev/iterations/iteration-3/stories/915.md:23`). Change only (1) the stated reason at plan :42, to: reserved and unverified: the draft eval spec stores campaign slot data outside `src/` (`.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:361-363`), so this entry matters only if slot-map data ever ships under `src/` (`.dev/iterations/iteration-3/stories/915.md:41`); and (2) the plan :55 documentation, to say the same. Add no existence check for this path (do not copy the pattern at `tests/skills/test_model_alias_policy.py:246-249`). Name no replacement location. Record it in the plan :42 text, the plan :55 docs and the staged package artifacts (plan :22); add no PR-publication step to the plan (the PR body is story step 10's job, `.dev/iterations/iteration-3/stories/915.md:59`)."
- Success check: plan :42 and the plan :55 docs state the reserve as unverified with the spec reference; the plan :46 tests still cover the entry; no test requires the folder to exist.
- Provenance: Variant 3 F1 on its corrected basis ("Grounding searched current files but not spec", `adversarial/variant-3-original.md:15`); Variant 1 F5 remedy and spec citation (`adversarial/variant-1-original.md:19`); Round 2 C-003, X-003, X-010 3/3 (Advocates 1 and 2 changed from Medium in Round 2); invariant INV-012, INV-015 (resolved), INV-018 (addressed).

### M3 (topic C-004; debate point C-004)
- Category: Drift
- Label: MEDIUM (winner Variant 2 F1)
- Grade: Blocking (Missing): a probe question the source assigns is absent from the probe. Affected action: the Task 1 probe and its record `./artifacts/t1-probe.md` (plan `:29-34`).
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:29-34` (and `:21`)
- What diverged and consequence: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:24` leaves three questions "to the probe". The plan covers Agent-call refusal (plan :29-32) and gateway availability of glm-5.4, qwen4-max and Ember (plan :23, :55), but not "whether the gateway accepts a request for a model in no allowed tier". Plan :21 only restates the proxy's local forward-as-sent behaviour (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706-711`); an unknown `claude-gw-` alias is logged and forwarded unchanged (`local-gateway-alias-proxy.py:687-699`), so the planned smoke calls cannot answer the question by accident. The executor can pass every planned check while the source-assigned question stays unanswered and unrecorded, and #917 (whose eval layer waits on #915, `.dev/iterations/iteration-3/stories/915.md:31`) receives the access override (`.dev/iterations/iteration-3/stories/915.md:33`) with no gateway-side observation or recorded inability.
- Evidence: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:24`; plan `:21`, `:23`, `:29-34`, `:55`; `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:687-699`, `:706-711`, `:1048`; `.dev/iterations/iteration-3/stories/915.md:31`, `:33`
- Correction (adopted: INV-002 3/3, INV-004 3/3, INV-019 by 2-of-3 majority with the fault-finder's closing text, INV-021 fault-finder recommendation): "Add to Task 1 (plan :29) and its acceptance criteria (plan :32-34) the third question that `source.md:24` leaves to the probe: whether the gateway accepts a request for a model in no allowed tier. Answer it only through the agent-file route already in Task 1: a scratch project agent definition called with `Agent(subagent_type)` and no model override (plan :29, :33). Do not use `claude -p`, any headless or subprocess launch, environment remapping, or any direct HTTP or curl request to the proxy or the gateway. For the probe file's `model:`, first use an ID the plan already allows in a scratch file that the proxy resolves and that `src/superclaude/skills/ccsession-tag/models.py in-my-tiers <model>` reports outside this owner's tiers (exit 1; `src/superclaude/skills/ccsession-tag/models.py:893-904`, `:994-996`): a maintained picker ID (plan :23, :29) or a plan :55 smoke ID (Ember, glm-5.4, qwen4-max). Only if none qualifies, Task 1 may write exactly one more scratch probe definition whose `model:` is the `claude-gw-` routing alias of one gateway-listed model in no allowed tier, never a raw native ID; this is a stated exception to plan :23 and plan :29 for that one file. Send one minimal, harmless prompt; do not score the result; never place the file under `src/superclaude/agents/`; copy and remove it under M1. Make the call in Task 1; if it reuses a plan :55 smoke ID, Task 3 reads that record and does not repeat the call. `./artifacts/t1-probe.md` records the requested ID, the `in-my-tiers` result, the proxy's `REQUEST alias=... -> real=...` or `WARN unknown alias` line, the `RESPONSE backend served model=` line (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1048`) and the gateway's answer, or an evidence-backed statement that it could not be observed through this route. The headless hold stays." (Variant 2's original words "and coverage matrix" are dropped: the reflect coverage matrix already carries the question as INF-022, `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/coverage.md:41`.)
- Success check: `./artifacts/t1-probe.md` contains an observed gateway answer for a no-allowed-tier request, or an evidence-backed inability statement; no headless or direct-HTTP route was used.
- Recorded dissent (INV-019): Advocate 2 would allow only the plan's existing smoke IDs and no additional scratch ID (`adversarial/transcripts/round2_5r-advocate-2.md:25`). Open warning: INV-021 (MEDIUM, UNADDRESSED in the probe; its one-sentence fix is included above as the fault-finder's recommendation, not debated).
- Provenance: Variant 2 F1 and its Required correction (`adversarial/variant-2-original.md:15`, `:29`); Round 2 C-004 3/3 (A-011 3/3 QUALIFY on the weight of `source.md:24`); invariant INV-002, INV-004, INV-019 (resolved), INV-005 (addressed), INV-021 (warning).

### M4 (topic C-005; debate points C-005, X-004)
- Category: Drift
- Label: HIGH (winner Variant 3 F3)
- Grade: Blocking (Missing): a deliverable the story names is absent. Affected action: the Task 2 policy-test edit (plan `:42-47`).
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:42-47`
- What diverged and consequence: the story requires the D6 exception to have its own allow-list line in the policy test, worded by agent name ("the D6 exception and its allow-list line in the policy test go with it; 915 words the exception by agent name so removing a name removes the line", `.dev/iterations/iteration-3/stories/915.md:38`), and says the story must honor such rows (`.dev/iterations/iteration-3/stories/915.md:29`). The plan keeps the values (plan :20) but Task 2 adds no such line. `ALIASES` already accepts `opus` (`tests/skills/test_model_alias_policy.py:24`), and Task 2 makes tier and named IDs legal in agent files (plan :42, :45), so a later edit that turns `src/superclaude/agents/auggie-reviewer.md:6` or `src/superclaude/agents/eval-suite-author.md:6` (both `model: opus`) into an ID would pass every test. The D7 (`sc-bare-review`) part of Variant 3 F3 is dropped: the story line covers only D6.
- Evidence: `.dev/iterations/iteration-3/stories/915.md:29`, `:31`, `:38`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:19` (D6 owner answer); plan `:20`, `:42-47`; `tests/skills/test_model_alias_policy.py:24`, `:29-33`, `:95-100`, `:246-249`; `src/superclaude/agents/auggie-reviewer.md:6`; `src/superclaude/agents/eval-suite-author.md:6`
- Correction (adopted, INV-013 and INV-020, 3/3 on structure and shape): "Add a separate exact-value map next to `ISSUE_WORKER_PINS` with one entry per D6 agent: `src/superclaude/agents/auggie-reviewer.md` -> `opus` and `src/superclaude/agents/eval-suite-author.md` -> `opus`, with a comment naming D6 and story 915 line 38, so removing an agent's name removes its line. In the frontmatter test, check it by exact equality right after the pin branch (`tests/skills/test_model_alias_policy.py:95-98`) and before the general rule, and give it its own parametrized existence test modelled on `tests/skills/test_model_alias_policy.py:246-249`. Do not add these files to `ISSUE_WORKER_PINS` (the three pins and the three pin-entry checks stay exact, plan :42, :47) or to `TIER_TEXT_ALLOWED`. A permissive 'may use opus' entry does not satisfy this. No agent's model changes (lead rule 6); the open #916 question at `.dev/iterations/iteration-3/stories/915.md:31` stays with its owner."
- Success check: changing either agent's `model:` away from `opus` fails the policy test; deleting either agent fails the new existence test until its entry is removed; the three pins and three pin-entry checks are unchanged.
- Provenance: Variant 3 F3, D6 part (`adversarial/variant-3-original.md:17`); Round 2 C-005, X-004 3/3; invariant INV-006, INV-014 (addressed), INV-013, INV-020 (resolved).

### M5 (topic C-002; debate points C-002, X-002)
- Category: Drift
- Label: MEDIUM (winner Variant 1 F4; Variant 3 F4 HIGH kept as provenance); tag `consumer-unknown`
- Grade: Medium: a real defect in substance that nothing named rests on.
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:42`, `:45`
- What diverged and consequence: plan :42 derives "maintained named picker IDs from repository model data and the existing models.py alias builder" but names no source list or order. The ccsession tier blocks hold only `models_env` slot names (`src/superclaude/skills/ccsession-tag/ccsession-models.json:70-77` shows the pattern); `picker.show` (`ccsession-models.json:130-147`) lacks `gpt-6.1-terra` and includes Tier 0 `gpt-6-astra` (`:132`) and four image models (`:143-146`); Terra appears only in `one_million_context` (`:160`) and `display_overrides` (`:176`), which also lists `glm-5.2` and `Qwen/Qwen3-Max` (`:167-168`); the review data's tier5a to tier5c are review seats (`src/superclaude/cli/review/data/review-tiers.default.json:11-13`), Ember only at `:13`; the alias builder is order-dependent (`src/superclaude/skills/ccsession-tag/models.py:361-378`). Reading "picker IDs" as `picker.show` alone would reject the plan's own pilot model Terra (plan :55) in agent frontmatter, and a wide union would admit Tier 0 and image IDs, while the plan :45 fixtures pass either way. Not Blocking: the plan states no false reason, the repository's own meaning of picker IDs is tier-first (`models.py:880-882`), the scratch pilot is outside the policy scan (`tests/skills/test_model_alias_policy.py:85-89`), and no named consumer under `src/` is shown (SPECULATIVE).
- Evidence: plan `:42`, `:45`, `:55`; `src/superclaude/skills/ccsession-tag/ccsession-models.json:70-77`, `:130-147`, `:160`, `:167-168`, `:176`; `src/superclaude/cli/review/data/review-tiers.default.json:5-13`; `src/superclaude/skills/ccsession-tag/models.py:336-338` (`gateway_alias`), `:361-378`, `:880-882`; `tests/skills/test_model_alias_policy.py:85-89`
- Correction (adopted, INV-010, 3/3; follow-up, does not start a fix pass): "Name the source in plan :42: maintained named IDs are the `gateway_alias` of each non-native model listed under `tier1a` to `tier4` in `src/superclaude/cli/review/data/review-tiers.default.json:5-10`, built in tier order through `assign_aliases` (`src/superclaude/skills/ccsession-tag/models.py:361-378`), with the optional `[1m]` suffix. Take nothing from `picker.show`, `one_million_context`, `display_overrides` or the review seats tier5a to tier5c. Exact pins stay first." (Effect: Sol, Terra and Wonder accepted; Astra, the image models, `glm-5.2`, `Qwen/Qwen3-Max` and Ember rejected in agent frontmatter.)
- Provenance: Variant 1 F4 (finding, grade; `adversarial/variant-1-original.md:18`); Variant 3 F4 (hazard detail; its Blocking grade withdrawn in Round 2; `adversarial/variant-3-original.md:18`); Round 2 C-002, X-002 3/3; invariant INV-009 (addressed), INV-010 (resolved; Advocate 3 withdrew "then picker.show").

### M6 (topic C-008; debate point C-008)
- Category: Drift
- Label: MEDIUM (winner Variant 3 F5); stale-comment sub-note LOW (Variant 1 F6 second clause); tag `consumer-unknown`
- Grade: Medium
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:42`, `:45`
- What diverged and consequence: Task 2 adds `fable` to the policy test's standard aliases, but neither `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md` nor `.dev/iterations/iteration-3/stories/915.md` names fable (0 matches each). `ALIASES` (`tests/skills/test_model_alias_policy.py:24`) feeds both the frontmatter check (`:99`) and the reflect default guard (`:180`), so `model: fable` becomes legal agent frontmatter and a legal reflect default, for a Tier 0 model the tier table calls "never by default" (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40`) and the reflect panel rejects (`tests/review/test_review_panel_reflect_profile.py:121-129`). `docs/reference/model-aliases.md:48` documents fable only for the Agent-call `model` parameter, and `tests/skills/test_implement_launch_alias.py:29-31` keeps that set apart from `ALIASES` on purpose. Sub-note (LOW): that comment ("lacks `fable`") goes stale if fable is added. Nothing named rests on the addition.
- Evidence: plan `:42`, `:45`; `tests/skills/test_model_alias_policy.py:24`, `:99`, `:180`; `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40`; `tests/review/test_review_panel_reflect_profile.py:121-129`; `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:197` (the eval design's slot policy forbids fable and tier0); `docs/reference/model-aliases.md:48`; `tests/skills/test_implement_launch_alias.py:29-31`
- Correction (follow-up, does not start a fix pass; derived from the debate's C-008 and A-010 rows, 3/3: Drift, not an Authorized expansion): "Either drop 'add fable to standard aliases' from plan :42 and :45, leaving fable an Agent-call-only alias (`tests/skills/test_implement_launch_alias.py:29-31`), or cite an owner line that authorizes fable in agent frontmatter and as a reflect default. If fable is added anyway, update the comment at `tests/skills/test_implement_launch_alias.py:29-30`."
- Provenance: Variant 3 F5 (`adversarial/variant-3-original.md:19`); Variant 1 F6 second clause (`adversarial/variant-1-original.md:20`); Round 2 C-008 3/3; A-010 3/3.

### M7 (topic C-009; debate points C-009, X-007)
- Category: Drift (taxonomy value; the category is nominal because the defect is form-only, review R-09)
- Label: LOW (winner Variant 3 F6)
- Grade: Note (form only)
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:55`
- What diverged and consequence: plan :55 says "update only that hash in tests/review/fixtures/panel-golden-packaged-tiers.json", but `tiers_sha256` occurs 3 times in that fixture: the top-level key compared at `tests/review/test_review_panel_reflect_profile.py:77` and the encoded resolutions compared at `:89`, each embedding the hash (`src/superclaude/cli/review/panel.py:714`). The wording can be read as one occurrence; the planned tests catch a miss.
- Evidence: plan `:55`; `tests/review/test_review_panel_reflect_profile.py:77`, `:89`; `src/superclaude/cli/review/panel.py:714`; `tests/review/fixtures/panel-golden-packaged-tiers.json` (3 occurrences, Grep count)
- Correction (follow-up): "Reword plan :55 to update every occurrence of the old packaged-tier hash in that fixture (3 today)."
- Provenance: Variant 3 F6 (`adversarial/variant-3-original.md:20`); Round 2 C-009, X-007 3/3.

### M8 (topic C-010; debate point C-010)
- Category: Drift
- Label: LOW (winner Variant 1 F6 first clause)
- Grade: Note
- Location: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md:29`
- What diverged and consequence: plan :29 says "Exercise existing tier-pinned agent definitions without the per-call model override" and names no prompt. The pinned issue workers carry `Write` and `Bash` (`src/superclaude/agents/issue-worker-t2.md:5`), although their own rules keep GitHub read-only, limit git to `git fetch origin` and confine writes to `.dev/issues/` (`src/superclaude/agents/issue-worker-t2.md:28-30`), which bounds the risk.
- Evidence: plan `:29`; `src/superclaude/agents/issue-worker-t2.md:5`, `:28-30`
- Correction (follow-up): "Name a minimal, harmless prompt for the pinned-worker launches in plan :29."
- Provenance: Variant 1 F6 first clause (`adversarial/variant-1-original.md:20`); Round 2 C-010 3/3.

### Dropped candidates (not findings)
- D1 (topic C-006; Variant 1 F3; coverage candidate B-001): Not-a-defect, 3/3. The shared-file gate is start-only (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:21`, `.dev/iterations/iteration-3/stories/915.md:15`) and the lead already checked it (`.dev/iterations/iteration-3/stories/915.md:50`). Variant 1's advocate withdrew it. Its original label MEDIUM is kept as provenance only.
- D2 (topic C-007; Variant 1 F2; coverage candidate B-002): Not-a-defect, 3/3. The route reaches the pull request through the committed route docs (plan :55) and the staged artifacts (plan :22, :29); the PR body carrying the Decided block is story step 10's job (`.dev/iterations/iteration-3/stories/915.md:59`). Withdrawn by Variant 1's advocate. Original label MEDIUM kept as provenance only.

### Verdict and counts
- Verdict: FAIL (4 Blocking: M1, M2, M3, M4). FAIL holds even on M1 and M4 alone, both 3/3 from Round 1.
- finding_counts: blocking 4, label_high 3 (M1, M2, M4), medium 2 (M5, M6), note 2 (M7, M8). Total findings 8; dropped candidates 2 (not counted).
- Category totals: Drift 8; Authorized expansion 0; Necessary deviation 0; Regression 0.

## Planned Changes

### Change 1: Provenance header and merged card header (from Variant 3 header breakdown; base header otherwise)
- **Source**: Variant 3 header grade breakdown (`variant-3-original.md:9`; S-001 3/3); base header fields (`variant-2-original.md:3-9`, including "time unavailable"); counts consistent with rows (S-006, X-008 3/3).
- **Target**: `merged-output.md` top (restructure).
- **Rationale**: S-001, S-006, X-008 won 3/3 in Round 2.
- **Integration point**: Start with the HTML provenance header (`<!-- Provenance: This document was produced by /sc:adversarial -->`, `<!-- Base: Variant 2 (reviewer-2, qa; requested alias class haiku; served backend unknown) -->`, `<!-- Merge date: <ISO-8601> -->`). Then `# Reflect Reviewer — Deviation Findings (merged)` and the header fields: Reviewer persona "merged: analyzer (V1) + qa (V2, base) + refactorer (V3)"; Model class requested "sonnet, haiku, opus (alias classes only; served backends unknown)"; Grounding root `/home/coder/workspaces/worktrees/IronClaude/issue-915`; Diff scope "plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md` versus `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md` and `.dev/iterations/iteration-3/stories/915.md`"; Timestamp "2026-11-29 (time of the source cards unavailable)"; Merge method "adversarial (sc-adversarial-protocol Mode A, depth standard)"; Verdict "FAIL"; Total deviations "8 (four Blocking, two Medium, two Note)"; Dropped candidates "2 (not upheld)".
- **Risk**: Low (header only).
- **Concrete anchors preserved**: verdict FAIL, counts 8/4/2/2, dropped 2.

### Change 2: Deviations table layout (base columns plus consequence and provenance)
- **Source**: reviewer-card template (`~/.claude/agents/reflect-reviewer.md:82-87`, `:122`); consequence column from Variants 1 and 3 (S-002 3/3); label kept separate from grade (S-008 3/3).
- **Target**: `merged-output.md` `## Deviations` (replace the base table header).
- **Rationale**: S-002, S-008 3/3; the template requires each "What diverged" cell to start with the grade and, for Blocking, the affected action.
- **Integration point**: Columns: `# | Category | Location | What diverged and consequence | Evidence (file:line) | Severity (label) | Provenance`. Row IDs M1 to M8 in the order M1, M2, M3, M4, M5, M6, M7, M8. Each "What diverged and consequence" cell begins with the grade token exactly as in the Merged Finding Specification (`Blocking (Decision):`, `Blocking (Missing):`, `Medium:`, `Note:`), then the affected action for Blocking rows, then the text. The Severity cell holds only the label (HIGH, MEDIUM, LOW), plus `consumer-unknown` for M5 and M6. Each row carries an inline requirement-level provenance tag as an HTML comment inside the Provenance cell or immediately above the table naming: source variant and finding ID, debate point IDs, change number, disposition.
- **Risk**: Medium (restructures the base table).

### Change 3: Rewrite the base finding as M3 (base, modified)
- **Source**: base Variant 2 F1 (`variant-2-original.md:15`) and Required correction (`:29`).
- **Target**: Deviations row M3; Required correction entry for M3 (replace).
- **Rationale**: C-004 3/3 Blocking-Missing (Round 1 and Round 2); correction wording from INV-002, INV-004, INV-019, INV-021.
- **Integration point**: Use the M3 specification verbatim (grade, location, consequence, evidence, correction, success check, recorded dissent, warning). Provenance disposition: modified (correction rewritten; "and coverage matrix" dropped).
- **Risk**: Medium (modifies base content).
- **Concrete anchors preserved**: `source.md:24`, plan :21, :29-34, :55, proxy :687-699, :706-711, :1048; the `models.py in-my-tiers <model>` check (`models.py:893-904`, `:994-996`) named in the fault-finder's closing INV-019 text; the "observed result or evidence-backed inability" condition and "without lifting the headless hold" from the base correction.

### Change 4: Insert M1 (from Variant 1 F1, deduplicated with Variant 3 F2)
- **Source**: Variant 1 F1 (`variant-1-original.md:15`); Variant 3 F2 (`variant-3-original.md:16`).
- **Target**: Deviations row M1 (insert as the first row); Required correction entry M1.
- **Rationale**: C-001, X-001 3/3 Blocking-Decision; INV-017 resolved 3/3.
- **Integration point**: M1 specification verbatim, including the `CRITERION-CONFLICT M1` note in Notes.
- **Risk**: Low (additive).
- **Concrete anchors preserved**: plan :22, :29, :55, :60; `Makefile:126-130`, `:218-226`, `:348-353`; `tests/cli/test_verify_sync_hooks.py:58-66`, `:124-141`; `.gitignore:127-128`; `CLAUDE.md:16-18`; `t1-card.md:13`; Variant 1's "explicit artifact copy and removal from active folder before sync"; Variant 3's "Global agents should not be used as scratch" and "Existing project directory absent at review time".

### Change 5: Insert M2 (from Variant 3 F1 on corrected basis, with Variant 1 F5 remedy)
- **Source**: Variant 3 F1 (`variant-3-original.md:15`); Variant 1 F5 (`variant-1-original.md:19`).
- **Target**: Deviations row M2; Required correction entry M2.
- **Rationale**: C-003, X-003 3/3 Blocking-Decision (second Decision branch: stated reason unsupported); INV-012, INV-015 resolved.
- **Integration point**: M2 specification verbatim, including the rejected parts (cli/lab "contradicted", "could fail future lab slot maps", "harmless") so the merged text cannot be read as endorsing them.
- **Risk**: Medium (merges two cards' opposing consequence statements into one corrected statement).
- **Concrete anchors preserved**: `src/superclaude/cli/eval/slots/` (kept in the rule); plan :42, :46, :55, :22; story :23, :41, :59; `SPEC-AND-CONTEXT.md:361-363`, `:621`; `i489.txt:4`, `:22`, `:24`; `codegraph-grounding.md:21`; `tests/skills/test_model_alias_policy.py:50`, `:115`, `:246-249`.

### Change 6: Insert M4 (from Variant 3 F3, D6 part only)
- **Source**: Variant 3 F3 (`variant-3-original.md:17`).
- **Target**: Deviations row M4; Required correction entry M4.
- **Rationale**: C-005, X-004 3/3 Blocking-Missing; INV-013, INV-020 resolved.
- **Integration point**: M4 specification verbatim; state that the D7 `sc-bare-review` part is dropped.
- **Risk**: Low (additive).
- **Concrete anchors preserved**: story :29, :31, :38; plan :20, :42-47; `tests/skills/test_model_alias_policy.py:24`, `:29-33`, `:95-98`, `:246-249`; `src/superclaude/agents/auggie-reviewer.md:6`; `src/superclaude/agents/eval-suite-author.md:6`; "three pins", "three pin-entry checks".

### Change 7: Insert M5 (from Variant 1 F4, with Variant 3 F4 hazards)
- **Source**: Variant 1 F4 (`variant-1-original.md:18`); Variant 3 F4 (`variant-3-original.md:18`).
- **Target**: Deviations row M5; follow-up correction list.
- **Rationale**: C-002, X-002 3/3 Medium; INV-010 resolved (one boundary).
- **Integration point**: M5 specification verbatim; tag `consumer-unknown`.
- **Risk**: Low (additive).
- **Concrete anchors preserved**: plan :42, :45, :55; `ccsession-models.json:70-77`, `:130-147`, `:132`, `:143-146`, `:160`, `:167-168`, `:176`; `review-tiers.default.json:5-13`; `models.py:336-338`, `:361-378`, `:880-882`; `tests/skills/test_model_alias_policy.py:85-89`; Terra, Ember, Astra, `glm-5.2`, `Qwen/Qwen3-Max` named; Variant 1's "Choosing picker.show alone rejects pilot Terra"; Variant 3's "review tier keys include non-gateway seats5a/b/c".

### Change 8: Insert M6 (from Variant 3 F5, with Variant 1 F6 second clause as sub-note)
- **Source**: Variant 3 F5 (`variant-3-original.md:19`); Variant 1 F6 clause 2 (`variant-1-original.md:20`).
- **Target**: Deviations row M6; follow-up correction list.
- **Rationale**: C-008 3/3 Medium; A-010 3/3 (Drift, not Authorized expansion).
- **Integration point**: M6 specification verbatim; sub-note label LOW shown inside the row text, row label MEDIUM; tag `consumer-unknown`.
- **Risk**: Low.
- **Concrete anchors preserved**: plan :42, :45; `tests/skills/test_model_alias_policy.py:24`, `:99`, `:180`; `MODEL-TIERS.md:40`; `tests/review/test_review_panel_reflect_profile.py:121-129`; `SPEC-AND-CONTEXT.md:197`; `docs/reference/model-aliases.md:48`; `tests/skills/test_implement_launch_alias.py:29-31` (Variant 1 cited the wider `:27-35`, narrowed to the lines that hold the comment and the set); "0 matches" for fable in source and story.

### Change 9: Insert M7 (from Variant 3 F6)
- **Source**: Variant 3 F6 (`variant-3-original.md:20`).
- **Target**: Deviations row M7; follow-up list.
- **Rationale**: C-009, X-007 3/3 Note.
- **Integration point**: M7 specification verbatim.
- **Risk**: Low.
- **Concrete anchors preserved**: plan :55; `tests/review/test_review_panel_reflect_profile.py:77`, `:89`; `src/superclaude/cli/review/panel.py:714`; "3 occurrences" in `tests/review/fixtures/panel-golden-packaged-tiers.json`.

### Change 10: Insert M8 (from Variant 1 F6 first clause)
- **Source**: Variant 1 F6 clause 1 (`variant-1-original.md:20`).
- **Target**: Deviations row M8; follow-up list.
- **Rationale**: C-010 3/3 Note.
- **Integration point**: M8 specification verbatim.
- **Risk**: Low.
- **Concrete anchors preserved**: plan :29 quoted ("Exercise existing tier-pinned agent definitions without the per-call model override"); `src/superclaude/agents/issue-worker-t2.md:5` (tools) and `:28-30` (rules). Variant 1 cited `issue-worker-t2.md:21-30`; narrowed to the tools line plus the three rule lines that bound the risk (`:28-30`, verified); the lines before `:28` are not needed for the claim.

### Change 11: Rewrite the Adherence summary (base, modified)
- **Source**: base `variant-2-original.md:19` unit frame (S-007 3/3), extended per S-007 rows (story cross-issue rows and plan-step conflicts).
- **Target**: `## Adherence summary` (replace).
- **Rationale**: S-007 3/3 on the unit frame (Variant 2's explicit unit list extended to the story rows and plan-step conflicts). The S-007 rows' further request for a row map is NOT carried out (listed in Changes NOT Being Made, review R-02). The base's "21 substantively covered; one missing" count is withdrawn (conceded by its own advocate, `transcripts/round2-advocate-2.md:18-21`); the reviewer-card template asks for units audited, fully adherent and category counts (`~/.claude/agents/reflect-reviewer.md:89-93`).
- **Integration point**: Write exactly:
  - "Spec units audited (union of the three cards): the 22 quote-pinned source units INF-001 to INF-022 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/coverage.md`), the story's cross-issue decision rows (`.dev/iterations/iteration-3/stories/915.md:29-42`), and conflicts between plan steps."
  - "Fully adherent: not computed. No input card mapped units to rows (calibration reports `reviewer-1-calibration.md:13`, `reviewer-2-calibration.md:13`, `reviewer-3-calibration.md:12`), and this merge does not invent that mapping. The base card's '21 substantively covered' count is withdrawn."
  - "Authorized expansion: 0 | Necessary deviation: 0 | Drift: 8 | Regression: 0."
  - "No runtime, gateway, pilot or headless result is credited; every finding is from static reading of the plan, source, story and repository."
- **Risk**: Medium (modifies base).

### Change 12: Notes (base bullets kept, merged bullets added)
- **Source**: base Notes (`variant-2-original.md:23-25`; S-009); Variant 1 Notes (`variant-1-original.md:28`); Variant 3 Notes (`variant-3-original.md:28`); debate shared assumptions; invariant probe.
- **Target**: `## Notes` (append to base).
- **Rationale**: S-009 (one bullet per disposition); A-009, A-011, A-014, A-015 accepted or qualified 3/3 as preconditions, not findings.
- **Integration point**: One bullet each:
  1. B-001 (shared-file start gate) not upheld: see Dropped candidates D1.
  2. B-002 (route publication to the PR) not upheld: see D2.
  3. The original coverage extraction omitted the two `source.md:24` questions; the supplemented `coverage.md` now carries them as INF-021 and INF-022 (`coverage.md:40-41`).
  4. Precondition (A-009): the policy test's frontmatter scan reaches only `agents/*.md`, `skills/*/SKILL.md` and `commands/*.md` (`tests/skills/test_model_alias_policy.py:85-89`); it holds on current files, but a lowercase `skill.md` (which `Makefile:115` also syncs) would escape the alias-only check. Not a finding.
  5. Precondition (A-011): `source.md` lines that assign work carry requirement weight; `source.md:24` is enough for M3's Missing grade, below the weight of a Decided-block line (`.dev/iterations/iteration-3/stories/915.md:23`).
  6. Precondition (A-014): #915's edits to `docs/reference/model-aliases.md` stay limited to its own route, failover-attribution and allow-list facts and build on #922's failover facts without restating them (`.dev/iterations/iteration-3/stories/915.md:32`; `source.md:31`).
  7. Precondition (A-015): the D9 stop rule is recorded policy and pilot practice in this issue, not existing eval code (plan :55, :58).
  7a. Precondition (A-012, 3/3 ACCEPT): the three issue-worker pins stay exact under the new allowed-ID rule, because the pin-first branch runs before any alias or ID check (`tests/skills/test_model_alias_policy.py:95-100`; plan :42, :45).
  7b. Precondition (A-013, 3/3 ACCEPT): the `src/superclaude/cli/review/data/` allow-list entry (`tests/skills/test_model_alias_policy.py:43`) is right only while the review-tier file stays there; if #520/#549 move it, the entry moves with it (`.dev/iterations/iteration-3/stories/915.md:42`).
  8. `CRITERION-CONFLICT M1`: the text from the M1 specification.
  9. Label rule (INV-008): as in the Merged Finding Specification; HIGH label count 3 is separate from the Blocking count 4.
  10. Recorded dissent (INV-019) and open warning INV-021 (MEDIUM): as in M3.
  11. Not verified by any card or by this merge: live Agent schema and dynamic project-agent discovery (`variant-1-original.md:28`; `variant-3-original.md:28`), nested agent discovery, served-model identity of any reviewer or agent, and full-suite behaviour. Nothing was executed against the gateway.
  12. Calibration: blind calibrated means 0.73 (V1), 0.83 (V2), 0.73 (V3); calibrator diversity degraded, backend unknown. Calibration informed but did not settle truth.
- **Risk**: Low (additive).

### Change 13: Required correction section (base section, extended) and follow-up candidates
- **Source**: base `## Required correction` (`variant-2-original.md:27-29`; S-003 3/3).
- **Target**: `## Required correction` (restructure into entries M1, M2, M3, M4, each with its correction text and success check from the specification), then a separate `## Follow-up candidates (non-blocking; no fix pass)` section listing the M5, M6, M7 and M8 corrections.
- **Rationale**: S-003 3/3; only Blocking findings enter a reviser brief, and Medium and Note findings never start a fix pass (`/home/coder/.claude/agents/reflect-reviewer.md:120`); grade definitions at `adversarial/debate-rules.md:48-51` (citation corrected per review R-10).
- **Risk**: Medium (restructures base section).

### Change 14: Write `merged-verdict.yaml` (final unified machine-readable verdict)
- **Source**: this plan's Merged Finding Specification, `adversarial/scoring/convergence-round2.md`, `adversarial/invariant-probe.md`, `adversarial/base-selection.md`.
- **Target**: new file `artifacts/reflect-pre/merge/merged-verdict.yaml` (sibling of `adversarial/`).
- **Rationale**: the reflect consumer reads `merge_method`, `verdict`, `convergence_score`, `base_variant`, `source_cards`, the merged findings and `finding_counts` (`~/.claude/skills/sc-reflect-protocol/SKILL.md:346`, `:819`, `:832`); the lead named this exact basename.
- **Integration point**: YAML with exactly these top-level keys, values copied, never invented:
  - `merge_method: adversarial`
  - `verdict: FAIL`
  - `convergence_score: 1.0`
  - `convergence_threshold: 0.80`
  - `convergence_status: CONVERGED`
  - `depth: standard`
  - `base_variant`: `{variant: 2, card: reviewer-2, persona: qa, requested_alias_class: haiku, served_backend: unknown}`
  - `judge_identity: unknown` and `judge_class_collision: unknown` (the protocol pins no judge; scoring agents ran on the session's default model, backend unknown)
  - `source_cards`: list of three items, one per card, each with `card` (full path `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-N.md`, N = 1, 2, 3, written out), `variant` (N), `persona` (analyzer, qa, refactorer), `requested_alias_class` (sonnet, haiku, opus), `served_backend: unknown`, `calibration` (full path `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-N-calibration.md`, written out) and `calibrated_mean` (0.73, 0.83, 0.73)
  - `finding_counts: {blocking: 4, label_high: 3, medium: 2, note: 2}`
  - `findings`: list M1 to M8; each item has keys `id`, `topic`, `debate_points`, `category`, `label`, `label_provenance`, `consumer_unknown` (bool), `grade`, `grade_criterion` (Decision, Missing, or null for Medium/Note), `affected_action` (Blocking only), `location` (list of full `path:line`), `evidence` (list of full `path:line`), `consequence`, `correction`, `success_check` (Blocking only), `blocking_correction` (bool: true for M1 to M4), `provenance` (source findings, debate points, rounds, invariant rows), and for M1 `criterion_note`, for M3 `dissent` and `warning`. Full repository-relative paths only; no shorthand.
  - `dropped_candidates`: D1 and D2 with `topic`, `source_finding`, `original_label`, `disposition: Not-a-defect`, `reason`, `evidence`.
  - `unaddressed_invariants: []` (no HIGH UNADDRESSED after re-check)
  - `invariant_warnings`: one item: `id: INV-021`, `category: interaction_effects`, `severity: MEDIUM`, `status: UNADDRESSED` (as recorded by the fault-finder), `note: "Which task makes the no-tier probe call; the fault-finder's one-sentence fix (make the call in Task 1; Task 3 reuses the record) is carried in M3's correction, not debated."`
  - `unresolved_conflicts: 0`
  - `taxonomy_gate: PASS`
  - `artifacts_dir: .dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial`
  - `merged_output_narrative: .dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/merged-output.md`
  - `fallback_mode: false`, `notes`: list including (a) the CRITERION-CONFLICT M1 marker text, (b) the Round 2 [OMISSION] of S-009 by Advocate 1, (c) the RC limitation from base selection, and (d) the consumer path note (review R-05): "This run's output root is artifacts/reflect-pre/merge/, chosen by the lead; the reflect EV-1 check for this run must read .dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/merged-verdict.yaml, not <output>/adversarial/merged-verdict.yaml. The merge did not write outside its output root." The same note goes into `adversarial/merge-log.md` Summary.
- **Risk**: Medium (new machine-readable file; must parse as YAML).

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base (or base) Approach | Rationale for Not Merging |
|------------|-------------------|---------------------------|
| C-006, X-005, X-009 | Variant 1 F3: repeated shared-file gate before the Task 3 edit (MEDIUM) | Not-a-defect 3/3: the gate is start-only (`source.md:21`, story :15) and already checked (story :50); withdrawn by its own advocate (`transcripts/round2-advocate-1.md:6-9`). Listed as dropped candidate D1. |
| C-007, X-006 | Variant 1 F2: explicit PR-ready route paragraph (MEDIUM) | Not-a-defect 3/3: the route reaches the PR via committed docs and staged artifacts; the PR body is story step 10's job (story :59). Withdrawn. Dropped candidate D2. |
| X-001 | Variant 3 F2 criterion Blocking (Missing) for the scratch lifecycle | Debate settled Decision 3/3; Variant 3's advocate conceded (`transcripts/round1-advocate-3.md:86`). Kept as the `CRITERION-CONFLICT M1` note because `~/.claude/agents/reflect-reviewer.md:124` supports Missing too. |
| C-003, X-003 | Variant 3 F1 basis "contradicted by framework design ... cli/lab" and consequence "could fail future lab slot maps" | Rejected 3/3: `SPEC-AND-CONTEXT.md:621` is about framework code, slot data lives at `SPEC-AND-CONTEXT.md:361-363`, outside the `src/superclaude` scan (`tests/skills/test_model_alias_policy.py:50`); SPECULATIVE consequence. |
| C-003, X-003 | Variant 1 F5 consequence "Harmless reserve" | Rejected 3/3 in Round 2: the unsupported stated reason is rested on by plan :46 and :55. Variant 1's remedy is kept. |
| C-003 (INV-012) | Variant 3 refactorer cost note read as removing the reserve entry and its tests (`transcripts/round2-advocate-3.md:64`) | Withdrawn as a remedy by its advocate (`transcripts/round2_5r-advocate-3.md:30`); removal would drop the Decided block's third folder (story :23). |
| C-005 | Variant 3 F3 D7 extension (`sc-bare-review` sonnet exception line) | Dropped 3/3: story :38 covers only D6; skills stay alias-only. |
| C-002, X-002 | Variant 3 F4 grade Blocking (Decision) | Withdrawn 3/3 in Round 2: no false stated reason, nothing named rests on it (Medium). Variant 3's hazard detail is kept in M5. |
| C-002 (INV-010) | Variant 3 "then `picker.show`" source extension (`transcripts/round2-advocate-3.md:48`) | Withdrawn by its advocate; it would readmit Tier 0 and image IDs that all three C-002 rows exclude. |
| S-007, C-011 | Base Variant 2 "21 substantively covered; one missing" | Withdrawn: conceded by its own advocate (`transcripts/round2-advocate-2.md:18-21`); it hid M1, M2 and M4. |
| C-004 (INV-002) | Base Variant 2 correction words "and coverage matrix" | Dropped 3/3: the matrix is a reflect artifact and already holds INF-022 (`coverage.md:41`). |
| C-004 (INV-019) | Advocate 2's narrower remedy (existing smoke IDs only, no additional scratch ID) | Not adopted (2-of-3 majority and fault-finder ruling for the bounded additional ID); recorded as dissent in M3. |
| X-008 | Variant 1 Adherence sentence about a "three Medium" header count | Dropped 3/3: the persisted header has no such count (`variant-1-original.md:9`, `:24`). |
| S-008 | Variants 1 and 3 "minor Medium" / "minor Note" label wording | Replaced by separate label and grade fields (S-008 3/3). |
| A-010 | Advocate 1's Round 1 proposals that C-003 is a Necessary deviation and C-008 an Authorized expansion | Withdrawn in Round 2 (`transcripts/round2-advocate-1.md:63-69`); Drift 3/3. |
| S-007 | The Round 2 S-007 rows' request to "add a row map" of audit units to findings (`transcripts/round2-advocate-1.md:120`, `round2-advocate-2.md:130`, `round2-advocate-3.md:143`) | Not built (review R-02). No input card mapped units to rows, and building the map in the merge would create unit-level adherence claims that no card or debate row verified (lead rules 1 and 10). The unit frame part of S-007 is carried (Change 11); "Fully adherent" is stated as not computed. |

Anchor-level omissions (every requirement-level anchor from a non-base card that does not appear in the merged output):

| Source variant | Anchor type | Anchor text or ID | Reason for omission | Debate evidence |
|---|---|---|---|---|
| Variant 1 | count | "Seven assigned INF rows audited; four adherent, three mapped" (`variant-1-original.md:24`) | Per-card slice counts are replaced by the union frame in Change 11; a merged fully-adherent count is not computed | S-007 3/3 |
| Variant 3 | count | "Eleven assigned INF rows plus three cross-slice concerns" (`variant-3-original.md:24`) | Same as above | S-007 3/3 |
| Variant 3 | count | header "6 (four blocking, one Medium, one Note)" (`variant-3-original.md:9`) | Replaced by the merged counts 8 (four Blocking, two Medium, two Note); the breakdown form is kept (Change 1) | S-001, S-010 3/3 |
| Variant 1 | citation | "Makefile:...109-130,351-352" range form (`variant-1-original.md:15`) | Replaced by the verified narrower ranges `Makefile:126-130`, `:218-226`, `:348-353` | C-001 rows, diff-analysis C-001 evidence |
| Variant 1 | citation | "ccsession-models.json129-161; review-tiers5-13" (`variant-1-original.md:18`) | Replaced by the verified specific lines in M5 | C-002 rows |
| Variant 3 | citation | "story572", "t1-card13", "panel714", "policy50", "reuse-audit37", "MODEL-TIERS40" shorthand | Resolved to full paths (`.dev/iterations/iteration-3/stories/915.md:38`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/t1-card.md:13`, `src/superclaude/cli/review/panel.py:714`, `tests/skills/test_model_alias_policy.py:50`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reuse-audit.yaml:37` (not carried: superseded by the M5 boundary), `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40`) | S-005 3/3 |
| Variant 3 | citation | `SPEC-AND-CONTEXT.md:194-206`, `:590` for M2 | Not carried as M2 evidence: `:194` is a relative path and `:590` concerns cliEval, neither supports the corrected basis; `:361-363` and `:621` are carried | C-003 rows, diff-analysis C-003 |
| Variant 1 | citation | `tests/skills/test_model_alias_policy.py:246-249` | Carried in M2 and M4 as the pattern not to copy (M2) and to model (M4) | INV-013 |
| Variant 1 | citation | `SPEC-AND-CONTEXT.md:342` (`lab init <campaign>` scaffolds `slots/`) (`variant-1-original.md:19`) | Not carried as M2 evidence: `:361-363` states the storage location the corrected basis needs; `:342` adds no further fact (review R-07) | C-003 rows |
| Variant 1 | citation | `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:194` for M2 (`variant-1-original.md:19`) | Not carried: relative `slots/<env>.yaml` path; superseded by `:361-363` | diff-analysis C-003; calibration `reviewer-3-calibration.md:31` |
| Variant 3 | note | `validate_tiers` accepts a string note; unrelated shadow runs use an older hash, so no new loss (`variant-3-original.md:28`; U-011) | Not carried as a finding or correction: it supports the plan rather than a deviation, and no debate row used it; recorded here for transparency (review R-07) | diff-analysis U-011 |
| Variant 1 | citation | `src/superclaude/agents/issue-worker-t2.md:21-30` (`variant-1-original.md:20`) | Narrowed to `:5` and `:28-30` in M8 (see Change 10 anchors) | C-010 rows |
| Variant 1 | citation | `tests/skills/test_implement_launch_alias.py:27-35` (`variant-1-original.md:20`) | Narrowed to `:29-31` in M6 (see Change 8 anchors) | C-008 rows |
| Variant 3 | citation | `MODEL-TIERS40`, `policy24`, `policy176-180`, `test_review_panel_reflect_profile121-129`, `SPEC-AND-CONTEXT197` (`variant-3-original.md:19`) | All carried in M6 in full form (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40`, `tests/skills/test_model_alias_policy.py:24`, `:180`, `tests/review/test_review_panel_reflect_profile.py:121-129`, `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:197`); `policy176-180` narrowed to `:180` (the guard line) | C-008 rows |

## Threshold and Count Preservation

| Value | Source variant | Disposition |
|---|---|---|
| 3 issue-worker pins (exact) | all (plan :42; `tests/skills/test_model_alias_policy.py:29-33`) | preserved-exact (M4 correction) |
| 3 pin-entry checks (plan :47) | debate INV-013 | preserved-exact (M4 correction) |
| 3 occurrences of `tiers_sha256` in the packaged-tier golden fixture | Variant 3 F6 | preserved-exact (M7) |
| 22 source units INF-001 to INF-022 | Variant 2 | preserved-exact (Change 11) |
| "21 substantively covered; one missing" | Variant 2 | dropped-with-rationale (conceded) |
| 7 INF rows (V1), 11 INF rows plus 3 concerns (V3) | Variants 1, 3 | dropped-with-rationale (anchor table above) |
| Variant 1 "four adherent, three mapped to nonblocking concerns" (`variant-1-original.md:24`) | Variant 1 | dropped-with-rationale: per-slice adherence counts are not merged; S-007 (review R-06) |
| Card totals: Variant 2 "Total deviations: 1" (`variant-2-original.md:9`), Variant 1 "Total deviations: 6" (`variant-1-original.md:9`), Variant 3 "6 (four blocking, one Medium, one Note)" (`variant-3-original.md:9`) | Variants 1, 2, 3 | modified-with-rationale: replaced by the merged total 8 (four Blocking, two Medium, two Note) plus 2 dropped candidates; S-001, S-006, S-010 3/3 (review R-06) |
| Calibrated means 0.73 / 0.83 / 0.73 | calibration inputs | preserved-exact (Change 12, Change 14) |
| Convergence threshold 0.80; convergence 1.0 (38/38) | protocol, Round 2 tally | preserved-exact (Change 14) |
| finding_counts 4 / 3 / 2 / 2 | this plan | preserved-exact (Change 1, Change 14) |
| "exactly one more scratch probe definition" (M3) | INV-019 | preserved-exact |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Header counts disagree with rows | Recompute from rows M1-M8 |
| 2 | Medium | Grade or label lost from a row; consumer miscounts `finding_counts` | Restore column order from this plan |
| 3 | Medium | Base finding loses its headless-hold condition or gains an unauthorized route | Re-copy M3 specification |
| 4 | Low | Scratch lifecycle omits plan :55 (the INV-017 failure) | Re-copy M1 specification |
| 5 | Medium | Merged text reads as endorsing "contradicted" or "harmless", or names a replacement location (lead rule 2) | Re-copy M2 specification including rejected parts |
| 6 | Low | D7 part reintroduced, or a permissive line accepted | Re-copy M4 specification |
| 7-10 | Low | Medium/Note rows drift to Blocking or enter the Required correction section | Move to Follow-up candidates |
| 11 | Medium | An invented fully-adherent count appears | Restore Change 11 text |
| 12 | Low | A precondition is written as a new finding (lead rule 10) | Keep it in Notes as precondition |
| 13 | Medium | Medium/Note corrections appear as required fixes | Split per Change 13 |
| 14 | Medium | YAML invalid, a count differs from the rows, or a path uses shorthand | Regenerate from this plan; validate with a YAML parser |

## Review Status
- [x] Auto-approved (default, non-interactive)
- [ ] User-approved (--interactive)
- Approved by: auto, subject to the independent analytical review recorded in `adversarial/refactor-plan-review.md` (Step 4 "debate-orchestrator drafts, analytical agent reviews")
- Review result: PASS (0 Blocking, 7 Medium, 5 Note). Revision 1 applied all twelve review fixes before Step 5, because R-06 and R-07 are Step 4 planning gaps that `refs/debate-protocol.md:233-235` returns to Step 4, and R-03 conflicts with the lead's requirement of full file:line evidence: R-01 (M3 `in-my-tiers` restored, verified at `src/superclaude/skills/ccsession-tag/models.py:893-904`, `:994-996`), R-02 (S-007 row map listed as not made), R-03 (path expansion rule), R-04 (M1 success check narrowed), R-05 (consumer path note), R-06 (card totals in the threshold table), R-07 (anchors added to M4, M5, M6 and Changes 7 to 10; omission rows), R-08 (`convergence_threshold` key), R-09 (M7 category Drift), R-10 (Change 13 citation), R-11 (A-012, A-013 bullets), R-12 (INV-021 note text). No grade, label, count, finding or verdict changed. Not re-reviewed: the review passed and none of its findings was Blocking.
- Approval timestamp: 2026-11-29 (time recorded in orchestrator-log.md)
