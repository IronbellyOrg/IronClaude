review: 1 of 3

# Specification critique — Alias-only model selection (#384, option A)

| Review metadata | Value |
|---|---|
| Candidate | `TASK-WF-makeTheAliasOnly-20261105-051649/candidate.md` |
| Candidate SHA-256 | `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4` |
| Reviewer model | `gpt-6.3-astra` |
| Repository snapshot | `73a6ca6` |
| Review date | 2026-12-20 |
| Mode | Critique — first review |
| Scope | All nine tasks, constraints, acceptance criteria and affected dependencies |

## Executive assessment

**Three blocking findings and five Medium follow-up candidates.**

The plan is internally well organized and addresses the four previous defects identified in `source.md`. However, the supplied repository contains changes that postdate the plan. Several mandatory acceptance checks no longer describe that repository, and the proposed launcher specification conflicts with its existing behavior.

The distinction matters: the seven expected initial failures cannot be reproduced on this checkout, the proposed tier-text allow-list introduces a different failure, and the launcher test would now fail for a different reason than the change it is intended to justify.

The findings below distinguish verified checkout incompatibilities from omissions or ambiguous instructions. I have not treated the current repository as proof that the same incompatibilities existed on 2026-11-05.

## Coverage and evidence

I reviewed the candidate and its adjacent `source.md`, then inspected the policy tests, worker pins, reflect command and manual, issue chains, audit documentation, retry ladder and mirrors, alias readers, mapping documentation, launcher, tier configuration and launcher test harness.

The candidate hash matched the supplied hash before and after inspection.

| Claim | Status | Evidence/Justification | Source |
|---|---|---|---|
| The current policy suite already exists and passes | Verified | 13 policy tests passed | `tests/skills/test_model_alias_policy.py:22-249` |
| The seven proposed red conditions still exist | Incorrect | All seven corresponding assertions passed against the supplied checkout | `tests/skills/test_model_alias_policy.py:139-243` |
| The proposed tier-text exceptions cover the current source tree | Incorrect | Replaying the test in memory with the candidate's exact exceptions identified two additional JSON files | `src/superclaude/cli/review/data/review-tiers.default.json:5-10`; `review-panel.live7.json:5` |
| The issue-worker pins match the intended tiers | Verified | T1 → tier1a, T2 → tier2, T3 → tier3 | `tests/skills/test_issue_worker_agents.py:22-24` |
| The issue chains already use default brainstorm models | Verified | All three feature rows omit the override | `src/superclaude/skills/sc-issue-protocol/refs/chains.md:11-13` |
| Reflect already defaults to `opus` | Verified | Default and environment precedence are present | `src/superclaude/cli/reflect/commands.py:37,365` |
| Retry references and their plugin mirrors agree | Verified | Both source/mirror pairs passed byte comparison | `src/superclaude/skills/sc-implement-protocol/refs/retry.md:162-172`; corresponding `plugins/superclaude/` files |
| The existing sprint and reflect characterization cases pass | Verified | 15 sprint and 14 swarm tests passed | `tests/sprint/test_aienv.py:163-184`; `tests/swarm/test_coder_tier_env_2026_10.py:128-136` |
| The unchanged launcher lacks alias exports | Incorrect | The launcher already exports access-aware, context-suffixed tier IDs | `src/superclaude/skills/ccsession-tag/ccsession:882-898` |
| The fake launcher harness lacks the three captures | Incorrect | All three captures already exist | `tests/unit/test_ccsession_tiers.py:399-411` |
| The historical launcher base can be inspected locally | Incorrect | The historical commit recorded in the existing follow-up specification is absent from this snapshot's Git object database | `.dev/issues/384/launcher-followup.md:5` |

### Executed verification

