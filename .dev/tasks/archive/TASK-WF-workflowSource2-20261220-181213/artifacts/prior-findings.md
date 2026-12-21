```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 126
citations_revalidated: 126
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the rebuilt 12-task plan for issue 1479 (release testing runs its live-session tests itself), checked against its source and `.dev/issues/1479/design.md`. Two reviewers on different models read it, a debate merged their findings (both sides agreed on every point), and every citation was re-read.
What each answer does: No answer needed. The workflow repairs the 7 blocking findings on a copy of the plan and reviews the copy again.
Risks: as written, four of the plan's own acceptance checks fail against today's files, the new script cannot read its own flags through the shared helper it is told to use, the live parts of four groups would start without their prepared folders, and the final proof has two conditions a correct run cannot both meet.

## Inferred requirements (Pass 2)

The source has no parsed requirement ids (`D-NNN` does not match `ID_REGEX`), so 38 rows were inferred, each quote-pinned to its source line. Coverage over the union: 34 of 38 (0.8947); unmapped: INF-001, INF-002, INF-003, INF-018 (process rules the plan restates in its Constraints, plan lines 19-20, except INF-003). All 38 quotes matched on re-read; nothing was dropped and no coverage figure changed.

| INF id | Verbatim quote (cut at 220 characters) | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Build exactly the design in .dev/issues/1479/design.md (written by /sc:design on this branch; its proofs are in .dev/issues/1479/proof/). | source.md:1 | MATCH; tasks: unmapped |
| INF-002 | Build small: the issue's 'Build small' section binds the plan | source.md:1 | MATCH; tasks: unmapped |
| INF-003 | never follow sc-iteration-plan or sc-iteration-clickup | source.md:1 | MATCH; tasks: unmapped |
| INF-004 | scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh | source.md:1 | MATCH; tasks: T1 |
| INF-005 | new scripts/live-session.sh | source.md:1 | MATCH; tasks: T6 |
| INF-006 | SKILL.md, refs/run.md, refs/helpers.md, refs/result.md | source.md:1 | MATCH; tasks: T5 |
| INF-007 | templates/catalogue.md | source.md:1 | MATCH; tasks: T1 |
| INF-008 | docs/testing/release/ (README.md | source.md:1 | MATCH; tasks: T7 |
| INF-009 | G01-routing-help.md | source.md:1 | MATCH; tasks: T4 |
| INF-010 | G06-pr-git-closeout.md | source.md:1 | MATCH; tasks: T9 |
| INF-011 | G17-session-ccsession.md | source.md:1 | MATCH; tasks: T7 |
| INF-012 | XC-cross-cutting.md | source.md:1 | MATCH; tasks: T2 |
| INF-013 | rehearsal.md line 79 | source.md:1 | MATCH; tasks: T3 |
| INF-014 | CHANGELOG.md [Unreleased] | source.md:1 | MATCH; tasks: T11 |
| INF-015 | the tests named in design section 4.5 | source.md:1 | MATCH; tasks: T6 |
| INF-016 | One small test per behaviour, script behaviour only; no prose-pinning tests. | source.md:1 | MATCH; tasks: T4 |
| INF-017 | Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 Tier C entry, the G01 Step 13 and G06 Step 5 rewrites, and A5 | source.md:1 | MATCH; tasks: T12 |
| INF-018 | read gh issue 1479 on IronbellyOrg/IronClaude with --comments (correction comments win over the body). | source.md:1 | MATCH; tasks: unmapped |
| INF-019 | D-001: `refs/promote.md:71` still says a person makes the version active and updates the test workspace. Edit it as design section 4.3 says, and delete its pin at `tests/skills/test_release_testing_protocol.py:1086`. | source.md:9 | MATCH; tasks: T5 |
| INF-020 | D-002: `tests/skills/test_release_testing_protocol.py:1032-1035` also pins the removed `refs/run.md:33` clause. Delete that pin with the clause (pins of removed text are deleted, never rewritten). | source.md:10 | MATCH; tasks: T5 |
| INF-021 | D-003: the new script breaks `tests/skills/test_release_testing_e2e_install.py:849-857` (exact list of 7 scripts) and `tests/skills/test_release_testing_build_template.py:1772-1777` (every script must be in G01's presenc | source.md:11 | MATCH; tasks: T4 |
| INF-022 | D-004: the scripted tiers of G01, G02, G04 and G17 on the workspace (design section 5 step 3: a `check` block that clones the repository into a new `/tmp` folder, checks out the head, runs `run-test.sh run`, reads the ev | source.md:12 | MATCH; tasks: T6 |
| INF-023 | D-005: every live proof's acceptance is that its output meets the step's own expected result; for A5 that includes both PRECONDITION counts, the Part 2 judge ruling and `shim writes refused: 0`. | source.md:13 | MATCH; tasks: T12 |
| INF-024 | D-006: exactly one implementation task proves the finished script end to end, after every code and text task and the full test suite, writing commands and outputs under `.dev/issues/1479/proof/`; earlier tasks do not run | source.md:14 | MATCH; tasks: T12 |
| INF-025 | D-011: on `LIVE not_ready` A5 stays `MISSING` (never SKIP, never PASS); other live rows post SKIP with the reason. | source.md:15 | MATCH; tasks: T5 |
| INF-026 | D-012 (Safety): every session whose step puts a `gh` or `git` stand-in first passes `--path-first ../bin`: G01 Step 13, G06 Step 5, A5 Part 2 and A5 Part 3. A test shows `setup` writes `PATH` with the shim folder first. | source.md:16 | MATCH; tasks: T6 |
| INF-027 | D-014: `setup` writes the settings file only when the block exported a variable or `--path-first` is given, so the `ls -A "$S"` checks of G07 (line 158) and G10 (lines 67, 101) still hold. A test shows no settings file i | source.md:17 | MATCH; tasks: T6 |
| INF-028 | D-015: G01 Step 8 runs with `open --shell` (coordinator decision), G09 Step 13 runs through `check` under `script -qec '<line>' /dev/null` (no session), G15 Step 23 then 24 are two `open` calls each after its own `setup` | source.md:18 | MATCH; tasks: T6 |
| INF-029 | D-016: `SKILL.md:104` ("run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver") must name neither the stand-in nor the waiver; acceptance: `grep -n "on the stand-in\/stand-in install\/ow | source.md:19 | MATCH; tasks: T5 |
| INF-030 | D-018: six more tests in `tests/skills/test_release_testing_file_tests.py` hard-code 5 rows or numbers 101-105 (named in design section 4.5); update them with the expansion change. | source.md:20 | MATCH; tasks: T1 |
| INF-031 | D-007: the proof task proves `send` (a multi-line entry: G01 Steps 9 to 11 in one session), `open --shell` and the `exited` end (G01 Step 8, its line ending `; exit`), not only single-line `open`. | source.md:24 | MATCH; tasks: T12 |
| INF-032 | D-008: the proof task runs `ready` first, and says how the template version of the staging head is found (`coder templates versions list` for the newest `stg-<first 12 hex of the head>-` name); a script defect found in t | source.md:25 | MATCH; tasks: T12 |
| INF-033 | D-013: when a step names its working folder by a variable (G07, G10) the block file ends with `cd` to it; a one-line start (G14) is that line without its final `claude`. | source.md:26 | MATCH; tasks: T6 |
| INF-034 | D-017: a group row's Tier A and B start in Wave 2 and do not wait for the build; on `LIVE not_ready` its evidence keeps them and the row posts SKIP. | source.md:27 | MATCH; tasks: T5 |
| INF-035 | D-019: G15 Step 23 reads its log count before the session and expects it not to grow (the real home keeps rows from earlier runs). | source.md:28 | MATCH; tasks: T7 |
| INF-036 | D-020: `send` and `close` refuse a handle this run did not open (`not_opened`); `ready` refuses while a session is open (`sessions_open`); tests for both. | source.md:29 | MATCH; tasks: T4 |
| INF-037 | D-021: the new script and new skill text contain none of the words `integration`, `master` or `main` (two protocol tests scan every skill file); the full suite runs. | source.md:30 | MATCH; tasks: T4 |
| INF-038 | Files added to the file list by these fixes: `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md` (line 71), `docs/testing/release/G15-freshness-hooks.md` (Step 23), `tests/skills/test_release_testing_e2e | source.md:5 | MATCH; tasks: T4 |

Postscript: no INF row was dropped.

## Verdict

FAIL as a plan to execute: 7 blocking, 6 medium, 4 note (finding_counts `{blocking: 7, label_high: 7, medium: 6, note: 4}`). Of the first review's 19 corrections the plan was rebuilt for, 14 are fixed and 5 are incomplete (D-003, D-004, D-007, D-008, D-017 of that review; findings D-001, D-004, D-006, D-007, D-009, D-010 below). Merge: `sc-adversarial-protocol`, base reviewer 1 (analyzer, sonnet), CONVERGED 13 of 13. Full rows with provenance: `adversarial/merged-output.md`; citation check: `artifacts/evidence-validation.md` (126 re-read, 1 dropped, not load-bearing, 1 line-off).

## Deviations

"Plan" is `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; "design.md" is `.dev/issues/1479/design.md`; `common.sh` and `run-test.sh` are in `src/superclaude/skills/sc-release-testing-protocol/scripts/`. The finding ids below are the ids of this review; the grade at the start of each headline is the grade.

