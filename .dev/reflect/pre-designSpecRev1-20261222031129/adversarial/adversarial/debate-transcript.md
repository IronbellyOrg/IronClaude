# Adversarial Debate Transcript

## Metadata
- Depth: standard (rounds 1 and 2, plus the round 2.5 invariant probe)
- Rounds completed: 2 (round 1 parallel, round 2 sequential) and round 2.5
- Convergence achieved: 100% (24 of 24 diff points; see the Convergence Assessment for the two thin margins)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (sonnet class for both; variant 1 = reviewer 1, analyzer lens, haiku class; variant 2 = reviewer 2, qa lens, opus class)
- Diff points: 3 structural (S-001 to S-003), 15 content (C-001 to C-015), 4 contradictions (X-001 to X-004), 2 promoted shared assumptions (A-001, A-002); A-003 was STATED and not promoted. Total counted: 24.
- Taxonomy levels covered: L1 (S-001, C-012, C-014), L2 (S-002, C-003, C-005, C-007, C-010), L3 (C-001, C-002, C-004, C-006, A-001, A-002, X-001, X-002). All three levels were debated; no forced round was needed.

The advocates read the live plan, spec and repository files and cite them (plan:N is the plan under review, spec:N its spec, impl:N the `/sc:implement` protocol). The full statements follow, with their headings moved down three levels.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer 1, analyzer lens, haiku class, calibrated C 0.69)

#### Round 1 advocate statement: variant-1-original (reviewer 1, analyzer lens, haiku class, C 0.69)

Opponent: variant-2-original (reviewer 2, qa lens, opus class, C 0.80).
Citation keys: plan:N = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`; spec:N = `source.md` in the same folder; impl:N = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`.
Method note: I read the live plan, spec, the pr-submit `SKILL.md`, `.gitignore`, `.pre-commit-config.yaml`, the test file and the `/sc:implement` protocol. I used one read-only shell call (sed over line ranges) to read line ranges; I changed nothing and ran no tool or test.

##### Position summary

V1 is the more precise audit of what actually blocks execution: it finds the plan-wide staging contradiction and the seven-path versus evidence-log tension, and it grades the rest by whether the executor can actually fail. V2 finds real extra defects (the line-356 locator after the reformat is the best of them), but it over-grades several, and a few of its rows depend on an executor behaviour that the `/sc:implement` protocol does not have. I concede V1's coverage gap (C-004 above all) and its too-high grade on C-002.

##### Steelman (for V2)

The strongest version of V2: a pre-execution audit exists to find every place where a literal executor fails, and a missed trap halts a `/sc:implement` run (a confirmed blocking finding goes to the fix pass and then the retry ladder, impl:154). V2 read the plan against all 14 rows of spec section 9 and built a row-by-row map (V2 report, "Spec section 9 verification table"), which V1 does not have; that map is the only artifact showing, for each spec check, which plan bullet carries it and whether it can pass where it sits. V2 also verified details in live files. On C-004 the evidence is strong: the Python block before line 356 of the pr-submit `SKILL.md` has magic trailing commas (a trailing comma that makes ruff put each item on its own line) after `route,` (line 100) and after `current_head_sha=expected_head,` (lines 112, 116, 137, 141), so the formatter will expand them and line 356 moves. Plan:221 then says "taken exactly as written on line 356", so B4 (the earlier finding that line fixes) is not fully resolved. V1 marked B4 "Resolved" (V1 report, Adherence item 4) and never checked what the reformat does to line numbers. A 3-row review leaves residual risk unreported, and V2's 14 rows give the plan author a complete worklist.

What V2 gets right and V1 does not: C-004 (line locator), C-007 (shellcheck fallback names a package, not an executable), C-008 (the expected `lint` log observation against spec:193), C-012 (the plan never states "three" documentation files, spec:212), C-014 (README line numbers can shift), and the section 9 row map (U-004).

##### Strengths claimed (V1)

1. **It finds the staging contradiction at its source.** V1 row 1 cites plan:28 ("No task stages or commits anything"), plan:59 (`git add scripts/ruff.sh` before `git ls-files -s`), and spec:199 plus spec:213. Spec:213 limits "stages nothing" to the reformat task ("The reformat task stages nothing; the launch step stages every changed path"); the plan widened it to every task at plan:28. V1 says so ("The source spec ... restricts the no-staging rule to the reformat task"); V2 gives the contradiction and a fix but not where it came from. Under the executor, a quoted constraint breach counts as blocking (impl:114, "a quoted breach is `quoted-constraint-breach`"), so a Blocking grade has a mechanical basis, not only a style one.
2. **It names the seven-path/evidence tension.** Plan:218 says the changes of Task 11 "touch only the seven listed paths"; plan:221 has Task 11 write a log; plan:229 says the decision record is "in this package". Whatever the grade, a literal reviewer reading plan:218 against plan:221 has a real question to ask. V2 files the same tension but builds it on a different, weaker mechanism (see weakness 2).
3. **Its grading follows the executor, not the plan author's tidiness.** The executor runs "sequential in source order" and "Unmarked = sequential" (impl:118); the plan has no `independent` marker. V1's Note on Task 8's dependency line (C-003) and its silence on Task 5 against Task 6 (C-005) both follow from that. Each of those V2 rows only fails under a scheduler that the executor does not use.
4. **Accurate adherence table for the earlier findings.** V1 lists all 11 earlier findings with plan lines (plan:122-124, :80-83, :223, :173/:221, :59, :62-64, :144/:174, :229/:235). I checked M7: plan:144 and plan:174 do carry the format checks the spec asks for (spec:201); I checked M8 to M11 at plan:229, :235. Spec:201 asks for format checks only, which is exactly what V1 accepts as resolved (see weakness 5).
5. **Fewer unverified inferences.** V1 states "No commands were run ... established from the plan text" and marks nothing as inferred from tool behaviour. V2 itself marks rows 2, 5 and 6 as `[INFERRED]` from tool knowledge, and its row 7 was rejected by its own calibrator as unsupported (V2 calibration note). Lower inference share is a correctness property for a pre-execution gate.
6. **It correctly leaves the unspecified probe-environment point as a non-defect** (plan:64, V1 Notes): the task defines the environment and leaves construction to the executor; V2 itself concludes the stderr check "catches this, so it is an executor trap, not a false pass" (V2 row 13) and files it only as a Note.

##### Weaknesses identified in V2 (each diff point, with a verdict and confidence)

Verdict key: "V1" or "V2" is the variant I judge right on the point; the number is my confidence in that verdict (50-99).

**C-001 / X-004 (staging contradiction, plan:28 against plan:59).** Both file it Blocking (Decision), same evidence. Tie on the defect. The grade: the fix is one sentence (V2's own proposal), so the calibrator thought Blocking overstated; but impl:114 makes an unfixed breach blocking at run time. Verdict: tie on existence (95), and Blocking is defensible (60). V1 adds the spec origin (spec:213) that V2 lacks.

**C-002 / X-002 (seven paths against the evidence log, plan:218 against plan:221).** V2 reads this as a risk that the log lands in the root `artifacts/` folder and gets staged. I checked `.gitignore`: line 86 is `*.log` (matches at any depth), and line 92 re-includes only `!.dev/tasks/**/*.log`. So `./artifacts/t11-vg4-forms.log` at the root is ignored and would not be staged, and V2's stated consequence ("the publish step ... would then stage a root `artifacts/` file") does not follow; V2's own evidence note ("no root `artifacts` entry") overlooks `*.log`. The `./` prefix also follows the plan's own convention (`source: ./source.md` at plan:3, and `./artifacts/decision-record.md` "in this package" at plan:229), so the base is the package. Against V1: the executor snapshot (impl:131-132) uses `git add -A` into a temporary index, so non-ignored untracked files are in the snapshot, and Q2 adds untracked touched files to the review package (impl:147); the package log is non-ignored (line 92). So whether plan:218 counts it is genuinely ambiguous (impl:140: touched files are "product paths, not the ledger"). V1 is right that the text is ambiguous; V1 is wrong to call it Blocking (the log is evidence, not a product path, and a one-line scope fix repairs it). Verdict: V1 on the existence of the ambiguity (75), V2 on the grade being below Blocking (70); V2's mechanism is wrong (80).

**C-003 / X-003 (Task 8 "Depends on: Task 1" but its check runs `scripts/ruff.sh`, plan:164, :174).** V2 says the check "passes only if tasks run in number order". The executor does run in source order (impl:118), and Task 2 precedes Task 8 in the file. So no run can fail on this. The omission is real as documentation; V1's Note fits. Verdict: V1 (80).

**C-004 / X-001 (line-356 locator breaks after the reformat; B4 resolved or not).** I verified the live file: line 356 is item 4 "VG-4 `uv run ruff format --check src/ tests/`"; the Python block before it (lines 97-154) has the trailing commas V2 names, and SKILL.md is itself one of the seven reformatted files (plan:212). The line moves. V2 is right and V1 missed it. Grade: the item is found by its `**VG-4**` text in one grep, so the calibrator's "overstated" is fair; Medium, not Blocking. Verdict: V2 on the fact (88), V2 on "B4 partly resolved" (75), Medium rather than Blocking (65).

**C-005 (Task 5's hook check on `tests/cli/eval/test_ban_import_rule.py` against Task 6's edit of the same file, plan:123, :130, :134).** The failure needs Task 6 to run before Task 5. The executor does not reorder (impl:118), and Task 5 comes first in the file. It is a latent hazard only if someone adds an `independent` marker. Verdict: V1 (70) for omitting it; V2's repair advice (use a file no task edits) is cheap and good as a Note.

**C-006 (the "no letter Z" check, plan:62).** V2's mechanism is sound: plan:50 requires the stderr line to name the file path, and a random `mktemp` directory name can hold an uppercase Z (about 15 percent for 10 random characters, V2's own `[INFERRED]` figure). But the executor chooses the temporary directory, and nothing forces `mktemp`. A flaky check, not a spec deviation. Verdict: V2 on the mechanism (70), Note-to-Medium grade; V1 missed a minor trap.

**C-007 (shellcheck fallback `uvx shellcheck-py ...`, plan:66).** `.pre-commit-config.yaml:119-123` shows the repository `shellcheck-py/shellcheck-py` with hook id `shellcheck`. That the PyPI package's executable is named `shellcheck`, not `shellcheck-py`, I know from tool knowledge, not from a file I read here (marked unverified). If so, V2 is right that the fallback fails. It is the fallback for the case where the hook repository cannot be fetched, so the primary command still works. Verdict: V2 (70), grade Note, not Medium.

**C-008 (expected observation "log shows ruff 0.17.7", plan:229 and :235, against spec:193 and :154).** Spec:193 says the job log "does not show the version", and plan:229's last sentence says the `lint` log "shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7". V2 is right about the text conflict, and that spec:154 expects the job "green". No check can fail on it (it is an expected observation in a record, plan:235), so Note. Verdict: V2 (70) on the fact; V1 missed it; grade Note (60).

**C-009 (no `ruff check` on the two edited test files; `import sys` possibly left unused, plan:136, :144).** I verified `sys` is used only at test_claude_process_adapter.py lines 437 and 468 (both replaced) besides the import at line 45. Task 6 says "Remove the `sys` import only if nothing else in the file uses it", so the removal is specified, and Task 11 runs `scripts/ruff.sh check src/ tests/` (plan:217), which catches an F401 miss. Spec:201 asks for format checks only. So there is no spec deviation and no unowned failure (Task 11 owns lint). V2's own calibrator marked it overstated. Verdict: V1 (65) for not raising; V2's point is a reasonable hardening Note.

**C-010 (spec rules with no check: no env override, writes nothing, no Markdown exclude, plan:52, :54, :157).** V2 is right that no bullet tests them directly (the Task 2 criteria test `cd`/`pushd` but not an env override). On the Markdown exclude, plan:20 is a global constraint that leaves lines 175 to 220 of `pyproject.toml` unchanged, and the executor's reviewer reads global constraints (impl:114), so a `*.md` entry would be a quoted-constraint breach in Task 7's review; Task 7's own bullet (plan:157) checks the narrower `[tool.ruff.format] exclude`. V2's observation that Task 11's seven-path check would not see a Task 7 edit is right. Verdict: V2 on missing checks (65); grade Note-to-Medium (55).

**C-011 (no method for the "clean copy of origin/integration", plan:223).** Plan:223 repeats spec:153 and spec:194 faithfully ("clean `origin/integration` copy"), so as a plan-against-spec audit there is no deviation. V2's hazard (an executor reflexively using `git worktree add`, which the project CLAUDE.md forbids for project worktrees, with exceptions for internal temporary checkouts) is real as advice. Verdict: V1 (60) on classification; V2 adds a useful Note.

**C-012 (documentation-file count three, spec:212).** I searched the plan for "documentation files", "three documentation": no match. V2 is right; the spec's note says to absorb it "when it costs nothing". Verdict: V2 (85), Note.

**C-013 (missing-uvx PATH setup omits `bash`, plan:64).** V1 judged it not a defect, V2 filed a Note and admits "the stderr check catches this". Verdict: tie; V2 slightly better for naming the trap (55).

