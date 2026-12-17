# Round 2 rebuttal: Variant 1 (reviewer-1-card, persona analyzer)

Verdict line (criticism a, conceded): **Verdict: PASS with advisory findings, zero blocking.**

## Response to criticisms (a-f)

**(a) No explicit verdict line. Conceded.** The card has none, and a reader has to count `blocking: true` objects. The line above is the fix. It changes no finding.

**(b) F2 remedy is thin, "consumer-unknown" is unexplained, and the all-`not checked` path is not named. Conceded in part, with a better remedy.**
- "consumer-unknown" was an admission that I could not name the step that would read the "unverified" label. I can now. The plan has six tasks and no final-report task (plan lines 26-117). The only places a label can land are the Task 4 artifact, the Task 5 guide wording and the Task 6 changelog wording, plus the ledger that `/sc:implement` prints (`~/.claude/skills/sc-implement-protocol/SKILL.md` line 199: a `compliant` line "may carry a `notes@` token"). So my Round 1 remedy ("final report lists REQ-1252004/005 as source-read only") pointed at a step that does not exist. The right place is Task 4's acceptance (plan lines 73-77).
- The path where all three Task 4 sections end `not checked`: plan line 75 allows `not checked` "with the reason ... when it could not read that file". Task 4's other acceptance lines (74, 76, 77) can all pass with three `not checked` sections. The `Covers:` line (plan line 67) still claims REQ-1252004 and REQ-1252005. Task 5 (plan lines 87 and 100) and Task 6 (plan line 117) then word every session and subagent sentence as "not verified", so nothing false ships, but REQ-1252004 and 005 end with zero evidence and the plan says nothing about whether that is a stop. V2 named this and I did not. It is real.
- One correction that cuts the other way: plan line 75's `not checked` is conditional on being unable to read the file. It is not a free pass. Both Round 1 statements described it as an open hatch. It is a hatch that depends on the executor's own report of failure, and Round 2 evidence below shows the read normally succeeds.
- Remedy, one clause in Task 4 acceptance: if all three sections are `not checked`, Task 4 is not complete; stop and report REQ-1252004 and REQ-1252005 as unverified. The artifact also states that live-session acceptance of those two criteria was not run.

**(c) F4 at MINOR leaves lint and sync with no owner. Countered for sync and tests, conceded for lint wording.**
- Sync has nothing to check. `make sync-dev` copies `skills, agents, commands, hooks, templates` into `.claude/` (project CLAUDE.md). The plan edits `src/superclaude/cli/user_settings_defaults.json`, a test file, `docs/` and `CHANGELOG.md` only, none of which is synced.
- Full suite: a repo-wide search of the live tree (excluding `.dev` and `.git`) for `PONYTAIL_DEFAULT_MODE` finds only the shipped default (line 15), the two stale assertions (`tests/cli/test_install_user_setup.py` lines 138 and 205), the preservation test (lines 253 and 260), the guide, `CHANGELOG.md` and the `docs/testing/` transcripts. No other test or code consumer exists, so a full-suite run adds little over the two files the plan runs (plan lines 47-48, 61).
- Lint and tests do have an advisory owner: `sc-implement-protocol/SKILL.md` lines 175-189 ("Extras (after verdict, never the gate)") detect and run `ruff`/`make lint` and `make test`/`uv run pytest`, scoped to the task's files where possible, and record `lint=` and `test=`. A failed extra "does not change the spec verdict" (line 187). So the owner is advisory, which is what MINOR means. I hold MINOR. I concede one line in Task 3 acceptance (run `make lint` on the new test) would make the owner explicit.