### Deviation D-001: Blocking (Decision): the new script goes last in G01's presence loop, which a test forbids
- **Location:** plan:72 (Task 4); `docs/testing/release/G01-routing-help.md:68`
- **Mapped tasklist item:** Task 4
- **Spec section:** source D-003 of the first review
- **Evidence:** plan:72 puts `live-session.sh` "after `scripts/build-template.sh`"; `tests/skills/test_release_testing_build_template.py:1770` asserts the last two entries are exactly `scripts/record.sh`, `scripts/build-template.sh`; Task 4's acceptance runs that file (plan:75).
- **Classification:** drift
- **Classification rationale:** a check the plan runs cannot pass as written; the order was copied from design.md (section 4.4).
- **Default remediation:** put `scripts/live-session.sh` before `scripts/record.sh` in the loop (both presence tests then pass), in the plan and in design.md.

### Deviation D-002: Blocking (Decision): Task 8's `PERSON` grep always matches
- **Location:** plan:137 (Task 8)
- **Mapped tasklist item:** Task 8
- **Spec section:** n/a
- **Evidence:** the check `grep -n 'PERSON\|sandbox repository on the person'` must print nothing, but `docs/testing/release/G01-routing-help.md:28` holds `~/.claude/PERSONAS.md` in a Tier A step that Task 8 does not touch.
- **Classification:** drift
- **Classification rationale:** an acceptance check that can never pass.
- **Default remediation:** anchor the grep as `\[PERSON\]`.