| Targeted verification | Result |
|---|---:|
| Existing model alias policy | 13 passed |
| Sprint alias reader | 15 passed |
| Swarm/reflect tier environment | 14 passed |
| Issue protocol, issue workers and implement adviser family | 191 passed |
| Selected launcher export, non-tier, restricted-owner and missing-tier cases | 4 passed |
| **Total** | **237 passed** |

Additional isolated checks exercised the candidate's exact allow-list, model-flag regex, numbered-slot cooldown behavior and relocated harness import.

All Python checks ran through `uv`. No whole-suite run was performed. The candidate, production code and launcher were not edited. No additional review was started. The single-review findings block was accepted by the local review merge tool, which returned `FAIL` and `REVISE`.

## Guard Condition Boundary Table

The table covers the candidate's policy, fallback, environment and execution guards. A `GAP` identifies a finding; it does not automatically make that finding blocking.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Source/mirror synchronization | Constraints | Zero/Empty | No plugin counterpart | False | Edit canonical source only | OK |
| Source/mirror synchronization | Constraints | Typical | Byte-identical counterpart | True | Copy edited source to mirror | OK |
| Source-only edit boundary | Constraints | Legitimate Edge Case | Existing test outside `src/` | Ambiguous | Source-only rule versus named test edits | GAP F4 |
| Frontmatter model presence | Task 1 | Zero/Empty | No `model:` field | False | Skip file | OK |
| Frontmatter alias membership | Task 1 | One/Minimal | `opus` | True | Accept | OK |
| Frontmatter alias membership | Task 1 | Sentinel Value Match | `inherit` | True | Accept | OK |
| Issue-worker exception | Task 1 | Typical | T1/T2/T3 agents | True | Require respective tier pins | OK |
| Tier-text allow-list | Task 1 | Typical | Listed worker or protocol path | True | Permit picker text | OK |
| Tier-text allow-list | Task 1 | Legitimate Edge Case | Review panel data | False | Reject two tracked configuration files | GAP F2 |
| Python literal selection | Task 1 | Zero/Empty | Comments/docstrings only | False | Exclude from scan | OK |
| Python literal selection | Task 1 | One/Minimal | Full-ID string constant | True | Reject unless allow-listed | OK |
| Markdown flag detection | Task 1 | Typical | Direct full-ID argument | True | Reject | OK |
| Markdown flag detection | Task 1 | Legitimate Edge Case | Quoted argument or later list item | False | Pattern does not detect the selection | GAP F8 |
| Initial red acceptance | Task 1 | Zero/Empty | Zero of seven expected failures | False | Require exactly seven named failures | GAP F1 |
| Reflect override | Task 2 | Zero/Empty | Missing, empty or whitespace-only override | False | Use `opus` | OK |
| Reflect override | Task 2 | Typical | Nonempty `ANTHROPIC_MODEL` | True | Preserve explicit selection | OK |
| Brainstorm override | Task 3 | Zero/Empty | No `--models` flag | False | Use default alias rotation | OK |
| Audit description | Task 4 | One/Minimal | One forbidden `Haiku` reference | True | Fail audit documentation check | OK |
| Primary ladder activation | Task 5 | Zero/Empty | Zero to three nonempty required variables | False | Use complete fallback ladder | OK |
| Primary ladder activation | Task 5 | Typical | Four nonempty required variables | True | Use complete primary ladder | OK |
| Executor tier matching | Task 5 | Sentinel Value Match | Unknown Sonnet executor | False | Adviser A takes top rung | OK |
| Executor tier matching | Task 5 | Legitimate Edge Case | Identical GLM IDs on two rungs | Multiple matches | Current rung composition differs from specified evidence | GAP F7 |
| Sprint alias lookup | Tasks 6, 8 | Typical | `opus` with tier-valued slots | True | Suggest `sonnet` | OK |
| Sprint ID lookup | Tasks 6, 8 | Zero/Empty | No matching resolved slot | False | Return `None` | OK |
| Sprint ID lookup | Task 6 | Legitimate Edge Case | Real ID matches a numbered slot | True | A different resolved model can be returned | GAP F6 |
| Reflect distinct count | Tasks 6, 8 | Maximum/Overflow | Three distinct configured alias values | True | Count three | OK |
| Launcher edit authorization | Task 9 | Sentinel Value Match | #315 not merged | False | Do not edit launcher | OK |
| Tier mode | Task 9 | Zero/Empty | No tier window | False | Preserve inherited environment | OK |
| Tier mode | Task 9 | Sentinel Value Match | `CCSESSION_TIERS=0` | False | Do not activate tier mode | OK |
| External profile | Task 9 | Sentinel Value Match | `CCSESSION_EXT_PROFILE=1` | False | Do not activate tier mode | OK |
| Tier export | Task 9 | One/Minimal | Tier window exists, mode enabled | True | Candidate expects bare IDs; existing tests require suffixed IDs | GAP F3 |
| Tier export | Task 9 | Legitimate Edge Case | Owner restricted to tier2/tier3 | True | Existing launcher exports only the usable alias | GAP F3 |
| Scratch harness root | Task 9 | Legitimate Edge Case | Harness relocated beneath `artifacts/` | False | Relative repository lookup can fail before assertion | GAP F5 |

