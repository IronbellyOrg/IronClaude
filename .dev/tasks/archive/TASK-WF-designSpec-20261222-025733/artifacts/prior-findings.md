```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 143
citations_revalidated: 143
citations_dropped: 12
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Header notes: `status: partial` because the evidence validator dropped 12 citations (rule of section 11.2). Verdict of the review itself: **FAIL**, 3 blocking findings open. `confidence_calibrated` is the mean of the two blind-calibrated Tier 2 reviewer cards (0.74 and 0.83), rounded. Citations: 101 evidence entries of the merged card plus 42 inferred-requirement rows, all re-Read (143 of 143, stricter than the sampled policy that applies above 20).

## In plain words

Background: this reviews the written plan for issue 925 (ccsession-orca names a Coordinator session `COORD-<Repo>`, resumes it on relaunch and refuses a second live copy) against the design it came from, before any code is built. Two independent reviewers read it, a debate between them merged their cards, and each cited line was re-read.
What each answer does: no answer is needed from a person. The plan is repaired next by the plan-repair step of /sc:workflow (it fixes the 3 blocking findings first, then the 6 medium ones); the one point that is the owner's call, whether Coordinator sessions should show in the ordinary `ccsession --here` list, is disclosed, not changed (finding MF5).
Risks: if the 3 blocking findings are left, the new tests would fail at random in the project's parallel CI run, one acceptance check could never pass, and the refusal test could not check exit status 75.

Run: `reflect-pre-designSpec-20261222021217`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`. Tier 2 (rule 4: three domains; also the parsed-sparse pre-filter and calibrated confidence 0.72 under 0.85). Legacy reviewer rotation was used: the review panel refused (`ExclusionExhausted`, no tier5a model once the executor class sonnet is excluded), so `t2_engine_effective: legacy`.

## Coverage (UC-1)