### Deviation D-003: Blocking (Missing): Task 9 leaves G06 line 5 ("or is a person's step")
- **Location:** plan:145, :148 (Task 9)
- **Mapped tasklist item:** Task 9
- **Spec section:** issue acceptance "no [PERSON] step can hold the verdict"
- **Evidence:** Task 9 edits lines 17 and 171 and the Step 5 heading (`docs/testing/release/G06-pr-git-closeout.md:17`, `:171`, `:295`); its grep `"PERSON\|person's step"` must print nothing, but line 5 says "or is a person's step"; line 305 ("The row stays `MISSING` until the person pastes the evidence") is also stale.
- **Classification:** drift
- **Classification rationale:** a needed edit is missing, so the acceptance check fails.
- **Default remediation:** add line 5, and line 305 if it survives the Step 5 rewrite, to Task 9.

### Deviation D-004: Blocking (Decision): Task 5 breaks a pin it may not delete
- **Location:** plan:87, :93 (Task 5); `src/superclaude/skills/sc-release-testing-protocol/refs/run.md:12`
- **Mapped tasklist item:** Task 5
- **Spec section:** source D-017 of the first review
- **Evidence:** Task 5 rewrites `refs/run.md:12` so only Tier C waits, and deletes the pins at 1320-1321, 1032-1035 and 1086 "and only those"; `tests/skills/test_release_testing_protocol.py:1048-1051` pins the line-12 sentence "A `live` row waits for the ending line of the build of the head it runs on".
- **Classification:** drift
- **Classification rationale:** Task 5's pytest acceptance fails as written; the delete list was copied from design.md (section 4.5).
- **Default remediation:** add the pin at 1048-1051 to the delete list (plan and design.md), or keep that sentence and add the Tier A and B clause after it.