**Input-class exclusions:** String membership and path guards do not have numeric overflow boundaries. Binary guards collapse equivalent minimal and typical inputs. The reflect counter has three fixed slots, so a fourth slot cannot overflow that counter. Sentinel and legitimate-edge rows are included where distinct semantics exist.

## Quantity Flow Diagram

```text
Policy verification
[10 stated policy rules]
    --> [Apply candidate's exact exception set to supplied checkout]
    --> [9 passing rules + 1 tier-text failure]
    --> [Task 1 expects 7 different failures]                   MISMATCH F1
    --> [Tasks 2–7 leave both review JSON files unchanged]
    --> [Task 8 expects 0 remaining failures]                   MISMATCH F2

Reflect diversity
[3 alias variables]
    --> [Resolve configured values]
    --> [Deduplicate strings]
    --> [3 distinct values]
    --> [count_model_aliases = 3]                              CONSISTENT

Sprint alternate suggestion
[3 alias slots + N populated numbered slots]
    --> [3 + N candidates]
    --> [Find failed alias or resolved model]
    --> [0 or 1 alternate]
    --> [Real ID can match a numbered slot]                     F6

Launcher
[3 potential alias exports]
    --> [Tier-mode check]
    --> [Existing usable-tier filter]
    --> [3 unrestricted / 1 limited example / 0 non-tier]
    --> [Existing exported values carry [1m]]
    --> [Candidate expects 3 bare values in default launch]      MISMATCH F3
```

## Blocking findings

### === REQUIREMENTS ANALYSIS ===

### F1 — The mandatory seven-test red baseline is no longer reproducible

**Severity:** MAJOR — Blocking  
**Experts:** Wiegers, Adzic, Gregory  
**Priority:** High  
**Location:** Task 1, lines 46–47; dependent Tasks 2–6  
**Category:** Unpassable check

**Grading check:** An implementer who follows the stated text as written builds a policy suite that must demonstrate seven named failures on the unchanged tree, and that suite is wrong because all seven corresponding conditions already pass on the supplied tree.

The candidate requires failures for seven specific defects, not merely seven arbitrary failures. Each corresponding fix is already present:

| Required initial failure | Observed checkout state |
|---|---|
| Python full-ID constant | The AST policy test passes |
| Reflect default | `_DEFAULT_MODEL = "opus"` |
| D12 manual | Expected command contains `--model opus` |
| Brainstorm chain | Three feature steps omit `--models` |
| Cleanup-audit | Scanner and corresponding documentation use Sonnet |
| Retry variables | Primary ladder uses the exported spellings |
| Mapping reference | Reference page exists and names the three mappings |