**(d) F1 rests on the 5.3.3 lead only. Countered with the pinned source.** I read the three pinned hook files at commit `4b36f09c2754e7663f93afe1ee8b79b684e59356` by plain HTTP GET (read-only, nothing run, nothing saved). In the pinned `hooks/ponytail-activate.js`, `activate()` returns at lines 33-35 (`if (mode === 'off') { clearMode(); process.exit(0); }`), and the statusline nudge section starts at line 73 ("Detects missing statusline config"), with `nudge` computed at line 116 and written at line 133. So under `off` the one-time note never fires at the pin either. The three files all differ from the 5.3.3 cache (`diff -q`), so 5.3.3 alone would not have been evidence; the pinned lines happen to match. F1 is now pin-grounded, not a lead.
- Two honest limits on F1. First, the paragraph (guide lines 517-524) sits inside Task 5's stated range, "about lines 448 to 565" (plan line 87), so the plan scope covers it even though the change list does not name it. Second, Task 5 acceptance (plan line 100) says "No sentence about session or subagent behavior is stronger than the evidence", and the statusline sentence is a session-start behavior with no Task 4 evidence, so a literal executor would have to hedge or edit it. That is an incidental backstop, not a directive, and Task 4 gathers nothing on it. F1 stays a non-blocking MAJOR, with the fix being one Task 4 section line and one Task 5 bullet.

**(e) F5 is weak. Conceded and dropped.** Plan line 46 is a Task 2 check applied when Task 2 runs; Task 3 depends on Task 2 (plan line 54) and runs after it. Nothing in the plan applies Task 2's line to the final diff. Round 1 only downgraded it to a note; I now drop it.

**(f) F3 partly restates existing guide text. Conceded, finding kept at MINOR.** The guide already says bare `/ponytail` switches on at `full` when the default is `off` (guide lines 541-543) and already lists `/ponytail off|lite|full|ultra` (lines 537-539). So plan line 91 is partly "keep". What survives is narrow and cheap: Task 4's third section covers only `/ponytail lite` (plan line 74) while Task 5 line 91 states three more behaviors. The pinned mode tracker answers all of them at lines 112-124 (`lite` at 112, `full` at 113, `ultra` at 114, `off` at 115, bare `/ponytail` mapping to `full` when the default is `off` at 117-124), so widening that one section costs nothing.

## Answers to the unresolved question

### 1. Which blocking rule is right for a pre-execution review?

Neither as worded. My disclosure exemption is wrong in principle, and V2's literal rule is too strict. I also overstated the source in Round 1 ("the source anticipates it"): lines 16, 39 and 53 do not accept a lower level of proof (see 2).

- **Why disclosure alone cannot exempt.** Telling the reader a criterion was not met does not meet it. Under my Round 1 rule any plan could escape any criterion by saying so. Disclosure only prevents a false claim (plan line 76 does that); it does not decide whether the criterion is satisfied.
- **Why V2's literal rule is too strict.** "Cannot satisfy a numbered source acceptance criterion" read as "cannot show it in a live session" would block any plan that obeys a stated safety rule such as plan line 71, even where the source itself names a different verification method (source line 27). Its only cure would be to break plan line 71.
- **Rule I propose.** A finding is blocking only if, with every task executed faithfully and every acceptance line passing, at least one holds:
  1. a numbered REQ is false or contradicted in the delivered state;
  2. a numbered REQ has no route to the level of evidence the source asks for, and no source text accepts a lower level (a disclosure is not acceptance);
  3. a shipped statement is false, or data is lost.
- **Applied.**
  - V2.F1/V1.F4: no REQ names a full suite; the only source mention is in the "worker estimate, not measured" block (source lines 10-21, line 16). Not triggered.
  - V1.F1: the stale sentence survives only if line 100 is ignored; with every acceptance line passing it cannot ship unhedged. Not triggered by faithful execution (see d).
  - V1.F2/V2.F2: test 2 below. Not triggered, but only narrowly.
- **Where my Round 1 flip warning goes.** I said a stricter rule would flip the verdict. Tested, a rule like "any REQ not shown in a live session" turns on a requirement the plan is forbidden to meet (see 3). That is a conflict to rule on, not a plan defect to revise, so I no longer treat it as the deciding fork.

### 2. Can the plan as written satisfy REQ-1252004 and REQ-1252005?

Two senses of "satisfy" matter.

- **The criterion is true of the product after Task 1.** Yes, on the evidence I read. At the pin: `ponytail-activate.js` lines 33-35 exit under `off` before any context is written, so no `PONYTAIL MODE ACTIVE` (REQ-1252004, session); `ponytail-subagent.js` lines 19-21 exit when the mode is absent or `off` and inject nothing (REQ-1252004, subagent); `ponytail-mode-tracker.js` line 112 maps `/ponytail lite` to `lite` (REQ-1252005). I read these files; I did not run them, and I did not read the pinned hooks manifest.
- **The criterion is shown in a fresh session.** No. No task starts a session (plan line 76 says so), and plan line 71 forbids executing vendor code. So on the main path the plan yields source-level evidence only, and on the Task 4 exception path (all three `not checked`) it yields none.

