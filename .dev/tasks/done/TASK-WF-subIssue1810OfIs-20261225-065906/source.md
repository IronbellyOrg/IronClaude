# Source snapshot (inline prompt with its two expanded file references)

Origin: inline prompt given to /sc:workflow on 2026-12-25, flags --depth standard --handoff none.

## Prompt

Sub-issue 1810 of issue 1765 (deliverable D1 only): guard the swarm run target text against hidden instructions by neutralising close markers in _assemble_inline_prompt, the overlapping marker rule in _neutralize_bypass, the optional manifest field accepted_delimiters restored on resume, the three close-marker refusals, and the early check that a guarded template holds a close marker after {target_content}; failing-first tests as listed; no other deliverable. Requirements: @.dev/issues/1765/sub-issues/01-guard-hidden-instructions.md ; design detail: part A.2 rows D1 and part B section D1 of @.dev/issues/1765/design-spec.md ; files: src/superclaude/cli/swarm/commands.py, preflight.py, models.py, schema.py and tests/swarm

## Reference 1, in full: .dev/issues/1765/sub-issues/01-guard-hidden-instructions.md

# Swarm run: stop the reviewed text from ending its own data block (guard against hidden instructions)

Parent: issue 1765 (swarm command line faults). Finding: C-0385. Size: at most 2 hours (a ceiling from the parent's effort table, not measured). Grade: high, security.

## In plain words

Background: `superclaude swarm run` pastes the text under review (the target) into each model's prompt between two marker lines, `<<<TARGET>>>` and `<<<END TARGET>>>`. The models are told that everything between the markers is data. Today the target is pasted unchanged, so a target that itself contains the line `<<<END TARGET>>>` followed by an instruction can end the data block early and give the models orders. A helper that breaks such markers exists, but the run never calls it.

What each answer does: No answer needed. This is a work item.

Risks: the fix stops exact markers only; a lookalike with other spacing can still mislead a model, and the system sentence stays the second defence. A custom prompt template that ends its block with other text than the declared marker is now refused before any model is called.

## What it delivers

The target text handed to a model holds no exact close marker (the text that ends the data block). This holds for normal, background and resumed runs.

1. One new function in `src/superclaude/cli/swarm/preflight.py`, `neutralize_target_markers(text, delimiters)`, called once inside `_assemble_inline_prompt` (`src/superclaude/cli/swarm/commands.py:1073`). It breaks the default close marker and the job's own close marker by inserting an invisible character. Open markers are left alone.
2. The existing helper `_neutralize_bypass` (`preflight.py:1311`) gets a rule that also covers short and repeating markers such as `>>` inside `>>>`. Its name and arguments stay.
3. The job's markers are saved in the job record (`manifest.json`) in a new optional field, `accepted_delimiters`, so that a resumed job keeps its protection. An old record resumes with the default markers.
4. A close marker with fewer than 2 characters, with the invisible character, or with a line break is refused, on a new run and on resume.
5. A new early check: when the guard is on and the prompt template holds `{target_content}`, the template must contain the default or the declared close marker after it. Otherwise the run is refused, because the guard would protect nothing.

Full design, with the exact rule and line numbers: `.dev/issues/1765/design-spec.md`, part A.2 rows D1 and part B section D1.

## Acceptance checks

- A target with the line `<<<END TARGET>>>` followed by an instruction adds no exact close marker to the prompt, for every bundled lens (parent criterion REQ-1765004).
- A target without any marker gives a prompt that is byte for byte the same as today.
- An open marker in the target is unchanged. The target checksum is unchanged.
- Fresh and resumed prompts for the same job are identical. An old job record without the new field still resumes.
- The three kinds of bad close marker are refused on a new run and on resume; a resume refused for this reason leaves the earlier completion file (`done.json`) in place.
- A new job with the guard on and a template without a close marker after `{target_content}` is refused before any model is called.

## Failing-first tests

Each is written first and must fail for the stated reason before the change. Tests live in `tests/swarm/`. No test calls a model.

| Test file | What it asserts |
|---|---|
| `test_prompt_injection_neutralization.py` | For each bundled lens, built from `_build_spec_from_lens`: the prompt with the hostile target, compared with the prompt for a harmless target, holds no exact close marker in the target text. |
| `test_prompt_injection_neutralization.py` | No exact marker is left for `>>` in `>>>`, `====` in `=======`, `abcab` in `abcabcab`; a clean target and literal braces are unchanged; a custom close marker is neutralised too. |
| `test_injection_guard_all_paths.py` | `swarm run --transport stub` with the hostile target on the job-file, stdin and custom-prompt paths: the prompt handed to a patched `dispatch_wave1` is neutralised. |
| `test_resume_context.py` | A resume sends the same neutralised prompt, also for custom markers; an old record still resumes; a bad restored marker stops the resume before `done.json` is removed. |
| `test_preflight.py` | The new early check refuses a guarded job whose template has no close marker after the placeholder; the same job with the guard off is not checked. |
| `test_manifest.py` | The new field survives saving and loading; the pinned field list at line 66 gains it. |

Stated limits, each shown by a test or a sentence in the pull request: a marker formed by custom template text joined with the start or end of the target; a job with the guard off; an old record with custom markers; a model may still read a broken marker as a marker.

## Gate

`uv run pytest tests/swarm` and `make lint` pass before the single commit.

## Document lines to correct

None.

## What it needs first

Nothing. It is the first deliverable.

## Parallel work

It may run beside deliverable 06 (small faults) only. It shares `commands.py`, `preflight.py`, `models.py` and `test_manifest.py` with 02 to 05.

## Reference 2, excerpts: .dev/issues/1765/design-spec.md

### Excerpt: part A.2, header and rows D1 (file lines 44 to 52)

### A.2 New and changed interfaces, by deliverable

| Deliverable | Interface | Kind | Contract |
|---|---|---|---|
| D1 | `_neutralize_bypass(target: str, close_delim: str) -> str` (`preflight.py:1311`) | changed body, same signature | For `close_delim` of at least 2 characters: `k = min(3, len(m) - 1)`; insert the zero-width space at every position, overlapping ones included, where the text before ends with `m[:k]` and the text after starts with `m[k:]`. Output for the default marker is identical to today's. Its only production caller today is `wrap_target_with_delimiters` (`preflight.py:1339`), which the run path does not use. |
| D1 | `neutralize_target_markers(text: str, delimiters: Delimiters) -> str` in `preflight.py` | new, public | Applies `_neutralize_bypass` for the default close marker and for `delimiters.close`. Pure function, no input or output. |
| D1 | `Manifest.accepted_delimiters: Optional[Delimiters] = None` (`models.py`) | new optional field | Filled by `run_preflight`, restored by `resume_mode`. `None` means an old record: default markers. |
| D1 | Close-marker refusals in `_DELIMITERS_SCHEMA` (`schema.py`) and at the restore point in resume | new validation | Refuse fewer than 2 characters, a zero-width space, a line break. |
| D1 | Early check "template holds a close marker after `{target_content}`" in the first checks | new rule with its own name | Only when `target.injection_guard.enabled` is true and the user template holds `{target_content}`. |

### Excerpt: part B section 2, rules that hold for every deliverable (file lines 109 to 118)

## 2. Rules that hold for every deliverable

- **R1. Failing first.** Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. The pull request shows that output and the passing output.
- **R2. No paid call.** Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. No test starts a real swarm run against a proxy.
- **R3. Gate.** `uv run pytest tests/swarm` and `make lint` pass before the single commit. `uv run pytest tests/cli/reflect` also runs when `reduce.py`, `normalize.py`, `merge.py` or the transport factory changed. `make sync-dev` and `make verify-sync` run only when a skill file changed; stage only the `src/` side.
- **R4. Existing tests.** A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. No other test is loosened. Each deliverable lists the ones found under "Tests that pin the old behaviour".
- **R5. Old job records.** A manifest that lacks a new field still resumes. New fields are optional and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites the manifest.
- **R6. Documents.** This is decided. The coordinator answered Yes on 2026-12-25 (Orca message msg_e3cdd03de8f6): "Each pull request corrects exactly the docs/swarm lines its code change makes wrong, listed in the sub-issue text, and nothing else under docs/swarm." Each deliverable has a "Document lines" entry. The implementer checks each line before editing, because the lists come from reading.
- **R7. Files.** No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded.
- **R8. Moves first.** Where a deliverable starts with a pure move (the branch move in D2, the single build of the resumed job in D3, `_finish_run` in D4), run `uv run pytest tests/swarm` after the move and before the behaviour change. Both land in the one commit.

### Excerpt: part B section D1 (file lines 122 to 173)

### D1. Guard the target against hidden instructions (C-0385)

<!-- Source: Base (variant-A), modified by P-07, P-10, P-11, P-12, P-13, P-14, P-15 -->

**Delivers.** The target text handed to a model holds no exact close marker. This holds for fresh, background and resumed runs. The limits of this promise are listed in section 6 under "Stated limits".

**Design decision.**

1. Add `neutralize_target_markers(text, delimiters)` to `preflight.py`. It calls the existing `_neutralize_bypass` (`preflight.py:1311`) for two close markers: the default one and the job's own `target.delimiters.close`. Open markers are left unchanged, because only a close marker can end the data block.
2. Call it once, in `_assemble_inline_prompt` (`commands.py:1073`), on the target text before the `replace`. Fresh runs (`commands.py:1991`) and resume (`commands.py:2781`) both go through that function, and a background child is a fresh run.
3. Do not call `wrap_target_with_delimiters`: every lens template already holds the marker pair, so it would add a second one.
4. Save the job's markers in the manifest as `accepted_delimiters: Optional[Delimiters] = None`, and let `resume_mode` (`preflight.py:1914`) restore them. Without this, a resumed job with custom markers would lose their protection, because `resume_mode` rebuilds the target with default markers. An old manifest resumes with the default markers.
5. Change the rule inside `_neutralize_bypass` to cover short and repeating markers. Today the short-marker branch (`preflight.py:1331-1333`) puts the zero-width space (an invisible character) in front of a marker of three characters or fewer, so the marker is still there in full. The new rule: for a close marker `m` of at least 2 characters, let `k = min(3, len(m) - 1)`. Insert the zero-width space at every position, overlapping ones included, where the text before ends with `m[:k]` and the text after starts with `m[k:]`. Use `re.sub` with a lookbehind and a lookahead. `_neutralize_bypass` keeps its name and arguments, because `tests/swarm/test_prompt_injection_neutralization.py:494` replaces it by name. For the default marker the output is identical to today's.
6. Refuse three kinds of close marker: one with fewer than 2 characters (the empty string included), one that contains the zero-width space, and one that contains a line break. Put the refusals in the job schema (`schema.py:250`). Apply the same test where resume restores `accepted_delimiters`, before the earlier marker file is removed.
7. The guard runs even when `target.injection_guard.enabled` is false. That switch is about the required sentence in the system prompt; the markers are in the template either way.
8. Add one early check to the first checks, with its own rule name. On a fresh run with `target.injection_guard.enabled` true and a user template that holds `{target_content}`, the text after the placeholder must contain the default close marker or the job's declared close marker. Otherwise the run is refused, because the guard would protect nothing. The check is not made when the guard is off.

**Why.** One call in the shared function is the smallest change that covers every path. The default close marker is always included because the lens templates contain it as fixed text and no code reads the job's own markers today.

**Acceptance checks.**

- A target with the line `<<<END TARGET>>>` followed by an instruction adds no exact close marker to the prompt, for every bundled lens.
- A target without any marker gives a prompt that is byte for byte the same as today.
- An open marker in the target is left unchanged.
- The target checksum does not change: it is still taken before the neutraliser runs.
- Fresh and resumed prompts for the same job are identical.
- A close marker with fewer than 2 characters, with the zero-width space or with a line break is refused on a fresh run and on resume. A resume refused for this reason leaves the earlier marker file in place.
- A fresh job with the guard on and a user template without a close marker after `{target_content}` is refused in the first checks.

**Failing-first tests.** Build the guard tests from `_build_spec_from_lens`. Fixtures that use the template `Review: {{target}}` never receive the target, so they prove nothing here.

| Test file | Asserts |
|---|---|
| `test_prompt_injection_neutralization.py` | For each bundled lens, the prompt from `_assemble_inline_prompt` with the hostile target is compared with the prompt for a harmless target. The inserted target text holds no exact close marker. Do not count markers against a fixed number, because the system sentence also names both markers. |
| `test_prompt_injection_neutralization.py` | The marker rule leaves no exact marker for `>>` in `>>>`, `====` in `=======` and `abcab` in `abcabcab`. A clean target is unchanged. Literal braces are unchanged. A job with a custom close marker has that marker neutralised too. |
| `test_prompt_injection_neutralization.py` | Both joins, shown as stated limits: a marker formed by custom template text joined with the start of the target, and one formed with the end of the target. |
| `test_injection_guard_all_paths.py` | `swarm run --transport stub` with the hostile target, on the fresh spec-file, stdin and custom-prompt paths: the `prompt` handed to a patched `dispatch_wave1` holds no exact close marker in the target text. |
| `test_resume_context.py` | A resume with a patched transport factory sends the same neutralised prompt, including for custom markers. A manifest without `accepted_delimiters` still resumes, with only the default marker guarded. A restored close marker that fails the refusals of item 6 stops the resume before the earlier marker file is removed. |
| `test_preflight.py` | The early check of item 8: a job with the guard on and a template without a close marker after the placeholder is refused under its own rule name. The same job with the guard off is not checked (a stated limit). |
| `test_manifest.py` | The new field survives a round trip; the pinned field list (`EXPECTED_TOP_LEVEL_FIELDS`) gains it. |

The plan names no test file for the schema refusals of item 6 on a fresh run; the implementer chooses one. The first file's existing tests build their prompt with `wrap_target_with_delimiters`, which production never calls. That is why they pass today although the guard is missing.

**Tests that pin the old behaviour.** `test_manifest.py:66` lists every field of the job record; add the new one.

**Document lines.** None.

**Needs first.** Nothing.

**Parallel.** With D6 only. It shares `commands.py`, `preflight.py`, `models.py` and `test_manifest.py` with D3, and `commands.py` with D2, D4 and D5.

**Upper size.** 2 h. This is a ceiling from the issue's effort table, not measured.

### Excerpt: stated limits, rows D1 (file lines 510 to 519)

### Stated limits

These limits are accepted on purpose. Each is shown by a test or by a sentence in the pull request of its deliverable.

| Limit | Where |
|---|---|
| A close marker formed by custom template text joined with the start or the end of the target is not stopped. | D1 |
| A job with the guard off and a template without markers is not checked by the early check. | D1 |
| An old record without saved markers resumes with only the default close marker guarded. | D1 |
| A model may still read a broken marker as a marker. | D1 |

## Revision 1

- Replaces package: TASK-WF-subIssue1810OfIs-20261225-062023 (archived under .dev/tasks/archive/TASK-WF-subIssue1810OfIs-20261225-062023/)
- Review report: .dev/reflect/pre-TASK-WF-subIssue1810OfIs-20261225062630/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-subIssue1810OfIs-20261225-065457 (archived under .dev/tasks/archive/TASK-WF-subIssue1810OfIs-20261225-065457/)
- Review report: .dev/reflect/rereview-TASK-WF-subIssue1810OfIs-20261225-065457/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