Evidence includes `src/superclaude/cli/reflect/commands.py:37`, `docs/testing/v5.0.0/user/D12-reflect.md:235`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md:11-13`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68`, `src/superclaude/skills/sc-implement-protocol/refs/retry.md:162` and `docs/reference/model-aliases.md:26-35`.

The existing policy file passes all 13 collected tests. Running the corresponding predicates with the candidate's narrower tier-text allow-list produces the failure described in F2, not the seven required failures.

**Recommendation:** Identify an accessible pre-fix revision for the historical red run, or redefine the evidence requirement around isolated regression fixtures and current-tree verification. Preserve the distinction between demonstrating that a test catches a defect and demonstrating that the current checkout still contains it.

**Quality impact:** Task 1 cannot satisfy its acceptance criteria as written. Tasks 2–8 consequently lack a valid starting checkpoint.

---

### === ARCHITECTURE AND INTEGRATION ANALYSIS ===

### F2 — The tier-text allow-list excludes required review configuration

**Severity:** MAJOR — Blocking  
**Experts:** Fowler, Hohpe, Newman  
**Priority:** High  
**Location:** Task 1, lines 32 and 35; Task 2, line 60; Task 8, line 125  
**Category:** Unpassable check

**Grading check:** An implementer who follows the stated text as written builds a tier-text scanner that rejects two tracked review configuration files, and that scanner is wrong because neither file is permitted by the stated allow-list or changed by any subsequent task, so the required final green run cannot pass.

The specified allow-list contains only the three issue workers, `sc-issue-protocol/` and `ccsession-tag/`. The scan explicitly includes `cli/`.

Two tracked files outside those exceptions contain the prohibited text:

| File | Evidence |
|---|---|
| `src/superclaude/cli/review/data/review-tiers.default.json:5-10` | Gateway tier aliases associated with ordered model lists |
| `src/superclaude/cli/review/data/review-panel.live7.json:5` | Panel description referencing the gateway tier2b alias |

These are not speculative future cases. Replaying the existing scanner in memory with the candidate's exact allow-list returned both files.

The current policy already recognizes this dependency at `tests/skills/test_model_alias_policy.py:42-43`. The review resolver consumes the tier configuration at `src/superclaude/cli/review/panel.py:355,463-506`.

**Adversarial analysis — divergence attack:** I can break this specification by **divergence**. The invariant at **Task 8's complete policy run** fails when **the CLI review-data directory participates in the mandated text scan**. Concrete attack: start with the two existing configuration files, apply the candidate's three exception classes, execute all planned production edits, then rescan. Both paths remain prohibited.

**Recommendation:** Preserve the existing documented exception for the review configuration, or explicitly limit the scan to the intended model-selection surfaces while retaining coverage of executable CLI code. Describe the exception as configuration required for review resolution, not a general permission to hardcode picker IDs.

**Quality impact:** The candidate introduces a permanent policy failure independent of the seven historical defects. It invalidates acceptance criteria in three tasks.

---

### === CORRECTNESS AND TESTING ANALYSIS ===

### F3 — The launcher specification requires values incompatible with existing launch tests

**Severity:** MAJOR — Blocking  
**Experts:** Nygard, Crispin, Whittaker, Hightower  
**Priority:** High  
**Location:** Task 6, line 99; Task 9, lines 129–133  
**Category:** Unpassable check

**Grading check:** An implementer who follows the stated text as written builds a launcher follow-up specification requiring three bare tier IDs, and that specification is wrong because the existing default-tier launch test requires those same three environment variables to contain context-suffixed IDs.

The unchanged launcher already contains the relevant exports at `src/superclaude/skills/ccsession-tag/ccsession:892-898`.

| Variable | Candidate requires | Existing launcher and default-tier test require |
|---|---|---|
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | `claude-gw-tier1a` | `claude-gw-tier1a[1m]` |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | `claude-gw-tier1b` | `claude-gw-tier1b[1m]` |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | `claude-gw-tier2` | `claude-gw-tier2[1m]` |

