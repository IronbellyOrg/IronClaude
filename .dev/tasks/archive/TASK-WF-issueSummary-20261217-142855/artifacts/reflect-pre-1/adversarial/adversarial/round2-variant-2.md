# Round 2 rebuttal: Variant 2 (reviewer-2-card, persona qa)

Verdict line: **PASS with required one-clause edits. No finding in either card is blocking.** I tested that result against the strongest case for FAIL (next-but-one section) before accepting it.

In this file, "plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-1252/.dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md`, "source" is the `source.md` beside it, and "guide" is `/home/coder/workspaces/worktrees/IronClaude/issue-1252/docs/getting-started/installation.md`. All line numbers below were re-read in this round.

## Response to criticisms (a-g)

**(a) A "worker estimate, not measured" line treated as an acceptance criterion. Conceded for V2.F1 only.**
- Source line 16 is the p5 row of the block that runs from line 9 to line 21 and is headed "Effort breakdown (worker estimate, not measured)". Line 20 adds that the 2.25 hour total is "outside the class range". The numbered criteria are the six REQ lines (source 57-62), and none names a full suite, lint or sync. My card wrote "Source:16 explicitly requires all four kinds of verification" and rated it blocking. That overstated the line.
- Limit of the concession: V2.F2 does not rest on line 16. Its citations are source 25 (the issue's own ask: "verify that a fresh session and its subagents receive no Ponytail rules until the user activates Ponytail manually") and source 60-61 (REQ-1252004 and REQ-1252005). Criticism (a) hits F1, not F2.

**(b) Blocking flags do not match the card's own evidence. Conceded, and now tested rather than just accepted.**
- V2.F2's evidence (source 25, 60-61; plan 67, 74-76) does show a real verification-level gap. What it does not show is that executing the plan would produce a wrong or false result. The next section sets out why the blocking label fails even on the strongest reading.

**(c) Two severity scales, two taxonomies, and "Drift" on a pre-execution audit. Conceded.**
- The deviation table (card lines 18-22) says MEDIUM, MEDIUM, LOW and "Drift". The findings block (card lines 31-33) says MAJOR, MAJOR, MINOR and `missing-requirement`, `missing-requirement`, `other`. "Drift" belongs to the post-execution taxonomy, and nothing here has been executed, so nothing can have drifted. The findings block is the machine-read part; the table should not have carried a second, conflicting scale.

**(d) No grounding beyond plan and source, so the statusline defect was missed. Conceded, and the defect is real.**
- Guide lines 517-524 promise "the first session on the workspace gets a one-time note" about the statusline badge. In the cached 5.3.3 `ponytail-activate.js`, `activate()` exits on `off` at lines 33-36 (`clearMode(); process.exit(0);`), before the codebase map and before the statusline step ("// 3. Detect missing statusline config"). I also fetched the pinned file (commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) read-only; it has the same exit at lines 33-36 with no stdout write before it. So the note does not fire under `off`. I did not myself confirm V1's line numbers 73-133 for the nudge at the pin.
- Guide lines 504-515 (Task 5's named range) stop before 517. Task 5's overall range (plan 87, "about lines 448 to 565") includes 517-524, but no change-list bullet names it and the "otherwise unchanged" list (plan 101) does not list it either.

**(e) Header says haiku, self-report says "OpenAI GPT". Conceded.** Card lines 2-3 against line 36. It changes no finding, and it lowers trust in how the card was produced.

**(f) V2.F3 is about the review brief, not the plan. Mostly conceded.**
- The brief's last instruction (the "Persona instruction (qa)" line) tells the qa reviewer to audit the coverage matrix against the spec body and report any requirement-bearing span the matrix misses. V2.F3 did that: the matrix's inferred list (brief lines 16-36) has no entry for source line 14's "optional backed-up migration".
- It is a record defect, not a plan defect. The plan already covers the point (plan 92). So it stays informational, non-blocking, and needs no plan edit.

**(g) V2.F2's remedy ("actual verification") cannot be done under plan line 71, and my text did not note plan line 75's condition. Partly conceded, partly countered.**
- Conceded on line 75: it reads "or states `not checked` with the reason (for example the source was unreachable) when it could not read that file". My card said the plan "permits" `not checked` without that condition. The hatch opens only when the executor cannot read a pinned file. It is not a free pass.
- Conceded on the remedy: my card named no feasible fix, and "actual verification" is not something this plan can do as written.
- Countered on the reasoning: plan line 71 ("do not install, update or execute any vendor code") is the plan author's own constraint. I searched source.md for install, execute and vendor and found no ban; the only hit on installing is line 34, which describes the installer. A constraint written into the plan under audit cannot be the reason the plan is exempt from a source criterion, or any plan could escape any criterion by adding a constraint. The correct reason to reject "actual verification" is practical and different: it needs the pin installed in a throwaway profile, which is an added scope and a safety decision, and this plan should carry a label and a follow-up instead.

## Strongest case for keeping a blocking flag, and whether it survives

### Case for V2.F2 as blocking

1. **Two of six numbered criteria get no live evidence at any point.** REQ-1252004 and REQ-1252005 (source 60-61) are outcomes of a live session. Task 4 `Covers:` both (plan 67). Plan line 76 says no fresh session is started. No other task touches them. The coverage slice in the brief still marks both "covered" (rows REQ-1252004 and REQ-1252005).
2. **No source text accepts reading code as the evidence level.**
   - Source 25 and the p5 row (source 16) both say "verify" fresh-session and subagent behavior.
   - Source 27 ("Preserve that current pin and verify its actual hooks, rather than relying on the older locally cached plugin") names which hooks to check, the pinned ones and not the cached 5.3.3 copy. It says nothing about how.
   - Source 39 says "Current-pin runtime acceptance remains unchecked because only v5.3.3 is cached locally". That treats runtime acceptance as its own open item and gives the reason it is open: the pin is not installed here. It does not say reading the pin's code closes it. Source 53 ("No tests, fresh-session checks... ran") only logs what the summarizing pass did.
   - So V1's own test 2 ("no route to the level of evidence the source asks for, and no source text accepts a lower level") appears to trigger.
3. **The only obstacle is plan-authored** (plan 71), as shown under (g).
4. **A zero-evidence path exists.** If the pinned source is unreachable, all three Task 4 sections may say `not checked` (plan 75), the other acceptance lines (74, 76, 77) can all pass, and the ledger would still show the task done while `Covers:` claims both criteria.
5. **The failure runs the wrong way.** In the cached `ponytail-config.js` (lines 4-10, 85-88, 103-104) the default resolves in order: the `PONYTAIL_DEFAULT_MODE` environment variable, then a config file, then `full`. If the variable did not reach the hook, a new user would get `full`, which is more Ponytail, not none. The guide would then say the opposite.
6. **A live check is not exotic.** One throwaway profile with the pin installed would settle it.

### Why it does not survive as blocking

1. **Blocking should mean faithful execution produces something wrong.** Task 1 produces exactly what REQ-1252001 asks. Whether a fresh session is silent is decided by Task 1's value plus the vendor's code, not by how the plan verifies it. The plan cannot make REQ-1252004 false. It can only leave it less proven than the issue wanted.
2. **Nothing false ships.** Task 4 must state that the fresh-session behavior is read from source only (plan 76). Task 5 may say only what the artifact supports and must word `not checked` as not verified (plan 87, 100). Task 6's session and subagent wording is bound the same way (plan 117). An all-`not checked` run therefore produces hedged docs, not false ones.
3. **The residue V1 listed is smaller than stated.**
   - Whether `env.PONYTAIL_DEFAULT_MODE` reaches the hook: Claude Code's settings reference says `env` sets variables "for every session and for the subprocesses Claude Code starts from it", and its hooks page says a hook process "inherits the parent environment" apart from OTEL exporter variables and, when `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` is `1`, the variables that option strips (read through the documentation index at `https://code.claude.com/docs/en/settings-reference` and `https://code.claude.com/docs/en/hooks`). That is vendor documentation, not a live run, so it narrows the unknown without closing it.
   - Whether the pinned manifest registers other hooks that emit context: at the pin, `hooks/claude-codex-hooks.json` registers exactly three events: SessionStart to `ponytail-activate.js`, SubagentStart to `ponytail-subagent.js`, UserPromptSubmit to `ponytail-mode-tracker.js`. This came from a WebFetch summary, not a verbatim read, and the pin's `plugin.json` holds only `{"name":"ponytail"}`, so I could not confirm that this is the file Claude Code loads. The cached 5.3.3 manifest (`claude-codex-hooks.json`) has the same three events, and its `claude-band.json` has `"hooks": {}` with only a UI module.
   - The cached mode tracker writes "PONYTAIL MODE ACTIVE" only in the report-only branch (lines 112-131), which needs Ponytail to be on already. For `off` it writes "PONYTAIL MODE OFF" on deactivation (lines 150-156, 160-166). Ordinary prompts under `off` produce no output on Claude Code.
4. **The same dependency already ships.** Guide lines 504-506 and 449-455 already say the installer's `lite` value under `env` makes every session start inject at the lite level. The plan flips the value on a path that already exists; it adds no new unproven route. (Observation, not proof: the Ponytail ruleset injected into this agent's own start is labelled level lite. I did not check whether that value came from the variable or from a config file.)
5. **"Verify" has no stated level in the source.** The reading that source 27 and 39 point at live runs is plausible; the reading that deterministic early-exit code can be read to verify an outcome is also plausible, and the plan discloses which one it chose. A finding that depends on a contested reading of the source should not block when the cost of the other reading is a one-clause label.
6. **The zero-evidence path is conditional and cheap to close.** It opens only when the vendor source cannot be read (plan 75), and one clause closes it.

**Result:** V2.F2 stays non-blocking. What survives of the case are three required edits, listed under Answers 2.

### Brief checks on the other candidates

- **V2.F1 (full suite, lint, sync).** Does not survive. Source 16 is in the estimate block and no REQ names it. Task 2 and Task 3 already run the two installer test files (plan 47-48, 61). Sync has nothing to check: the plan edits `src/superclaude/cli/user_settings_defaults.json`, a test file, the guide and `CHANGELOG.md`, and none of those is copied by `make sync-dev` (which copies skills, agents, commands, hooks and templates). `/sc:implement` runs lint and tests as advisory extras after each verdict (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md` lines 175-187: heading "Extras (after verdict, never the gate)", lint row at 181, "Extra `fail` does not change the spec verdict" at 187). That is an advisory owner, which fits MINOR.
- **V1.F1 (stale statusline paragraph).** This is the only finding about a possible false shipped statement, so it is the most serious of V1's. It does not meet V1's test 3 on faithful execution: Task 5's acceptance (plan 100) forbids any session-behavior sentence stronger than the artifact's evidence, and the artifact has no statusline section, so a literal executor must hedge or reword it. The backstop is incidental, not a directive, so the fix (one Task 4 section line and one Task 5 bullet) is still required. Non-blocking.

## Answers

### 1. Is V1's three-test blocking rule right, and does source line 27 lower the evidence bar?

- **Line 27 does not lower the bar.** The sentence is "Preserve that current pin and verify its actual hooks, rather than relying on the older locally cached plugin." Its contrast clause is about which version to check. The criterion it relates to, REQ-1252004, is phrased as a fresh-session outcome (source 60), and line 25 asks to "verify that a fresh session and its subagents receive no Ponytail rules". Line 27 chooses the target (the pinned hooks, not the 5.3.3 cache) and is silent on method. Line 39 even calls runtime acceptance a separate item that "remains unchecked". V1 Round 2 applied test 2 by reading line 27 as "the only line that supplies a method"; that over-reads it.
- **The rule itself is mostly right.** Test 1 (a numbered REQ would end false) and test 3 (a shipped statement would be false, or data lost) are sound. Test 2 is sound in spirit but needs two corrections:
  - It must not be satisfied by the plan's own constraint. "No route inside plan line 71" is circular, because line 71 is plan-authored. Judge routes against the source's own limits.
  - It must say what the source's "verify" asks for. Where the source gives no level, the contested reading should not block.
- **Where I land, via a different route than V1.** Test 2 does not trigger, but not because line 27 accepts reading. It does not trigger because "verify" is level-unspecified in the source, the plan discloses its level, and nothing false ships. A workable merged rule: blocking only if, with every acceptance line passing, (i) a numbered REQ ends false or contradicted, (ii) a shipped statement is false or data is lost, or (iii) a numbered REQ ends with no evidence of any kind and the plan still reports it covered, with no one-clause fix inside the plan. Path (iii) is real only on the all-`not checked` branch, which the stop clause removes.

### 2. Does Task 4 establish REQ-1252004, or only make it likely? Should V2.F2 be blocking?

- **It makes it likely; it does not establish it.** A source read can show that `activate()` and the subagent hook exit on `off` before any output (cached activate 33-36, subagent 20-22; pinned activate 33-36) and that `/ponytail lite` maps to `lite` in the tracker (cached line 105). The documentation says the variable reaches hook processes. What no read can show is the combined behavior in a running session at the pin: the host passes the variable, no other registered hook speaks, and nothing else prints the phrase. That takes a live run.
- **Disposition: non-blocking, with a required label and two further clauses.** Required before execution, all one clause each:
  1. Task 4 acceptance: if all three sections are `not checked`, Task 4 is not complete; stop and report REQ-1252004 and REQ-1252005 as unverified.
  2. Task 4 acceptance: the artifact states, for REQ-1252004 and REQ-1252005, "read from pinned source only; no fresh session run; live-session acceptance not done". The plan already tells the worker to read the pinned plugin's hooks manifest (plan 71) but the acceptance list does not record it, so add: list every hook the manifest registers and whether any can emit context when the mode is `off`.
  3. The coverage slice should say "covered at source-read level" for these two rows, not "covered".
- **Follow-up outside this plan:** a person or sandbox run in a fresh profile after the pin is installed, to see the phrase absent and `/ponytail lite` working. Whether to add that run as new scope is the owner's call. It is not a defect in this plan, so it does not decide the verdict.

### 3. Is any finding still blocking? Final blocking values

| Finding | Blocking |
|---|---|
| V1.F1 | false |
| V1.F2 | false |
| V1.F3 | false |
| V1.F4 | false |
| V1.F5 | false (dropped) |
| V2.F1 | false |
| V2.F2 | false |
| V2.F3 | false |

None survives as blocking. The merged verdict is PASS with the required edits above.

## Updated assessment of Variant 1

- **Strengths confirmed.**
  - It was the only card grounded in live files, and every plan line it cited matches the plan (46, 50-61, 65-77, 81-101).
  - V1.F1 is a verified, unique defect in a shipped document (guide 517-524 against the activate exit at 33-36 in both the cache and, per my fetch, the pin).
  - Its Round 2 self-correction was honest: it withdrew "disclosure exempts a criterion", withdrew "the source anticipates it", and moved the remedy from a final-report step that does not exist to Task 4's acceptance (plan 73-77). That is the best remedy offered by either side.
- **Weaknesses that remain.**
  - Reading source line 27 as supplying a verification method (see Answer 1).
  - Calling V2's remedy impossible "under plan line 71" is circular, because line 71 is the plan's own constraint.
  - "Not known" for whether `env` reaches the hook is too strong; the vendor documentation answers it at documentation level.
  - No explicit verdict line in the original card (V1 conceded).
- **Net.** V1's blocking values are right, mostly for sound reasons. The one reason I replace is the line 27 argument.

## New evidence

1. **Plan line 75's condition is verified:** `not checked` is allowed only "when it could not read that file". This narrows the hatch that both Round 1 statements described as open.
2. **No install or execute ban in source.** A search of source.md for install, execute and vendor finds none beyond the installer description at line 34. Plan line 71's ban is plan-authored.
3. **Env propagation is documented.** Claude Code's settings reference says `env` applies "for every session and for the subprocesses Claude Code starts from it", and its hooks page says a hook process inherits the parent environment (with the OTEL and scrub exceptions above).
4. **Resolution order and failure direction.** In the cached `ponytail-config.js`, the default resolves from the environment variable, then a config file, then `full` (lines 4-10, 16, 85-88, 103-104). Failure of the variable to reach the hook means `full`, not silence.
5. **Pinned-commit reads (read-only WebFetch, summarizer level, nothing run or saved):** `hooks/claude-codex-hooks.json` registers SessionStart, SubagentStart and UserPromptSubmit only; `hooks/ponytail-activate.js` exits on `off` at lines 33-36 with no stdout write before the exit. A direct GitHub API call from Bash was refused by this session's launch guard, so I did not repeat it and used WebFetch instead. I could not confirm which file the pin's plugin metadata points at as the hooks manifest.
6. **Cached tracker behavior under `off`:** "PONYTAIL MODE ACTIVE" is written only in the report-only branch (lines 112-131); `off` writes "PONYTAIL MODE OFF" (lines 150-156, 160-166); ordinary prompts write nothing on Claude Code.
7. **Statusline gap placement.** Task 5's named ranges are 451-453, 504-515, 537-547 and 526-535 (plan 89-94); the statusline paragraph at guide 517-524 is in none of them and is not in the "otherwise unchanged" list (plan 101).
8. **Citation check on both cards:** the plan and source lines cited by V2 (plan 45-48, 58-61, 71-76, 92; source 14, 16, 25, 60-61; brief 16-36) and by V1 (plan 46, 50-61, 65-77, 81-101; source 39, 53) all match the files.

## Updated finding dispositions

| Finding | Disposition | Blocking | Reason |
|---|---|---|---|
| V1.F1 (stale statusline paragraph) | kept (MAJOR) | false | Guide 517-524 against activate 33-36 (exit on `off` before the statusline step), confirmed in the cache and at the pin. Paragraph sits outside Task 5's named ranges and is not on the unchanged list; plan 100 is an incidental backstop. Add one Task 4 section line and one Task 5 bullet. |
| V1.F2 (runtime checks only read) | kept (MAJOR), merged with V2.F2. CHANGED (remedy) | false | Remedy moves from a nonexistent final report to Task 4 acceptance: stop if all three sections are `not checked`, and label REQ-1252004 and REQ-1252005 as source-read only. |
| V1.F3 (Task 5 claims beyond Task 4 evidence) | kept (MINOR) | false | Task 4 section 3 covers only `/ponytail lite` (plan 74); Task 5 asserts `full`, `ultra` and bare `/ponytail` (plan 91). Widen one section; the guide already holds most of the text (guide 537-543). |
| V1.F4 (full suite, lint, sync) | kept (MINOR), merged with V2.F1 | false | Estimate-block line (source 16), no REQ, no synced directory touched, advisory lint and test extras (SKILL.md 175-187). Optional: one `make lint` line in Task 3. |
| V1.F5 (Task 2 vs Task 3 wording) | dropped. CHANGED (was kept as a nit) | false | Plan 46 is a Task 2 check; Task 3 depends on Task 2 (plan 54) and runs after it. A contradiction appears only if someone invents a final-diff check. |
| V2.F1 (full suite, lint, sync) | downgraded to MINOR, merged with V1.F4 | false | Same evidence as V1.F4; an estimate line is not an acceptance criterion. |
| V2.F2 (live-session checks replaced) | downgraded, merged with V1.F2. CHANGED (remedy narrowed) | false | Gap is real. The remedy is no longer "actual verification" but: stop clause, source-read-only label, and a listing of every manifest-registered hook (plan 73-77). A live run is an owner-scoped follow-up. |
| V2.F3 (matrix omits the migration requirement) | kept (MINOR, informational) | false | Brief 16-36 lacks source 14's backed-up migration; plan 92 covers it; fix the matrix, not the plan. |

## Updated per-point positions

| Point | Superior variant | One-line evidence |
|---|---|---|
| C-001 (runtime-check remedy) | TIE (was V1) | V1 Round 1 pointed at a final-report step that does not exist; V2's "actual verification" does not fit the plan; V2 alone named the `not checked` path (plan 75) and V1 Round 2 supplied the workable clause (Task 4 acceptance). |
| X-003 (runtime-check blocking) | V1 (reason changed) | Non-blocking because the source's "verify" is level-unspecified, the plan discloses its level (plan 76) and nothing false ships, not because source line 27 accepts hook-reading. |
| A-003 (meaning of blocking) | TIE (rule changed) | Neither Round 1 rule holds. Use: blocking only if (i) a numbered REQ ends false, (ii) a shipped statement is false or data lost, or (iii) a numbered REQ ends with no evidence of any kind and no in-plan one-clause fix. |
| U-003 (Task 2 vs Task 3 wording) | TIE (was V1) | Dropped with V1.F5; no merged value. |

All other rows: no changes.

## Updated recommended verdict

**PASS** (advisory findings only, none blocking). Required one-clause edits before execution:
1. Task 4 acceptance: all three sections `not checked` means Task 4 is incomplete; stop and report REQ-1252004 and REQ-1252005 as unverified.
2. Task 4 acceptance: the artifact states that REQ-1252004 and REQ-1252005 are read from pinned source only, no fresh session run, and lists every hook the pinned manifest registers and whether any can emit context under `off`.
3. Add the statusline paragraph (guide 517-524) as a Task 4 section and a Task 5 bullet.
4. Widen Task 4 section 3 to `lite`, `full`, `ultra` and bare `/ponytail`.
5. Coverage slice: mark REQ-1252004 and REQ-1252005 "covered at source-read level".
6. Optional: one `make lint` line in Task 3.

Open item for the owner, outside this plan: whether to add a live fresh-session run in a throwaway profile as follow-up scope.