- Parsed ids: 19. Four are the issue's REQ-925001 to REQ-925004, all matched exactly (tasks 1 to 8 name them on `Covers:` lines). Fifteen are `REQ-01`..`REQ-18` tokens that the design quotes from another document, so they match no task (`unmapped_requirements`).
- Inferred rows (Pass 2): 42 emitted, 42 re-checked, 0 dropped; 40 map to a task. `coverage_pct` 0.2105 (parsed only), `coverage_pct_union` 0.7213, `S_dev_density` 0.2787, `coverage_degraded: parsed-sparse`. Unmapped in the union: the 15 foreign tokens plus INF-002 and INF-003 (they live in the plan's Constraints, not in a task).
- Reading: every design requirement row of sections 4 to 9 has a task; the parsed number is low only because of the 15 foreign tokens. Best-practice grade: 3 of 5 (a plan that passes the gate and covers the design, but whose tests are not safe to run in parallel and whose refusal test cannot be built as written).

## Verdict

**FAIL.** Findings after the debate and the invariant probe: 3 blocking, 6 medium, 5 notes. Convergence of the advocates: 0.929 (13 of 14 points). Invariant probe: 12 items, 0 high and unaddressed.

## Findings

### MF1 (Blocking (Decision)): collision-in-parallel-run

- **Claim:** Every Coordinator test uses the fixed name COORD-Repo and the shared seeded SESSION_ID, and the holder check reads all of the user's processes. Under CI's parallel run or overlapping worktree runs, a live holder or a running launch in one test makes another test's launch exit 75 at random.
- **Consequence and repair:** Intermittent exit-75 failures reach CI and unrelated pull requests. Repair: give each test a unique repository name and a unique seeded session id, one tmp_path per case (or delete the fake ps and record.json before each launch), and assert the exit status on every refused or started case.
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:120`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:105`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:106`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:107`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:52`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:154`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:159`
  - `.github/workflows/test.yml:47`
  - `tests/unit/test_ccsession_tag.py:1989`
  - `tests/unit/test_ccsession_tag.py:2005`
  - `tests/unit/test_ccsession_tag.py:2022`
  - `tests/unit/test_ccsession_tag.py:2144-2146`
- **Dropped by the evidence validator:** 4 entries (listed under Grounding Gaps).

### MF2 (Blocking (Decision)): removal-check-scope

- **Claim:** Task 5 says each test fails when the Coordinator block is removed. The folder-name and explicit-name/resume tests only assert that COORD- is absent, so they still pass without the block, and the line cannot be met as written.
- **Consequence and repair:** Task 5 cannot close on this line. Repair: limit the removal check to the tests that assert COORD-Repo is present (folder name, prompt, symlink-on), keep the negative tests as regression checks, and name a safe revert method (comment the block out, run, restore, confirm with git diff).
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:121`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:122`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:123`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:124`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:125`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:129`
- **Dropped by the evidence validator:** 2 entries (listed under Grounding Gaps).

### MF3 (Blocking (Missing)): refusal-helper-gap

- **Claim:** Task 4 says check=False lets a test assert exit status 75. The helper still reads record.json unconditionally, though a refused launch never writes it, and it never returns the process exit status. The Task 7 refusal test raises FileNotFoundError before it can assert anything.
- **Consequence and repair:** The exit-75 check of REQ-925002 has no working mechanism, and Task 4 closes before Task 7 shows it. Repair: make the record read optional and return the exit status (or call subprocess.run directly), keeping existing callers' return values unchanged.
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:103`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:110-112`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:154`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:159`
  - `tests/unit/test_ccsession_tag.py:2144-2146`

### MF4 (Medium): readme-contradiction

- **Claim:** Task 8 says the Coordinator row wins over the --session-id rows. The design and Task 3 say a chosen --session-id cancels the Coordinator default, to avoid two session ids (a chosen one plus the saved label's resume id). The README would document the opposite of the built behavior. No test fails on it.
- **Consequence and repair:** The README misleads readers, and the design carries the same wrong list. Repair: Task 8 documents that an explicitly chosen --session-id disables the Coordinator default, and the plan states outright that it overrides the wrong list at source.md line 235.
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:177`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:76`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:86`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:123`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:179`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:120`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:235`

### MF5 (Medium): acceptance-wording-gap

- **Claim:** REQ-925004 words Coder's check as ccsession --here. The plan keeps the session agent-named, which --here hides, and checks ccsession --here --agents instead. The plan states this openly, but no owner ruling covers the reworded check.
- **Consequence and repair:** Coder's check, as the issue words it, would fail after the change ships. Repair: disclose the rewording in the plan constraints, the pull request body and the result file. Making Coordinator launches show in the ordinary list is the owner's decision, not the plan's.
- **Evidence (re-Read, kept):**
  - `.dev/issues/925/criteria.md:6`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:21`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:185`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:19`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:162`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:237`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:254`
  - `src/superclaude/skills/ccsession-tag/ccsession-orca:198`
  - `src/superclaude/skills/ccsession-tag/ccsession-orca:255`
  - `src/superclaude/skills/ccsession-tag/README.md:307-308`
  - `src/superclaude/skills/ccsession-tag/README.md:949`
  - `.dev/brainstorms/20261222-013756-coordinator-session-name/adversarial/merge-log.md:114`

### MF6 (Medium): test-helper-folder

- **Claim:** The tab-reopen test cannot reuse the tab helpers as the plan says. A reopen needs the recorded tab folder to equal the current physical folder, but the tab helpers fix it to work, and Task 4 adds a folder argument only to the two launch helpers.
- **Consequence and repair:** Followed literally, nothing reopens, the Coordinator rule fires, and the test fails with COORD-Repo in the arguments. Repair: Task 4 or Task 6 adds a folder argument to the tab helper (the hook helper already takes one).
- **Evidence (re-Read, kept):**
  - `src/superclaude/skills/ccsession-tag/ccsession:821-829`
  - `tests/unit/test_ccsession_tag.py:2536-2540`
  - `tests/unit/test_ccsession_tag.py:2558`
  - `tests/unit/test_ccsession_tag.py:4338-4341`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:103`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:140`

### MF7 (Medium): nested-folder-trigger

- **Claim:** The trigger tests the base name of the current physical folder and never checks that it is the worktree top level. A subfolder named Coordinator inside an ordinary worktree takes COORD-<Repo>, so it resumes the wrong conversation or is refused while the coordinator runs. No test row covers it.
- **Consequence and repair:** A launch in a nested Coordinator folder gets the wrong name or a false refusal. Repair: either require the folder to be the worktree top level, or state in the README that any folder named Coordinator counts, and add a test row for it.
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:251`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:118`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:187`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:77`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:84`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:125`
  - `src/superclaude/skills/ccsession-tag/ccsession:2553-2554`
- **Dropped by the evidence validator:** 1 entry (listed under Grounding Gaps).

### MF8 (Medium): bypass-and-coder-limits

- **Claim:** Three gaps. The README limits omit that a tab reopen skips the holder check. The refusal text does not name the override (CCSESSION_NAME or --name). The guard assumes Coder passes no name and does not retry on exit 75, and no step records that.
- **Consequence and repair:** A reader may think the refusal is absolute, a person is refused with no way out, and the guard may never run for Coder's real launch. Repair: add the reopen limit and the override hint to Task 8 and the refusal text, and a Coder-side precondition line to Task 8's README text and the pull request body.
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:77-78`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:89`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:178`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:185`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:189`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:196`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:197`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:236`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:254`
  - `src/superclaude/skills/ccsession-tag/ccsession-orca:131-134`
  - `src/superclaude/skills/ccsession-tag/ccsession-orca:164-190`
  - `src/superclaude/skills/ccsession-tag/ccsession:828-830`
- **Dropped by the evidence validator:** 2 entries (listed under Grounding Gaps).

### MF9 (Medium): macos-process-listing

- **Claim:** The scan assumes ps -U lists every process of the user on macOS. The macOS manual names -x for processes with no controlling terminal, so ps -U alone may omit them. This is unverified because the host is Linux.
- **Consequence and repair:** On macOS a launch with no terminal could miss its own row and start every time, or a holder with no terminal could go undetected. Repair: state macOS as unverified in the README limits; do not add -x until it is checked on a macOS host.
- **Evidence (re-Read, kept):**
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:51`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:77`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:103`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:186`

### Notes

- **N1 (Note):** ensure_names_migrated can write once on the refusal path (marker file, renamed dot labels, copied name lists), against the spec's 'Nothing new is written'. Named and auto-named launches already run it, and skipping it could report a held name as free. The design needs a one-line exception to source.md line 55.
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:52`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:55`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:138`
  - `src/superclaude/skills/ccsession-tag/ccsession:329`
  - `src/superclaude/skills/ccsession-tag/ccsession:333`
  - `src/superclaude/skills/ccsession-tag/ccsession:903`
  - `src/superclaude/skills/ccsession-tag/ccsession:2502-2510`
- **N2 (Note):** The review's coverage map files INF-015 (the own-process check) under Task 3, but Task 2 implements it. The row exists only in review artifacts, not in the plan, so no plan change is needed.
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:50`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:53`
- **N3 (Note):** Task 5 says the block is 'checked once by reverting the block locally' and names no safe method. The executor pins the tree at each task start, and the plan says block, not file, so following it loses nothing. The safe method is folded into the consequence of MF2.
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:129`
  - `src/superclaude/skills/sc-implement-protocol/SKILL.md:131-137`
- **N4 (Note):** Task 3 is reviewed before Task 4's helpers exist, because tasks run in source order and Task 4 has no Depends on line. The Task 3 reviewer must build a scratch launch. Ordering of form only; no decision changes.
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:84-88`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:98-103`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:116`
  - `src/superclaude/skills/sc-implement-protocol/SKILL.md:118`
  - `tests/unit/test_ccsession_tag.py:2133-2137`
- **N5 (Note):** When two processes match, the refusal names only the first process id. After the person ends that process, a second refusal names the other, and nothing says how many matched.
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:98`
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:78`

### Tier 1 candidates that Tier 2 did not confirm (not counted)

- Line numbers in the plan (for example "the name chain that starts at line 199", test line 2595) drift after earlier tasks insert code above them; the text anchors beside them still resolve the target. Cheap fix: lead with the anchor text.
- [INFERRED] The `Start state: none` opt-outs of Tasks 1 to 3 may not hold if the saved session id counts as a runtime id read at start; the gate accepts the text, so only a reviewer comparing it with the diff can tell.
- `REQ-01`..`REQ-18` appear in the design's test table without a definition in `source.md`; no task uses them.
- The wrapper's header comment (`ccsession-orca` line 19) will go stale when the Coordinator default is added.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | A relaunch resumes the saved `COORD-<Repo>` conversation. A second live copy is refused with a clear message and a non-zero exit. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:17` | MATCH |
| INF-002 | No new state file, no lock, no change to ccsession's own resume code (`ccsession:2535-2568`). | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:18` | MATCH |
| INF-003 | Out of scope: the worker contract, renaming old conversations, Coder-side changes, any change to which sessions the ordinary list shows. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:19` | MATCH |
| INF-004 | Prints `repo_name` (`ccsession:243-251`) with a trailing newline and exits 0. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:63` | MATCH |
| INF-005 | Exits 1 with no output and no error text when `repo_name` fails | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:64` | MATCH |
| INF-006 | Header comment gains one line next to `--check-name` (`ccsession:102-103`). | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:65` | MATCH |
| INF-007 | a live process of the current user holds `<name>` | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:73` | MATCH |
| INF-008 | no holder; the process list was read and is believed complete | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:74` | MATCH |
| INF-009 | cannot tell (empty argument, `ps` missing or failing, empty listing, or the listing lacks the helper's own process id) | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:75` | MATCH |
| INF-010 | Source of truth: one `ps` listing, `ps -U "$(id -u)" -ww -o pid= -o command=`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:77` | MATCH |
| INF-011 | whole whitespace-separated words of the `command` field, never a regex or a substring | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:79` | MATCH |
| INF-012 | `--name` followed by a word equal to `<name>`; or the single word `--name=<name>`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:81` | MATCH |
| INF-013 | `--resume` or `-r` followed by a word equal to `<id>`; or the single word `--resume=<id>`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:82` | MATCH |
| INF-014 | Skipped rows: the helper's own process (`$$`) and its parent (`$PPID`, the wrapper). | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:84` | MATCH |
| INF-015 | is exit 2, not exit 1. This stops an unreadable list from reading as "free". | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:86` | MATCH |
| INF-016 | `basename "$(pwd -P)"` equals `Coordinator` exactly, case-sensitive, on the physical path | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:118` | MATCH |
| INF-017 | `name_carried=0` (no valid `CCSESSION_NAME`, no Claude `--name`, `-n`, `--name=`; lines 92-93, 129-139). | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:119` | MATCH |
| INF-018 | `resume_like=0` (lines 90-91) and no `--session-id`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:120` | MATCH |
| INF-019 | `print_mode=0`, `no_session=0`, `autostart=1` | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:121` | MATCH |
| INF-020 | `ccsession --repo-name` succeeds and `ccsession --check-name "COORD-<repo>"` exits 0 | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:122` | MATCH |
| INF-021 | A prompt or `--prefill` does not cancel the rule | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:124` | MATCH |
| INF-022 | When the rule applies, the question is not asked (`ask=0`). | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:124` | MATCH |
| INF-023 | skips the rule silently, with no error and no warning, and the launch is handled exactly as today. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:126` | MATCH |
| INF-024 | the block calls `ccsession --name-holder "$coord_name"` in the `set -e` safe form the wrapper already uses | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:134` | MATCH |
| INF-025 | Refuse: two lines on standard error, then `exit 75`. Claude never starts; no session record and no name-list entry is written. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:138` | MATCH |
| INF-026 | Warn `[ccsession] cannot check whether '<name>' is already running; starting it anyway` on standard error and continue with the name. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:140` | MATCH |
| INF-027 | Exit status 75 (`EX_TEMPFAIL`) | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:149` | MATCH |
| INF-028 | Fail-open on an unreadable list (rc 2) does not reopen the owner's choice | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:151` | MATCH |
| INF-029 | Plain-tab reopen (lines 164-191): runs first and `exec`s, so the new block never sees a reopen. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:157` | MATCH |
| INF-030 | `origin` stays `agent` (line 198), so the session is agent-named | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:162` | MATCH |
| INF-031 | Gets the Coordinator name: it resumes the coordinator's conversation, or is refused while that is live. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:178` | MATCH |
| INF-032 | The caller (Coder's helper, an Orca restart) handles exit 75 without a retry loop. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:189` | MATCH |
| INF-033 | `_orca_tty` and `_orca_no_tty` gain an optional `cwd` (default unchanged); `_orca_no_tty` also gains `check=False` so an exit 75 can be asserted. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:206` | MATCH |
| INF-034 | `_coord_repo(tmp_path, origin, folder="Coordinator")`: makes `tmp_path/folder`, runs `git init`, adds `origin` when given. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:207` | MATCH |
| INF-035 | `_seed_repo_label(tmp_path, cwd, name)`: seeds the label file and transcript under the key printed by `ccsession --key` in `cwd` | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:208` | MATCH |
| INF-036 | `_holder(args)`: starts `[sys.executable, "-c", "import time; time.sleep(60)", *args]`; killed in `finally`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:209` | MATCH |
| INF-037 | A fake `ps` written into `tmp_path/tools` after `_orca_env`, for the unreadable-list cases only. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:210` | MATCH |
| INF-038 | One new row in the launch table (lines 458-469) | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:234` | MATCH |
| INF-039 | the Coordinator row wins over the automatic-name rows (prompt, `--prefill`, `--session-id`, and the no-terminal row) | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:235` | MATCH |
| INF-040 | A subsection after the `CCSESSION_NAME` subsection (ends line 528) | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:236` | MATCH |
| INF-041 | a session started by Coder's helper shows as `COORD-<Repo>` in `orca terminal list` and in `ccsession --here --agents`, and a restart leaves no second conversation. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:237` | MATCH |
| INF-042 | `make sync-dev`, `make verify-sync`, `make lint`, full test file. | `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:245` | MATCH |

POSTSCRIPT: no inferred row was dropped. `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` are therefore unchanged by the validator.

## Grounding Gaps

These are citations the evidence validator dropped, not classification gaps; no open decision depends on them (`needs_human_decision: false`). Each finding keeps at least the citations that held; the claim of each finding was checked against them.

### Gap G-01

- **Finding:** MF1
- **Citation dropped:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:59`
- **Why:** Task 2 criterion on fake ps exit codes; says nothing about shared names or parallel collisions
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-02

- **Finding:** MF1
- **Citation dropped:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md:156`
- **Why:** direct helper test of exit codes; no fixed name, shared session id or exit-75 assertion
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-03

- **Finding:** MF1
- **Citation dropped:** `tests/unit/test_ccsession_tag.py:1993-1995`
- **Why:** only creates the home, work and tools folders
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-04

- **Finding:** MF1
- **Citation dropped:** `src/superclaude/skills/ccsession-tag/ccsession-orca:261`
- **Why:** the final exec; shows no collision or exit-75 behavior
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-05

- **Finding:** MF2
- **Citation dropped:** `src/superclaude/skills/sc-implement-protocol/SKILL.md:102-112`
- **Why:** describes acceptance qualification, not a safe revert
- **Next evidence needed:** none; the finding stands on its other citations (MF2's "safe revert method" rests on N3's SKILL.md:131-137, which held)

### Gap G-06

- **Finding:** MF2
- **Citation dropped:** `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:117`
- **Why:** about --commit-tasks gating the commit, not removal checks
- **Next evidence needed:** none; the finding stands on its other citations (MF2's "safe revert method" rests on N3's SKILL.md:131-137, which held)

### Gap G-07

- **Finding:** MF7
- **Citation dropped:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:172`
- **Why:** row about a subfolder of the Coordinator worktree, the opposite case
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-08

- **Finding:** MF8
- **Citation dropped:** `src/superclaude/skills/ccsession-tag/ccsession-orca:153-155`
- **Why:** ask=0 when a name or task is carried; not the reopen bypass
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-09

- **Finding:** MF8
- **Citation dropped:** `src/superclaude/skills/ccsession-tag/ccsession-orca:201-213`
- **Why:** the name-question branch; unrelated to the override hint
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-10

- **Finding:** N2
- **Citation dropped:** `.dev/reflect/pre-designSpec-20261222021217/artifacts/coverage-matrix.json:351`
- **Why:** shows only the INF-015 id; the Task 3 assignment is at line 357
- **Next evidence needed:** none; the finding stands on its other citations

### Gap G-11

- **Finding:** N3
- **Citation dropped:** `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:117`
- **Why:** about --commit-tasks, not the tree pinning at SKILL.md:131-137
- **Next evidence needed:** none; the finding stands on its other citations (MF2's "safe revert method" rests on N3's SKILL.md:131-137, which held)

### Gap G-12

- **Finding:** N5
- **Citation dropped:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/source.md:107`
- **Why:** the ps argument-joining limit, not two matching processes
- **Next evidence needed:** none; the finding stands on its other citations

## Process notes

- Panel engine refused (`ExclusionExhausted`), fell back to the legacy rotation: reviewer 1 haiku (analyzer), reviewer 2 opus (qa). Reviewer 1 reported itself as "GPT-5.2" while pinned to a haiku alias: `identity_mismatch_suspected: true`.
- Debate: two advocates, Round 1 and Round 2, then the invariant probe. The advocates' grade kinds differed on three points (collision, removal check, refusal helper) and on one extra finding (acceptance wording); the orchestrator settled them (`adversarial/debate-transcript.md`). Base variant: reviewer 1 (0.8865 against 0.7446).
- Reviewer 2 cited five `source.md` lines that do not hold the quoted text; those were dropped from the merged card, not downgraded.
- The input tree was re-hashed before this report: unchanged (`b4561227...`, 7 files).

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 143` = 0.01

## Recommendations

### Recommendation R-1: Make every Coordinator test independent

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Give each test a unique repository name and a unique seeded session id, one tmp_path per case (or delete the fake ps and record.json before each launch), and assert the exit status on every refused or started case.
- **Verifier:** Re-review of the revised plan; after the build, `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` passes alone and, where xdist is installed, with `-n 4`.
- **Linked deviation(s):** MF1
- **Priority:** P0

### Recommendation R-2: Limit the removal check to tests that need the block

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Task 5 asks the block-removal check only of the tests that assert COORD-Repo is present, keeps the negative tests as regression checks, and says how to remove the block safely (comment it out, run, restore, confirm with git diff).
- **Verifier:** Re-read Task 5 acceptance lines; no line asks a negative test to fail.
- **Linked deviation(s):** MF2
- **Priority:** P0

### Recommendation R-3: Give the refusal test an exit status and an optional record

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Task 4 makes the launch helper read record.json only when it exists and return the exit status (or has Task 7 call subprocess directly), keeping the return values of the existing 18 and 38 callers.
- **Verifier:** Task 4 acceptance asks for a refused launch with exit 75 and no record.json; the existing launch tests still pass.
- **Linked deviation(s):** MF3
- **Priority:** P0

### Recommendation R-4: Correct the README --session-id sentence

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Task 8 documents that a chosen --session-id disables the Coordinator default, and the plan says it overrides source.md line 235.
- **Verifier:** grep of the plan for `--session-id` shows no line that says the Coordinator row wins over it.
- **Linked deviation(s):** MF4
- **Priority:** P1

### Recommendation R-5: Disclose the --here --agents rewording

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** State in the Constraints, the pull request body and the result file that REQ-925004 words the check as `ccsession --here` and that the plan checks `ccsession --here --agents` because the session stays agent-named.
- **Verifier:** The sentence is present in all three places.
- **Linked deviation(s):** MF5
- **Priority:** P1

### Recommendation R-6: Let the tab helper take a folder

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Task 4 or Task 6 adds a folder argument to the tab-seeding helper so the reopen test can record the tab in the Coordinator folder.
- **Verifier:** The reopen test passes with COORD-Repo absent from the recorded arguments.
- **Linked deviation(s):** MF6
- **Priority:** P1

### Recommendation R-7: Decide the nested Coordinator folder

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Either require the folder to be the worktree top level or state that any folder named Coordinator counts; add a test row and a README line.
- **Verifier:** A test row for `<worktree>/notes/Coordinator` exists and matches the stated rule.
- **Linked deviation(s):** MF7
- **Priority:** P1

### Recommendation R-8: State the bypass, the override and the Coder preconditions

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Task 8 and Task 3 add the tab-reopen limit, an override hint to the refusal text, and a Coder-side precondition line (no name passed by the helper, no retry loop on exit 75).
- **Verifier:** README test asserts the new sentences; the refusal-text test asserts the hint.
- **Linked deviation(s):** MF8
- **Priority:** P1

### Recommendation R-9: Mark macOS as unverified

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md`
- **Change:** Task 8 lists macOS process listing as unverified in the README limits; do not add -x until it is checked on a macOS host.
- **Verifier:** The README limits list names macOS.
- **Linked deviation(s):** MF9
- **Priority:** P2

## Findings block

```findings-v2
{"id": "MF1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Every Coordinator test uses the fixed name COORD-Repo and one shared seeded session id, so the machine-wide holder check makes tests refuse each other under CI parallel runs.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 120, "line_end": 120, "quote": "so the name is `COORD-Repo`:"}]}
{"id": "MF2", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Task 5 requires every test to fail when the Coordinator block is removed, which the negative tests (other folder, explicit name or resume) cannot do.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 129, "line_end": 129, "quote": "Each test fails when the Coordinator block of Task 3 is removed (checked once by reverting the block locally)"}]}
{"id": "MF3", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "lens": "reflect-pre", "claim": "check=False does not let a test assert exit status 75: the launch helper reads record.json unconditionally and returns no exit status.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 103, "line_end": 103, "quote": "`check=False` lets a test assert exit status 75"}]}
{"id": "MF4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "lens": "reflect-pre", "claim": "Task 8 says the Coordinator row wins over --session-id rows, but Task 3 and the design cancel the rule for a chosen --session-id.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 177, "line_end": 177, "quote": "the Coordinator row wins over the automatic-name rows (prompt, `--prefill`, `--session-id` and the no-terminal row)"}]}
{"id": "MF5", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "REQ-925004 words Coder's check as ccsession --here; the plan checks --here --agents because the session stays agent-named, with no owner ruling on the rewording.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 185, "line_end": 185, "quote": "in `orca terminal list` and in `ccsession --here --agents`, and a restart leaves no second conversation"}]}
{"id": "MF6", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "The tab-reopen test cannot reuse the tab helpers: they fix the folder to work and a reopen needs the recorded folder to equal the current one.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 140, "line_end": 140, "quote": "placed in the Coordinator folder with another session"}]}
{"id": "MF7", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "The trigger tests only the base name of the current folder, so a nested folder named Coordinator in an ordinary worktree takes COORD-<Repo>; no test row covers it.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 77, "line_end": 77, "quote": "equals `Coordinator` exactly (case-sensitive, physical path)"}]}
{"id": "MF8", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "The README limits omit the tab-reopen bypass, the refusal text hides the override, and no step records the Coder-side preconditions of the guard.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 178, "line_end": 178, "quote": "the four limits (a `/rename` keeps the old name in the argument list"}]}
{"id": "MF9", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The process listing is assumed complete on macOS, where ps -U may omit processes with no controlling terminal; unverified.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 51, "line_end": 51, "quote": "Use the keyword `command`, not `args` (portable to macOS)."}]}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "ensure_names_migrated inside --name-holder can write once on the refusal path; the design needs a one-line exception.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 52, "line_end": 52, "quote": "read after `ensure_names_migrated`"}]}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The review's coverage map files INF-015 under Task 3 though Task 2 builds it; a review artifact, no plan change.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 53, "line_end": 53, "quote": "Skip the rows of the helper's own process (`$$`) and its parent (`$PPID`)"}]}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The revert step names no safe method; the safe method is folded into the repair of MF2.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 129, "line_end": 129, "quote": "checked once by reverting the block locally"}]}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 3 is reviewed before the Task 4 helpers exist; ordering of form only.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 116, "line_end": 116, "quote": "Depends on: Task 3, Task 4"}]}
{"id": "N5", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "When two processes match, the refusal names only the first process id.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-designSpec-20261222-020710/TASK-WF-designSpec-20261222-020710.md", "line_start": 78, "line_end": 78, "quote": "Go to that terminal, or end process <pid> if it is stale, then start again."}]}
```
