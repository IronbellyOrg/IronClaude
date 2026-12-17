# Tier 1 reflection card (UC-1): TASK-WF-ownerDecisionC-20261130-204000

Produced by the `requirements-analyst` agent (independent of the plan's author) and persisted by the orchestrator on receipt, 2026-11-30T20:52Z. All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-942`. Spec: `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md`. The analyst computed the ratios with a read-only stdlib script and wrote nothing to disk.

## 1. Pass 1 (ID_REGEX)

`\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b` over `source.md`, fenced code skipped, returns no IDs. `parsed_count = 0`.

## 2 and 3. Pass 2 rows, containment match and judgement

Every quote was checked as a verbatim substring of `source.md` at the cited line. Fixed stopword list, tokens `[a-z0-9_]+`, case-folded.

| Row | Quote (shortened to its key words) | Cite | Best task, ratio, method | Really covered? |
|---|---|---|---|---|
| INF-001 | "The owner chose to turn Claude Code's prompt suggestions OFF for worker sessions (option C): a worker-only settings file written by this repository's claim and start steps…" | source.md:4 | T2 0.550, none | yes. The Goal line (plan:15) and Tasks 1 and 2 deliver it. |
| INF-002 | "Write `.claude/settings.local.json` into a worker worktree with `promptSuggestionEnabled` set to `false` and an `env` entry…" | source.md:7 | T1 1.000, containment | yes. Task 1. |
| INF-003 | "Merge into an existing file; never overwrite other keys; keep the file valid JSON; write it with a temp file and an atomic rename." | source.md:7 | T5 0.769, containment | yes, but the real owner is Task 1 (merge and `atomic_write_text`). Task 5 only tests it. |
| INF-004 | "The file must stay untracked (`.claude/` is gitignored except `.claude/settings.json`; check `.gitignore` and never stage it)." | source.md:7 | T3 0.667, containment (T6 ties, T3 wins on order) | yes. Task 1 refuses a tracked file, Task 6 adds the `check-ignore` test, and Task 3 forbids staging `.claude/`. |
| INF-005 | "Where: the worktree step of `src/…/orca_worktree.py` (…), so it covers both the claim launch and the coordinator start path…" | source.md:8 | T7 0.720, containment | yes, but the mechanical match is the wrong task. Tasks 1 and 2 (`finish()`) are the real cover. |
| INF-006 | "Also decide whether `/home/coder/.claude/WORKER-CONTRACT.md` needs one line saying a coordinator…must prepare it the same way…" | source.md:8 | T7 0.591, none | yes. Task 4 adds the bullet, and the decision not to require coordinator preparation is recorded at plan:26. The mechanical miss is a near-threshold miss. |
| INF-007 | "Do NOT edit `~/.claude/settings.json` (…) and do NOT edit the `ccsession-orca` wrapper (…)." | source.md:9 | T2 0.467, none | partly. It is in Constraints (plan:20) and Task 2's acceptance line (plan:70). Task 2 cannot check `~/.claude` with `git diff` (defect D5). |
| INF-008 | "Keep the contract rule "send nothing when unsure" for person sessions; this change does not remove it." | source.md:10 | T7 0.600, containment (exactly at the floor) | yes. The real cover is Constraints (plan:22) and Task 4's acceptance (plan:96), not Task 7. The mechanical match is incidental. |
| INF-009 | "Tests: unit tests for the writer (new file, merge, …file stays untracked); a test on the worktree step that the file exists before the agent starts." | source.md:11 | T5 0.621, containment | yes. Tasks 5 and 6. |
| INF-010 | "Live check to put in the plan: start a fresh disposable session in a prepared worktree and read its screen with `orca terminal read…`…" | source.md:11 | T7 0.923, containment | yes. Task 7. |
| INF-011 | "Also a session after a multi-step turn should show no suggestion text." | source.md:11 | T7 1.000, containment | yes. Task 7. |
| INF-012 | "Name the overlap in the plan and state the order: this change goes after 949's pull request, or in a separate function that does not touch the same lines." | source.md:21 | T1 0.467, none | yes. Constraints (plan:23) and Task 1's start condition (plan:34). The 949 line ranges are UNVERIFIED in the plan itself. |
| INF-013 | "Workers already running (468, 942, 949, 950) keep suggestions until restarted; say so in the plan." | source.md:22 | T7 0.846, containment | yes. Constraints (plan:24) and Task 7's acceptance (plan:155). |
| INF-014 | "No commit, push or pull request. Stop at the plan approval step." | source.md:24 | T1 0.250, none | partly. It is a Constraints-only line (plan:19) and no task enforces it. |
| INF-015 | "our sessions show them anyway, so do not rely on the default." | source.md:17 | T7 0.167, none | yes. Task 1 writes explicit values, and Constraints (plan:25) lists the default as NOT verified. |

Full ratio vectors, T1 to T7, for the close or ambiguous rows: INF-004: 0.417, 0.417, 0.667, 0.25, 0.333, 0.667, 0.417. INF-006: 0.227, 0.318, 0.409, 0.5, 0.409, 0.318, 0.591. INF-008: 0.2, 0.2, 0.2, 0.5, 0.2, 0.1, 0.6.

## 4. Metrics

- `parsed_count = 0`, `inferred_count = 15`, `coverage_pct = null` (parsed_total is 0).
- Matched rows (mechanical): INF-002, 003, 004, 005, 008, 009, 010, 011, 013 = 9. `coverage_pct_union = 9/15 = 0.6000`.
- `unmapped_requirements_union = [INF-001, INF-006, INF-007, INF-012, INF-014, INF-015]` (6 rows).
- `S_dev_density = 6/15 = 0.4000` (unmapped-ratio part only; no missing-implementations term).
- `coverage_degraded: parsed-sparse` applies (inferred 15 > parsed 0).
- Advisory judgement column: only INF-007 and INF-014 are "partly"; the other 13 are "yes". Four of the six mechanical misses are real coverage that the 0.6 floor misses (text sits in Constraints or acceptance lines). Two of the nine mechanical hits (INF-005, INF-008) match the wrong task.

## 5. Tier 1 reflection card

### (i) best_practice_grade: 4 / 5

- Tasks stand alone: pass with caveats; Task 4 should depend on Task 2 because its bullet describes behaviour Task 2 creates (no `Depends on` line today). [INFERRED]
- No verification-only tasks: pass.
- No numbered or checkbox lines: pass (grep of `^\s*(\d+[.)]\s|- \[[ xX]\])` found nothing).
- Delivery files repo-relative: minor fail. Task 7 writes `./artifacts/t7-live-check-procedure.md` (plan:144), package-relative; the repo-relative path is `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/artifacts/t7-live-check-procedure.md`.
- Every source requirement covered: substantially; INF-007 and INF-014 rest on Constraints text and a few acceptance lines are weak (D5).
- Citations: most accurate (section 6).

### (ii) Gap registry

- G1, INF-014 (no commit, push or PR): only in Constraints (plan:19); no task acceptance line carries it. Grounded: `source.md:24`.
- G2, INF-007 (`~/.claude/settings.json` untouched): Task 2's acceptance (plan:70) uses `git diff --name-only`, which cannot see files outside the repository. Grounded: `plan:70`.
- G3, unverified claim written into the contract: Task 4's bullet says the input box "normally shows no grey suggestion", but Task 7 settles that and a person runs it later. Grounded: `plan:91` against `plan:25` and `plan:28`.
- G4, existing-file cases missing from Task 5: a non-UTF-8 file raises `UnicodeDecodeError`, a `ValueError`, not an `OSError`. Task 1 says "never raises" but names only `OSError` for the write (plan:43). `read_settings` catches `(OSError, ValueError)` (`orca_worktree.py:966`). [INFERRED]

### (iii) Risk register

- R1, overlap with issue 949: the "separate lines" claim depends on 949's edits (plan:23), which the plan could not read. The new tests are appended at the end of `tests/skills/test_issue_orca_worktree.py` (plan:106); if 949 also appends there, the merge conflicts at the end of that file. `finish()`, `WARNING_ORDER`, docstring lines 23-40, the `SKILL.md` Error handling row and the `claim.md` Wave 7 table are shared surfaces. [INFERRED]
- R2, tests outside the plan's run list import the script: `tests/skills/test_issue_l2_install.py:25,585`, `tests/hooks/test_launch_level_pre_push.py:31`, `tests/hooks/test_launch_level_guard_worker.py:347`. Task 6 runs only two test files (plan:134). Grounded for the imports; the regression itself is [INFERRED].
- R3, blast radius: `finish()` runs on every claim and every coordinator worktree step; a bug in the writer reaches both. Mitigation in the plan: the writer returns "refused" and never changes `status`.
- R4, an invalid settings file now causes two failures: the writer refuses (`W-WORKER-SETTINGS-FAILED`), then the launch preflight reads the same file with `read_settings` and fails at `orca_worktree.py:1047-1048` (`W-ENFORCEMENT-ABSENT`). The remedy text should say so. [INFERRED]
- R5, hand-off to the coordinator path: a worker started through `worker-start` never runs the preflight; the file is read only by Claude Code.
- R6, the contract bullet rides on an unverified fact (G3). If Task 7 finds the setting does not remove the text, the bullet is wrong in a normative file.
- R7, ordering: Task 4 edits the contract before Task 7 can show the behaviour; Tasks 3 and 4 each run `make sync-dev` and `make verify-sync` (repeated, harmless).
- R8, the plan can halt `/sc:implement`: Task 6's launch-order test needs `launch_scene`, a re-`respond` of `worktree-list` and `agent-launch` with an `effect`, then `run_wt` and `run_launch`; if response counters are not reset between `run_wt` and `run_launch` the wrong response is served. The read-only `.claude` test leaves a directory that `tmp_path` cleanup may fail to remove unless the test restores the mode. [INFERRED]

### (iv) Recommendations

- Task 1 (plan:40): add "catch `(OSError, ValueError)` around read and parse"; add a Task 5 case for a non-UTF-8 file (bytes unchanged, status unchanged, warning `W-WORKER-SETTINGS-FAILED`). Criterion: the new test passes and the function never raises.
- Task 1, "unchanged" test (plan:42): compare with `is False` and `== "false"`; Python's `0 == False` would otherwise count `0` as already set. Criterion: a test with `"promptSuggestionEnabled": 0` yields "written".
- Task 3 (plan:80): insert the new `claim.md` paragraph after the remedy table, or before the "Remedy lines of the worktree warning codes" sentence; `claim.md:109` ends with a colon that introduces the table at `claim.md:111`. Criterion: `claim.md:109` still ends directly above the table.
- Task 2 acceptance (plan:70): replace the "no file outside the repository" check with a before and after hash of `~/.claude/settings.json`, or drop that clause. Criterion: the line names a command that can fail.
- Task 4 (plan:91): add `Depends on: Task 2`; either reword the bullet to "is intended to" or move Task 4 after the Task 7 live-check results. Criterion: no sentence in the contract states observed behaviour before it has been observed.
- Task 6 (plan:134): extend the run command to `tests/skills/test_issue_l2_install.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_worker.py`. Criterion: they pass.
- Task 7 (plan:144): write the artifact path repo-relative. Criterion: the path starts with `.dev/tasks/`.
- Constraints (plan:19): repeat "no commit, push or PR" in Task 6's acceptance. Criterion: the line appears in a task, not only in Constraints.
- Task 5, read-only test (plan:115): require restoring `.claude` to mode 0o755 in a `finally`. Criterion: `tmp_path` cleanup raises nothing.

### (v) Claim status

Every row and bullet above is Grounded in a Read or command output, except those tagged [INFERRED].

## 6. Factual claim checks

| Claim | Result | Evidence |
|---|---|---|
| (a) `finish(` at 538 with call sites 652, 676, 737 only | CONFIRMED | `orca_worktree.py:538` def; calls at `:652` (in `reuse_record`), `:676` and `:737` (in `cmd_worktree`, def `:636`). The `finish` at `:1743` is a different nested function inside `cmd_launch`. |
| (b) `WARNING_ORDER` at 230 used by `Outcome.as_dict` via `.index` | CONFIRMED | `:230` list; `:279` `min(..., key=WARNING_ORDER.index)`, run only when `primary` is None and notes exist, so an unlisted code in `notes` raises `ValueError`. |
| (c) `enforcement_preflight` reads `<wt>/.claude/settings.local.json` through `read_settings` | CONFIRMED | `:1045-1049` loops over `("settings.json", "settings.local.json")` and calls `read_settings(path, required=False)`; defs at `:998` and `:957`. |
| (d) `test_issue_protocol.py:449` requires each code in SKILL.md Error handling and a Wave 7 row | CONFIRMED | `tests/skills/test_issue_protocol.py:449-460`; `SKILL.md:152` is `## Error handling`, so row `:161` sits inside the checked part. |
| (e) `.gitignore` ignores `.claude/settings.local.json` via `.claude/*`, `.claude/settings.json` allowed | CONFIRMED | `.gitignore:127`, `:128`; `git check-ignore -v` printed `.gitignore:127:.claude/*`. |
| (f) `WORKER-CONTRACT.md:316` begins "Worktree, then worker." | CONFIRMED | `src/superclaude/core/WORKER-CONTRACT.md:316`. |
| (g) `launch_scene`, `run_launch`, `launch_calls`, per-response `"effect"` | CONFIRMED | `tests/skills/test_issue_orca_worktree.py:1345`, `:1383`, `:1401`; `"effect"` documented `:33-39`, run `:62-63`; `tab_scene` uses it at `:905`. |
| (h) `atomic_write_text` at 183 does `os.chmod(tmp_name, 0o644)` then `os.replace` | CONFIRMED | `:183`, `:197`, `:198`. Side effect: an existing file with a stricter mode becomes 0644 after the replace. |
| (i) `first_symlink(root, target)` requires `target` below `root` | CONFIRMED | `:435`, `:443` (`target.relative_to(root)`); raises `ValueError` otherwise; existing callers pass a path below the root (`:480`, `:1717`). |

Further plan citations that held: 118 tests in `tests/skills/test_issue_orca_worktree.py`; `WORKER-CONTRACT.md:141` and `:321-324`; `test_worker_contract.py:3787` (`_bullet`) and the `new-child` check at `:930-932`; `orca_worktree.py:805` and `:1662` are the defs of `cmd_prompt` and `record_launch` (the plan calls them "callers"; `record_launch` has two `atomic_write_text` calls at `:1674` and `:1683`).

### Defects only visible at implementation

- D1, paragraph placement (Task 3): `claim.md:109` ends "…Remedy lines of the worktree warning codes (printed in the final output below):" and the table starts at `claim.md:111`. The plan says to add a paragraph "after the paragraph that describes the copy and the first-tab close" (plan:80); done literally it separates the colon from the table.
- D2, `_check_repo_setup_gated` risk in Task 4: none found. The regex at `test_worker_contract.py:903-908` does not match `` `.claude/settings.local.json` ``. The bullet is inside `_duties()` (`test_worker_contract.py:3617-3620`), so `_bullet` finds exactly one line.
- D3, fake git trap: none found. The suite uses real git with `GIT_CONFIG_*` isolation (`test_issue_orca_worktree.py:127-128`); the new `ls-files -- .claude/settings.local.json` is a separate invocation from `tracked_under` (`orca_worktree.py:425-432`), so the existing "git cannot say" test (`:760-775`) is unaffected.
- D4, existing tests the new code would break: none found. `test_fo18_exact_commands_and_no_forbidden_flag` (`:853-886`) asserts only the Orca calls; the `launch` tests that compare `tree_listing(wt)` and `git status --porcelain` (`:2278-2290`) never run the worktree step; `test_st4_script_has_no_forbidden_orca_flag…` (`test_issue_protocol.py:486-516`) matches only `--[a-z]…` strings.
- D5, weak acceptance line (Task 2): `git diff --name-only` cannot list files outside the repository (plan:70).
- D6, TOCTOU: check order is `first_symlink`, `ls-files` (subprocess), read and parse, `mkdir`, `mkstemp` and `os.replace`. `atomic_write_text` protects only the final path component (docstring `orca_worktree.py:186-190`). If `.claude` is swapped for a symlink after the check, `mkstemp(dir=path.parent…)` and `os.replace` go through it. There is also a lost-update window between read and replace (Claude Code can write `settings.local.json` itself when a person chooses "always allow", for example in a reused worktree with a running agent). Re-running `first_symlink` just before the write narrows the window and does not close it; no agent has started in a newly created worktree, so exploitability is low. [INFERRED]
- D7, Task 6 launch-order test: works in principle (`launch_scene` supplies worktree, record and prompt, `run_wt` reuses it); the executor must reset or re-`respond` `worktree-list` and `agent-launch` after `launch_scene` set them; the plan says this for `agent-launch` only (plan:127). [INFERRED]
- D8, not run: the plan's tests were not run and no code exists, so none of the new behaviour is verified beyond the reads.

Files read: source.md, the plan, `orca_worktree.py`, `SKILL.md`, `refs/claim.md`, `WORKER-CONTRACT.md`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_worker_contract.py`, `.gitignore`.