### Deviation D-005: Blocking (Missing): the new script cannot read its flags through `common.sh`
- **Location:** plan:64, :75 (Task 4)
- **Mapped tasklist item:** Task 4
- **Spec section:** design.md section 4.1
- **Evidence:** plan:64 tells the script to use `parse_flags` and `refuse`; `parse_flags` stops on any flag outside its fixed list (`common.sh:92-93`), which lacks most of the script's flags (`--workspace`, `--environment`, `--version`, `--terminal`, `--line`, `--out`, `--folder`, `--shell`, `--source`, `--path-first`), and needs a value for every flag (`common.sh:106`, `shift 2` at `:167`), so the value-less `--shell` fails too; `refuse` prints `REFUSE` (`common.sh:77-80`), not `LIVE refuse` (design.md:48, :51). The design names no `common.sh` helper for the script (design.md:36, :41-58).
- **Classification:** drift
- **Classification rationale:** the plan's own addition makes "every verb ends with one `LIVE` line" (plan:75) impossible.
- **Default remediation:** the script reads its own flags in a short loop (`--shell` takes no value) and prints its own `LIVE refuse <token>: ...` line; it may keep `usage_error`, and Task 4 says a usage error (exit 2) is not a verb result.

### Deviation D-006: Blocking (Missing): the reused fixture steps of four groups are never run
- **Location:** plan:101 (Task 6), plan:182 (Task 12)
- **Mapped tasklist item:** Tasks 6 and 12
- **Spec section:** design.md section 5 step 3 ("their reuse entries too"); first-review D-004
- **Evidence:** G01 Step 5 (`docs/testing/release/G01-routing-help.md:99-107`), G02 Step 3 (`docs/testing/release/G02-plan-implement.md:83-91`), G04 Step 3 (`docs/testing/release/G04-troubleshoot-analyze.md:51-59`) and G17 Step 4 (`docs/testing/release/G17-session-ccsession.md:133-137`) hold only a `reuse:` line; `run-test.sh` reports such an entry `NOBLOCK`, "the session runs it" (`run-test.sh:51`, `:228`); the clone block of plan:101 runs only `run-test.sh run`; every move empties `/tmp` (plan:23); Task 12's premise "they make `/tmp/d05`" (plan:182) is false.
- **Classification:** drift
- **Classification rationale:** a required behaviour (running the reuse entries) is missing, so the live parts of G01, G02, G04 and G17 start without their folders in every release run.
- **Default remediation:** Task 6's method runs, after `LIVE ready` and after every later `ready` (Wave 3 fix rounds), one `check` per reused block with the workspace's real HOME, never inside `run-test.sh` (G01 Step 16 compares `/tmp/d05/real.cksum` with the real `~/.claude`, `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:107-108`, `:300`; `run-test.sh:150-157` deletes its throwaway HOME); G01 Step 5's "Run it in the shell of this tier" (`G01-routing-help.md:107`) says so; Task 12 checks `/tmp/d05/real.cksum` has 5 lines before G01 Step 8.

### Deviation D-007: Blocking (Decision): Task 12 wants `LIVE idle` and `LIVE exited` from the same `send`
- **Location:** plan:190 (Task 12)
- **Mapped tasklist item:** Task 12
- **Spec section:** first-review D-007
- **Evidence:** plan:190 requires `LIVE idle` after each `send` and `LIVE exited` for G01 Step 8; Step 8 types `/exit` (`D05-routing-core-files-issue-templates.md:174-175`) by `send`, and with the start line ending `; exit` (plan:105) that `send` ends the shell, which design.md:56 defines as `exited`.
- **Classification:** drift
- **Classification rationale:** two acceptance conditions a correct run cannot both meet.
- **Default remediation:** "`LIVE idle` after each `send`, except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`".

