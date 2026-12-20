review: 1 of 3

# Specification critique — Alias-only model selection (#384, option A)

| Review metadata | Value |
|---|---|
| Candidate | `TASK-WF-makeTheAliasOnly-20261105-051649/candidate.md` |
| SHA-256 | `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4` — verified |
| Source | `TASK-WF-makeTheAliasOnly-20261105-051649/source.md` |
| Reviewer | `gpt-6.3-astra` |
| Mode | Critique, first review |
| Scope | All nine tasks, constraints, acceptance criteria and affected dependencies |
| Repository snapshot | `73a6ca6` |
| Result | **FAIL — three blocking findings; five follow-up candidates** |

## Executive assessment

The revised plan addresses the four defects explicitly identified in its source: the reflect comment avoids the prohibited literal, the launcher test captures the environment variables and is actually run, the brainstorm acceptance grep matches the revised instructions, and the D12 manual test is updated.

Three problems remain:

1. The specified tier-text allow-list cannot pass the policy check against the supplied repository.
2. Activating the retry ladder exposes contradictory adviser-selection instructions with the exact workspace values specified in Task 5.
3. The global source-only editing restriction contradicts mandatory deliverables outside `src/`.

The alias-remapping strategy itself has supporting empirical evidence. The blockers concern enforcement, integration and execution scope rather than requiring a different overall strategy.

**Repository provenance limitation:** The supplied checkout already contains substantial implementation of #384 and subsequent launcher changes. The historical base commit identified in `.dev/issues/384/launcher-followup.md:5` is unavailable in this checkout. I distinguish findings demonstrated against this snapshot from intrinsic contradictions in the candidate. I do not treat the mere existence of already-implemented fixes as a defect in the original plan.

## Coverage and verification

