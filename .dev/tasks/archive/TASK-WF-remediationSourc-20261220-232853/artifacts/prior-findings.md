```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.89
citations_total: 21
citations_revalidated: 21
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report (pre-execution): TASK-WF-remediationSourc-20261220-223455

## In plain words

Background: This reviews the written plan (five tasks) that is meant to stop `superclaude sweep run` from deleting git-tracked report files, before any code is written. Two reviewers on different model classes, a blind calibrator and an adversarial merge all read it.
What each answer does: No answer needed from a person yet. The workflow's repair step fixes the two blocking findings and the medium ones on a copy of the plan, then a final review decides.
Risks: If the plan were run as written, the final lint and full sweep test run would never happen, and the real-git test would stop with exit 2 before it reaches the deletion code, so it would not prove the fix.

## Verdict

FAIL (status `partial`): two Blocking findings remain (B-01, B-02). Merge method: adversarial (convergence 1.0, base variant opus:qa). Source: `.dev/reflect/pre-remediationSourc-20261220223715/adversarial/merged-output.md`.

## Coverage (UC-1)

Parsed requirements REQ-1278001 and REQ-1278002 are both matched (coverage_pct 1.0). The spec labels sparsely (2 parsed, 11 inferred), so `coverage_pct_union` is 0.8462 and the Tier 1 stop was forbidden. Unmatched inferred rows: INF-008 (covered in substance by Task 1) and INF-011 (the final gate, finding B-01).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-008 | A failed or incomplete git check never permits a deletion: it returns one stderr line and deletes nothing. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/source.md:25 | none by containment (0.5385); covered in substance by Task 1 |
| INF-011 | No new lint or type errors introduced; `make lint` and the sweep tests (`uv run pytest tests/sweep -v`) pass. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/source.md:28 | none by containment (0.5385); real gap, see B-01 |

## Findings

### B-01 (Blocking, Missing): no task runs the spec's final gate

- Citations: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/source.md:28 ("`make lint` and the sweep tests (`uv run pytest tests/sweep -v`) pass"); .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md:92 (the last criterion).
- Fix: add a final task depending on Tasks 1-5 whose criteria are `make lint` passes and `uv run pytest tests/sweep -v` passes, and point Task 3's whole-folder criterion at it.

### B-02 (Blocking, Missing): Task 4 never binds a Run

- Citations: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md:74; tests/sweep/test_cli_contract.py:184-188 (`_run` adds only `--root`); tests/sweep/test_cli_contract.py:394-409 (`test_binding_1` expects exit 2); src/superclaude/cli/sweep/commands.py:669-671 (exit 2).
- Fix: Task 4 must bind a Run as `_bind` does (tests/sweep/test_cli_contract.py:172-174) or pass `--run <id>`, use `--root` of its own fresh checkout, and assert exit 0 before checking files and `git status`.

### Medium findings (one repair pass)

- M-01: Tasks 2 and 4 require a failing run "against the code from before Task 1" (tasklist lines 49 and 79) but name no step that produces it; add "write the test before Task 1 changes commands.py, record the failing run, then apply Task 1".
- M-02: Task 4 points at the `env` fixture (tests/sweep/test_cli_contract.py:82) which fakes git, on a folder that is not a real repository (tests/sweep/conftest.py:357-364); say to build the Orca fake, clock patch and `sweep_home` directly, `git init` a fresh folder, copy `_isolated_git` (tests/sweep/test_git_config_hole.py:28-46) and add a git `skipif`.
- M-03: Task 4's status criterion (tasklist line 77) does not say whether the repo `.gitignore` (.gitignore:263 ignores `.dev/sweeps/`) is copied, so the allowed untracked entries are undefined; name one setup.
- M-04: an inherited `GIT_INDEX_FILE` makes `git ls-files -z` exit 0 with nothing printed, so every tracked report would look untracked (src/superclaude/cli/sweep/probes.py:426, :433-444); either skip the read and delete nothing when `GIT_DIR`, `GIT_WORK_TREE` or `GIT_INDEX_FILE` is set, with one Task 2 test, or state the exposure as an accepted risk. No production path that sets such a variable for `sweep run` was shown, so the grade stays Medium; a reachable path makes it Blocking (Safety).

### Notes

N-01 timeout comment has no criterion (and must not contain the number 3600, because tests/sweep/test_cli_contract.py:2205-2208 counts it); N-02 file-scope and four-reports constraints have no check; N-03 the `_trim_history` docstring (src/superclaude/cli/sweep/commands.py:479-489) will drift; N-04 "read once" has no check; N-05 the 10-second read sits outside the sweep's time budget.

Corrections carried: the Tier 1 card's test_classify.py citation does not support B-01 (tests/sweep/test_classify.py:2445-2455 never scans commands.py); and "lines already collected is always empty" is wrong (src/superclaude/cli/sweep/commands.py:525-534).

## Recommendations

### Recommendation R-001: Add a final gate task

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md
- **Change:** add a last task with `make lint` and `uv run pytest tests/sweep -v` as criteria, plus the file-scope and four-reports checks (N-02).
- **Verifier:** the plan gate (`remediate.py gate`) and a re-read of the tasklist's last task.
- **Linked deviation(s):** none (plan findings B-01, N-02)
- **Priority:** P0

### Recommendation R-002: Make Task 4's recipe runnable

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md
- **Change:** rewrite Task 4's setup sentence to bind a Run, avoid `env` and `patch_git`, `git init` its own checkout, copy `_isolated_git`, add the `skipif`, name one `.gitignore` setup and require exit 0 first (B-02, M-02, M-03).
- **Verifier:** the final review of the repaired plan; later, `uv run pytest tests/sweep/test_trim_tracked_real_git.py -v`.
- **Linked deviation(s):** none (plan findings B-02, M-02, M-03)
- **Priority:** P0

### Recommendation R-003: Fix the Medium and Note wording in one pass

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md
- **Change:** apply M-01, M-04 and N-01, N-03, N-04, N-05 as listed above.
- **Verifier:** the final review after the Medium pass.
- **Linked deviation(s):** none
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 21` = 0.05

