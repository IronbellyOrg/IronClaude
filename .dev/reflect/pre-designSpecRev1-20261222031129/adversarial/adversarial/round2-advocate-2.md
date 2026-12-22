# Round 2 rebuttal: advocate for variant-2-original (reviewer 2, qa lens, opus class, C 0.80)

Opponent: variant-1-original (reviewer 1, analyzer lens, haiku class, C 0.69). I am answering `round2-advocate-1.md`.
Citation keys: plan:N = `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`; spec:N = `source.md` in the same folder; impl:N = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; qa:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md`; mw:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`.
Method: Read, Grep and Glob only; nothing executed. Every line cited below was re-read live in this round. Where a fact comes from my knowledge of a tool and not from a file, I say so.
Grade scale (same as advocate 1): Blocking = the plan cannot be executed as written without breaking a stated rule or failing a stated check; Medium = a real defect an executor will probably meet; Note = low-risk wording, hardening or latent hazard.

## 1. Executor facts, re-read live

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

## 2. New facts checked this round (not in either round 1)

1. **The `shellcheck-py` executable name is now read from a file, not inferred.** `/home/coder/.cache/uv/archive-v0/kv1BiUtyw78ZKonSpCygE/shellcheck_py-0.9.0.6.dist-info/RECORD` line 1 is `shellcheck_py-0.9.0.6.data/scripts/shellcheck,...`; the whole RECORD lists only that script, `top_level.txt`, `LICENSE`, `METADATA`, `WHEEL` and itself, and the dist-info folder has no `entry_points.txt` (Glob of the folder). The 0.11.0.1 archive (`J7-b8AbL8zilpO9syEEa4`) has the same single script `shellcheck`. METADATA line 36: "the `shellcheck` binary should be available". So the package provides `shellcheck` and nothing called `shellcheck-py`. That `uvx shellcheck-py ...` then fails for want of a same-named executable is uv behaviour that I know but did not run [tool knowledge].
2. **The primary shell-lint command probably works offline here.** `/home/coder/.cache/pre-commit/repo81vovd79/.pre-commit-hooks.yaml` line 1 is `- id: shellcheck`, so a clone of the shellcheck hook repository is already cached; I could not confirm it is the `v0.9.0.6` rev. That is why the broken fallback is a low-probability trap.
3. **How far line 356 moves.** Live `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: line 356 is "4. **VG-4** `uv run ruff format --check src/ tests/` ...". The Python fence at lines 97-154 holds: an import at lines 98-101 with 9 names and a trailing comma after `route,` (one name per line after formatting: +7 lines); four calls with a magic trailing comma at lines 111-113, 115-117, 136-138 and 140-142, each with 4 arguments on one line (one argument per line: +3 each, +12); and line 145, 16 spaces plus 73 characters, over the 88 limit at `pyproject.toml:176` (wrapped: +2). My count is about +21 lines, so the VG-4 item lands near line 377, before Task 8's own rewrite of line 356 is counted. Advocate 1 said "roughly ten"; the figure is my own count of constructs and ruff's exact output is [INFERRED], but every reading moves the line. plan:212 lists this file among the seven that Task 11 formats, and plan:166 only protects the edit of Task 8 ("apply this edit before that task").
4. **E501 is off.** `pyproject.toml:199` ignores `E501`, so lengthened comment lines in the two Task 6 test files cannot trip `ruff check`. The only plausible lint miss in Task 6 is an unused `import sys` (F401), as in C-009.
5. **`make test` side effects on tracked files.** `tests/cli/test_verify_sync_hooks.py` writes with `write_text` at lines 74 and 115 and restores the original in `finally` at lines 76-77 and 117-118 (Grep). Advocate 1's reading holds for a run that finishes. I drop my round 1 worry on this.
6. **No tracked plugin mirror of the reformatted skill.** `plugins/superclaude/skills/sc-pr-submit-protocol/SKILL.md` does not exist (Glob), and `release-spec-template.md` exists only under `src/superclaude/` and the venv's installed copy. So `make sync-dev` (Makefile:110-173, which copies only into `.claude/`) cannot make Task 11 touch an eighth tracked path. Nothing new there for the seven-path check.

## 3. Position on every diff point

Format: winner, my confidence (50-99), grade I now hold, status. AGREED means advocate 1 (round2-advocate-1.md section 2) and I name the same winner and the same grade.

### Content differences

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

### Contradictions

**X-001 is B4 resolved?** V2, "partly resolved", 78. Medium. AGREED. Same evidence as C-004. The substance (exact quoted command checked at plan:173, both forms run at plan:221) is present; the locator is what breaks.

**X-002 can the seven-path check and the evidence log both be satisfied?** Yes in principle; V2 closer on the answer and on grade, 72; Note. AGREED. V2's root-folder mechanism fails (`.gitignore:86`, `:92`; mw:33). V1's "No" fails (impl:140). The one-clause fix of C-002 settles it.

**X-003 grade of the Task 8 dependency omission.** V1 (Note), 82. AGREED. Same as C-003.

**X-004 is the staging contradiction blocking?** Same as C-001: Blocking, 62. AGREED, with the thin margin stated there. Advocate 1 and I differ only on confidence (55 against 62), not on the grade.

### Structural differences

**S-001 section set.** V2 (the section 9 row map), 80. Note. AGREED. Re-checking my own map against advocate 1's corrections: row 7 of the cards (root `artifacts/`) is withdrawn; rows 1 to 4, 9 to 14 are re-graded above; the map entries for spec:149 (fallback), spec:150 (staging conflict), spec:154 (green missing) and spec:155 (locator) stand.

**S-002 size and grading detail.** V2 on coverage (85), V1 on restraint (65). Note. AGREED on method. The re-graded table, which both of us now accept: 1 Blocking (C-001), 1 Medium (C-004), and Notes for C-002, C-003, C-005 to C-012, C-014 (C-013 gets no row). The card headline "2 Blocking, 9 Medium, 3 Note" is rejected by both advocates; V1's "2 Blocking, 1 Note" is rejected too (C-002 was not Blocking, and eleven real defects were missing).

**S-003 calibration block.** V2's higher C (0.80), 75. Note. AGREED. The calibrator's charges against V2 (rows 1, 2, 9 overstated, row 7 unsupported, row 5 name-dependent) all hold after my re-check; the charge against V1 (risk coverage 0.55, no recommendations) also holds, because V1 missed C-004 and C-007 to C-014.

### Shared assumptions

- **A-001 ("the changes this task made" at plan:218 means the diff of tracked product files from the Q0 snapshot): ACCEPT, with one condition.** impl:131-132 builds the snapshot from a temporary index, impl:140 excludes the ledger from touched files, and mw:33 puts `./artifacts/` in the package. The condition is the index nuance under C-002: the reading is safe through the touched-file scoping, not through `git diff` alone. So the plan should say it.
- **A-002 (acceptance bullets run in file order at the end of their own task): ACCEPT.** impl:100 and impl:118. I withdraw my "scheduled by their dependency lines" wording in the card.
- **A-003 (the reviewers' reading of the live worktree equals the executor's): ACCEPT.** I re-read `SKILL.md:356`, `.gitignore:86` and `:92`, `pyproject.toml:176-199`, `.pre-commit-config.yaml` (via advocate 1 and the cache) and the plan lines cited above; they match. I could not check `reviewer_isolation: disabled`.

### Unique contributions

| # | Status after round 2 |
|---|---|
| U-001 line-356 locator (V2) | Valid, Medium (C-004). |
| U-002 Task 5 and 6 shared file (V2) | Valid on the fact, Note (C-005). |
| U-003 shellcheck fallback (V2) | Valid, now verified from a file, Note (C-007). |
| U-004 section 9 row map (V2) | Valid; keep in the merge, with rows re-graded. |
| U-005 Markdown-exclude loophole (V2) | Valid as a gap in the bullets, covered by plan:20 and qa:52, Note. |
| U-006 evidence log against the seven paths (V1) | Withdrawn as a finding by both advocates; the surviving residue is the missing "in this package" (Note). |
| U-007 clean-copy method (V2) | Valid, Note. |

## 4. Answers to advocate 1's specific claims

- **"Staging appears in no diff line, so the reviewer cannot see the plan:28 breach" (advocate 1, section 1).** Accepted in substance. One precision: a staged new file does appear in `git diff "$start"` [tool knowledge], but as the same new-file hunk that impl:147 produces for an untracked file, so the staged and unstaged cases look identical. The conclusion (per-task review cannot flag it) stands. This costs my round 1 reasoning, not the Blocking grade (C-001).
- **"The route that fires reliably is the other direction" (obey plan:28, cannot print `100755`).** Accepted, qa:49. Added: the managed FINAL (qa:311) is a second route, and mw:44 means neither can be repaired by editing the plan.
- **"mw:36 shows plan:28 is stricter than the protocol".** Accepted. The executor stages `.dev/tasks` itself; that is the executor, not a task, so it does not breach plan:28, but it shows the "no staging" text is wider than the system it runs in.
- **"V2's root-folder risk fails (`.gitignore:86`, `:92`)".** Already conceded in round 1; confirmed again.
- **"The line-356 locator is a plan-introduced anchor, not a spec requirement" (spec:195 has no line number).** Accepted. It does not lower the grade, because the plan is what the executor reads, and the plan is frozen once it starts (mw:44). It does make the repair a one-phrase edit.
- **"C-003, C-005 cannot fail under the executor" (impl:100, impl:118).** Accepted. I withdraw Medium on both.
- **"Still contested: a missed trap halts a `/sc:implement` run."** I narrow that claim. It holds for C-001 (a literal executor stops) and, in the tail, for C-004 (qa:281). It does not hold for C-003, C-005, C-006 to C-014, which I grade as Notes.
- **Advocate 1's "V2's rows 1, 2 and 9 are now Blocking, Medium and Note".** Accepted: C-001 Blocking, C-004 Medium, C-009 Note.

## 5. Updated assessment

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