`tests/unit/test_ccsession_tiers.py:3273-3288` asserts the suffixed tuple and verifies corresponding context windows. The harness already captures the three variables at lines 408–410.

In addition, the owner-access behavior is implemented and tested:

- Restricted owners retain inherited values for unavailable tiers: `tests/unit/test_ccsession_tiers.py:3323-3339`.
- Missing tier1a/tier1b leaves their variables untouched: `tests/unit/test_ccsession_tiers.py:3342-3378`.
- Non-tier launches with the variables initially removed leave them unset: `tests/unit/test_ccsession_tiers.py:3291-3302`.

Four selected launcher cases passed.

The repository also contains `.dev/issues/384/launcher-access-aware.md:19-29`, which records the subsequent per-tier access rule.

**Adversarial analysis — sentinel collision attack:** I can break this specification by **sentinel collision**. The invariant at **Task 9's failing-first evidence** fails when **the launcher already exports the requested tier but includes `[1m]`**. Concrete attack: clear all three variables, launch in default tier mode, observe three populated suffixed IDs, then compare them with the three bare IDs. The assertion fails, satisfying the superficial red-log requirement while demonstrating a suffix disagreement rather than missing exports.

A follow-up implementing the bare tuple as the final environment would then fail the existing exact-value assertions. A red log alone does not resolve this incompatibility.

**Recommendation:** Separate the historical pre-export demonstration from the current launcher contract. Identify the appropriate pre-change baseline if historical evidence is required. For the current tree, reconcile the documented logical tier IDs with the actual exported values and preserve existing access-aware behavior. Keep the launcher read-only in this plan.

**Quality impact:** The proposed evidence can establish the wrong defect, and the resulting follow-up specification is incompatible with existing behavioral tests.

## Follow-up candidates

The following findings are nonblocking under the supplied grading rule. Their remediation is not included in the blocking reviser brief.

### F4 — The edit-scope constraint admits conflicting readings

**Severity:** MAJOR — Medium  
**Experts:** Wiegers, Cockburn  
**Priority:** Medium  
**Location:** Constraints, line 21; Tasks 1–9

The instruction `Edit under src/ only` conflicts under a literal global reading with mandatory changes to existing tests, user documentation, developer documentation, plugin mirrors and `.dev/issues/384/`.

The adjoining explanation about gitignored `.claude/` output supports a narrower reading: edit distributable primitives in `src/`, not in generated copies. That interpretation permits the other explicitly named deliverables.

**Recommendation:** Limit the source-only constraint explicitly to canonical distributable primitives and retain the separately authorized paths.

**Why Medium:** The narrower reading is supported by the surrounding text. A wrong implementation requires choosing the broader reading.

### F5 — Relocating the launcher harness changes its repository-root calculation

**Severity:** MAJOR — Medium  
**Experts:** Crispin, Whittaker  
**Priority:** Medium  
**Location:** Task 9, lines 129–133

The current harness initializes:

```python
REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "ccsession-tag"
```

Source: `tests/unit/test_ccsession_tiers.py:31-34`.

When copied unchanged beneath `artifacts/t9-scratch/`, this calculation identifies the candidate package rather than the repository root. An isolated relocation check of that initialization produced:

```text
No module named 'models'
```

**Adversarial analysis — sequence attack:** I can break this specification by **sequence**. The invariant at **Task 9's assertion-only failure requirement** fails when **the original relative-root initializer is retained during relocation**. Concrete attack: copy the harness, apply the JSON capture additions, collect the scratch module, and encounter the failed `models` import before either launch assertion executes.

**Recommendation:** Specify how the scratch copy binds the actual repository root, while leaving the eventual repository test's normal root calculation intact.

**Why Medium:** The plan requires a working scratch copy but does not explicitly require copying every initializer verbatim. A competent implementation can adapt the root without violating the stated task.

### F6 — The sprint cooldown explanation omits numbered model slots