| Claim | Status | Evidence/Justification | Source |
|---|---|---|---|
| Candidate identity and requirements | Verified | SHA-256 matches; candidate and its source are readable. | `candidate.md:1-135`, `source.md:1-20` |
| Issue-worker exceptions | Verified | T3, T2 and T1 pin tier3, tier2 and tier1a respectively. | `tests/skills/test_issue_worker_agents.py:21-25`; corresponding agent frontmatter, line 6 |
| Python constants scan | Verified on supplied snapshot | Parsed 376 non-excluded Python modules using AST, excluding actual docstrings; no matching constants remain. | `candidate.md:36`; `src/superclaude/cli/reflect/commands.py:37` |
| Reflect default and environment precedence | Verified | Current default is `opus`; a nonempty `ANTHROPIC_MODEL` overrides it. | `src/superclaude/cli/reflect/commands.py:37,365`; `docs/testing/v5.0.0/user/D12-reflect.md:225-259` |
| Brainstorm defaults | Verified | The protocol defaults to three aliases, and the three feature chains use them without an explicit model list. | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:104,226`; `src/superclaude/skills/sc-issue-protocol/refs/chains.md:11-13` |
| Cleanup-audit scanner | Verified | The scanner pins Sonnet. Current skill, command and report-template text agree. | `src/superclaude/agents/audit-scanner.md:5`; `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68,95,114` |
| Retry names and archive parser | Verified | Both mirrors compare byte-for-byte equal, and the archive grammar accepts the new names. Adviser-selection consistency remains unresolved. | `src/superclaude/skills/sc-implement-protocol/refs/retry.md:162-185`; `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:56-57` |
| Mapping and observed alias resolution | Verified with qualification | The Opus and Haiku probe supports the stated observations. The separate Sonnet probe records an exception involving a Sonnet parent. | `.dev/issues/384/analysis/probe-alias-remap.md:7-21`; `.dev/issues/384/analysis/probe-sonnet-alias.md:9-20` |
| Sprint and reflect characterization | Verified | The exact three-variable environment produces `sonnet`, `None` and a diversity count of three as specified. | `src/superclaude/cli/sprint/aienv.py:50-83,111-153`; `src/superclaude/cli/reflect/runner.py:291-310` |
| Launcher guard and harness | Verified on supplied snapshot | Tier detection, external-profile exclusion, fake-Claude capture, environment copying and restricted-owner cases were inspected. | `src/superclaude/skills/ccsession-tag/models.py:474-484,628-652`; `tests/unit/test_ccsession_tiers.py:368-444,3266-3378` |
| Historical seven-failure baseline | Unverified | The checkout contains the fixes already; the historical base object is absent. The proposed candidate allow-list was independently exercised against the supplied snapshot. | `candidate.md:46-47`; `.dev/issues/384/launcher-followup.md:5` |

### Executed verification

- Ran the existing policy, sprint alias, swarm environment and implement-adviser-family test files through UV using the available environment: **45 passed in 2.14 seconds**.
- Independently reran the ten relevant policy checks with the tier-text allow-list narrowed in memory to exactly the candidate's stated entries: **nine passed, one failed**. The failure identified two review configuration files.
- Exercised sprint alternate-model selection with the specified environment and again with numbered proxy slots present.
- Checked the proposed Markdown full-ID expression against direct, quoted and comma-separated model arguments.
- No candidate, production, test or documentation files were modified. No second review was started.

## Guard Condition Boundary Table

The following table covers the selection, exception, environmental and execution guards in the candidate. Numeric overflow does not apply to alias strings, file membership or Boolean switches. For the retry ladder, the relevant maximum is four required populated slots; the optional slot is evaluated separately. For model lists, the relevant boundary is a prohibited selection after the first element.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Frontmatter model present | T1, L34 | Zero/Empty | No `model:` key | False | Skip file | OK |
| Frontmatter model allowed | T1, L34 | Typical | `sonnet` | True | Accept | OK |
| Frontmatter special value | T1, L32-34 | Sentinel Value Match | `inherit` | True | Accept frontmatter inheritance | OK |
| Issue-worker exception | T1, L32-34 | Legitimate Edge Case | T3 worker with tier3 | True | Accept exact pin | OK |
| Issue-worker exception | T1, L32-34 | Legitimate Edge Case | T3 worker with tier2 | False | Reject wrong pin | OK |
| Picker-ID text exception | T1, L32-35 | Typical | Issue-protocol reference | True | Permit tier text | OK |
| Picker-ID text exception | T1, L32-35 | Legitimate Edge Case | `cli/review/data/review-tiers.default.json` | False | Reject existing configuration, preventing green acceptance | GAP — F1 |
| AST docstring exclusion | T1, L36 | Sentinel Value Match | Actual module/function/class docstring | True | Ignore documentation | OK |
| AST full-ID detection | T1, L36 | Typical | String constant starting `claude-opus-4-8` | True | Reject unless legitimately excepted | OK |
| Markdown flag detection | T1, L37 | One/Minimal | `--model claude-opus-4-8` | True | Reject | OK |
| Markdown flag detection | T1, L37 | Legitimate Edge Case | `--models opus,claude-sonnet-4-6` | False | Prohibited selection escapes the specified expression | GAP — F4 |
| Reflect fallback | T2, L56 | Zero/Empty | Unset, empty or whitespace-only override | False | Select `opus` | OK |
| Reflect override | T2, L56 | Typical | `ANTHROPIC_MODEL=my-model` | True | Preserve explicit override | OK |
| Brainstorm default | T3, L66-70 | Zero/Empty | No `--models` argument | True | Use three default aliases | OK |
| Retry primary ladder | T5, L86 | Zero/Empty | No required variables | False | Use fallback ladder | OK |
| Retry primary ladder | T5, L86 | One/Minimal | One required variable populated | False | Use fallback ladder | OK |
| Retry primary ladder | T5, L86 | Legitimate Edge Case | Three populated, fourth empty | False | Use fallback ladder | OK |
| Retry primary ladder | T5, L86 | Maximum | Four required slots populated | True | Activate primary ladder | OK |
| Executor-only slot | T5, L86 | Legitimate Edge Case | `T2Model01` absent, four required slots present | True | Primary ladder remains active | OK |
| Executor family and next rung | T5, L86 | Legitimate Edge Case | GPT executor on rung 0 | True | Existing next-rung, same-family and GPT-T1 rules disagree | GAP — F2 |
| Executor tier lookup | T5, L86 | Sentinel Value Match | Sonnet with no matching rung | False | Record unknown; adviser A takes top rung | OK |
| Sprint alias lookup | T6/T8, L99,121 | Typical | `opus` with three tier IDs | True | Suggest `sonnet` | OK |
| Sprint real-ID lookup | T6/T8, L99,121 | Legitimate Edge Case | `claude-opus-5-5` absent from all slots | False | Return `None` | OK |
| Sprint numbered-slot lookup | T6, L99 | Legitimate Edge Case | Real ID matches a numbered proxy slot | True | Existing implementation can suggest another model despite the proposed blanket statement | GAP — F5 |
| Reflect diversity | T8, L121 | Typical | Three distinct tier IDs | True | Count three | OK |
| Tier-mode detection | T9, L129 | Zero/Empty | No tier-window variable | False | Leave inherited environment untouched | OK |
| Tier-mode suppression | T9, L129 | Sentinel Value Match | `CCSESSION_TIERS=0` | False | Leave inherited environment untouched | OK |
| External profile | T9, L129 | Sentinel Value Match | `CCSESSION_EXT_PROFILE=1` | False | Do not enter tier-mode branch | OK |
| Tier-mode detection | T9, L129 | One/Minimal | One matching window key, no suppression | True | Enter tier-mode branch | OK |
| Per-owner tier access | T9, L129 | Legitimate Edge Case | Tier2/tier3-only owner | True for tier mode | Candidate does not distinguish available from unavailable target tiers | GAP — F6 |
| Non-tier environment preservation | T9, L129 | Zero/Empty | All three variables removed | False | Remain unset | OK |
| Non-tier environment preservation | T9, L129 | Legitimate Edge Case | Pre-existing nonempty values | False | Preserve values; required test only exercises absence | GAP — F7 |
| Scratch harness root | T9, L129 | Legitimate Edge Case | Harness copied below `artifacts/t9-scratch/` | False for original root calculation | Harness must find the repository to reach the intended assertion | GAP — F8 |

## Quantity Flow Diagram

The relevant count-changing paths are static policy filtering, retry-ladder selection and sprint model discovery.

```text
[Policy: 376 non-excluded Python modules in supplied snapshot]
  --> [AST traversal: discard comments and actual docstrings]
  --> [Matching full-ID constants: 0]
  --> [Python constants check: pass]