Does the source authorize the lower level?
- **Line 16 ("Assume the pinned plugin already supports off mode as described"): no.** It sits in the p5 row of the estimate block and scopes the hours (do not budget time to fix the plugin). The same sentence still says to "verify fresh-session and subagent silence, manual activation", so it does not waive the check.
- **Line 39 ("Current-pin runtime acceptance remains unchecked because only v5.3.3 is cached locally"): no.** It records the state when the summary was written and why. "Remains unchecked" leaves the obligation open.
- **Line 53 ("No tests, fresh-session checks... ran"): no.** It logs what the summarizing pass did.
- **Line 27 ("Preserve that current pin and verify its actual hooks, rather than relying on the older locally cached plugin"): this is the only line that supplies a method.** It names the pinned hooks as the verification object. That is what Task 4 does, and it is why test 2 is not triggered.
- **Line 25 ("then verify that a fresh session and its subagents receive no Ponytail rules until the user activates Ponytail manually"): binds.** It is the issue's own statement of the ask and says "verify" without a method. It binds at the same weight as REQ-1252004 and 005, which Task 4's `Covers:` line (plan line 67) already accepts. It does not override line 27's method or plan line 71.

Result under each rule: my Round 1 rule passes the plan trivially (disclosure). V2's rule passes it on the main path (true product, source evidence, method from line 27) and fails it only on the all-`not checked` path, which the one clause in (b) closes. Neither rule yields FAIL for the plan with that clause added.

### 3. Is a fresh-session check feasible inside plan line 71?

- **A live fresh-session check: not feasible inside plan line 71.** Local cache holds only `ponytail/5.3.3` (directory listing of `~/.claude/plugins/cache/ironclaude/ponytail/`, dated Nov 5), so the pin (v5.4.0) is not installed. Any session that loads the pin has to install it first, and any session that loads a Ponytail plugin runs its hooks, which the guide says "run with your permissions" (installation guide line 455). Both break "do not install, update or execute any vendor code". A session on the cached 5.3.3 would execute vendor code and would not test the pin.
- **The pinned-source read that line 71 allows: feasible, shown.** `curl` GET (read-only) of `hooks/ponytail-activate.js`, `ponytail-subagent.js` and `ponytail-mode-tracker.js` at the pinned SHA returned HTTP 200 with 9382, 3497 and 10370 bytes. So `not checked` because the source was unreachable should be rare.
- **Not known.** Whether Claude Code passes `env.PONYTAIL_DEFAULT_MODE` from `settings.json` into the hook process, and whether the pinned hooks manifest registers other hooks that emit context under `off`. Neither is shown by source reading of three files, and a search of `docs/` for `PONYTAIL MODE ACTIVE` finds no transcript. That residue is the real value of a live run, and it belongs in a stated follow-up (a person or sandbox run after install), not in this plan.

## Updated assessment of Variant 2

- **Right, and now partly stronger than I allowed.** V2.F2's all-`not checked` path (plan lines 67 and 75) is a real hole that my card did not name. V2.F3 (matrix omits the backed-up migration, source line 14, plan line 92) is accurate and, being a defect in the brief, needs no plan edit.
- **Wrong or overstated.** V2.F1 treated an estimate line as a requirement. V2.F2's remedy ("actual verification") cannot be done under plan line 71. Its Round 1 text said the plan "permits" `not checked` without noting the condition in plan line 75 ("when it could not read that file").
- **Honest credit.** V2 conceded both blocking flags in Round 1. I tested that concession instead of accepting it, and it holds: neither gap meets any of the three tests above.
- **Card quality.** The two-scale table and the "Drift" label (a post-execution term) on pre-execution items remain defects; V2 conceded them.

## New evidence