**Severity:** MAJOR — Medium  
**Experts:** Fowler, Adzic  
**Priority:** Medium  
**Location:** Task 6, line 99; Task 8, line 121

The three-variable characterization in Task 8 is correct. Its generalization in Task 6 is broader than the implementation.

`src/superclaude/cli/sprint/aienv.py:73-83` loads numbered `T2Model` slots in addition to the three Anthropic aliases. Lines 111–152 match a failed real ID against those values before returning `None`.

The following cases were verified using the existing `env=` interface:

| Tier-valued Anthropic slots | Additional slots | Failed model | Actual result |
|---|---|---|---|
| All three | None | `opus` | `sonnet` |
| All three | None | `claude-opus-5-5` | `None` |
| All three | `T2Model01=claude-opus-5-5`, `T2Model02=glm-5.3` | `claude-opus-5-5` | `glm-5.3` |

**Recommendation:** State that a real cooldown ID returns no suggestion when it matches none of the resolved slots, including numbered proxy slots. Retain the Task 8 characterization.

**Why Medium:** The narrow environment expressly specified by Task 8 behaves correctly. The defect concerns an additional environment configuration not stated in that test.

### F7 — The retry-ladder evidence describes an older workspace configuration

**Severity:** MAJOR — Medium  
**Experts:** Nygard, Hightower  
**Priority:** Medium  
**Location:** Task 5, line 86; Task 6, line 99

The current workspace defaults do not match the candidate's rung-0 example.

| Rung | Variable | Candidate value | Observed value |
|---|---|---|---|
| 0 | `T3Model01` | `gpt-6.1-terra` | `glm-5.3` |
| 1 | `T2Model02` | `glm-5.3` | `glm-5.3` |
| 2 | `T1Model02` | `gpt-6.1-sol` | `gpt-6.1-sol` |
| 3 | `T1Model01` | `claude-opus-5-5` | `claude-opus-5-5` |

Source: `/etc/aidev02/aienv.d/defaults.sh:37,57,87,89`.

The current tier reference likewise places GPT-6.1 Terra in tier2b and GLM-5.3 first in tier3: `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:42-43`.

The activation conclusion remains valid: all four required variables are populated, and a Sonnet executor still has no matching primary rung. However, the current environment has a duplicate ID on rungs 0 and 1, rather than GPT models on rungs 0 and 2.

**Recommendation:** Date the historical example explicitly or derive the evidence from the environment at execution time. Distinguish the invariant four-variable activation condition from workspace-specific model composition.

**Why Medium:** The named Sonnet adviser-selection example remains valid. The incorrect current rung composition does not invalidate that acceptance outcome.

### F8 — The model-flag regex misses quoted IDs and later list entries

**Severity:** MAJOR — Medium  
**Experts:** Whittaker, Crispin  
**Priority:** Medium  
**Location:** Task 1, line 37

The specified expression detects an unquoted full ID immediately after the flag, but it does not cover several ordinary textual forms.

The candidate's exact regex produced these results:

| Markdown command fragment | Detected |
|---|---|
| `--model claude-opus-4-8` | Yes |
| `--models=claude-opus-4-8,sonnet` | Yes |
| `--model "claude-opus-4-8"` | No |
| `--models opus,claude-opus-4-8` | No |

**Adversarial analysis — divergence attack:** I can break this specification by **divergence**. The invariant at **Task 1's Markdown selection scan** fails when **the full ID is quoted or follows a valid alias in a comma-separated list**. Concrete attack: begin with a detected full-ID argument, add shell quoting without changing its argument value, and rerun the expression. The match disappears.

**Recommendation:** Consider matching the complete model argument and checking individual entries after removing permitted delimiters, with small positive and negative fixtures.

**Why Medium:** The candidate expressly defines a narrower detection expression. The additional representations are coverage gaps rather than an unavoidable failure of its enumerated acceptance checks.

