# Reflect report (pre-execution): issue 879 follow-ups plan

```yaml
contract_version: 1.9.0
status: partial                      # forced by 2 Blocking findings; see Review process for the merge
mode: pre
tier_reached: 2
confidence_calibrated: 0.30          # Tier 1 card, protocol score (no claim-class header on the card); 0.67 on content reading
citations_total: 34                  # 19 file:line citations plus 15 checkable claims, as counted by the validator (inferred rows not included)
citations_revalidated: 31            # 29 verified, 2 corrected
citations_dropped: 3                 # see Inferred-claim audit
citations_inferred: 32               # all 32 verbatim in source.md
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Spec: `.dev/tasks/to-do/TASK-WF-followupsSource-20261129-030824/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-followupsSource-20261129-030824/TASK-WF-followupsSource-20261129-030824.md`
Output folder: `.dev/reflect/pre-TASK-WF-followupsSource-20261129-030824-20261129031342/`

## Verdict

**FAIL (advisory): the plan has 2 Blocking findings.** The design is sound: the guard, the red-first order, the `_check_launch` change and the launcher block all hold up on a read of the code. The two problems are in what the replacement quietly removes and in one replay command. If implemented as written, Tasks 2 to 4 would turn the model-data network refresh back on at the launching test sites without any test going red, and Task 6's replay would print the wrong text on a workspace that has the tier defaults file. Four Medium findings and six Notes are recorded; none blocks. All three reviewers returned FAIL; the merge (one round, three advocates) put the Blocking count at two clusters (convergence 0.70). Reviewers, calibrator and the plan author share one model family (`t2_effective_diversity: none`).

## Coverage

Spec requirement ids: none (0 parsed). 32 inferred rows (Pass 2), quote-checked against the spec by script. Deterministic containment match: 28 of 32 (`coverage_pct_union` 0.8750; `S_dev_density` 0.1250; `coverage_degraded: parsed-sparse` forced Tier 2). Read by meaning, the 4 unmatched rows are 3 matcher artifacts (INF-008, INF-012, INF-013) and one by design (INF-032, `Refs #879`, a pull request body matter). `coverage_pct` (parsed only) is null. Matrix: `artifacts/coverage-matrix.md`.

## Inferred requirements (Pass 2)

32 rows, `INF-001` to `INF-032`, each with its verbatim quote and `source.md:N` citation, in `artifacts/coverage-matrix.md`.

## Findings

