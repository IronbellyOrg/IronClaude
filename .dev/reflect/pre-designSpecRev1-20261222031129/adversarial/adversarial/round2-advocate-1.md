# Round 2 rebuttal: advocate for variant-1-original (reviewer 1, analyzer lens, haiku class, C 0.69)

Opponent: variant-2-original (reviewer 2, qa lens, opus class, C 0.80).
Citation keys: plan:N = `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`; spec:N = `source.md` in the same folder; impl:N = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; qa:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md`; mw:N = `/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`.
Method: Read, Grep and Glob only; nothing executed. Every line cited below was re-read live in this round.
Grade scale used: Blocking = the plan cannot be executed as written without breaking a stated rule or failing a stated check; Medium = a real defect that an executor will probably meet; Note = low-risk wording, hardening or latent hazard.

## 1. The executor facts you asked me to re-verify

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

## 2. Point-by-point positions

Format: winner (confidence), grade I now hold, status. "AGREED" means both advocates name the same winner and grade in their round 1 text (V2's statements are in `round1-advocate-2.md`, "Verdict on each disputed point" and "Concessions") and I accept it.

### Content differences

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

### Contradictions

**X-001 B4 resolved or partly resolved.** V2 (75): "Partly resolved". Grade: Medium. AGREED (V2 gives 55 on "partly"; same direction).
**X-002** is C-002: Note, V2 closer on grade, both mechanisms wrong. AGREED.
**X-003** is C-003: V1 on grade, Note. AGREED.
**X-004** is C-001: Blocking, 55. AGREED on grade.

### Structural differences

**S-001 section set.** V2 (80). Grade: Note. AGREED. V2's row map of the 14 verification rows of spec section 9 is a real extra and should go into the merge. Having re-read spec:140-155 against it, I found no row the map mislabels except row 8 (see C-008) and row 12 (spec:153, which the plan carries but without a method, see C-011).

**S-002 size and grading detail.** V2 on coverage (85), V1 on restraint (65). Grade: Note. AGREED on method. After the joint re-grade the table is: 1 Blocking (C-001), 1 Medium (C-004), the rest Notes (C-002, C-003, C-005, C-006 to C-014). V2's headline "2 Blocking, 9 Medium, 3 Note" is rejected by both advocates (V2 round 1 concession 8 says "about 1 Blocking, 2 Medium, 11 Note"; the only difference from mine is the hedged C-008). V1's 3 rows (2 Blocking, 1 Note) is rejected by me: one Blocking was wrong (C-002) and 11 real defects were missing.

**S-003 calibration block.** V2 (75) on the higher C. Grade: Note. AGREED. The calibrator charged V1 for coverage (risk_surface_coverage 0.55) and charged V2 for overstated rows 1, 2 and 9 and unsupported row 7. My re-check agrees with both charges: V1 missed C-004 and C-007 to C-014; V2's row 7 (root `artifacts/`) is wrong by `.gitignore:86` and `:92`, and V2's rows 1, 2 and 9 were Blocking, Blocking and Medium and are now Blocking (kept), Medium and Note.

### Unique contributions and shared assumptions

- **U-001 to U-005, U-007 (V2).** U-001 line-356 locator: valid, Medium. U-002 Task 5 and 6 shared file: valid, Note. U-003 shellcheck fallback: valid on the fact (I could not verify), Note. U-004 row map: valid, keep. U-005 Markdown-exclude loophole: valid as a gap in the bullets, but covered by plan:20 and the review contract, so Note, not "High". U-007 clean-copy method: valid, Note.
- **U-006 (V1).** My evidence-log row is withdrawn as a finding (see C-002).
- **A-001: ACCEPT, now resolved.** "The changes this task made" at plan:218 means the Q2 diff (impl:145) over the task's touched files, which are "product paths, not the ledger" (impl:140), and the package's `./artifacts/` is the ledger and task-owned evidence folder (mw:33). So untracked package artifacts and ignored `.claude/` mirrors are outside it. V2's condition (a) (an untracked evidence file at a repository path would join the review package, qa:9) does not apply to a log under `<pkg>/artifacts/`. The residual risk V2 listed as unverified (that `make test` leaves tracked files rewritten) is lower than stated: `tests/cli/test_verify_sync_hooks.py` replaces files only inside context managers that restore the original in `finally` (lines 69-77, 91-118 of the live test file), so a run that finishes leaves them unchanged.
- **A-002: ACCEPT.** Verified at impl:100 and impl:118 (section 1).
- **A-003: ACCEPT.** I re-read the cited anchors live (`SKILL.md:356`, `.gitignore:86` and `:92`, `import sys` at line 45 of the test file, `.pre-commit-config.yaml:119-123`) and they match. I could not check `reviewer_isolation: disabled`.

## 3. Response to V2's concessions and criticisms of V1

- V2 concession 1 (row 7 misreads `.gitignore`): accepted; it matches my round 1 check and section 2 C-002.
- V2 concessions 2 and 4 to 6 (rows 1 to 4, 9 to 14 over-graded or not spec divergences): accepted as to grade; I keep C-001 at Blocking at lower confidence than V2's card. I add one correction to concession 6: row 12 (C-012) is a real, if soft, deviation from a spec note (spec:212), so it stays a Note and not "not a divergence"; rows 13 and 14 are plan-quality remarks and I agree they are not spec drift.
- V2 concession 3 (row 5 depends on the temporary-directory name): accepted; I add the `mktemp` against Python `tempfile` difference.
- V2 weakness 2 (C-002 Blocking wrong): accepted and strengthened by mw:33.
- V2 weakness 3 (B4 resolved without checking the locator): accepted (C-004, X-001).
- V2 weakness 4 (B2 resolved while plan:229 reintroduces the unobservable claim): accepted (C-008).
- V2 weakness 1 (thin coverage) and weakness 5 (no fix text): accepted; this round adds a fix line for C-001, C-004 and C-008.
- Still contested: V2's steelman claim that a missed trap "halts a `/sc:implement` run". For C-003, C-005, C-006, C-007, C-009 to C-014 no stated rule of the executor halts on them (impl:118, qa:81), which is why I hold them at Note.

## 4. Updated assessment

**Agreed (both advocates, same winner and grade):** C-001/X-004 (Blocking, both at 55-60 percent), C-002/X-002 (Note, neither original grade right), C-003/X-003 (Note, V1 on grade), C-004/X-001 (Medium, V2 on fact), C-005 (Note), C-008 (Note), C-009 (Note), C-010 (Note), C-011 (Note), C-012 (Note), C-013 (no row), C-014 (Note), C-015, S-001, S-002 (method), S-003, A-001 to A-003.

**Still open (margin only, no winner dispute):**
1. **C-001 grade, Blocking against Medium (55/45).** Agreed in name, weakly. Evidence that would close it: whether the Task 2 reviewer subagent is given anything beyond the brief and the diff (qa:9 says no) so it can see the index; or a run of Task 2 under the executor showing whether the executor follows plan:59 or plan:28. If the reviewer cannot see staging and the executor follows the AC, the practical grade is Medium and only the spec drift (spec:213) remains.
2. **C-006 grade, Note against low Medium.** Evidence: how the executor names the temporary directory (a `mktemp` name can hold `Z`; a Python `tempfile` name cannot). A one-clause rewrite of plan:62 removes the question.
3. **C-007 grade, Note against Medium.** Evidence: the real executable name of the PyPI package `shellcheck-py` (not readable with the allowed tools). If it is `shellcheck`, the fallback fails as written and is a true but low-risk defect; the primary command at plan:66 still satisfies the AC.

**Points where my position changed from round 1:** C-002 from Blocking to Note (mw:33, impl:140); C-004 and X-001 from "not raised, resolved" to Medium and "partly resolved"; C-008 from "resolved" to a Note-level wording conflict; C-001 mechanism narrowed (qa:9 and impl:145: staging is not in the diff); C-006 narrowed to the `mktemp` case; C-009 and C-010 kept at Note with new reasons (F401 would land outside plan:218's seven paths; qa:52 lists explicit task instructions as an anchor).