## Panel synthesis

| Dimension | Score | Assessment |
|---|---:|---|
| Clarity | 8/10 | Precise paths and explicit behavioral examples, with a scope ambiguity |
| Completeness | 7/10 | Covers all four original work streams; misses subsequently introduced review configuration and launcher behavior |
| Testability | 5/10 | Strong intended red/green structure, but the required baseline and launcher expectations are incompatible with the supplied tree |
| Consistency | 6/10 | The original four review defects are addressed; current dependency contracts are not reconciled |
| **Overall** | **6.5/10** | **Revise the baseline and dependency assumptions before execution** |

**Consensus:** Preserve the owner decision to select models through plain aliases, the issue-worker exceptions, the independent launcher ownership boundary and the targeted verification approach.

**Qualification:** The repository snapshot is newer than the plan. The review establishes incompatibilities with the supplied checkout, not that the historical author necessarily mischaracterized the November 5 baseline. The prior four defects described in `source.md:15-18` should not be reopened merely because the repository has advanced.

## Reviser brief

**Blocking findings only: F1, F2, F3** (merged ledger IDs L1, L2, L3 respectively).

- **F1:** Reconcile Task 1's mandatory seven-failure baseline with an accessible pre-fix tree or reproducible isolated regression evidence.
- **F2:** Reconcile the tier-text allow-list with the tracked review configuration and the required final green policy run.
- **F3:** Reconcile the launcher follow-up and failing-first evidence with the existing context-suffixed, access-aware launcher contract, without editing the launcher in this change.

Revise only text named by these blocking findings. Prefer deleting or narrowing text where the original requirements remain satisfied. Add no unrelated rule, mechanism or section. Each added paragraph or table must cite its finding ID. Report the candidate's byte size before and after revision and the bytes added and deleted per finding ID.

End the revision output with a `fixmap-v1` block containing one entry per blocking finding. For an `applied` entry, name the changed hunk in its one-sentence reason. For a `rejected` entry, begin the reason with `declined <id>` and explain why. Leave Medium findings alone. Return the candidate once and do not award it a PASS.

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"run on the unchanged tree fails exactly these seven tests","refs":["Task 1 AC1-2","Tasks 2-6"],"claim":"The seven specified failures cannot be reproduced on the supplied tree because all seven target conditions already pass."}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths.","refs":["Task 1 AC1","Task 2 AC2","Task 8 AC2"],"claim":"The stated allow-list rejects two tracked review JSON files that no fix task changes, preventing final green."}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"the three export lines exactly (export ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a, export ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b, export ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2)","refs":["Task 6","Task 9 AC1-2"],"claim":"The proposed bare exports conflict with the current launch tests requiring suffixed values, so a suffix mismatch would masquerade as evidence of absent exports."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"Edit under src/ only","anchor2":"In tests/skills/test_issue_protocol.py rename test_brainstorm_steps_have_no_handoff_and_pin_models","refs":["Constraints","Task 3"],"claim":"A global reading forbids the required edits to existing tests and docs."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"copy the harness and the test into a scratch module under ./artifacts/t9-scratch/","refs":["Task 9 AC2"],"claim":"An unchanged relative root in the relocated harness makes the models import fail before launch."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","anchor":"returns nothing when it is given as a real model id from a cooldown body while the slots hold tier ids","refs":["Task 6","Task 8"],"claim":"The three tier-valued aliases do not preclude a real ID matching a numbered proxy slot and yielding an alternate."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"T3Model01 gpt-6.1-terra, T2Model02 glm-5.3","refs":["Task 5","Task 6"],"claim":"The current defaults put GLM on both rungs 0 and 1, not GPT on rung 0."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"other","anchor":"--models?[ =]+`?claude-(opus|sonnet|haiku|fable)-\\d","refs":["Goal","Task 1"],"claim":"The flag regex misses quoted full IDs and full IDs after the first list element."}
```

verdict: FAIL