### Deviation D-008: Medium: G01 Step 8 has no rule for a login prompt
- **Location:** plan:134 (Task 8), effect plan:182, :189 (Task 12)
- **Mapped tasklist item:** Tasks 8 and 12
- **Spec section:** n/a
- **Evidence:** D05 Step 8 starts `claude` with `HOME=/tmp/d05/home` and says it may ask to log in (UNVERIFIED) (`D05-routing-core-files-issue-templates.md:168`, `:171`); G17 already SKIPs "when ... Claude Code asks for a login" (`G17-session-ccsession.md:207`).
- **Classification:** drift
- **Classification rationale:** a failure scenario with no fallback; no session can answer a login screen.
- **Default remediation:** add the SKIP-on-login rule to G01 Step 8 and say so in Task 12.

### Deviation D-009: Medium: `SKILL.md:82` still makes a live row wait for the build
- **Location:** plan:87 (Task 5); `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:82`
- **Mapped tasklist item:** Task 5
- **Spec section:** first-review D-017
- **Evidence:** plan:87 keeps "Before the first `live` row, read the line that ends the build script" (`SKILL.md:82`), pinned at `tests/skills/test_release_testing_protocol.py:1345`; group rows are now `Runner: live`.
- **Classification:** drift
- **Classification rationale:** the Tier A and B of a group row would wait for the build, which the source forbids; only `refs/run.md` is changed.
- **Default remediation:** reword as "before the first live part" and delete the pin at `tests/skills/test_release_testing_protocol.py:1344-1346` (plan:19: a pin of changed text is deleted).

### Deviation D-010: Medium: Task 12 can prove the wrong commit or skip the update
- **Location:** plan:181, :189-190 (Task 12)
- **Mapped tasklist item:** Task 12
- **Spec section:** source.md:25; design.md:102, :121
- **Evidence:** (a) plan:181 takes the version "for the newest staging commit that has one" and plan:190 checks `head=` against "the version's commit", not the staging head; (b) "the version before it" can be a second build of the same commit (`.dev/issues/1479/proof/before.txt:5-6`), so neither `ready` runs the update; the G01 clone block has no pass condition.
- **Classification:** drift
- **Classification rationale:** both halves pass silently; Medium because the release path fails closed through `ready`'s commit check (design.md:47).
- **Default remediation:** use the staging head's version and stop when it has none; the older version is a `stg-` version of a different commit, its 40-hex `--head` from `git rev-parse` of its 12 hex digits; record the installed commit before each `ready`; give the G01 clone block a pass condition.

### Deviation D-011: Medium: G01 Step 8's shell has no registered folder
- **Location:** plan:105, :182 (Tasks 6 and 12)
- **Mapped tasklist item:** Tasks 6 and 12
- **Spec section:** design.md section 4.1
- **Evidence:** `open` takes `--folder` (plan:68) and `orca terminal create --worktree path:<folder>` needs a folder `setup` registered with `orca repo add` (plan:66); plan:105 and :182 give G01 Step 8 only its start line.
- **Classification:** drift
- **Classification rationale:** a missing step on the shell path.
- **Default remediation:** run a `setup` whose block ends `cd /tmp/d05/plain` before `open --shell` (no export, so the folder stays empty as D05 Step 8 needs).

### Deviation D-012: Medium: `close` on a terminal that already exited is unspecified
- **Location:** plan:70 (Task 4)
- **Mapped tasklist item:** Task 4
- **Spec section:** n/a
- **Evidence:** plan:70 removes a handle only after `orca terminal close`; G01 Step 8 ends `LIVE exited`; plan:190 needs an empty run file at the end, and a left handle makes the next `ready` refuse `sessions_open` (plan:65).
- **Classification:** risk note (UNVERIFIED Orca behaviour)
- **Classification rationale:** a possible stall of the proof and of fix rounds.
- **Default remediation:** Task 4 says `close` removes the handle when the terminal is already gone, with a test.