**C-014 (README line numbers can shift, plan:197, :202).** I read `.github/workflows/README.md:18-23`: line 20 is a sub-bullet ("`ruff check` and `ruff format --check`"). If the edit adds a sub-bullet, lines 55, 58, 61 shift. Verdict: V2 (70), Note.

**C-015 (status of earlier findings).** V1: 10 resolved, M5 partly resolved. V2: 10 resolved, B4 partly resolved, M5 resolved but conflicting. V2 is right on B4 (see C-004). On M5, both say the same thing in different words; V1's "partly" is the more conservative label. Verdict: V2 on B4 (75); tie on M5.

**Structural, S-001 to S-003.** V2's row map is a genuine extra (U-004). Its higher calibrated C (0.80 against 0.69) reflects coverage_completeness 0.9 against 0.7; I do not dispute it. I note its citation_grounding (0.88) is below V1's (0.92) and its row 7 was marked unsupported.

##### Concessions

1. V1 missed C-004, the line-356 locator, and wrongly labelled B4 "Resolved". This is V1's largest miss (V2 U-001, rated High in the diff analysis); I accept that the plan author should fix it.
2. V1's Blocking on the seven-path/evidence-log tension (C-002) is overstated: the log is evidence, a one-line scope sentence repairs it, and the calibrator said "a wording ambiguity, not a blocker". I accept Medium.
3. V1 raised nothing on C-007, C-008, C-012 and C-014, and each of those is a true (if low-grade) defect. V1's coverage_completeness (0.7) and risk_surface_coverage (0.55) reflect that.
4. V1 has no recommendations section and gives little fix guidance; V2's rows give fixes (V1's actionability 0.55 against V2's 0.62).
5. V2's row map of spec section 9 is a valuable artifact V1 lacks. V1's adherence section covers the 11 earlier findings but not the 14 verification rows of section 9.
6. C-006 is a real flake risk that V1 did not see.

##### Shared assumptions

**A-001: QUALIFY.** The assumption says "the changes this task made" at plan:218 means a tracked-file diff against the executor's snapshot, so untracked package artifacts are outside it. That is only half supported. The snapshot is taken with `git add -A` into a temporary index (impl:131-132), so untracked, non-ignored files are in the start state, and ignored `.claude/` mirrors are outside it (correct). But Q2 runs `git diff "$start"` and then explicitly adds untracked touched files to the review package (impl:147), while "touched files" are "product paths, not the ledger" (impl:140). A package log under `.dev/tasks/` is non-ignored (`.gitignore:92`), untracked and not clearly a product path, so the executor's reading is genuinely open; this is the ambiguity behind C-002, and neither variant resolves it. Stated as an executor fact it needs the cited protocol lines, which neither card gave.

**A-002: ACCEPT.** The executor runs tasks "sequential in source order" and treats "Unmarked" as sequential (impl:118); the plan carries no `independent`, `parallel-ok` or `Independent` marker, and each task's acceptance criteria are reviewed at that task's own Q3 (impl:149). So V1's "sequential execution" is right and V2's "if they are scheduled by their dependency lines" describes a scheduler the executor does not have. Consequence: C-003 and C-005 are documentation or latent-hazard Notes, not failures. Caveat: if a future plan edit adds an `independent` marker, both rows would become real.

**A-003: ACCEPT.** Both reviewers read the live worktree (no snapshot, `reviewer_isolation: disabled`), and the executor will see the same files. I re-read the cited anchors live: SKILL.md:356 is the VG-4 item, `.gitignore:86` and `:92` are the `*.log` rule and its package re-include, and `import sys` is at test_claude_process_adapter.py:45. Low impact, as the diff analysis says; the only drift risk is that the plan is edited before execution, which would move plan line numbers (not source line numbers) for both cards.

### Variant 2 Advocate (reviewer 2, qa lens, opus class, calibrated C 0.80)

#### Round 1 advocate statement: variant-2-original (reviewer 2, qa lens, opus class, C 0.80)

Opponent: variant-1-original (reviewer 1, analyzer lens, haiku class, C 0.69).
Citation keys: plan:N = `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`; spec:N = `source.md` in the same folder. Other files are cited by path:line. Everything below was re-read live in this run (Read, Grep, Glob only; nothing executed).

##### Position summary

V2 finds more real defects than V1 and is the only card that maps all 14 verification rows of spec section 9 to plan bullets. Its best findings are the stale line-356 locator after the Task 11 reformat, the wrong fallback executable name for shell lint, and the log claim the spec says cannot be observed. V2 over-grades several rows (1, 2, 9, plus the Task 8 and Task 5/6 ordering rows) and misreads `.gitignore` in row 7, and I concede those below; V1 is accurate on what it reports but covers only 3 rows, and one of its two Blocking grades (the evidence log) is wrong.

##### Steelman (for V1)

The strongest version of V1's case is this. A pre-execution audit exists to stop an executor from failing or from being misled, not to list every untidy sentence. V1 reports only what it can pin to plan text and spec text, and it is right about the central defect. Its row 1 names the real root cause: the plan turned the spec's narrow rule into a wide one. Spec:213 says "The reformat task stages nothing; the launch step stages every changed path", while spec:199 requires `git add scripts/ruff.sh` before `git ls-files -s`. Plan:28 widened that to "No task stages or commits anything", which plan:59 then breaks. V1 cites both spec lines; V2 cites only spec:199.

V1 is also right that, under sequential execution, Task 8's missing dependency on Task 2 does not fail (plan:164, plan:174). The executor really does walk tasks in document order (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:92`, "Mix in document order → T1..TN"). V1 is right that the plan spells out the commands for both VG-4 forms in full at plan:221, so B4's substance (run both forms, check the exact quoted command at plan:173) is present. V1 is right that `bash` is a reasonable thing to leave for the executor to supply (plan:64), and that the machine-specific path at plan:142 is an observation, not a requirement. Finally, V1's small number of rows is a virtue: V2's 14 rows contain five or six that a careful executor would never trip over, and that noise is what the calibrator charged against V2's actionability (0.62).

V1's weak point, stated fairly: its row 2 (the evidence log versus the seven-path limit) is a real wording gap at plan:218, because plan:218 relies on an executor snapshot rule the plan never spells out. Raising it is defensible. Grading it Blocking is not (see weakness 2).

##### Strengths claimed

1. **The line-356 locator breaks after the reformat (V2 row 2, U-001), and I re-verified the mechanism.** Plan:221 tells the executor to take the two VG-4 forms "exactly as written on line 356" of the pr-submit `SKILL.md`, after Task 11 has reformatted that same file (plan:212, which lists `SKILL.md` as one of the seven paths). In the live file, line 356 is the VG-4 item today (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356`). But the file has an unformatted Python block above it. Lines 98-101 are an import with a magic trailing comma (`...reviewer_activity, route,` then `)`). Ruff's formatter puts each name of such an import on its own line, which adds about 7 lines for the 9 names. Line 145 (`raise ValueError("Codex findings signal without actionable root details")`, 16 spaces of indent plus 73 characters = 89 columns) is over the 88-column limit in `pyproject.toml:176`. Both effects sit before line 356, so VG-4 moves. The plan knows line numbers matter before the reformat (plan:166 says "apply this edit before that task") but not after it. V1 never raised this and marks B4 resolved.

2. **A complete map of spec section 9 (V2 Adherence summary table, U-004).** V2 maps each of the 14 verification rows (spec:142-155) to the plan bullet that checks it and says whether that bullet can pass where it sits. V1 has no such map; its "spec units" are only the 11 earlier findings. The map is what exposes the rows that are only partly covered: spec:149 (shell lint, fallback command), spec:150 (mode, conflicts with plan:28) and spec:154 (CI "green", missing from the plan's expected observation at plan:229).

3. **The shell-lint fallback names the wrong executable (V2 row 6, U-003).** The repository's own hook takes `id: shellcheck` from the `shellcheck-py` repository (`.pre-commit-config.yaml:119-123`). The PyPI package `shellcheck-py` installs a program called `shellcheck`, so `uvx shellcheck-py ...` at plan:66 asks uv to run a program named `shellcheck-py`, which that package does not provide (the working form is `uvx --from shellcheck-py shellcheck ...`). I did not run it (read-only rules), so this rests on how uv and that package are documented to behave; I put it at about 85-90%. It affects only the fallback path, which is why I grade it a Note-to-Medium item, not a blocker.

4. **The expected observation at plan:229 asks for something the spec says cannot be seen (V2 row 8).** Plan:229 and plan:235 want the decision record to say the pull-request `lint` job log "shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7". Spec:193 says that job log "does not show the version". The spec's own verification row also wants the job "green" (spec:154); plan:229 never says green. V1 marks B2 resolved without noticing that the resolution reintroduced the unobservable claim.

5. **Spec rules with no check (V2 rows 10 and 12).** Spec:212 asks the plan to "State the design's count of documentation files as three". I searched the plan for "three": the hits are plan:53, :134, :136, :184 and :229, none of which is a documentation-file count, so row 12 holds. The three rules of row 10 (no environment override, spec:39; writes nothing, spec:46; no Markdown exclude, spec:15) appear in plan:22, plan:52, plan:54 and plan:20 as statements but have no acceptance bullet. That is a genuine coverage gap, even though (see concessions) the global constraints partly cover it.

6. **A latent flake in the launcher check (V2 row 5).** Plan:62 demands "no letter `Z`" in a stderr line that, by plan:50, also names the file path. A path under `mktemp -d` has a random 8-10 character suffix drawn from letters and digits, so an uppercase Z has roughly a 12-15% chance of appearing (1 minus (61/62) to the power 10 is about 15%). It is a flaky check only if the executor uses a randomly named directory; I concede this below.

7. **Grounding.** V2's 14 rows each carry plan:N and file:line citations, and I re-read the key ones: `.gitignore:86` and `:92`, `pyproject.toml:196-197` (lint rules `E, F, I, N, W, TID`), `tests/cli/eval/test_claude_process_adapter.py:45, :437, :468` (the only uses of `sys`), `.github/workflows/README.md:20, :55, :58, :61`. All matched. V2's claim on the single-source row (spec:144) also holds: `0\.1[5-9]\.[0-9]+` over `pyproject.toml`, `.pre-commit-config.yaml`, `Makefile` and `.github/workflows` matches only `.pre-commit-config.yaml:131` and `pyproject.toml:54` today (both removed by Tasks 5 and 7), and `^\s+(uvx )?ruff ` matches only `test.yml:102` and `:106` (both changed by Task 3).

##### Weaknesses identified in V1

1. **Thin coverage.** V1 reports 3 rows and audits 11 spec units (the earlier findings only). The calibrator scored its risk-surface coverage at 0.55 and its coverage at 0.7. It never maps the 14 verification rows of spec section 9, so it cannot say, for example, that spec:149 and spec:154 are only partly delivered. Its Notes line says it "checked ... task-local acceptance timing, launcher checks, hook checks" (V1 Notes) but lists no result for any of them beyond "resolved".

2. **Its second Blocking finding (C-002) is wrong.** V1 says Task 11 cannot satisfy plan:218 because the evidence log at plan:221 "is not one of the seven paths". The executor's rules say otherwise. "Touched files" are "product paths, not the ledger" (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:140`), and the managed ledger directory is the package's `artifacts/` folder (SKILL.md:18). The diff is `git diff "$start"` (SKILL.md:145), a comparison of a tree with the worktree that does not list untracked files. The plan itself uses `./artifacts/` to mean the package folder: plan:229 says "Write `./artifacts/decision-record.md` in this package", and plan:3 uses `./source.md` the same way. Plan:238 says Task 12 changes nothing outside `./artifacts/`. A package-folder log therefore sits outside the seven-path check by construction. V1's own calibrator note says the same ("the evidence log lives in the package artifacts folder and the snapshot diff is a tracked-source diff, so it is a wording ambiguity, not a blocker"). V1 did not look up the executor rule that decides the question (see A-001).

3. **V1 marks B4 "Resolved" without checking the locator it relies on (C-004, X-001).** It cites plan:173 and plan:221 but not the fact that plan:212 reformats the file whose line 356 plan:221 names. See Strength 1.

4. **V1 cites spec:193 for B2 but misses that plan:229 contradicts it (C-008).** Its B2 line lists "plan:80-83, plan:229, plan:235; spec:193" and says "Resolved". Spec:193 says the job log "does not show the version"; plan:229 expects the log to show "ruff 0.17.7". It also does not compare the record's expectation with spec:154 (CI "green").

5. **No fix for either Blocking finding.** V1 says the staging conflict needs a decision but proposes no repair; the calibrator gave it recommendation_actionability 0.55 and noted "no recommendations section". V2 states the fix (an explicit exception at plan:28 for the single `git add`).

Verdict on each disputed point (which variant is right, and how sure I am):