[INFERRED] M-04's "no production path was shown that sets an absolute foreign `GIT_DIR` or `GIT_INDEX_FILE`" is an absence claim from the reviewers, not a proof.

## Findings block

(Appended by the parent after the evidence validation. It restates the findings above in the machine-readable form that `remediate.py medium-ids` and the re-review read; every citation points at a span the validator already checked or at plan text confirmed by Grep on 2026-12-20.)

```findings-v2
{"id":"B-01","severity":"CRITICAL","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"No task runs make lint or uv run pytest tests/sweep -v, which the spec names as acceptance.","refs":["INF-011"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/source.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":92,"line_end":92,"quote":"No other documentation file is changed"}]}
{"id":"B-02","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4 never binds a Run, so sweep run exits 2 before publish and trim; its criteria cannot pass.","refs":["REQ-1278001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":74,"line_end":74,"quote":"drive `superclaude sweep run --root"},{"role":"spec","path":"tests/sweep/test_cli_contract.py","line_start":184,"line_end":188}]}
{"id":"M-01","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Tasks 2 and 4 require a failing run against the code from before Task 1 but name no step that produces it.","refs":["REQ-1278002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":49,"line_end":49,"quote":"that test fails against the code from before Task 1 (the file is deleted there)"}]}
{"id":"M-02","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 asks for real git but points at the env fixture, which fakes git, on a folder that is not a real repository.","refs":["REQ-1278001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":74,"line_end":74,"quote":"Reuse the isolated git environment of tests/sweep/test_git_config_hole.py"}]}
{"id":"M-03","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4's status criterion does not say whether the repo .gitignore is copied, so the allowed untracked entries are undefined.","refs":["REQ-1278001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":77,"line_end":77,"quote":"shows no deleted entry and only untracked entries for the new report files"}]}
{"id":"M-04","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"An inherited GIT_INDEX_FILE makes git ls-files exit 0 with nothing printed, so every tracked report would look untracked and be deleted.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":29,"line_end":29,"quote":"When `probes._git` raises `probes.GitCallFailed`, stop deleting"}]}
{"id":"N-01","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The timeout comment step in Task 1 has no acceptance criterion, and the comment must not contain 3600.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":29,"line_end":29,"quote":"Mark the 10-second timeout"}]}
{"id":"N-02","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The file-scope and four-reports constraints have no check.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":19,"line_end":21}]}
{"id":"N-03","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The _trim_history docstring would no longer describe the code.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":29,"line_end":29}]}
{"id":"N-04","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan says the tracked list is read once but no criterion checks the number of reads.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":29,"line_end":29}]}
{"id":"N-05","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The 10-second read sits outside the sweep's 90 s time budget; a killed read deletes nothing.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223455/TASK-WF-remediationSourc-20261220-223455.md","line_start":29,"line_end":29}]}
```