| ID | Grade | Finding | Fix |
|---|---|---|---|
| K1 | **Blocking** (Decision: the named decision "the helper stays PATH-only" and the "passes in full" acceptance checks of Tasks 2 to 4 rest on a premise that is false) | The two autouse fixtures set `CCSESSION_MODELS_REFRESH=0`, a private `XDG_CACHE_HOME`, `AIDEV_AI_DEFAULTS_PATH` and (tag file) `CCSESSION_MANAGED_SETTINGS_DIR` on `os.environ` (`tests/unit/test_ccsession_tag.py:47`, `tests/unit/test_ccsession_tiers.py:113`). The 34 sites receive `CCSESSION_MODELS_REFRESH` and `XDG_CACHE_HOME` only through the whole-environment copy (the validator found none that sets them itself); several sites already set `AIDEV_AI_DEFAULTS_PATH` or `CCSESSION_MANAGED_SETTINGS_DIR` by name (all six tier sites; the two tag retention sites), others do not. With a PATH-only helper the unset ones vanish: the launcher then refreshes model data over the network (`src/superclaude/skills/ccsession-tag/ccsession:2367`, the call ends in `\|\| true`, so no test goes red and the widening rule never fires), reads the host defaults file, and the shim fixture writes its log to the real `~/.cache` (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:90`). The precedent of pull request 934 passes the first two by name (`tests/unit/test_ccsession_tiers.py:1978`). | In Tasks 2 to 4 state that the launching sites carry the fixtures' test-owned values by name (`CCSESSION_MODELS_REFRESH=0` at every site that reaches the launcher, `AIDEV_AI_DEFAULTS_PATH` at the tag launching sites that do not already set it, `XDG_CACHE_HOME` or `GW_PROXY_LOGFILE` at the shim starts), and add an acceptance check that no launched site runs the model-data refresh. |
| K7 | **Blocking** (Missing: Task 6's third acceptance bullet cannot be satisfied on this host as written) | The replay `env -i PATH HOME CCSESSION_MODELS_REFRESH=0 ccsession --profile nope` sets no `AIDEV_AI_DEFAULTS_PATH`. This host has `/etc/aidev02/aienv.d/defaults.sh` (`src/superclaude/skills/ccsession-tag/models.py:109`), so tier mode is on and the launcher prints `--profile is not used in this workspace` (`src/superclaude/skills/ccsession-tag/ccsession:1107`) and never reaches `apply_profile`. The replays of pull request 934 passed the variable on every line. Raised in the debate and by the calibrator, not by a reviewer card; checked by reading, not run. | Add `AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh` to the replay command in Task 6. |
| K2 | Medium | The widening rule (plan line 23) allows adding "that variable, at that site, by name"; for a name containing TOKEN, KEY, SECRET or PASSWORD that means forwarding a real value (`tests/unit/test_ccsession_tiers.py:4103` sets `ANTHROPIC_AUTH_TOKEN`, the shim redacts values found in its own environment). | Executor rule: never widen such a name from `os.environ`; pass the test's own value (`start(ANTHROPIC_AUTH_TOKEN=credential)`). |
| K5 | Medium | Task 7 compares pass counts per file but runs one combined command that prints one aggregate. The aggregate is derivable (expected 728 = 722 + 6; per-file counts 495 and 227 from the baseline's dots). | Executor: run the two files as two commands and save each summary line. |
| R3-F4 | Medium | Shared helpers (`_addon_launch`, `_launch_env`) are fed by `monkeypatch.setenv` in some tests and by `delenv` in sibling tests, so the by-name form `os.environ["NAME"]` raises `KeyError` there; widen at the caller through `extra`. | Executor note; reds catch it. |
| R3-F7 | Medium | The plan carries no "Refs #879, never Fixes" and no instruction to record the follow-up 2 decisions in the pull request body (`source.md:3`, `source.md:77`). | Pull request body (`/sc:pr-submit` step). |
| N-1 to N-6 | Note | Plan line numbers called post-edit numbers are pre-edit ones; replay file named `t6-replays.txt` (spec `t-replays.txt`); the credential-count command skips `GIT_CONFIG_KEY_*` and `STARSHIP_SESSION_KEY` by the owner's standing rule; extra dead `pop` lines at tag 230 and tiers 504-510 and 568-574; the guard matches only the four forms the spec lists; the `--help` launch at tag 177 passes no `env=` (out of scope). | None. |

`finding_counts: {blocking: 2, label_high: 0, medium: 4, note: 6}`

What held up, by file reads (and a run of the guard logic on the unmodified files by the orchestrator, 28 and 6 hits at the plan's lines; no artifact holds that run, so the validator did not count it): the launcher branch at `ccsession:1393`, the helper contract (`models.py:850`, exit 0 or 3), `set -e` safety of the new capture (`ccsession:156`), the `_check_launch` wrapper reuse and its three callers, the four failure rows and the control row (traced on the old and new launcher), the `-k` selectors, the six added tests, the CHANGELOG form, and the red-first order.

## Review process

Tier 2 (forced by `coverage_degraded: parsed-sparse`; also rule 4 and rule 6). Three read-only `reflect-reviewer` agents (analyzer on the sonnet slot, qa on the haiku slot, refactorer on the opus slot); every alias is a gateway Claude model, so `t2_vendor_diversity: single`. Blind calibration of the Tier 1 card by the opus-slot calibrator. Adversarial merge through `sc-adversarial-protocol`: 3 advocates, one round (quick depth), `merge_method: adversarial`; three advocates returned late as notifications, not inline, and the orchestrator recorded `fallback_mode: false`. Nothing was run by any reviewer; every red or green claim is by reading. Real runs by the orchestrator: the baseline of both whole test files (722 passed) and the guard logic on the unmodified files.

## Grounding Gaps

None written.

## Inferred-claim audit

- `citations_inferred: 32` (all Pass 2 rows, quote-checked by script and again by the validator; none dropped). Fraction 32 / 66 is high by design: the spec has no requirement IDs, which is what `coverage_degraded: parsed-sparse` records.
- Validator drops (3, all corrected in this report): the sentence that no site sets the isolation variables itself (true only for `CCSESSION_MODELS_REFRESH` and `XDG_CACHE_HOME`); the figure "about 22 to 24 launching sites" (no artifact counts it); the claim that the stub rows were "traced on the old and new launcher" and the guard run were backed by output (they were done by reading and by an unsaved run). Two corrections: `test_ccsession_tiers.py:1978` is `1978-1979`; the shim redacts values from its own environment and also request-header values.

## Recommendations

### Recommendation R-001: Carry the fixtures' test-owned isolation values by name
- **File:** the plan, Tasks 2, 3 and 4 and the widening rule line
- **Verifier:** an acceptance check that no launched site runs the model-data refresh
- **Linked deviation(s):** K1
- **Priority:** P0

### Recommendation R-002: Pass the defaults-file override in the Task 6 replay
- **File:** the plan, Task 6 acceptance bullet 3
- **Verifier:** the replay prints `ccsession: unknown profile 'nope'` and exits 2
- **Linked deviation(s):** K7
- **Priority:** P0