- **C-001 staging contradiction (plan:28 against plan:59).** Both are right that it is a real defect (97%). V1 gives the better root cause (spec:213 limits the no-staging rule to the reformat task); V2 gives the fix. Grade: both say Blocking, and I think that is defensible, not only because the calibrator disagreed on severity. Plan:28 is a global constraint that the reviewer receives (`/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:356`, `{global_constraints}`), and a breach of a quoted constraint is blocking under SKILL.md:141. Task 2's acceptance bullet cannot be met without breaking it. A one-sentence repair makes it cheap to fix, not non-blocking. 60% Blocking, 40% Medium; no winner between the variants on grade.
- **C-002 / X-002 seven-path check against the evidence log.** Neither is fully right. V1 is wrong that the task cannot pass (80%). V2's mechanism is wrong too (see concession 1), but V2's grade (Medium, hedged with "could") is closer, and the residual truth is a Note: plan:221 does not say "in this package" where plan:229 does. Verdict: V2 closer, 75%.
- **C-003 / X-003 Task 8 dependency line.** Both agree on the facts (plan:164 says Task 1, plan:174 calls the launcher made in Task 2). Under document-order execution (A-002) V1's Note is the better grade (70%). V2's Medium is overstated. The finding is still a real deviation from spec:210, which asks that any dependency the plan relies on be declared.
- **C-004 line-356 locator.** V2 right (85%) on the fact. The grade is Medium, not Blocking, because plan:221 also writes both commands out in full, and a grep for "VG-4" finds the item wherever it moved.
- **C-005 Task 5 and Task 6 share a file with no ordering edge.** V2 is right on the fact (95%: plan:100 and plan:130 both depend only on Task 2; plan:123 asserts a clean `git status` on `tests/cli/eval/test_ban_import_rule.py`; plan:134 edits it). In document order Task 5 runs first, so it passes. A Note (70%), and V1's silence costs it little.
- **C-006 "no letter Z" check.** V2 right that the check is fragile (65%). It fails only for a random temporary name containing Z; a fixed name or a check on the value part passes. A Note to low Medium.
- **C-007 shellcheck fallback name.** V2 right (85%). Fallback path only, so Note-to-Medium.
- **C-008 expected observation at plan:229.** V2 right on the facts (75%); spec:193 says the log does not show the version. Note, because it is text in a record, not an acceptance bullet of a file-changing task.
- **C-009 `import sys` and no lint run in Task 6.** V2 right on the facts (`sys` is used at test_claude_process_adapter.py:437 and :468 only, both replaced; F is selected at `pyproject.toml:197`, so F401 would fire). But the plan says "Remove the `sys` import only if nothing else in the file uses it" (plan:136), and Task 11's `check src/ tests/` catches a miss (plan:217). M7 (spec:201) asks for format checks, not lint. So this is a Note (70%), and my row-9 grade was overstated.
- **C-010 spec rules with no check.** V2 right that no bullet tests them (70%), but plan:20 and plan:22 are global constraints that the per-task reviewer receives (qa.md:356), so a Markdown exclude would be caught as a constraint breach. Note.
- **C-011 clean copy of `origin/integration`.** V2 right that the method is unnamed (75%), but spec:153 and spec:194 leave it unnamed too, so the plan mirrors the spec. Note; it matters only if `make test` has remaining failures.
- **C-012 documentation-file count.** V2 right (90%): spec:212 asks for the count three, and the plan states none (searched). Note.
- **C-013 `bash` missing from the no-`uvx` PATH.** V1 right that it is not a defect (60%): plan:64 says "the executables the script itself calls", and a literal executor includes `bash`. V2 itself says the stderr check catches the mistake. Not worth a row.
- **C-014 README line numbers.** V2 right on the facts (75%): plan:197 edits line 20, which will also match the grep at plan:202 (the bullet says it "hits lines 55, 58 and 61", which a superset satisfies). Trivial Note.
- **C-015 status of earlier findings.** Counts agree (11 each). The only difference is how B4 and M5 are labelled; see X-001.
- **X-001 B4 resolved or partly resolved.** V2 55%. The substance of B4 (the exact command checked at plan:173, both forms run at plan:221) is present, which is V1's point. But the cross-check "taken exactly as written on line 356" cannot be executed literally after the reformat, so "partly resolved" is the more accurate label.
- **X-002.** See C-002: V2 closer, 75%.
- **X-003.** See C-003: V1 closer on grade, 70%.
- **X-004 staging blocking or not.** Same grade from both. I hold Blocking at 60% for the reason under C-001, and V2's fix (an exception at plan:28) matches spec:213.

##### Concessions