[Picker-ID scan: six source directories]
  --> [Remove candidate's documented exception paths]
  --> [Remaining matching files: 2]
  --> [Task 1 remaining checks expect 0 matching files]  <-- F1
  --> [Task 8 final policy check expects 0]              <-- F1

[Retry: 5 named workspace variables]
  --> [4 required rung variables + 1 executor-only variable]
  --> [4 primary rungs when all required variables are populated]
  --> [Escalation 1: 2 adviser selections]
  --> [GPT executor case: conflicting adviser-A targets] <-- F2

[Sprint: 3 Anthropic slots + 0..9 numbered proxy slots]
  --> [Always retain 3 aliases; discard empty proxy slots]
  --> [3..12 discovered mappings]
  --> [Find failed alias or resolved ID]
  --> [Return 0 or 1 distinct alternative]
  --> [A real ID can match a retained proxy slot]        <-- F5

[Launcher: 3 candidate alias exports]
  --> [Tier-mode guard: 0 or 3 under proposed rule]
  --> [Actual usable-tier filtering: 0..3]
  --> [Restricted-owner behavior differs]                <-- F6
```

The retry ladder's optional slot is not counted as a fifth adviser rung. Reflect's diversity count is a count of distinct configured strings, not of distinct underlying models.

## Blocking findings

### F1 — The tier-text allow-list prevents the required green policy result

**Analysis:** Testing and integration  
**Severity:** CRITICAL — blocking  
**Expert perspectives:** Lisa Crispin, Gregor Hohpe, Karl Wiegers  
**Priority:** High  
**Location:** `candidate.md:32-35,46,60,125`

**Grading check:** An implementer who follows the stated text as written builds a tier-text policy that rejects the repository's review configuration files, and that policy is wrong because the specified allow-list excludes those files while Tasks 1, 2 and 8 require the tier-text check to pass.

The candidate permits tier text only in the three issue-worker files and the issue-protocol and ccsession-tag directories. Its scan expressly includes `cli`.

The supplied repository contains two additional matching files:

| File | Evidence |
|---|---|
| `src/superclaude/cli/review/data/review-tiers.default.json:5-10` | The review-tier configuration maps picker IDs to model lists. |
| `src/superclaude/cli/review/data/review-panel.live7.json:5` | The live panel description contains a gateway tier alias. |

The existing policy implementation explicitly includes another exception with a reason at `tests/skills/test_model_alias_policy.py:42-43`.

I removed only that exception **in memory**, leaving the rest of the check unchanged. The resulting assertion reported exactly these two files:

```text
FAIL test_tier_ids_appear_only_in_allowed_paths
['src/superclaude/cli/review/data/review-panel.live7.json',
 'src/superclaude/cli/review/data/review-tiers.default.json']
```

None of Tasks 2–7 removes those occurrences. Consequently, the final green policy requirement is unattainable on the supplied snapshot under the candidate's stated allow-list.

This is a demonstrated incompatibility with the supplied checkout, not a claim that these two files existed at the unavailable historical base.

**Recommendation:** Document and permit the legitimate review configuration paths, preferably the specific files, or explicitly bind the plan to a pre-review-configuration baseline and state how that baseline will be obtained. Do not silently narrow the scan to Python and Markdown files.

**Quality impact:** Restores the validity of the failing-first classification and the final regression gate.

### F2 — Activating the primary ladder makes adviser A's selection contradictory

**Analysis:** Correctness and architecture  
**Severity:** CRITICAL — blocking  
**Expert perspectives:** Martin Fowler, Michael Nygard, James Whittaker  
**Priority:** High  
**Location:** `candidate.md:86-91`; `src/superclaude/skills/sc-implement-protocol/refs/retry.md:162-185`

**Grading check:** An implementer who follows the stated text as written builds an active primary ladder whose GPT executor is directed to conflicting adviser-A models, and that ladder is wrong because its next-rung example selects a non-GPT model while its family rule requires a GPT T1 adviser and its first named T1 slot contains a Claude model.

Task 5 expressly supplies this configuration:

| Rung | Variable | Value | Family |
|---|---|---|---|
| 0 | `T3Model01` | `gpt-6.1-terra` | GPT |
| 1 | `T2Model02` | `glm-5.3` | Neither GPT nor Claude |
| 2 | `T1Model02` | `gpt-6.1-sol` | GPT |
| 3 | `T1Model01` | `claude-opus-5-5` | Claude |

The task changes variable names and thereby activates these rungs, but leaves the operative selection rules intact:

- `retry.md:167` requires adviser A to use the executor's own family, one rung higher.
- `retry.md:169` requires every GPT adviser to be a T1 model and directs a GPT executor toward `T1Model01` when not already on it.
- `retry.md:172` gives `T3Model01 → T2Model02` as the primary-ladder example.
- `retry.md:183-185` records that no GPT spawn path has been verified and places model selection on the Agent call's alias-only `model` parameter.

**Adversarial analysis — divergence attack:** I can break this specification by **divergence**. The invariant at **Task 5, escalation-1 adviser selection** fails when **the executor occupies the configured GPT rung 0**. Concrete attack: **populate all four required variables → activate the primary ladder → match the executor to `T3Model01` → follow the worked example to GLM → apply the same-family rule and require GPT → apply the first-choice T1 expression and obtain Claude.**

The stated workspace values are sufficient to produce this contradiction. No hypothetical future configuration is needed.

The existing adviser-family test does not resolve the conflict. Its reference function supplies a preselected GPT T1 model rather than resolving the four environment variables (`tests/skills/test_implement_adviser_family.py:17-18,28-48`).

**Recommendation:** Specify an unambiguous family-aware precedence rule using the actual exported slot values, reconcile the worked example with that rule, and state the reachable alias/family fallback for adviser A when the selected model cannot be requested through the Agent interface. Add a test for the supplied GPT rung-0 configuration.

**Quality impact:** Prevents a previously dormant selection contradiction from becoming the normal retry behavior.

### F3 — The source-only editing constraint prohibits mandatory deliverables

**Analysis:** Requirements consistency  
**Severity:** MAJOR — blocking  
**Expert perspectives:** Karl Wiegers, Alistair Cockburn  
**Priority:** High  
**Location:** `candidate.md:21,32,56,66,86,99,109,121,129`

**Grading check:** An implementer who follows the stated text as written builds a change restricted to `src/`, and that change is wrong because the plan explicitly requires new and edited files under `tests/`, `docs/`, `plugins/` and `.dev/` to satisfy its acceptance criteria.

The constraint is categorical:

> Edit under src/ only; the .claude/ copies are gitignored sync output regenerated by make sync-dev.

Yet the first mandatory action creates `tests/skills/test_model_alias_policy.py`. Subsequent tasks require edits to existing tests and documentation, plugin mirrors, and a launcher specification under `.dev/issues/384/`.

The mirror exception in the same paragraph does not authorize the other required paths. Taken together, these are incompatible scope instructions.

**Recommendation:** Narrow the restriction to its apparent source-of-truth purpose: edit distributable primitives in `src/superclaude/`, never their `.claude/` copies; explicitly permit the named tests, documentation, plugin mirrors, issue specification and package artifacts.

**Quality impact:** Gives implementers and automated scope checks a single enforceable write boundary without changing the intended deliverables.

## Follow-up candidates

These findings are nonblocking. They do not enter the Reviser brief.

### F4 — The Markdown full-ID expression misses list elements and quoted arguments

**Severity:** MAJOR — Medium  
**Expert perspectives:** James Whittaker, Lisa Crispin  
**Location:** `candidate.md:37`

The proposed expression checks only the immediate argument prefix. I exercised the equivalent expression against three inputs:

| Input | Detected |
|---|---|
| `--model claude-opus-4-8` | Yes |
| `--model="claude-opus-4-8"` | No |
| `--models opus,claude-sonnet-4-6` | No |

**Adversarial analysis — divergence attack:** I can break this specification by **divergence**. The invariant at **Task 1's Markdown selection check** fails when **a full model ID is not the first element of a model list**. Concrete attack: **start with an accepted alias → append a comma and a full ID → the regular expression still finds no violation**.

This is a coverage weakness, rather than a demonstrated prohibited selection remaining in the supplied Markdown tree.

**Recommendation:** Test the full argument value and each comma-separated element, including ordinary quoting. Add positive and negative fixtures to prevent the policy test from providing false reassurance.

### F5 — The sprint consequence is stated more broadly than the implementation supports

**Severity:** MAJOR — Medium  
**Expert perspectives:** Gregor Hohpe, Gojko Adzic  
**Location:** `candidate.md:99,121`

Task 8 correctly characterizes the exact three-variable environment. Task 6, however, describes the real-ID result without distinguishing IDs present in other slots.

The implementation reads the three Anthropic slots **and** numbered proxy slots (`src/superclaude/cli/sprint/aienv.py:73-83`). It searches all of them before returning `None`.

The executed counterexample was:

```text
Three Anthropic slots = tier1a, tier1b, tier2
T2Model01 = gpt-6.1-sol
T2Model02 = glm-5.3

suggest_alternate_model("gpt-6.1-sol", env=env)
→ "glm-5.3"
```

The candidate's specific `claude-opus-5-5` example still returns `None` in that environment. The implementation does not have a general rule that all real IDs produce `None` whenever the Anthropic slots contain tier IDs.

**Recommendation:** Qualify the documentation: the suggestion is absent when the reported real ID matches none of the discovered slots and no other applicable matching rule succeeds. Keep Task 8's existing example.

### F6 — The launcher follow-up needs an availability qualification

**Severity:** MAJOR — Medium  
**Expert perspectives:** Michael Nygard, Kelsey Hightower, Sam Newman  
**Location:** `candidate.md:99,109,129`

Tier mode and authorization to use a particular tier are separate conditions. The candidate specifies the tier-mode condition but does not distinguish an unrestricted owner from one restricted to tier2 and tier3.

The current implementation makes that distinction:

- `src/superclaude/skills/ccsession-tag/models.py:628-652` resolves the owner's usable tiers.
- `src/superclaude/skills/ccsession-tag/ccsession:891-898` gates each export independently.
- `tests/unit/test_ccsession_tiers.py:3217-3236` demonstrates rejection of unavailable tiers.
- `tests/unit/test_ccsession_tiers.py:3309-3378` verifies restricted owners and missing tiers.

The later owner decision in `.dev/issues/384/launcher-access-aware.md:7-11` explicitly addresses this case. It is not part of the initial option-A source supplied with the candidate, so I have not retroactively treated it as an original blocking requirement.

**Recommendation:** Before using the plan against this checkout, reconcile the launcher follow-up with the later access-aware decision. Preserve inherited values for unavailable tiers and avoid asserting that every tier-mode launch can use all three mappings.

### F7 — The non-tier test does not establish preservation of inherited values

**Severity:** MAJOR — Medium  
**Expert perspectives:** Gojko Adzic, Janet Gregory  
**Location:** `candidate.md:129`

The required behavior is to leave the inherited environment untouched. The proposed test removes all three variables before launching.

That proves the launcher does not introduce them into an initially empty environment. It cannot distinguish correct preservation from an implementation that unconditionally clears those variables.

**Adversarial analysis — zero/empty attack:** I can break this specification by **zero/empty input**. The invariant at **Task 9's inherited-environment guarantee** fails when **the test removes all evidence of the inherited values before launch**. Concrete attack: **start with three configured values → delete them during fixture preparation → run a launcher that clears them → observe the same empty result as a correct launcher**.

The existing proposed test remains a valid failing-first check for the required tier exports.

**Recommendation:** Add a separate non-tier case with three distinct inherited sentinel values and assert exact preservation.

### F8 — The scratch harness requires a repository-root adjustment

**Severity:** MAJOR — Medium  
**Expert perspectives:** Lisa Crispin, Michael Nygard  
**Location:** `candidate.md:129-133`

The existing harness calculates its root using:

```python
REPO_ROOT = Path(__file__).resolve().parents[2]
```

Source: `tests/unit/test_ccsession_tiers.py:31-33`.

That expression works from `tests/unit/`. From `artifacts/t9-scratch/`, the same expression resolves to the package directory rather than the repository root. A literal copy can therefore fail during import or launcher lookup instead of reaching the required assertion.

This is Medium because the candidate directs the implementer to copy a harness into a scratch module, not to preserve its location-dependent root calculation byte-for-byte. An implementer can adjust it while satisfying the stated requirement.

**Recommendation:** Explicitly direct the scratch harness to resolve the repository root independently of its new file depth. Keep the test body and production launcher unchanged.

## Panel synthesis

| Quality dimension | Score / 10 | Assessment |
|---|---:|---|
| Clarity | 8 | Concrete paths and expected values make the individual changes readily understandable. |
| Completeness | 7 | Main requested surfaces are covered; adviser dispatch and environment boundaries need qualification. |
| Testability | 7 | Useful failing-first criteria and targeted commands, but the stated allow-list conflicts with the supplied checkout. |
| Consistency | 5 | The edit boundary and active adviser-selection rules contain direct contradictions. |
| **Overall** | **6.8** | **Sound strategy, but not ready for execution as written.** |

The requirements and testing perspectives agree that retaining plain aliases is preferable to introducing picker IDs throughout the primitive definitions. The architecture and reliability perspectives agree that environment-dependent selection must be evaluated against actual dispatch capabilities and tier availability.

The main grading distinction is between demonstrated contradictions and additional protections. F1–F3 prevent consistent execution of named requirements. F4–F8 improve coverage or qualify behavior beyond what the original acceptance checks establish.

## Reviser brief

**Blocking IDs: F1, F2, F3 only.**

- **F1:** Reconcile the specified tier-text allow-list and the expected red/green results with the review configuration files present in the supplied repository, or identify a reproducible intended baseline.
- **F2:** Reconcile the newly activated primary ladder's adviser-selection rules with the specified environment values and the Agent-call model interface. Include a regression example for the GPT rung-0 case.
- **F3:** Narrow the source-only constraint so it permits every explicitly required non-source deliverable without authorizing edits to generated `.claude/` copies or protected launcher files.

Repair only text named by these blocking findings. Prefer deleting or narrowing text over adding mechanisms. Add no rule, mechanism or section that a listed finding does not call for. Cite the applicable finding ID on every added paragraph or table. Report the byte size before and after revision and the bytes added and deleted per finding ID. End the revision with a `fixmap-v1` block containing one JSON object per blocking ID, using `applied` with a one-sentence reason naming the changed hunk, or `rejected` with a reason beginning `declined <id>`. Leave Medium and minor findings alone. Return the revised candidate once without awarding it a PASS.

## Findings block

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths.","refs":["Task 1 L32-35","Task 1 AC L46","Task 2 AC L60","Task 8 AC L125"],"claim":"The specified allow-list rejects two existing cli/review/data JSON files in the supplied checkout, so the required tier-text and final green policy checks cannot pass."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"the primary ladder now replaces the alias fallback ladder; rung 1 is a non-Claude model, rungs 0 and 2 are GPT models","anchor2":"the Agent-call model parameter takes only sonnet, opus, haiku and fable","refs":["Task 5 L86-91","Task 6 L99","retry.md § Model ladder L162-185"],"claim":"The activated ladder sends a GPT rung-0 executor toward GLM under the next-rung example and toward a Claude-valued first T1 slot under the GPT rule, conflicting with the required GPT-family adviser and the alias-only dispatch interface."}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"Edit under src/ only; the .claude/ copies are gitignored sync output regenerated by make sync-dev.","anchor2":"Create tests/skills/test_model_alias_policy.py","refs":["Constraints L21","Tasks 1-9"],"claim":"The source-only edit restriction prohibits mandatory test, documentation and issue-specification changes outside src/."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"matched by `--models?[ =]+`?claude-(opus|sonnet|haiku|fable)-\\d`","refs":["Task 1 L37"],"claim":"The specified expression misses quoted full model IDs and full IDs after the first entry of a comma-separated model list."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"returns nothing when it is given as a real model id from a cooldown body while the slots hold tier ids","refs":["Task 6 L99","Task 8 L121"],"claim":"The proposed sprint documentation overlooks real model IDs that match numbered proxy slots and therefore receive a valid alternative."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"and that they run only when tier mode is on, so a launch that is not in tier mode leaves the inherited environment untouched","refs":["Task 6 L99","Task 7 L109","Task 9 L129"],"claim":"The launcher specification does not distinguish tier-mode activation from permission to use each target tier, leaving restricted-owner and missing-tier behavior uncovered."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"The test asserts the three values in a default tier launch and that a non-tier launch leaves them unset.","refs":["Task 9 L129-133"],"claim":"A non-tier test starting with all three variables absent cannot detect a launcher that incorrectly clears inherited nonempty values."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"other","anchor":"copy the harness and the test into a scratch module under ./artifacts/t9-scratch/ with the harness addition applied","refs":["Task 9 L129-133","tests/unit/test_ccsession_tiers.py L31-33"],"claim":"The copied harness's location-dependent repository-root calculation needs adjustment in the scratch directory to avoid an import or launcher lookup failure before the intended assertion."}
```

verdict: FAIL