1. Pinned hook source (commit `4b36f09c...`), read over HTTP, not run: activate lines 33-35 (off exit) vs 73-133 (statusline nudge); subagent lines 19-21 (off exit); mode tracker lines 112-124 (`lite`, `full`, `ultra`, `off`, bare `/ponytail`). All three differ from the 5.3.3 cache by `diff -q`. I did not characterize those differences.
2. Local cache holds only 5.3.3. The pin is not installed, so a live run needs an install.
3. Repo-wide search: no consumer of `PONYTAIL_DEFAULT_MODE` besides the default, the tests named in the plan, the guide, the changelog and the `docs/testing/` transcripts. `docs/` has no `PONYTAIL MODE ACTIVE` text.
4. `sc-implement-protocol/SKILL.md` lines 175-189 (advisory lint and test extras, no sync) and line 199 (`notes@` token) show where an unverified label can and cannot land.
5. Plan line 87 puts guide lines 448-565 in Task 5's scope; plan line 100 is an incidental backstop for the statusline paragraph.

## Updated finding dispositions

| Finding | Disposition | Blocking | Reason |
|---|---|---|---|
| V1.F1 | kept (MAJOR) | false | Pin-grounded now: activate lines 33-35 exit before nudge at 73-133; Task 5's change list and Task 4 omit guide lines 517-524, but plan lines 87 and 100 are an incidental backstop, so not blocking. |
| V1.F2 | kept (MAJOR), merged with V2.F2. CHANGED (remedy only) | false | Remedy moves from a nonexistent final report to Task 4 acceptance: all three `not checked` means Task 4 is incomplete, and live-session acceptance is stated as not run. Source line 27 supplies the method, so test 2 is not triggered. |
| V1.F3 | kept (MINOR) | false | Task 4 section 3 covers only `/ponytail lite` (plan line 74); Task 5 line 91 states more; pinned tracker lines 112-124 give the evidence cheaply; guide lines 537-543 already hold most of the text. |
| V1.F4 | kept (MINOR), merged with V2.F1 | false | No REQ names a full suite; sync has nothing to check; `/sc:implement` extras (SKILL.md lines 175-189) run lint and tests as advisory; one line in Task 3 would make the owner explicit. |
| V1.F5 | dropped. CHANGED (was downgraded to a note) | false | Plan line 46 is a Task 2 check applied at Task 2 time; Task 3 runs after (plan line 54). No contradiction without an invented final-diff check. |
| V2.F1 | downgraded (MINOR), merged with V1.F4 | false | Estimate-block source (source line 16), no REQ, no other consumer; fails every blocking test. |
| V2.F2 | kept (MAJOR), merged with V1.F2 | false | The all-`not checked` hole is real (plan lines 67, 75); the live-session remedy breaks plan line 71, and the hook-reading method is named at source line 27. |
| V2.F3 | kept (MINOR, informational) | false | Brief lines 16-36 omit source line 14; plan line 92 covers it; fix the matrix, not the plan. |

## Updated per-point positions

| Point | Superior variant | One-line evidence |
|---|---|---|
| C-001 | TIE (was V1) | V1's remedy pointed at a nonexistent final-report step; V2's remedy breaks plan line 71; V2 alone named the all-`not checked` path (plan lines 67, 75); V1 matches the source method at line 27. |
| X-003 | V1 (reason changed) | Non-blocking because source line 27 names hook-reading as the method and the fetch works, not because the plan discloses the limit. |
| A-003 | TIE (rule changed) | Neither Round 1 rule holds: disclosure alone does not exempt, and "cannot show it live" is unpassable under plan line 71. Use the three-test rule in answer 1. |
| U-003 | TIE (was V1) | Dropped with V1.F5; no merged value. |

All other rows: no changes.

## Updated recommended verdict

**PASS** (with advisory findings, none blocking). Required edits before execution, all one-clause: (1) Task 4 acceptance: all three sections `not checked` means Task 4 is incomplete, stop and report REQ-1252004/005 as unverified; the artifact states live-session acceptance was not run; (2) add the statusline nudge as a Task 4 section and a Task 5 bullet for guide lines 517-524; (3) widen Task 4 section 3 to `lite`, `full`, `ultra` and bare `/ponytail`; (4) optional: one `make lint` line in Task 3. Residue for a person to rule on: whether `env` reaches the hook process and whether the pinned hooks manifest registers other context-emitting hooks. Only a live run after install shows that, and plan line 71 rules it out here.