1. **Row 7 misreads `.gitignore`; it is unsupported as written.** I read `.gitignore` lines 84-92. Line 86 is `*.log`, which ignores a `*.log` file at any depth, including a root `artifacts/t11-vg4-forms.log`. Line 92 (`!.dev/tasks/**/*.log`) re-includes the package log, with the comment at line 90 saying `.dev/tasks/` is always staged. So a root-level log would be ignored, not staged, and it would not appear in the tracked-source diff either. My claim that "the publish step ... would then stage a root `artifacts/` file" is false for this file name. Also, `./artifacts/` is package-relative in this plan (plan:229, plan:238; `./source.md` at plan:3). What survives of row 7 is a Note: plan:221 does not say "in this package" where plan:229 does.
2. **Rows 1, 2 and 9 are overstated.** Row 1: the repair is one sentence (though I still hold the finding is blocking in effect; see C-001 above). Row 2: plan:221 writes both commands out in full, so an executor that cannot find them on line 356 can still run them; it is Medium, not Blocking. Row 9: Task 11 runs `check src/ tests/` and `check .` (plan:217), and M7 (spec:201) asked only for format checks; Note.
3. **Row 5 depends on how the temporary directory is named.** The flake needs a random name with an uppercase Z (about 12-15% for `mktemp -d`). A fixed name or a check on the value text alone passes. Note to low Medium.
4. **Rows 3 and 4 (and V2's C-003/C-005 grades) are too high under document-order execution.** The executor walks tasks in document order (SKILL.md:92), reads no `Depends on:` line (a search of `/home/coder/.claude/skills/sc-implement-protocol` for "Depends on" finds nothing), so Task 8's launcher call and the Task 5/6 shared file pass in file order. Both are Notes. V1's Note for Task 8 is the better grade.
5. **Rows 10 and 11 are mostly covered or mirror the spec.** The global constraints (plan:20, plan:22) are handed to the reviewer (qa.md:356), so a Markdown exclude or an environment override would be caught as a constraint breach; spec:153 and spec:194 do not name a clean-copy method either. Both are Notes.
6. **Rows 12, 13 and 14 are not divergences from the spec.** They are plan-quality observations. Row 13 I flagged myself as "an executor trap, not a false pass", and V1's decision not to raise it is reasonable. Labelling all 14 rows "Drift" blurs the classification.
7. **Several of my findings rest on [INFERRED] tool behaviour** (ruff's exact line shift, the `shellcheck-py` executable name, the temp-name odds). In this run I confirmed the source lines that drive them (SKILL.md:98-101 and :145, `.pre-commit-config.yaml:119-123`) but did not and could not run the tools.
8. **Net effect on severity.** Of my 14 rows I would now keep one as Blocking in effect (row 1) and two as Medium (row 2, and row 8 only if the owner wants the record to be literally true); the other eleven are Notes. V2's headline "2 Blocking, 9 Medium, 3 Note" should read about "1 Blocking, 2 Medium, 11 Note". V2 still finds more genuine defects than V1; the gap is in grading, not in finding.

##### Shared assumptions

**A-001: QUALIFY.** The assumption is that "the changes this task made" at plan:218 means the tracked-file difference from the executor's task-start snapshot, so untracked package artifacts and ignored `.claude/` mirrors are outside it. I read the executor protocol and it mostly supports this, with two conditions. For: the snapshot is a tree built from HEAD plus tracked diffs plus non-ignored untracked files in a temporary index (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:131-132`); the diff is `git diff "$start"` (SKILL.md:145), which does not list untracked files; "touched files" are "product paths, not the ledger" (SKILL.md:140), and the package `artifacts/` folder is the ledger directory (SKILL.md:18). `make sync-dev` writes only ignored mirrors, so they stay out too. Conditions: (a) SKILL.md:147 and `refs/qa.md:9` add the full contents of untracked files "in the touched set" to the reviewer's package, so an untracked evidence file written to a repository path (not the ledger directory) would be seen and could be called a seventh-path breach; (b) the plan never says any of this, and plan:221 says only `./artifacts/`, whereas plan:229 says "in this package". So the assumption holds for a log written to the package folder, which is the plan's evident intent (plan:229, plan:238), and fails for a log written elsewhere. It also does not cover tracked files that `make test` may rewrite (`.github/workflows/README.md:17` says `tests/cli/test_verify_sync_hooks.py` "rewrites hook files in place"); I could not verify which files, so that stays an open risk. A one-clause fix at plan:218 (name the package `artifacts/` folder as outside the check) would remove the need for the assumption.

**A-002: ACCEPT.** The assumption is that each acceptance bullet runs at the end of its own task, in file order, by the `/sc:implement` executor. The protocol supports it: tasks are enumerated "in document order → T1..TN" (SKILL.md:92), the ledger is re-read at each iteration to find the next unfinished task (SKILL.md:126), Q0 to Q8 are per-task steps, and a search of the protocol folder for "Depends on" finds no use of dependency lines to reorder tasks. The consequence, which I accept against my own card: Task 8's launcher call (plan:174) and the Task 5/6 shared file (plan:123, plan:130) pass in file order, so C-003 and C-005 are Notes. The `Depends on:` lines still matter as documentation (spec:210 asks for them), so the Task 8 omission stays a small real deviation.

**A-003: ACCEPT.** The assumption is that the reviewers' reading of the live worktree equals what the executor will see. I read the live files in this run and they agree with the lines both cards cite (for example `SKILL.md:356`, `pyproject.toml:196-197`, `.pre-commit-config.yaml:119-134`, `.gitignore:86` and `:92`, `.github/workflows/README.md:20, :55, :58, :61`), and `git status` at the start shows only untracked `.dev/` and `docs/memory` paths, so no tracked file has local edits. I could not check `reviewer_isolation: disabled` directly. One limit: the plan's line anchors hold only up to the Task 11 reformat, which is what C-004 is about; that is a defect inside the plan, not a gap between the reviewers' view and the executor's.

## Round 2: Rebuttals

### Variant 1 Advocate (rebuttal)

#### Round 2 rebuttal: advocate for variant-1-original (reviewer 1, analyzer lens, haiku class, C 0.69)

Opponent: variant-2-original (reviewer 2, qa lens, opus class, C 0.80).
Citation keys: plan:N = `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`; spec:N = `source.md` in the same folder; impl:N = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; qa:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md`; mw:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`.
Method: Read, Grep and Glob only; nothing executed. Every line cited below was re-read live in this round.
Grade scale used: Blocking = the plan cannot be executed as written without breaking a stated rule or failing a stated check; Medium = a real defect that an executor will probably meet; Note = low-risk wording, hardening or latent hazard.

##### 1. The executor facts you asked me to re-verify

**How global constraints reach the per-task reviewer.**
- The plan's `## Constraints` section is plan:17-28, and plan:28 ("No task stages or commits anything. The step that publishes the work stages every changed path ...") is a bullet inside it. So plan:28 is a global constraint in the executor's sense.
- impl:114: "Global constraints (a quoted breach is `quoted-constraint-breach`, `refs/qa.md`): `## Constraints` / `## Out of scope` / `## Non-goals` / `## Non-negotiable`." impl:138 (Q0): "Read Ti text + AC ids + global constraints." qa:325 puts `Global constraints: {global_constraints}` into every reviewer prompt, and qa:356 says "`{global_constraints}`: the plan's constraint sections".
- qa:52: `quoted-constraint-breach` is yes when "The diff violates a parent `## Constraints` ... item or an explicit task instruction ..., and the reviewer can quote that text". qa:41 and qa:81: any confirmed `yes` is `blocking`. So a breach of plan:28 is blocking if it is detected as a breach.

**What round 1 on both sides left out (new).**
- qa:9: the reviewer's input is "the task brief (Ti text + AC ids + global constraints) and the diff (`git diff "$start"` vs the Q0 snapshot, plus full contents of untracked files in the touched set ...)". impl:145 defines that diff as tree-ish against worktree. Staging is a change to the Git index, and it appears in no diff line. So a reviewer given only the brief and the diff cannot see that Task 2 ran `git add scripts/ruff.sh`. The B4 route (qa:52) therefore fires only if the reviewer inspects Git state on its own, which the contract does not give it.
- The route that does fire reliably is the other direction: an executor that obeys plan:28 cannot produce the output plan:59 requires (a `100755` line from `git ls-files -s` needs the file in the index), which is `ac-outcome-missing` = yes (qa:49), a blocker.
- mw:36 shows the executor itself stages `.dev/tasks/` ("`.dev/tasks/` is always staged (`git add .dev/tasks`)"). That is the executor, not a task, so it is not a breach of plan:28, but it shows plan:28 is stricter than the protocol it runs under.

**Depends-on lines and order.** impl:100: "Ignore MDTM fields (`depends-on`, `agent:`, `wave:`, `compliance:`) except `independent`." impl:118: "Default sequential in source order ... Unmarked = sequential." A search of the whole protocol folder for "Depends on" finds nothing. The plan has no `independent` marker. So A-002 is confirmed as an executor fact, and `Depends on:` lines never reorder anything.

**Where `./artifacts/` points.** mw:33: "Task-owned evidence and delegate output live under `<pkg>/artifacts/` and are cited as `./artifacts/<file>:<line>`." This plan is managed (plan:2 is `schema: workflow-plan/1.2`, and its package folder holds `source.md`). impl:140: touched files are "product paths, not the ledger". This decides C-002 (section 2 below).

##### 2. Point-by-point positions

Format: winner (confidence), grade I now hold, status. "AGREED" means both advocates name the same winner and grade in their round 1 text (V2's statements are in `round1-advocate-2.md`, "Verdict on each disputed point" and "Concessions") and I accept it.

###### Content differences

**C-001 / X-004 staging contradiction (plan:28 against plan:59).** Both variants (95 on the defect). Grade: Blocking (Decision), 55; the alternative is Medium, 45. AGREED on Blocking (V2 says 60), with the mechanism corrected.
- New evidence: section 1 above. V2's round 1 claim that the breach is blocking "under SKILL.md:141" (impl:141 only says a drive-by file is blocking when a confirmed `quoted-constraint-breach` applies) and my own round 1 cite of impl:114 both stop short: neither shows the breach is visible to the reviewer. The visible failure is the other branch: obey plan:28 and the mode check at plan:59 cannot be met. The spec origin is also new for V2 to adopt: spec:213 limits "stages nothing" to the reformat task, and plan:212 repeats that limit for Task 11 ("This task stages nothing"), so plan:28 widened the spec for no reason.
- Why not Medium: an executor must choose which written rule to break, and one sentence at plan:28 cures it. Why not higher confidence: a likely run (follow the AC, stage, reviewer sees only a clean diff) completes without a halt.
- Fix to carry into the merge: at plan:28 add "except the one `git add scripts/ruff.sh` that Task 2's mode check needs".

**C-002 / X-002 seven-path check against the evidence log (plan:218, plan:221).** Neither variant is right. Grade: Note (a missing "in this package" at plan:221), 70. AGREED with V2's final position (Note; V2 says "V2 closer, 75%" only because of the grade).
- I withdraw Blocking. New evidence: mw:33 defines `./artifacts/<file>` as `<pkg>/artifacts/` for task-owned evidence in a managed run, and impl:140 excludes the ledger from touched files. The log therefore sits outside the "seven listed paths" by the executor's own definition. My round 1 position (the check is ambiguous) was too weak: in a managed run it is not ambiguous.
- V2's root-folder risk fails for the reason V2 conceded: `.gitignore:86` is `*.log` and `.gitignore:92` is `!.dev/tasks/**/*.log`, so a root `artifacts/t11-vg4-forms.log` would be ignored and unstaged, and the package log is un-ignored.
- Residual: plan:221 does not say "in this package" where plan:229 does. A one-clause edit removes any doubt for a reader outside the managed protocol.

**C-003 / X-003 Task 8 dependency line (plan:164, plan:174).** V1 on grade (80). Grade: Note. AGREED (V2: "V1 closer on grade, 70%", "Note").
- New: impl:100 and impl:118 (section 1) prove no executor run can fail on it. The omission is still a real, small deviation from spec:210 ("Any task that adds a dependency edge the plan relies on says so with a `Depends on:` line"), because plan:174 relies on the launcher from Task 2. So both are right on the facts and V1 is right on the grade.

**C-004 / X-001 line-356 locator after the reformat (plan:221, plan:212).** V2 (88). Grade: Medium, 70. AGREED (V2 round 1: "Medium, not Blocking"; V2's card said Blocking, so the card's grade is rejected by both advocates).
- I re-read the live `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: line 356 is today "**VG-4** `uv run ruff format --check src/ tests/` ..."; the Python fence at lines 97-154 has magic trailing commas at lines 100, 112, 116, 137 and 141, and line 145 is 16 spaces plus 73 characters (89 columns) against the 88 limit at `pyproject.toml:176`. plan:212 lists this file among the seven that Task 11 formats, and says ruff 0.17.7 formats the Python blocks in the Markdown. So the VG-4 item moves down by roughly ten lines.
- New: the "line 356" locator is the plan author's own addition. spec:195 (B4) says "the exact quoted command sits in the skill file" and the reformat task "runs the skill's two forms exactly as written", with no line number, so the defect is a plan-introduced anchor, not a spec requirement. plan:221 spells both commands out in full and the item is found by its `**VG-4**` text, so a run can recover: Medium.
- Fix: replace "on line 356" at plan:221 by "the VG-4 item (the line that begins `**VG-4**`)". plan:173 and plan:175 run before the reformat and stay valid.

**C-005 Task 5's hook check and Task 6's edit of the same test file (plan:123, plan:130, plan:134).** V2 on the fact (95), V1 on the grade. Grade: Note, 75. AGREED (V2: "A Note (70%)").
- New: impl:118 plus the absence of an `independent` marker (section 1). Task 5 comes first in the file and the file is clean at that moment (the start-of-session git status lists only untracked `.dev/` and `docs/memory` paths), so the check passes. It is a latent hazard only if someone later adds a parallel marker.

**C-006 "no letter Z" in the launcher's stderr line (plan:62, plan:50).** V2 on the mechanism (70). Grade: Note, 55. STILL OPEN on the margin only (V2: "Note to low Medium").
- New evidence: the flake depends on how the executor names its temporary directory. GNU `mktemp -d` draws 10 characters from 62 letters and digits (about 15 percent chance of an uppercase Z); a Python `tempfile` name is lowercase letters, digits and underscore (no Z) [from tool knowledge, not read here]. An executor that hits the flake sees the Z in the path itself and can rerun. A one-clause fix (check the value text, or a character that cannot occur in a path) closes it.

**C-007 shellcheck fallback `uvx shellcheck-py ...` (plan:66).** V2 (80 on the fact). Grade: Note, 60. STILL OPEN on the margin only (V2: "Note-to-Medium").
- I could not verify the executable name: `.pre-commit-config.yaml:119-123` shows only the repository `shellcheck-py/shellcheck-py`, `rev: v0.9.0.6`, hook `id: shellcheck`, and a search of `/home/coder/.cache` for `shellcheck_py*` found nothing to read. The claim rests on how uv and the package are documented, as V2 admits ([INFERRED]).
- Why Note: it is the fallback after the primary command; the AC at plan:66 is met by the primary; an executor that sees the fallback fail can pick `uvx --from shellcheck-py shellcheck`.

**C-008 expected observation "log shows ruff 0.17.7" (plan:229, plan:235; spec:193, spec:154).** V2 (75). Grade: Note, 60. AGREED (V2's verdict line: "Note, because it is text in a record"). V2's concession 8 hedges to Medium "only if the owner wants the record to be literally true"; I take the verdict line as V2's position.
- New: plan:229 can be read two ways ("shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7": the version may be the version applied, not a printed string). spec:193 says the job log "does not show the version", so the literal reading conflicts. It is a clause in a record that no AC can fail (plan:235 only requires that the open item be named). I also concede I marked B2 "Resolved" without catching it; B2 is resolved with a residual wording conflict.
- Fix: say "the `lint` job on the pull request is green and runs `scripts/ruff.sh` in both ruff steps"; drop "at ruff 0.17.7".

**C-009 no `ruff check` on the two edited test files; `import sys` (plan:136, plan:144).** V1 for not raising it above Note (65); V2's point is sound hardening. Grade: Note, 65. AGREED (V2 conceded Note, 70).
- Re-verified: `sys` appears in `tests/cli/eval/test_claude_process_adapter.py` only at line 45 (import) and lines 437 and 468 (`sys.executable`); plan:136 replaces both uses and removes the import "only if nothing else in the file uses it", a condition that holds. New point in V2's favour: a missed removal would surface as F401 in Task 11's lint run (plan:217), where fixing it would lie outside the seven paths of plan:218. That makes a miss costlier than V1 assumed, but it still needs an executor to ignore a stated condition, so I keep Note.

**C-010 spec rules with no direct check (plan:20, plan:22, plan:52, plan:54, plan:157).** V1's silence is defensible; V2's observation is true but covered (70). Grade: Note, 65. AGREED (V2: "Note").
- New: all three rules are protected by the review contract, not by an AC bullet. plan:20 and plan:22 are in `## Constraints` and reach the reviewer (section 1); plan:52 ("There is no environment-variable override of the version") and plan:54 ("The script writes nothing into the repository") are explicit task instructions, which qa:52 also lists as a B4 anchor. A `*.md` entry in `[tool.ruff] extend-exclude` would be a diff line inside lines 175 to 220 of `pyproject.toml`, which plan:20 says stay unchanged, so Task 7's reviewer sees it. V2's point that Task 11's seven-path check cannot see a Task 7 edit is true but not needed.

**C-011 no method for the "clean copy of origin/integration" (plan:223).** V1 on classification (65), V2 on usefulness. Grade: Note. AGREED (V2: Note, 75).
- New: spec:153 and spec:194 name no method either, so the plan copies the spec. The project `CLAUDE.md` allows raw `git worktree add` only for four named internal cases, so an executor reflex to use it would break the rule; a one-clause hint (`git archive origin/integration` into a fresh `/tmp` directory) is cheap.

**C-012 documentation-file count "three" (spec:212).** V2 (90). Grade: Note. AGREED.
- Re-verified by search: no line of the plan states a count of documentation files (the plan's "three"/"four" hits are plan:53, :134, :136, :150, :184, :229 and none counts documentation files). spec:207 introduces the notes as ones the plan "should also absorb ... when it costs nothing", which is why it is a Note.

**C-013 `bash` missing from the no-`uvx` PATH setup (plan:64).** Tie; at most a Note (60). AGREED that it earns no row of its own (V2 round 1: "Not worth a row"). Grade: Note or nothing.
- The check "its stderr line contains `uv`" (plan:64) catches a PATH without `bash` as a failure with no "uv" in the message, so it cannot false-pass.

**C-014 README line numbers can shift (plan:197, plan:202).** V2 (75). Grade: Note. AGREED.
- plan:202 says the grep "hits lines 55, 58 and 61", and a superset (line 20 now also names `scripts/ruff.sh`) satisfies a "hits" test; the only fragility is the line numbers themselves.

**C-015 status of earlier findings.** V2 (75). Grade: Note (label only). AGREED.
- Correct combined table: nine findings resolved (B1, B2 with the C-008 wording residual, B3, M6 with the C-006 flake residual, M7, M8, M9, M10, M11), B4 partly resolved (the line locator, C-004), M5 partly resolved (the staging conflict, C-001). V1's "10 resolved, M5 partial" missed B4; V2's "M5 resolved but conflicting" and V1's "M5 partly resolved" are the same finding in two labels.

###### Contradictions

**X-001 B4 resolved or partly resolved.** V2 (75): "Partly resolved". Grade: Medium. AGREED (V2 gives 55 on "partly"; same direction).
**X-002** is C-002: Note, V2 closer on grade, both mechanisms wrong. AGREED.
**X-003** is C-003: V1 on grade, Note. AGREED.
**X-004** is C-001: Blocking, 55. AGREED on grade.

###### Structural differences

**S-001 section set.** V2 (80). Grade: Note. AGREED. V2's row map of the 14 verification rows of spec section 9 is a real extra and should go into the merge. Having re-read spec:140-155 against it, I found no row the map mislabels except row 8 (see C-008) and row 12 (spec:153, which the plan carries but without a method, see C-011).

**S-002 size and grading detail.** V2 on coverage (85), V1 on restraint (65). Grade: Note. AGREED on method. After the joint re-grade the table is: 1 Blocking (C-001), 1 Medium (C-004), the rest Notes (C-002, C-003, C-005, C-006 to C-014). V2's headline "2 Blocking, 9 Medium, 3 Note" is rejected by both advocates (V2 round 1 concession 8 says "about 1 Blocking, 2 Medium, 11 Note"; the only difference from mine is the hedged C-008). V1's 3 rows (2 Blocking, 1 Note) is rejected by me: one Blocking was wrong (C-002) and 11 real defects were missing.

**S-003 calibration block.** V2 (75) on the higher C. Grade: Note. AGREED. The calibrator charged V1 for coverage (risk_surface_coverage 0.55) and charged V2 for overstated rows 1, 2 and 9 and unsupported row 7. My re-check agrees with both charges: V1 missed C-004 and C-007 to C-014; V2's row 7 (root `artifacts/`) is wrong by `.gitignore:86` and `:92`, and V2's rows 1, 2 and 9 were Blocking, Blocking and Medium and are now Blocking (kept), Medium and Note.

###### Unique contributions and shared assumptions

- **U-001 to U-005, U-007 (V2).** U-001 line-356 locator: valid, Medium. U-002 Task 5 and 6 shared file: valid, Note. U-003 shellcheck fallback: valid on the fact (I could not verify), Note. U-004 row map: valid, keep. U-005 Markdown-exclude loophole: valid as a gap in the bullets, but covered by plan:20 and the review contract, so Note, not "High". U-007 clean-copy method: valid, Note.
- **U-006 (V1).** My evidence-log row is withdrawn as a finding (see C-002).
- **A-001: ACCEPT, now resolved.** "The changes this task made" at plan:218 means the Q2 diff (impl:145) over the task's touched files, which are "product paths, not the ledger" (impl:140), and the package's `./artifacts/` is the ledger and task-owned evidence folder (mw:33). So untracked package artifacts and ignored `.claude/` mirrors are outside it. V2's condition (a) (an untracked evidence file at a repository path would join the review package, qa:9) does not apply to a log under `<pkg>/artifacts/`. The residual risk V2 listed as unverified (that `make test` leaves tracked files rewritten) is lower than stated: `tests/cli/test_verify_sync_hooks.py` replaces files only inside context managers that restore the original in `finally` (lines 69-77, 91-118 of the live test file), so a run that finishes leaves them unchanged.
- **A-002: ACCEPT.** Verified at impl:100 and impl:118 (section 1).
- **A-003: ACCEPT.** I re-read the cited anchors live (`SKILL.md:356`, `.gitignore:86` and `:92`, `import sys` at line 45 of the test file, `.pre-commit-config.yaml:119-123`) and they match. I could not check `reviewer_isolation: disabled`.

##### 3. Response to V2's concessions and criticisms of V1

- V2 concession 1 (row 7 misreads `.gitignore`): accepted; it matches my round 1 check and section 2 C-002.
- V2 concessions 2 and 4 to 6 (rows 1 to 4, 9 to 14 over-graded or not spec divergences): accepted as to grade; I keep C-001 at Blocking at lower confidence than V2's card. I add one correction to concession 6: row 12 (C-012) is a real, if soft, deviation from a spec note (spec:212), so it stays a Note and not "not a divergence"; rows 13 and 14 are plan-quality remarks and I agree they are not spec drift.
- V2 concession 3 (row 5 depends on the temporary-directory name): accepted; I add the `mktemp` against Python `tempfile` difference.
- V2 weakness 2 (C-002 Blocking wrong): accepted and strengthened by mw:33.
- V2 weakness 3 (B4 resolved without checking the locator): accepted (C-004, X-001).
- V2 weakness 4 (B2 resolved while plan:229 reintroduces the unobservable claim): accepted (C-008).
- V2 weakness 1 (thin coverage) and weakness 5 (no fix text): accepted; this round adds a fix line for C-001, C-004 and C-008.
- Still contested: V2's steelman claim that a missed trap "halts a `/sc:implement` run". For C-003, C-005, C-006, C-007, C-009 to C-014 no stated rule of the executor halts on them (impl:118, qa:81), which is why I hold them at Note.

##### 4. Updated assessment

**Agreed (both advocates, same winner and grade):** C-001/X-004 (Blocking, both at 55-60 percent), C-002/X-002 (Note, neither original grade right), C-003/X-003 (Note, V1 on grade), C-004/X-001 (Medium, V2 on fact), C-005 (Note), C-008 (Note), C-009 (Note), C-010 (Note), C-011 (Note), C-012 (Note), C-013 (no row), C-014 (Note), C-015, S-001, S-002 (method), S-003, A-001 to A-003.

**Still open (margin only, no winner dispute):**
1. **C-001 grade, Blocking against Medium (55/45).** Agreed in name, weakly. Evidence that would close it: whether the Task 2 reviewer subagent is given anything beyond the brief and the diff (qa:9 says no) so it can see the index; or a run of Task 2 under the executor showing whether the executor follows plan:59 or plan:28. If the reviewer cannot see staging and the executor follows the AC, the practical grade is Medium and only the spec drift (spec:213) remains.
2. **C-006 grade, Note against low Medium.** Evidence: how the executor names the temporary directory (a `mktemp` name can hold `Z`; a Python `tempfile` name cannot). A one-clause rewrite of plan:62 removes the question.
3. **C-007 grade, Note against Medium.** Evidence: the real executable name of the PyPI package `shellcheck-py` (not readable with the allowed tools). If it is `shellcheck`, the fallback fails as written and is a true but low-risk defect; the primary command at plan:66 still satisfies the AC.

**Points where my position changed from round 1:** C-002 from Blocking to Note (mw:33, impl:140); C-004 and X-001 from "not raised, resolved" to Medium and "partly resolved"; C-008 from "resolved" to a Note-level wording conflict; C-001 mechanism narrowed (qa:9 and impl:145: staging is not in the diff); C-006 narrowed to the `mktemp` case; C-009 and C-010 kept at Note with new reasons (F401 would land outside plan:218's seven paths; qa:52 lists explicit task instructions as an anchor).

### Variant 2 Advocate (rebuttal)

#### Round 2 rebuttal: advocate for variant-2-original (reviewer 2, qa lens, opus class, C 0.80)

Opponent: variant-1-original (reviewer 1, analyzer lens, haiku class, C 0.69). I am answering `round2-advocate-1.md`.
Citation keys: plan:N = `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`; spec:N = `source.md` in the same folder; impl:N = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; qa:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md`; mw:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`.
Method: Read, Grep and Glob only; nothing executed. Every line cited below was re-read live in this round. Where a fact comes from my knowledge of a tool and not from a file, I say so.
Grade scale (same as advocate 1): Blocking = the plan cannot be executed as written without breaking a stated rule or failing a stated check; Medium = a real defect an executor will probably meet; Note = low-risk wording, hardening or latent hazard.

##### 1. Executor facts, re-read live

**How global constraints reach the per-task reviewer (confirmed, with a correction to my round 1).**
- impl:114 lists `## Constraints` as a global-constraint section. qa:325 puts `Global constraints: {global_constraints}` into the closed reviewer template, and qa:356 defines the slot as "the plan's constraint sections". plan:28 sits inside `## Constraints` (plan:17-28), so the per-task reviewer is handed it.
- qa:52: `quoted-constraint-breach` is `yes` when "The diff violates a parent `## Constraints` ... item or an explicit task instruction ... and the reviewer can quote that text". The reviewer's input is the brief plus the diff (qa:9; qa:306: "Reviewer input includes the task brief and the diff, not extras results"). impl:145 defines the diff as `git diff "$start"`, and impl:147 adds the full contents of untracked touched files.
- Correction I owe advocate 1: in round 1 I said the plan:28 breach is blocking "under SKILL.md:141". That was wrong. impl:141 is about drive-by files, not staging. Staging is a state of the Git index, not text in a diff. A staged new file and an untracked new file both reach the reviewer as the same "new file mode 100755" hunk (a staged path shows in a tree-against-worktree diff [tool knowledge, not read]; an untracked one is added by impl:147). So the per-task reviewer cannot tell that Task 2 ran `git add`, and the "quoted constraint breach caught at Task 2" route is closed. I accept advocate 1's section 1 on this.
- What is left as a mechanical route to a blocker:
  1. The other branch. An executor that obeys plan:28 cannot print the `100755` line that plan:59 requires, so the output an AC requires is absent: `ac-outcome-missing` = yes (qa:49), which is a blocker (qa:81).
  2. The managed FINAL review. impl:198 says the managed FINAL is "not advisory and never skipped", and qa:311 says it returns `issues` when "a plan `## Constraints` item is violated" at the end state and hands the reviewer "the plan's `## Constraints`". It would catch a staged `scripts/ruff.sh` only if it looks at the index. I give that a low chance, but it is a real route to `E-ARCHIVE-BLOCKED`.
  3. The plan cannot be patched during the run: mw:44 makes any plan change after the first `T<id>: start` line `E-PLAN-CHANGED`. A contradiction met at Task 2 cannot be repaired by editing plan:28.

**Does the executor reorder by `Depends on:` lines?** No. impl:100: "Ignore MDTM fields (`depends-on`, ...) except `independent`." impl:118: "Default sequential in source order ... Unmarked = sequential." The plan has no `independent` marker. I accept advocate 1 on A-002.

**What the executor does with an acceptance bullet whose command cannot be run as written (the line-356 locator).** There is no rule for it in impl or qa. What the protocol does give:
- The reviewer marks each AC met or unmet with a citation (qa:334). An AC is unmet only when a parent-confirmed B1 or B2 blocker is attached (qa:99). The parent's Read-back of an `ac-outcome-missing` answer checks only that the quoted AC words are byte-present in the AC (qa:58). A reviewer who reads "taken exactly as written on line 356" literally, and finds a different line there, therefore produces a finding that passes the Read-back mechanically.
- A failing A1 goes to one fix pass (impl:154). The fixer edits product files, not the plan (mw:44).
- The ladder can end in the `dispute` halt: "only when the adviser disputes a blocking finding or the AC itself ... a disputed AC is a user decision" (qa:281).
- One softener: qa:311 says a moved line number "alone is never `issues`" in the managed FINAL. That protects Task 8's `hit line 356` bullets (plan:173, plan:175), which run before the reformat anyway. It is written about `evidence=` pointers, so it does not clearly cover an AC that carries the locator itself (plan:221).
- So the worst case for plan:221 is a user-decision halt over a locator. The likely case is that the executor runs the two commands that plan:221 spells out in full and the reviewer reads "line 356" as a pointer. That is a Medium, not a Blocking (section 2, C-004).

**Where `./artifacts/` points.** mw:33: "Task-owned evidence and delegate output live under `<pkg>/artifacts/` and are cited as `./artifacts/<file>:<line>`." This plan is managed (plan:2, `schema: workflow-plan/1.2`). impl:140: touched files are "product paths, not the ledger". mw:35 tells the executor to remove stray byproducts before Q2 because "Q0 snapshots sweep all non-ignored untracked files". I accept advocate 1 on C-002.

##### 2. New facts checked this round (not in either round 1)

1. **The `shellcheck-py` executable name is now read from a file, not inferred.** `/home/coder/.cache/uv/archive-v0/kv1BiUtyw78ZKonSpCygE/shellcheck_py-0.9.0.6.dist-info/RECORD` line 1 is `shellcheck_py-0.9.0.6.data/scripts/shellcheck,...`; the whole RECORD lists only that script, `top_level.txt`, `LICENSE`, `METADATA`, `WHEEL` and itself, and the dist-info folder has no `entry_points.txt` (Glob of the folder). The 0.11.0.1 archive (`J7-b8AbL8zilpO9syEEa4`) has the same single script `shellcheck`. METADATA line 36: "the `shellcheck` binary should be available". So the package provides `shellcheck` and nothing called `shellcheck-py`. That `uvx shellcheck-py ...` then fails for want of a same-named executable is uv behaviour that I know but did not run [tool knowledge].
2. **The primary shell-lint command probably works offline here.** `/home/coder/.cache/pre-commit/repo81vovd79/.pre-commit-hooks.yaml` line 1 is `- id: shellcheck`, so a clone of the shellcheck hook repository is already cached; I could not confirm it is the `v0.9.0.6` rev. That is why the broken fallback is a low-probability trap.
3. **How far line 356 moves.** Live `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: line 356 is "4. **VG-4** `uv run ruff format --check src/ tests/` ...". The Python fence at lines 97-154 holds: an import at lines 98-101 with 9 names and a trailing comma after `route,` (one name per line after formatting: +7 lines); four calls with a magic trailing comma at lines 111-113, 115-117, 136-138 and 140-142, each with 4 arguments on one line (one argument per line: +3 each, +12); and line 145, 16 spaces plus 73 characters, over the 88 limit at `pyproject.toml:176` (wrapped: +2). My count is about +21 lines, so the VG-4 item lands near line 377, before Task 8's own rewrite of line 356 is counted. Advocate 1 said "roughly ten"; the figure is my own count of constructs and ruff's exact output is [INFERRED], but every reading moves the line. plan:212 lists this file among the seven that Task 11 formats, and plan:166 only protects the edit of Task 8 ("apply this edit before that task").
4. **E501 is off.** `pyproject.toml:199` ignores `E501`, so lengthened comment lines in the two Task 6 test files cannot trip `ruff check`. The only plausible lint miss in Task 6 is an unused `import sys` (F401), as in C-009.
5. **`make test` side effects on tracked files.** `tests/cli/test_verify_sync_hooks.py` writes with `write_text` at lines 74 and 115 and restores the original in `finally` at lines 76-77 and 117-118 (Grep). Advocate 1's reading holds for a run that finishes. I drop my round 1 worry on this.
6. **No tracked plugin mirror of the reformatted skill.** `plugins/superclaude/skills/sc-pr-submit-protocol/SKILL.md` does not exist (Glob), and `release-spec-template.md` exists only under `src/superclaude/` and the venv's installed copy. So `make sync-dev` (Makefile:110-173, which copies only into `.claude/`) cannot make Task 11 touch an eighth tracked path. Nothing new there for the seven-path check.

##### 3. Position on every diff point

Format: winner, my confidence (50-99), grade I now hold, status. AGREED means advocate 1 (round2-advocate-1.md section 2) and I name the same winner and the same grade.

###### Content differences

**C-001 staging contradiction (plan:28 against plan:59). Tie on the defect (97); I hold Blocking, 62. AGREED (Blocking).**
- Position change: the mechanism, not the grade. The per-task reviewer cannot see staging (section 1), so my round 1 reason is withdrawn. The grade now rests on three things: (a) obeying plan:28 makes plan:59 impossible, which is `ac-outcome-missing` (qa:49) and a blocker; (b) the managed FINAL returns `issues` for a violated plan `## Constraints` item (qa:311), and the plan cannot be repaired after the first start line (mw:44); (c) consistency with the first review, which graded checks that cannot pass where they sit as Blocking (spec:192 B1, spec:193 B2). The class here is "a check that needs a step the plan forbids".
- Why not Medium: with the plan frozen at run time, the executor must pick which written rule to break, and a literal one stops. Why only 62: advocate 1 is right that a likely run follows the AC, stages, and completes with a clean diff.
- New text for the merge: scope plan:28 to "No task stages or commits anything, except the one `git add scripts/ruff.sh` that Task 2's mode check needs", and keep plan:212's own "This task stages nothing". spec:213 limits the ban to the reformat task, which is where plan:28 widened it. A check of the mode without touching the index (for example `git diff --no-index --summary /dev/null scripts/ruff.sh`, which prints the new-file mode) would also work [tool knowledge, not run], but spec:199 names `git add` then `git ls-files -s`, so the exception is the smaller change.

**C-002 seven-path check against the evidence log (plan:218, plan:221). Neither card is right; V2 closer on grade; Note, 72. AGREED (Note).**
- I accept advocate 1's evidence (mw:33, impl:140) and my own concession on `.gitignore`: `.gitignore:86` is `*.log` and `.gitignore:92` is `!.dev/tasks/**/*.log`, so a root-level log would be ignored and a package log is re-included.
- One nuance advocate 1 did not state: whether the log is "in the difference from the task-start snapshot" depends on the index. A path that is staged shows in a tree-against-worktree diff [tool knowledge]. impl:147 and mw:36 say the executor always stages `.dev/tasks`; if it does that after the log is written, a bare `git diff --name-only "$start"` would list the log and `progress.md`. What keeps them out is the touched-file scoping (impl:140; impl:146 "Scope to Ti touched files when possible"), and "when possible" is soft. That is why I keep the one-clause fix: at plan:218 say "among product paths, the package folder excluded", and at plan:221 write "in this package" as plan:229 does. Still a Note.

**C-003 Task 8 dependency line (plan:164, plan:174). V1 on grade, 82. Note. AGREED (Note).**
- impl:100 and impl:118 settle it: no run can fail on it. New: spec:207 files the dependency-line item under "Notes the new plan should also absorb when it costs nothing", so the spec itself grades it as a Note. My round 1 Medium is withdrawn.

**C-004 line-356 locator after the Task 11 reformat (plan:221, plan:212). V2 on the fact, 90; Medium, 68. AGREED (Medium).**
- My card said Blocking; I withdraw that. The reasons are in section 1: plan:221 spells both commands out in full, the Task 8 bullets run before the reformat, and a moved line number alone is never `issues` in the FINAL (qa:311).
- Why not Note: the tail is a user-decision halt (qa:281), because the plan is frozen (mw:44) and a literal reading of "exactly as written on line 356" has no line-356 text to match. The line moves by about 21 lines (section 2, item 3), so this is not a rounding issue.
- Fix, as advocate 1 proposed: replace "on line 356" in plan:221 by "the VG-4 item (the line that begins `**VG-4**`)".

**C-005 Task 5 hook check and Task 6 edit of the same test file (plan:123, plan:130, plan:134). V2 on the fact (95), V1 on grade (75). Note. AGREED (Note).**
- impl:118: the executor walks tasks in file order; Task 5 precedes Task 6 in the file. Latent only if someone adds an `independent` marker.

**C-006 "no letter Z" in the launcher stderr line (plan:62). V2 on mechanism, 70. Note, 65. AGREED (Note); the margin I left open in round 1 is closed.**
- I drop "low Medium". Advocate 1's point stands: the failure shows the Z in the path itself and an executor reruns. The odds: GNU `mktemp -d` makes a 10-character name from letters and digits, so about 15 percent for an uppercase Z; a Python `tempfile` name has none [tool knowledge, as advocate 1 says]. spec:211 tells the executor to use `uv run python -c` for Python checks, but nothing in the protocol names a temporary-directory tool. A one-clause rewrite of plan:62 (test the value text, not the whole line) removes it.

**C-007 shellcheck fallback `uvx shellcheck-py ...` (plan:66). V2 on the fact, 90 (now read from a file). Note, 65. AGREED (Note); advocate 1's open item is closed.**
- Evidence is in section 2, item 1: the package's RECORD lists only `scripts/shellcheck`. Advocate 1 could not read this; I did. The grade stays Note because plan:66 offers the fallback only "if the hook repository cannot be fetched" and the hook repository is already in the pre-commit cache (section 2, item 2). Fix: `uvx --from shellcheck-py shellcheck --severity=warning scripts/ruff.sh`.

**C-008 expected observation "log shows ruff 0.17.7" (plan:229, plan:235; spec:193, spec:154). V2 on the fact, 75. Note, 62. AGREED (Note).**
- My concession 8 hedged to Medium; I take the Note. No AC can fail on it: plan:235 only asks that the open item be named. Fix as advocate 1 wrote: say the `lint` job is green and runs `scripts/ruff.sh` in both ruff steps; drop "at ruff 0.17.7". I accept that advocate 1 marked B2 resolved with this residual.

**C-009 no `ruff check` on the two edited test files (plan:136, plan:144). V1 on not raising it above Note (65); V2's point is sound hardening. Note, 68. AGREED (Note).**
- New: E501 is ignored (`pyproject.toml:199`), so only F401 on `sys` is at stake, and plan:136's condition ("only if nothing else in the file uses it") holds because `sys` appears at lines 45, 437 and 468 only (advocate 1 re-verified, I had it in round 1). I accept advocate 1's point that a miss would land in Task 11's lint run, where the fix is outside the seven paths, but it still needs the executor to ignore a stated condition.

**C-010 spec rules with no direct check (plan:20, plan:22, plan:52, plan:54, plan:157). V2 true but covered, 70. Note. AGREED (Note).**
- New: qa:52 counts both a `## Constraints` item and "an explicit task instruction" as anchors, and plan:52 and plan:54 are explicit task instructions. A `*.md` entry in `extend-exclude` would be a diff inside `pyproject.toml` lines 175-220 (`extend-exclude` is at lines 180-183), which plan:20 forbids and the Task 7 reviewer is handed. So the loophole (U-005) is closed by the review contract, not by a bullet. I move U-005 from "High" to a Note-level gap.

**C-011 no method for the "clean copy of origin/integration" (plan:223). V1 on classification (65), V2 on usefulness. Note, 72. AGREED (Note).**
- spec:153 and spec:194 name no method either. mw:35 already tells the executor to remove stray byproducts, and the project CLAUDE.md allows raw `git worktree add` only for four internal cases, so a one-clause hint (`git archive origin/integration` into a fresh directory under `/tmp`) is cheap. The same location question applies to Task 11's `vg4-probe` temporary project.

**C-012 documentation-file count "three" (spec:212). V2, 90. Note. AGREED (Note).**
- Re-read plan:1-238: the words "three" or "four" at plan:53, :134, :136, :150, :184 and :229 count other things; no line counts documentation files. spec:207 introduces the item as a "when it costs nothing" note.

**C-013 `bash` missing from the no-`uvx` PATH setup (plan:64). Tie; no row, 60. AGREED (no row).**
- A PATH without `bash` makes `env` fail with its own message, which has no "uv" in it, so the plan:64 check cannot false-pass; the executor adds `bash` and reruns.

**C-014 README line numbers can shift (plan:197, plan:202). V2, 75. Note. AGREED (Note).**

**C-015 status of earlier findings. V2, 75. Note (label only). AGREED.**
- Combined table (advocate 1's, which I adopt): B1, B2 (with the C-008 wording residual), B3, M6 (with the C-006 residual), M7, M8, M9, M10, M11 resolved; B4 partly resolved (C-004); M5 partly resolved (C-001).

###### Contradictions

**X-001 is B4 resolved?** V2, "partly resolved", 78. Medium. AGREED. Same evidence as C-004. The substance (exact quoted command checked at plan:173, both forms run at plan:221) is present; the locator is what breaks.

**X-002 can the seven-path check and the evidence log both be satisfied?** Yes in principle; V2 closer on the answer and on grade, 72; Note. AGREED. V2's root-folder mechanism fails (`.gitignore:86`, `:92`; mw:33). V1's "No" fails (impl:140). The one-clause fix of C-002 settles it.

**X-003 grade of the Task 8 dependency omission.** V1 (Note), 82. AGREED. Same as C-003.

**X-004 is the staging contradiction blocking?** Same as C-001: Blocking, 62. AGREED, with the thin margin stated there. Advocate 1 and I differ only on confidence (55 against 62), not on the grade.

###### Structural differences

**S-001 section set.** V2 (the section 9 row map), 80. Note. AGREED. Re-checking my own map against advocate 1's corrections: row 7 of the cards (root `artifacts/`) is withdrawn; rows 1 to 4, 9 to 14 are re-graded above; the map entries for spec:149 (fallback), spec:150 (staging conflict), spec:154 (green missing) and spec:155 (locator) stand.

**S-002 size and grading detail.** V2 on coverage (85), V1 on restraint (65). Note. AGREED on method. The re-graded table, which both of us now accept: 1 Blocking (C-001), 1 Medium (C-004), and Notes for C-002, C-003, C-005 to C-012, C-014 (C-013 gets no row). The card headline "2 Blocking, 9 Medium, 3 Note" is rejected by both advocates; V1's "2 Blocking, 1 Note" is rejected too (C-002 was not Blocking, and eleven real defects were missing).

**S-003 calibration block.** V2's higher C (0.80), 75. Note. AGREED. The calibrator's charges against V2 (rows 1, 2, 9 overstated, row 7 unsupported, row 5 name-dependent) all hold after my re-check; the charge against V1 (risk coverage 0.55, no recommendations) also holds, because V1 missed C-004 and C-007 to C-014.

###### Shared assumptions

- **A-001 ("the changes this task made" at plan:218 means the diff of tracked product files from the Q0 snapshot): ACCEPT, with one condition.** impl:131-132 builds the snapshot from a temporary index, impl:140 excludes the ledger from touched files, and mw:33 puts `./artifacts/` in the package. The condition is the index nuance under C-002: the reading is safe through the touched-file scoping, not through `git diff` alone. So the plan should say it.
- **A-002 (acceptance bullets run in file order at the end of their own task): ACCEPT.** impl:100 and impl:118. I withdraw my "scheduled by their dependency lines" wording in the card.
- **A-003 (the reviewers' reading of the live worktree equals the executor's): ACCEPT.** I re-read `SKILL.md:356`, `.gitignore:86` and `:92`, `pyproject.toml:176-199`, `.pre-commit-config.yaml` (via advocate 1 and the cache) and the plan lines cited above; they match. I could not check `reviewer_isolation: disabled`.

###### Unique contributions

| # | Status after round 2 |
|---|---|
| U-001 line-356 locator (V2) | Valid, Medium (C-004). |
| U-002 Task 5 and 6 shared file (V2) | Valid on the fact, Note (C-005). |
| U-003 shellcheck fallback (V2) | Valid, now verified from a file, Note (C-007). |
| U-004 section 9 row map (V2) | Valid; keep in the merge, with rows re-graded. |
| U-005 Markdown-exclude loophole (V2) | Valid as a gap in the bullets, covered by plan:20 and qa:52, Note. |
| U-006 evidence log against the seven paths (V1) | Withdrawn as a finding by both advocates; the surviving residue is the missing "in this package" (Note). |
| U-007 clean-copy method (V2) | Valid, Note. |

##### 4. Answers to advocate 1's specific claims

- **"Staging appears in no diff line, so the reviewer cannot see the plan:28 breach" (advocate 1, section 1).** Accepted in substance. One precision: a staged new file does appear in `git diff "$start"` [tool knowledge], but as the same new-file hunk that impl:147 produces for an untracked file, so the staged and unstaged cases look identical. The conclusion (per-task review cannot flag it) stands. This costs my round 1 reasoning, not the Blocking grade (C-001).
- **"The route that fires reliably is the other direction" (obey plan:28, cannot print `100755`).** Accepted, qa:49. Added: the managed FINAL (qa:311) is a second route, and mw:44 means neither can be repaired by editing the plan.
- **"mw:36 shows plan:28 is stricter than the protocol".** Accepted. The executor stages `.dev/tasks` itself; that is the executor, not a task, so it does not breach plan:28, but it shows the "no staging" text is wider than the system it runs in.
- **"V2's root-folder risk fails (`.gitignore:86`, `:92`)".** Already conceded in round 1; confirmed again.
- **"The line-356 locator is a plan-introduced anchor, not a spec requirement" (spec:195 has no line number).** Accepted. It does not lower the grade, because the plan is what the executor reads, and the plan is frozen once it starts (mw:44). It does make the repair a one-phrase edit.
- **"C-003, C-005 cannot fail under the executor" (impl:100, impl:118).** Accepted. I withdraw Medium on both.
- **"Still contested: a missed trap halts a `/sc:implement` run."** I narrow that claim. It holds for C-001 (a literal executor stops) and, in the tail, for C-004 (qa:281). It does not hold for C-003, C-005, C-006 to C-014, which I grade as Notes.
- **Advocate 1's "V2's rows 1, 2 and 9 are now Blocking, Medium and Note".** Accepted: C-001 Blocking, C-004 Medium, C-009 Note.

##### 5. Updated assessment

**Where the two advocates now stand.** On all 22 diff points (C-001 to C-015, X-001 to X-004, S-001 to S-003) we name the same winner and the same grade. Final grades: Blocking C-001 (and X-004); Medium C-004 (and X-001); Note for C-002 (X-002), C-003 (X-003), C-005 to C-012 and C-014; C-013 gets no row; C-015, S-001 to S-003 are Notes (labels and method). The shared assumptions A-001 to A-003 are accepted (A-001 with the index condition).

**Points I would still call fragile (agreed in name, thin in margin).**
1. **C-001 / X-004, Blocking against Medium (me 62/38; advocate 1 55/45).** The plan:28 breach is invisible to the per-task reviewer (qa:9, qa:52, impl:145), so the practical grade depends on what a real executor does with two conflicting written rules. Evidence that would close it: (a) one run of Task 2 under `/sc:implement` showing whether the executor follows plan:59 (stages) or plan:28 (halts on `ac-outcome-missing`); or (b) a statement from the plan owner that a silent breach of plan:28 by the one `git add` is acceptable, which would make it a Medium text defect. The wording repair (an exception in plan:28) is the same either way and is one sentence.
2. **C-004 / X-001, Medium against Blocking (me 68/32).** The tail is a `dispute` halt over a locator (qa:281). Evidence that would close it: `ruff format --diff` of the pr-submit `SKILL.md` at 0.17.7 showing the real line shift (my estimate is about +21, not run), and one Task 11 review showing whether the reviewer reads "line 356" as a pointer or as text to match. Neither can be done with Read, Grep and Glob.

**Points closed this round by new evidence.**
- C-007: the package contents were read (section 2, item 1), so the wrong-executable fact is no longer inferred.
- C-006: both advocates now say Note; my round 1 "low Medium" is withdrawn.
- C-002, C-003, C-005, C-008, C-009, C-010: graded Note by both, with the executor rules (impl:100, impl:118, impl:140, mw:33, qa:52) as the shared basis.

**Points where my position changed from round 1.** C-001 mechanism (qa:52 needs a diff, staging is not one) with the grade held; C-004 from Blocking to Medium; C-003, C-005 from Medium to Note; C-006 and C-007 from Medium to Note; C-008 from "Medium if literal" to Note; C-009, C-010, C-011 to Note; C-002 mechanism replaced by the index nuance; U-005 from High to Note.

**Not checked.** I did not run any tool (so the ruff line shift, the `uvx shellcheck-py` failure, the `mktemp` odds and the staged-diff behaviour are from knowledge of the tools, and are marked), and I did not check `reviewer_isolation: disabled` or whether `make lint-architecture` passes today (`make lint` at Makefile:48 depends on it, so Task 4's `make lint exits 0` bullet inherits that unknown).


## Round 2.5: Invariant Probe (fault-finder)

#### Invariant Probe Results

##### Round 2.5 — Fault-Finder Analysis

Method: Read, Grep and Glob only; nothing was run. plan:N is the plan, spec:N is source.md, both in `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/`. "Status" is whether the emerging consensus fixes (the staging exception sentence, the `**VG-4**` locator, and the eleven Notes) already cover the assumption. Statements marked [tool knowledge] come from how ruff, pre-commit or uv behave and were not run here.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The git index holds nothing from this plan until the publishing step, except the one file Task 2 stages, and nothing later reads the index. | ADDRESSED | HIGH | plan:28 forbids all staging while plan:59 needs `git add scripts/ruff.sh` before `git ls-files -s` can print `100755`; spec:213 limits "stages nothing" to the reformat task and plan:212 repeats that limit, so plan:28 widened it. The one exception sentence fixes it. Residual: the sentence must name only `scripts/ruff.sh`; `.ruff-version` is never staged by a task (plan:39-41 use `git check-ignore`, not the index) and the last sentence of plan:28 (publishing step stages every path) must stay. |
| INV-002 | state_variables | The "temporary directory" (Task 2) and "temporary project" (Task 11) are outside the worktree, so ruff config discovery and the repository tree are not involved. | UNADDRESSED | MEDIUM | plan:61, plan:64 and plan:221 give no location. If the probe project sits under the worktree (for example under `./artifacts/`, which is `.dev/tasks/.../artifacts/`): ruff skips a `pyproject.toml` that has no `[tool.ruff]` table and climbs to the repository one [tool knowledge]; `pyproject.toml:180-183` has `extend-exclude = [".dev/", ...]`, so `format --check src/ tests/` there reports "no files" and exits 0 without checking anything; `uv run` also leaves `pyproject.toml`, `src/a.py`, `tests/b.py` un-ignored under `.dev/tasks/`, which the project rule always stages (`.gitignore:63` and `:176` ignore only `.venv/` and `uv.lock`). Fix text: at plan:221 after "in a temporary project" insert "created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check"; add the same clause for the script copies at plan:61 and plan:64. |
| INV-003 | state_variables | The uv cache and the pre-commit clone cache already hold what the checks need, or the network is up. | UNADDRESSED | LOW | plan:66, plan:122-124 and plan:217-221 run `uvx ruff@0.17.7`, `uvx pre-commit` and the hook; `pre-commit run <id>` resolves hook definitions by cloning every remote repo of the config, not only the selected hook [tool knowledge], and `.pre-commit-config.yaml:6`, `:39` and `:119` are remote repos. Only the shellcheck check has a stated fallback (plan:66). Fix text: at plan:122 add "These runs need the pre-commit clone cache or the network; if neither is available, record the check as BLOCKED with the error line, never as passed." |
| INV-004 | state_variables | The working-tree state of `tests/cli/eval/test_ban_import_rule.py` stays clean for as long as Task 5's bullet is evaluated. | UNADDRESSED | LOW | plan:123 requires `git status --porcelain tests/cli/eval/test_ban_import_rule.py` to print nothing; Task 6 edits that file (plan:134). A `Depends on` edge or an ordering sentence (the consensus Note) does not help when Task 5's bullet is re-read against the end state (the managed final review, per round2-advocate-2.md section 1, qa:311 as cited there). Fix text: at plan:123 replace the file name with a formatted Python test file that no task edits, for example `tests/test_precommit_evidence_exclusions.py` (it reads `.pre-commit-config.yaml` at line 47, so it also exercises the new hook entry). |
| INV-005 | guard_conditions | Task 8's docstring edit in `src/superclaude/pr_submit/fsm.py` is covered by the two tests plan:174 runs. | UNADDRESSED | MEDIUM | `tests/pr_submit/test_static_grep.py:47` puts `fsm.py` in `CORE_PURE_FILES`, and `:136-147` fail on any line of it that matches `\bgh\b` or `\bgit\b`. plan:168 and plan:174 run only `tests/pr_submit/test_validation_gate.py` and `tests/skills/test_worker_contract.py`, so a docstring that says "git" (for example "git root") first fails inside Task 11's `make test` (plan:223), where fixing `fsm.py` breaks the seven-path limit (plan:218). Fix text: in plan:168 add "The new docstring text must not contain the words `git` or `gh`"; in plan:174 add `tests/pr_submit/test_static_grep.py` to the pytest command. |
| INV-006 | guard_conditions | After Task 8 rewrites it, line 356 of the skill still begins with the `**VG-4**` marker, so the consensus locator fix works. | UNADDRESSED | LOW | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356` is the only line in the file that contains "VG-4" (Grep: one hit). plan:166 says "rewrite line 356 ... so it says ..." and never says to keep the list number or the bold marker; if the executor drops it, the locator "the line that begins `**VG-4**`" finds nothing. Fix text: in plan:166 add "keep the list number and the bold `**VG-4**` marker at the start of the item"; in plan:173 add `grep -c '\*\*VG-4\*\*' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints `1`. |
| INV-007 | guard_conditions | The grep guards of Task 3 and Task 7 can fail when the work is not done (they are not vacuous). | ADDRESSED | LOW | `.github/workflows/test.yml:100-106` has the two commands as continuation lines under `run: |`, so `^\s+(uvx )?ruff ` (plan:80) matches both today; no other workflow file mentions ruff (Grep of `.github`: only test.yml and README.md). `0\.1[5-9]\.[0-9]+` over the four paths (plan:155) hits exactly `.pre-commit-config.yaml:131` and `pyproject.toml:54` today and so prints nothing only after Tasks 5 and 7 (plan:148 declares both edges). Minor: `grep -c 'scripts/ruff.sh' test.yml` prints 2 only if the executor adds no comment line containing that string. |
| INV-008 | guard_conditions | The set of files that `format --check` flags equals the seven paths of Task 11, so plan:217 and plan:218 can both pass. | UNADDRESSED | LOW | plan:212 gives the baseline (6 under `src/ tests/`, 7 under `.`) as a number measured earlier; no step of Task 11 re-measures it before formatting, and plan:229 admits the set can change after the rebase. Glob confirms the six missing names are absent, except that `adversarial-integration.md` exists under `sc-release-split-protocol/refs/` (a different skill, not the issue's `sc-roadmap-protocol` path). Fix text: at the start of plan:212 add "First run `scripts/ruff.sh format --check .` and confirm the flagged paths are exactly the seven; if any other path is flagged, stop and record it, do not format it." |
| INV-009 | guard_conditions | `make lint` exits 0 once ruff is launched correctly. | UNADDRESSED | LOW | `Makefile:48` is `lint: lint-architecture`, and `lint-architecture` runs first (`Makefile:399`); plan:95 attributes the only risk to ruff ("All checks passed!"). Nobody in the debate ran or read that target for this worktree (round2-advocate-2.md "Not checked"). CI runs it on integration (plan:81), so the risk is small. Fix text: at plan:95 add "`make lint` also runs `lint-architecture` first; if that target fails before ruff runs, record it as pre-existing and use `scripts/ruff.sh check .` for the exit-0 check". |
| INV-010 | count_divergence | The VG-4 item is "on line 356" of the skill when Task 11 looks for it. | ADDRESSED | MEDIUM | plan:221 says "line 356", but plan:212 lists `SKILL.md` among the seven files Task 11 formats, and the Python fence in that file (about lines 97-154) is reformatted, so the item moves (the advocates estimate +10 to +21 lines, not run: round2-advocate-1.md C-004, round2-advocate-2.md section 2 item 3). The consensus fix (find it by its `**VG-4**` text) works while INV-006 holds. plan:173, plan:175 and plan:176 also cite 356, but they run at the end of Task 8, before the reformat. |
| INV-011 | count_divergence | The `pyproject.toml` line numbers in plan:20, plan:150 and plan:157 still point at the ruff tables when Task 7 checks them. | UNADDRESSED | LOW | `pyproject.toml:50-54` are five lines (four comment lines and `"ruff==0.15.20",`); deleting them moves `[tool.ruff]` from line 175 to 170 and the `[tool.ruff.format]` `exclude` list from 185-194 to 180-189. plan:157 is Task 7's own bullet and still says "lines 185 to 194". Fix text: plan:150 "lines 175 to 220 before the deletion"; plan:157 replace "lines 185 to 194" with "the six-path `exclude` list of `[tool.ruff.format]` (lines 185 to 194 before the deletion); `git diff -U0 pyproject.toml` shows one hunk, the removal of lines 50-54, and no other hunk". |
| INV-012 | count_divergence | The `Makefile` numbers in plan:89 are read before the new `RUFF :=` line is inserted. | UNADDRESSED | LOW | `Makefile:1-3` are `.PHONY`, `SHELL := /bin/bash`, blank; `:50` is `uv run ruff check .` and `:55` is `uv run ruff format .`. plan:89 inserts a line after line 2 and, in the same paragraph, says "Change line 50 ... line 55", which are lines 51 and 56 after the insert; "lines 578 and 579" (help text) become 579 and 580. The bullets use `grep` and `make -n` (plan:94), so they still pass. Fix text: plan:89 "(numbers below are those before the insert)". |
| INV-013 | count_divergence | The README and CONTRIBUTING line numbers in Tasks 9 and 10 stay valid while the same task edits earlier lines of the file. | UNADDRESSED | LOW | README: plan:197 lengthens line 20 (`.github/workflows/README.md:20`), then plan:202 expects hits "on lines 55, 58 and 61"; this is the consensus Note (ADDRESSED part). Not in the consensus: plan:191 says the PR-target section "from line 50" is unchanged, but `CONTRIBUTING.md:34-48` gain a command line, a bullet and four sentences (plan:184), so that section no longer starts at line 50 (it is `### Opening a PR` at line 50 today). Fix text: plan:191 "(the `### Opening a PR` section and everything after it, which moves down)". |
| INV-014 | count_divergence | The counts the plan states hold today: seven formatted paths, six missing files, nine replaced lines in the hook block, five deleted lines in `pyproject.toml`. | ADDRESSED | LOW | Glob: `repro/boundary_fork_repro.py` and the templates, `dynamic-use-checklist.md` and `grader-extensions.md` exist under `src/`; none of `code-templates.md`, `pipeline-spec.md`, `extraction-pipeline.md`, `skipped_verification_step_case.md`, `retry_loop_no_terminal_case.md` exists. `.pre-commit-config.yaml:126-134` is nine lines (four comment lines, repo, rev, hooks, id, files) and the plan:105-113 block is nine lines, so no later line moves (`:136` onward, plan:116 and plan:125 stay valid). `CONTRIBUTING.md:34-48` and `Makefile:48` match plan:184 and plan:89. |
| INV-015 | collection_boundaries | A one-line `.ruff-version` with zero carriage returns is checked by commands that all "print" the stated value. | UNADDRESSED | LOW | plan:40: `grep -c "$(printf '\r')" .ruff-version` prints `0` but grep exits 1 when the count is zero; an executor that chains bullets with `&&` or `set -e` reads Task 1 as failed. plan:41 already states the exit 1 for `git check-ignore`. Fix text: plan:40 "prints `0` (grep exits 1 here, which is the expected result)". |
| INV-016 | collection_boundaries | The hook gets zero matching files or only the frozen scorer, and still exits 0. | ADDRESSED | LOW | spec:126 (zero files: pre-commit skips the hook); plan:124 passes only `src/superclaude/cli/review/decide/eval/_proc.py`, which matches the hook pattern `^(src\|tests)/.*\.(py\|pyi\|md)$`, so ruff gets `format --force-exclude <excluded path>` and formats nothing; spec:63 measured the `--check` form (exit 0). The hook form has no `--check`, same discovery path. `pyproject.toml:187-194` lists the six scorers and `:180-183` the syntax-error fixture, so `--force-exclude` also protects `tests/audit/fixtures/syntax_error.py` in the `--all-files` run. |
| INV-017 | collection_boundaries | The seven-path check works when one of the seven (`SKILL.md`) already carries Task 8's edit, and when a rerun finds a path already formatted (empty reformat diff). | ADDRESSED | LOW | plan:218 measures against the task-start snapshot (spec:209), so Task 8's edit is already inside the snapshot; ruff format is idempotent, so a repeated run leaves an empty diff and the bullet still passes. The accepted reading (A-001) puts the package's `./artifacts/t11-vg4-forms.log` outside the product-path diff. |
| INV-018 | interaction_effects | Running `make test` "once, alone, in the background" cannot disturb the other Task 11 checks. | UNADDRESSED | MEDIUM | `Makefile:13-15` `test` is `uv run pytest`. The two ruff tests write probes into the source tree while they run: `tests/cli/eval/test_claude_process_adapter.py:428-450` writes `_t02_19_ban_probe.py` under `cli/eval/` and `tests/cli/eval/test_ban_import_rule.py:36,58-71` makes `_probe_synth_ban_import_rule/`; `tests/cli/test_verify_sync_hooks.py` rewrites hook files in place (`.github/workflows/test.yml:44-45`). While a background `make test` runs, `scripts/ruff.sh check src/ tests/` (plan:217), `make verify-sync` (plan:222) or a `git status` scope check can see a probe or a half-rewritten hook and fail for no real reason. plan:223 says "alone" but "in the background" invites overlap. Fix text: plan:223 "start `make test` only after every other bullet of this task has passed, run no other command until it exits (the background start only keeps the log small), and remove stray byproducts afterwards". |
| INV-019 | interaction_effects | `uvx pre-commit run ruff-format --all-files` (plan:220) changes nothing, so the seven-path bullet (plan:218) can be judged before it. | UNADDRESSED | LOW | The hook is a formatter, not `--check`: it rewrites any file it finds unformatted and exits 1. plan:217 (`format --check src/ tests/` exit 0) runs first, so a rewrite is unlikely, but the hook set is explicit files and the check set is discovery, which differ for tracked files that `.gitignore` or `include` filter [tool knowledge]. plan:218 comes before plan:220 in the list, so a rewrite outside the seven paths would not be seen if the bullets run in order. Fix text: plan:218 "judged after every other bullet of this task has run". |
| INV-020 | interaction_effects | Task 3's CI lines and Task 7's removal of ruff from the `dev` extra leave no CI job without a ruff. | ADDRESSED | LOW | `.github/workflows/test.yml:19-23`, `:64-68`, `:90-94` and `:161` all use `astral-sh/setup-uv`, so `uvx` exists in every job that runs pytest (the two ruff tests, plan:134-136) and in `lint` (plan:75); `make verify-deps` ignores allow-listed packages that are not installed (`scripts/verify_deps.py:82-85`, "informational, not a failure"), so the `ruff` line at `scripts/dependency_baseline.txt:60` is harmless; `src/superclaude/cli` mentions ruff only in a docstring (`claude_process.py:28`); Makefile has no other ruff caller (`:50`, `:55`, `:63` only). |
| INV-021 | sufficiency_challenge | A clean copy of `origin/integration`, made as the consensus Note suggests (for example `git archive` into a fresh `/tmp` directory), is enough to show that a `make test` failure is pre-existing. | UNADDRESSED | MEDIUM | `.github/workflows/test.yml:32-38` says several audit tests assert byte-identical parity with the `.claude/` mirrors, which are gitignored (`.gitignore:134`), so an archive copy fails those tests for a reason that has nothing to do with the plan, and `uv run pytest` in the copy builds a new environment (network, no `.venv`). "Identical failure" then holds trivially or not at all. plan:223 says nothing about this. Fix text: plan:223 "make the clean copy with `git archive origin/integration` into a fresh `mktemp -d` directory under `/tmp`, run `make sync-dev` there, then run the failing tests only and compare their names and messages". |
| INV-022 | sufficiency_challenge | The reformat's one text change (`{{SC_PLACEHOLDER:data_model_code}}` gains a space) cannot break a consumer. | ADDRESSED | LOW | Grep of the repository (excluding `.dev`, `.git`, `.venv`) finds `SC_PLACEHOLDER` in exactly two files, `src/superclaude/templates/documents/release-spec-template.md` and `src/superclaude/examples/release-spec-template.md`; so plan:218's Python-only grep misses nothing in this repository. `grep -c '{{SC_PLACEHOLDER:'` keeps its count because the changed line still contains that text. Copies in other projects are outside the plan. |
| INV-023 | sufficiency_challenge | The wording fixes of the consensus Notes (shellcheck fallback, "no letter Z", the `lint` job log) make their checks pass. | ADDRESSED | LOW | `shellcheck_py-0.9.0.6.dist-info/RECORD` (uv cache, line 1) lists only `shellcheck_py-0.9.0.6.data/scripts/shellcheck`, so `uvx --from shellcheck-py shellcheck --severity=warning scripts/ruff.sh` is the right fallback (the hook itself is `.pre-commit-config.yaml:119-124`). plan:62 fails only if a `mktemp` name contains `Z`; asserting on the value text removes that. plan:229 and plan:235 carry text for a record, not a check that can fail. No new falsifier found. |
| INV-024 | sufficiency_challenge | Adding the missing `Depends on:` edge to Task 8 (consensus Note) is enough to make its bullets valid. | ADDRESSED | LOW | plan:164 says `Depends on: Task 1` while plan:174 runs `scripts/ruff.sh` (Task 2). The executor walks tasks in file order and ignores dependency fields (round2-advocate-1.md section 1, impl:100 and impl:118 as cited there), so the edge is a text correction only. Every other task that runs the launcher already declares Task 2 (plan:73, 87, 100, 130, 182, 195), and Task 7 declares Tasks 5 and 6 (plan:148). Fix text: plan:164 "Depends on: Task 1, Task 2". |

##### Summary

- Total rows: 24
- ADDRESSED: 10 (INV-001, 007, 010, 014, 016, 017, 020, 022, 023, 024)
- UNADDRESSED: 14 (INV-002, 003, 004, 005, 006, 008, 009, 011, 012, 013, 015, 018, 019, 021)
- UNADDRESSED by severity: HIGH 0, MEDIUM 4 (INV-002 temporary-project location, INV-005 `test_static_grep.py` on the `fsm.py` docstring, INV-018 background `make test` overlap, INV-021 clean-copy method without `.claude/` mirrors), LOW 10
- The two agreed fixes (staging exception sentence, `**VG-4**` locator) are sufficient on their own only with two small guards: the exception must name `scripts/ruff.sh` only (INV-001), and Task 8 must keep the `**VG-4**` marker (INV-006).
- Not run, so unverified: how ruff 0.17.7 reflows `SKILL.md` (the line shift is the advocates' estimate), ruff's config discovery with a `pyproject.toml` that has no `[tool.ruff]` table, and pre-commit's cloning of every remote repo for `run <id>`.

## Scoring Matrix

Winner is the variant judged right on the point, or "Both" when the defect is common. Confidence is the pooled position of the two advocates after round 2 (the figures they gave; never 100 because neither side conceded everything).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | Variant 2 | 80% | Its row map of spec section 9 (14 rows, which bullet checks each, whether it can pass where it sits) is a real extra |
| S-002 | Variant 2 | 80% | Coverage (14 rows against 3) wins; method agreed; the joint re-grade is 1 Blocking, 1 Medium, 11 Notes |
| S-003 | Variant 2 | 75% | Higher calibrated C reflects coverage; both charges of the calibrator hold after re-checking |
| C-001 | Both | 58% (Blocking) | plan:28 forbids all staging while plan:59 needs `git add scripts/ruff.sh`; spec:213 limits the ban to the reformat task. Fix: one exception sentence. Blocking 55 to 62 percent against Medium |
| C-002 | Variant 2 (grade) | 72% | Evidence log sits in the package `artifacts/` folder, outside product paths (mw:33, impl:140); Blocking withdrawn; residue is a missing "in this package" at plan:221 (Note) |
| C-003 | Variant 1 | 82% | Executor ignores `Depends on:` (impl:100, impl:118); a Note |
| C-004 | Variant 2 | 90% | `SKILL.md` Python fence has magic trailing commas and a long line before line 356; the reformat moves the VG-4 line; Medium (68 to 70 percent) |
| C-005 | Variant 2 (fact) | 95% | plan:100 and plan:130 both depend on Task 2; plan:123 expects a clean test file that plan:134 edits; Note under file order |
| C-006 | Variant 2 | 70% | "No letter Z" can fail on a random temporary name; Note |
| C-007 | Variant 2 | 90% | `shellcheck_py-0.9.0.6.dist-info/RECORD` lists only the `shellcheck` script; the fallback command is wrong; Note (primary command works) |
| C-008 | Variant 2 | 75% | plan:229 expects "ruff 0.17.7" in a log that spec:193 says does not show it; Note |
| C-009 | Variant 1 (grade) | 68% | Task 11 runs `check`; plan:136 states the removal condition; Note |
| C-010 | Variant 2 (fact) | 70% | No bullet tests the three rules, but plan:20, plan:22, plan:52, plan:54 reach the reviewer as constraints and instructions; Note |
| C-011 | Variant 2 | 72% | No method for the clean copy; the probe later raised it to Medium (INV-021) |
| C-012 | Variant 2 | 90% | No plan line states the documentation-file count; Note |
| C-013 | Variant 1 | 60% | The PATH check catches a missing bash; no row |
| C-014 | Variant 2 | 75% | README line numbers shift when line 20 is edited; Note |
| C-015 | Variant 2 | 75% | B4 is partly resolved (the locator); M5 partly resolved (the staging conflict) |
| X-001 | Variant 2 | 78% | B4 partly resolved |
| X-002 | Variant 2 (closer) | 72% | Both mechanisms wrong; the log is outside the product-path diff |
| X-003 | Variant 1 | 82% | Note |
| X-004 | Both | 58% | Same as C-001 |
| A-001 | Accepted by both, with a condition | 78% | The reading holds through the touched-file scoping (impl:140), not through `git diff` alone; say it in the plan |
| A-002 | Accepted by both | 90% | impl:100 and impl:118: tasks run in source order, `Depends on:` is ignored |

## Convergence Assessment

- Points resolved: 24 of 24 (both advocates name the same winner and the same grade after round 2)
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED
- Thin margins (agreed in name, low confidence): C-001 and X-004 (Blocking against Medium, 55 to 62 percent) and C-004 and X-001 (Medium against Blocking, 68 to 70 percent). Neither changes the repair: each is a one-clause text edit.
- Unresolved diff points: none.
- Caution on the 100 percent figure: both advocates conceded many of their own round 1 grades in round 2 (variant 1 withdrew its second Blocking finding; variant 2 withdrew row 7 and lowered rows 1 to 4 and 9 to 14). The agreement follows new executor-protocol evidence that both read (impl:100, impl:118, impl:140, mw:33, qa:9), not a courtesy; the invariant probe below tests the consensus independently.

## Round 2.5 result (summary; full table above)

24 invariants probed; 10 ADDRESSED, 14 UNADDRESSED; UNADDRESSED by severity: HIGH 0, MEDIUM 4, LOW 10. No HIGH row, so the invariant gate does not block convergence. The four MEDIUM rows (INV-002, INV-005, INV-018, INV-021) are added to the merged findings as Medium rows, and the LOW rows are folded into Notes.