### Deviation D-013: Medium (consumer-unknown): the `sessions_open` guard sees one host only
- **Location:** plan:65, :23 (Tasks 4 and 12)
- **Mapped tasklist item:** Tasks 4 and 12
- **Spec section:** design.md:50, :54
- **Evidence:** the run file is local to one host; `coder update` restarts the shared workspace and ends every session in it.
- **Classification:** risk note (a gap in the design)
- **Classification rationale:** another run, worker or person's terminal on `rt-staging-1478` is not seen.
- **Default remediation:** add a line (design.md first) that the workspace is used by one run at a time.

### Deviation D-014: Note: the script header and test HOME
- **Location:** plan:65, :72, :76 (Task 4)
- **Mapped tasklist item:** Task 4
- **Spec section:** n/a
- **Evidence:** a header repeating "Never `claude -p`, never `--surface chat`" matches the plan:76 grep; fake-`coder` tests log under the real `~/.local/state/rt-forward/` unless they set `HOME`.
- **Classification:** risk note
- **Classification rationale:** form and test hygiene.
- **Default remediation:** keep those words out of the header; set `HOME` in the tests.

### Deviation D-015: Note: INF-003 not restated; left-open and first-run handles
- **Location:** plan against source.md:1; plan:65, :69-70, :72
- **Mapped tasklist item:** Task 4
- **Spec section:** source.md:1
- **Evidence:** "never follow sc-iteration-plan or sc-iteration-clickup" appears nowhere in the plan; a `timeout`, `blocked` or `exited` handle stays in the run file until `close`; a missing run file or state folder is not covered by a test.
- **Classification:** coverage note and risk note
- **Classification rationale:** nothing wrong is built.
- **Default remediation:** add the non-goal to Constraints; say a missing run file or state folder counts as no session open.

### Deviation D-016: Note: `orca terminal` calls without `--environment`
- **Location:** plan:69-71, :72 (Task 4)
- **Mapped tasklist item:** Task 4
- **Spec section:** n/a
- **Evidence:** `send`, `close`, `wait` and `read` are written with no `--environment <name>`, while every proof call passes it (`.dev/issues/1479/proof/typing-3.txt:1`, `.dev/issues/1479/proof/home-env.txt:8`); the fake `orca` cannot catch it.
- **Classification:** drift
- **Classification rationale:** form; Task 12 would catch it.
- **Default remediation:** one line in Task 4 and an assert in the `send` test.

### Deviation D-017: Note: the clone block assumes a public repository
- **Location:** plan:101 (Task 6)
- **Mapped tasklist item:** Task 6
- **Spec section:** n/a
- **Evidence:** the clone of `https://github.com/<R>` needs no login because the repository is public today.
- **Classification:** risk note
- **Classification rationale:** a private repository fails visibly in `LIVE check exit=<n>`.
- **Default remediation:** Task 6 states the assumption in one line.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 126` = 0.00

## Recommendations

### Recommendation R-001: Repair the seven blocking findings on a copy of the plan
- **File:** .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md (copy only)
- **Change:** apply the default remediation of D-001 to D-007.
- **Verifier:** the re-review marks D-001 to D-007 resolved and finds no new blocking finding.
- **Linked deviation(s):** D-001, D-002, D-003, D-004, D-005, D-006, D-007
- **Priority:** P0

### Recommendation R-002: Bring design.md in line with the repaired plan
- **File:** .dev/issues/1479/design.md
- **Change:** the presence-loop order (D-001), the pin delete list (D-004), the reuse-entry `check` blocks (D-006) and the script's own flag reader (D-005).
- **Verifier:** design.md section 4.4, 4.5 and 5 name the same order, pins and steps as the plan.
- **Linked deviation(s):** D-001, D-004, D-005, D-006
- **Priority:** P1
