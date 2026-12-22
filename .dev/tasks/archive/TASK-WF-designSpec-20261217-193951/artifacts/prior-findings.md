# Reflect report: second pre-execution review of the Track A plan (issue 917)

## Header

- Mode: UC-1 (pre-execution), `--mode pre`
- Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-171950/TASK-WF-designSpec-20261217-171950.md` (24 tasks, 11 phases); this is the regenerated plan that replaced `TASK-WF-designSpec-20261217-162800` (first review: 11 Blocking, 19 Medium, 7 Note)
- Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-171950/source.md` (the design plus a `## Revision 1` section with rules RV-1 to RV-11 for the 11 first-review blockers and a list of Medium and Note findings not to repeat)
- Tier reached: 2 (forced by `coverage_degraded: parsed-sparse`; rule 4 of the rubric also fires)
- Status: **partial** (verdict FAIL). Reasons: 1 claim dropped and 4 narrowed at the evidence gate; the Tier 2 panel engine fell back to the legacy rotation with two model classes
- Calibrated confidence: 0.75 on the Tier 1 card (blind calibrator, sonnet class); reviewer cards 0.58 (reviewer-1) and 0.67 (reviewer-2), both ESCALATE
- Findings: **3 Blocking, 14 Medium, 8 Note** (ids M01 to M26; M22 was dropped at the evidence gate, so 25 findings); 2 Tier 1 findings dismissed (T1-F2, T1-F5)
- Coverage: parsed `coverage_pct` 1.0 (7 of 7 REQ ids on `Covers:` lines); `coverage_pct_union` 0.8545 lexical (47 of 55 rows); 8 lexical misses, 7 covered in substance, 1 real gap (LR-5, M13)
- Citations: 98 re-read by an independent validator, 97 ok (M13 line number 628 corrected to 630), 1 claim dropped (M22), 4 narrowed (M02, M04, M08, M17), 2 regraded by the consequence rule (M02 to Medium, M09 to Note); inferred citations 0
- Reviewers: reviewer-1 analyzer on the haiku class (alias `claude-gw-tier2`; it names itself GPT-5.2, which does not match the pin), reviewer-2 qa on the opus class (alias `claude-gw-tier1a`); the plan author's class (sonnet, alias `claude-gw-tier1b`) was excluded; calibrators are sonnet class
- Engine: `--t2-engine panel` requested (default); effective `legacy` (same fallback as the first review: `@wonsol` with the sonnet class excluded raises ExclusionExhausted, gateway resolution `launch: null`, rule D4)
- Adversarial merge: convergence 0.935 (29 of 31 diff points; round 1 was 0.613; threshold 0.80), base variant B (0.9313 against 0.9146), status success, no HIGH invariant-probe row open

## Verdict

FAIL. The regenerated plan fixes most of the first review's blockers, but three defects remain that stop it as written. First, the pilot study (Task 19) must pass its own `eval freeze`, which refuses without a `leak-audit.json` that only study 1 gets (M01). Second, replacement cases are never built and never get the seven leak checks (M03). Third, no task owns the `score` and `judge` command entries that verify first and run from the frozen copies, and no test changes one byte and expects a refusal (M04, borderline). The 14 Medium findings are counted and not repaired by this review.

## Findings: Blocking

- M01 Blocking (Decision): The pilot (Task 19) runs `eval freeze` and `eval verify` on its own study before its first call, but `freeze` refuses with `E-NO-LEAK-AUDIT` when `leak-audit.json` is missing, that file is written only in the study 1 root by Task 18, and Task 19 does not depend on Task 18. The pilot runs over the 3 development cases, which live in `dev/` outside any study `cases/` folder, and Task 19 creates only `study.json` and `arms.json`, so the pilot's case folder, its `leak-audit.json` and the `analysis-plan.md` that the `scorers` group hashes have no source. The pilot is exempt from calibration "and from nothing else". Task 19's acceptance (the pilot's own freeze and `verify` exit 0 before the first call) cannot pass as written. Both cards and the Tier 1 card agree. (origin A+B, C-001, confidence 0.85)
  - Evidence: `plan:159` "`freeze` refuses with `E-NO-LEAK-AUDIT` when that file is missing" ; `plan:254` "run `eval freeze` and `eval verify` on the pilot study before its first call" ; `plan:254` "over the 3 development cases with its own `arms.json`" ; `plan:241` "Results go to `leak-audit.json` in the private study root" ; `plan:252` "Depends on: Task 11, Task 13, Task 14, Task 16, Task 17" ; `plan:21` "never inside a study root's `cases/` folder" ; `plan:183` "exempt from the calibration requirement and from nothing else"
  - Repair: Tasks 11 and 19 in the plan file: either exempt a `pilot: true` study from `E-NO-LEAK-AUDIT` or audit the development cases and write the pilot's `leak-audit.json`; say where the pilot's cases and `analysis-plan.md` come from.
- M03 Blocking (Missing): Replacement cases are never built and never pass the seven leak checks. Task 16 builds and leak-checks only the 30 selected cases; Task 18 replaces a case that fails the leak reader "from the selection order" and names only the two reader audits for a replacement. The spec requires the seven checks and the reader audit on every case, and the readers cannot make the 25-character, timestamp and 6-word checks, so a replacement can enter the 30 unchecked. The same Task 18 text also names two sources for replacements (the selection order; the excluded pool or eligible cases beyond the 30), a wording inherited from RV-8. (origin B, C-007, confidence 0.65)
  - Evidence: `plan:218` "Build the case bundles with `eval build-case` for the 30 selected cases" ; `plan:218` "Run `eval leak-check` on every case." ; `plan:241` "For each selected case and each replacement it runs the two reader audits" ; `plan:241` "replaced from the selection order" ; `plan:241` "replacements come from the excluded pool or from eligible cases beyond the 30" ; `source:199` "a deterministic checker (seven checks) and a tool-free reader audit run on every case"
  - Repair: Tasks 16 and 18 in the plan file: build each replacement with `eval build-case`, run `eval leak-check` on it before its reader audits, and name one source for replacements.
- M04 Blocking (Missing): No task owns the command entries that make `score` and `judge` run `verify` first and run from the frozen copies. Task 1 makes every subcommand body import one function from its repository module; Task 9 says the CLI entry "runs `verify` first" but writes only `calls.py` and `score.py`; Task 11 writes the entry script in `frozen/` and tests it by running the script, not the `eval score` or `eval judge` command. AC-A-10 (one changed byte makes `run`, `judge` and `score` refuse) therefore has no owner for the `score` and `judge` entries, and no test in Tasks 9, 11 or 13 changes a byte and expects a refusal. Narrowed to what the text shows: the frozen prompts and proxy are read from the frozen copy and `run` verifies before each repeat, and the pre-call `verify` in the supervisor paragraph can be read to cover judge calls, so the gap is the `score` and `judge` command entries and the changed-byte tests, not the whole of frozen execution. Advocate A refuted Tier 1 F3 on the ground that the scaffold owns registration; both advocates later agreed registration is not ownership of the entry. (origin B+T1, C-010, C-011, X-001, confidence 0.6)
  - Evidence: `plan:33` "Every subcommand body imports exactly one named function from its module" ; `plan:134` "the CLI entry, which runs `verify` first" ; `plan:159` "an entry script in `frozen/` inserts the `frozen/` folder first on `sys.path`" ; `plan:163` "runs the entry script from `frozen/`" ; `plan:183` "`judge` (a supervisor-only function builds the pair list from results and keys" ; `merged-requirements.md:550` "`run`, `judge` and `score` use only those copies" ; `merged-requirements.md:707` "One changed byte makes `verify` exit 1 and `run`, `judge`, `score` refuse"
  - Repair: Tasks 9, 11 and 13 in the plan file: assign the `score` and `judge` command entries (verify, then the frozen entry script) and add a test that changes one byte and expects `run`, `judge` and `score` to refuse.

## Findings: Medium

- M02 Medium: Tasks 17 and 18 make live calls through the Task 13 launch path before any freeze exists (the first freeze is the pilot's, Task 19), and the plan does not say which command issues the smoke calls or whether their proxy starts from the repository copy. The frozen-copy and `verify` rules are stated for scored runs, and `preflight/` is outside scoring, so an executor can run smoke calls from the repository copy: this is a missing instruction, not a changed decision. Regraded from Blocking to Medium after the evidence gate. (origin A, C-002, confidence 0.7)
  - Evidence: `plan:172` "starts one process from the frozen copy of" ; `plan:183` "`verify` runs before the first call, before each repeat" ; `plan:230` "through the real launch path of Task 13" ; `plan:228` "Depends on: Task 13, Task 10, Task 15, Task 3" ; `plan:241` "reusing the launch path of Task 13" ; `source:139` "verify freeze_root, re-hash loaded inputs" ; `plan:33` "fifteen eval subcommands: `harvest`, `select`, `build-case`"
  - Repair: Tasks 12, 13 and 17 in the plan file: say how preflight calls (LR-0 and LR-1) start the proxy, which command issues them, and whether they skip the frozen-copy and `verify` rule or follow a preflight freeze.
- M05 Medium: Task 13 requires `CLAUDE_CONFIG_DIR` "unset" and tests it as "absent", but `ClaudeProcess.build_env` copies the parent environment and only updates it from `env_vars`, so a variable cannot be removed that way, and `process.py` may not be edited. If the launching shell sets the variable, the call keeps it and can load the owner's `CLAUDE.md` and memory. Graded Medium: the plan says the helper "overrides it" (an override value is a possible repair), the LR-0 marker check would show a leak before any scored call, and the Task 13 test as written passes whatever the parent sets. Both advocates agree A's point holds. (origin A, C-004, confidence 0.65)
  - Evidence: `src/superclaude/cli/pipeline/process.py:178` "env = os.environ.copy()" ; `src/superclaude/cli/pipeline/process.py:182` "env.update(env_vars)" ; `plan:183` "`CLAUDE_CONFIG_DIR` unset" ; `plan:186` "(including `CLAUDE_CONFIG_DIR` absent)" ; `plan:188` "`src/superclaude/cli/pipeline/process.py` is unchanged" ; `plan:230` "a planted marker line in each is not echoed"
  - Repair: Task 13 in the plan file: set `CLAUDE_CONFIG_DIR` to the private HOME's folder (an override) or build the call environment outside `ClaudeProcess`, and test the effective environment.
- M06 Medium: Task 22's acceptance says call counts "sum to the planned calls", but the plan's own stop rules allow fewer calls: a failed seat means the chair never runs, and an arm whose INVALID cases exceed 10 percent is stopped. A correct run can fail the check. The mismatch arises only on failure paths the plan prescribes, so it is Medium. (origin A, C-006, confidence 0.65)
  - Evidence: `plan:291` "call counts that sum to the planned calls (the formula above for the arms that remain) plus retries" ; `plan:183` "so the chair never runs on fewer drafts" ; `plan:183` "an arm whose INVALID cases exceed 10 percent of n after retries is stopped and reported INVALID"
  - Repair: Task 22 in the plan file: sum to the planned calls less the calls the stop rules prevented, stated per arm.
- M07 Medium: One pool beyond the drawn 30 feeds the 3 development cases, the 5 real-case probes and every replacement, with no rule keeping them apart, so a replacement can be a case already used as a pilot or probe case. "Excluded pool" is never defined, so a replacement could come from a decision that failed E1 to E13. The stop-rule number 14 is not derived in the plan; the spec derives only 8 (3 + 5). Tier 1 F4 and B F3 are the same defect. (origin B+T1, C-008, confidence 0.65)
  - Evidence: `plan:218` "taken from the excluded pool or from eligible cases beyond the drawn 30, never from the 30" ; `plan:241` "replacements come from the excluded pool or from eligible cases beyond the 30" ; `plan:211` "at least 14 decisions are available beyond the 30" ; `source:295` "3 development cases and 5 real-case probes need 8"
  - Repair: Tasks 15 and 16 in the plan file: define the pool, reserve disjoint sets for development cases, probes and replacements, derive the number 14, and say a replacement must be eligible.
- M08 Medium: `leak-guard` scans the staged diff "for any path under the private root",, and Task 16's `case-set-summary.md` lists "the roots used" and is staged for the exit-0 check. The plan never says whether the matcher tests a staged file's location or the text of the diff, so the Task 16 exit-0 check can fail on its own summary or pass without testing anything. Not verified: how a real matcher would behave, so it is not Blocking. (origin B, C-012, confidence 0.55)
  - Evidence: `plan:100` "and for any path under the private root and exits 1 with `E-PRIVATE-STAGED`" ; `plan:207` "--out ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl" ; `plan:218` "the number of probe items per set, and the roots used" ; `plan:21` "Real case files, keys, runs and judgments live in the private data root"
  - Repair: Task 6 in the plan file: define the matcher (file location versus text) and test it with the plan's own text staged.
- M10 Medium: The spec says every writer (runs, judgments, scores, report) records `freeze_root`. The plan assigns it to the run and judgment files (Task 13) and the scores file (Task 9) but not to the report renderer (Task 14), whose text and tests never mention it, while Task 19 requires every output file to record it. The pilot would show the omission and Task 19 sends the fix to the owning task, so Medium. Unresolved in the debate: advocate B holds Blocking (named spec behaviour absent from the only task that builds the report), advocate A holds a local coverage weakness. (origin B, C-014, confidence 0.6)
  - Evidence: `source:303` "every writer (runs, judgments, scores, report) records `freeze_root`" ; `plan:194` "`report --study <dir>` renders from the scores" ; `plan:257` "every output file recording `freeze_root`" ; `plan:258` "Defects found are fixed in the owning task's files before Task 20 starts"
  - Repair: Task 14 in the plan file: state that `report.md`, the summaries and `report-public.md` record `freeze_root`, and test it.
- M11 Medium: Task 14's list of report contents omits the per-arm items AC-A-18 requires: Q with its intervals, agreement, better/worse/equal/unknown counts, and failed and INVALID counts. The task's tests check the limits text, privacy and the missing word "equivalent", so they could pass with none of them. The scores carry the values (Task 9), so the omission is in the renderer's text, not in the computation; AC-A-18's own check is a review against FR-A-075. (origin B, C-015, confidence 0.65)
  - Evidence: `merged-requirements.md:715` "holds, per arm, Q with its intervals, agreement, b/w/e/u, failed, INVALID and timeout counts" ; `plan:194` "each arm's substitution rate and timeout count"
  - Repair: Task 14 in the plan file: list the AC-A-18 items and test that they render from a synthetic scores file.
- M12 Medium: AC-A-20 is half tested. Task 4 checks every prebuilt request against contract section 2, but no task checks `result.json` against contract sections 4 and 5; Task 2's tests check exit codes and states, not the fields. (origin B, C-016, confidence 0.65)
  - Evidence: `merged-requirements.md:717` "checks prebuilt requests and `result.json` against contract sections 2, 4 and 5" ; `plan:81` "a contract compatibility test checks every prebuilt request against the contract section 2 names and types" ; `plan:50` "Tests show READY with exit 0, PARTIAL with exit 20"
  - Repair: Task 2 in the plan file: add a compatibility test of `result.json` against contract sections 4 and 5.
- M13 Medium: The spec says plan 1 must name the live run LR-5 (the Phase 3 run, run under plan 2), but the plan names only LR-0 to LR-4. The Tier 1 card's claim that its eight unmatched rows are all covered in substance is wrong for INF-035 (spec line 274, LR-5). (origin B, C-017, confidence 0.75)
  - Evidence: `source:274` "LR-5 Phase 3 run (named, run under plan 2)" ; `plan:24` "(LR-0 to LR-4)" ; `merged-requirements.md:630` "LR-5 Phase 3 run (named here, run under plan 2)" ; `t1-card.md:8` "8 did not (INF-002, 011, 013, 017, 033, 035, 041, 045), all covered in substance"
  - Repair: Constraints in the plan file: name LR-5 and state it runs under plan 2.
- M14 Medium: Task 19, a live paid task, has no dependency path to Task 18, where the recount of E can stop the plan, and Tasks 19, 21 and 22 do not list the E-count task (Task 15) directly as the spec asks; Task 15 reaches them only through other tasks. The prose rule "no later task starts" stops an executor that follows it; the `Depends on:` lines alone do not. Unresolved in the debate (advocate A: inherited through Tasks 16 and 20, a direct-list slip; advocate B: the Task 18 stop does not reach the pilot). (origin B, C-018, confidence 0.6)
  - Evidence: `plan:252` "Depends on: Task 11, Task 13, Task 14, Task 16, Task 17" ; `plan:239` "Depends on: Task 8, Task 13, Task 16, Task 17" ; `plan:264` "Depends on: Task 11, Task 14, Task 18, Task 19" ; `plan:241` "no later task starts" ; `source:317` "later live tasks list the E-count task in `Depends on:`"
  - Repair: Task 19 in the plan file: add Task 18 and Task 15 to `Depends on:`, and list Task 15 in Tasks 21 and 22.
- M15 Medium: The freeze environment record includes the Claude Code version, and the plan does not say how it is read. A `claude --version` call would need a process that CORE `freeze.py` may not start and that the `_proc.py` allow-list does not contain. The record never gates comparability, so the effect is small; B's claim that the call is needed is not established (the value could be read from package metadata). (origin B, C-019, confidence 0.55)
  - Evidence: `plan:159` "The environment record lists `uv.lock`, Claude Code version" ; `plan:33` "the one helper that runs read-only `gh`, `git` and `superclaude review panel resolve` commands" ; `plan:164` "`freeze.py` imports no LIVE module and no `subprocess`" ; `plan:159` "it is reported and never gates comparability"
  - Repair: Task 11 in the plan file: say how the Claude Code version is read, or add `claude --version` to the `_proc.py` allow-list.
- M16 Medium: Task 20 expects `eval verify --require-committed` to exit 0 after the commit and before any scored call exists, but Task 11 defines no rule and no test for the case of no scored calls (the comparison "earlier than the earliest `started_at`" has no earliest). (origin B, C-020, confidence 0.6)
  - Evidence: `plan:159` "earlier than the earliest `started_at` of any scored call" ; `plan:162` "`--require-committed` failing when the manifest is not committed or is committed after a scored call" ; `plan:266` "run `eval verify --require-committed` (exit 0)"
  - Repair: Task 11 in the plan file: define the no-scored-call case as a pass when the manifest is committed, and test it.
- M17 Medium: The list of processes that may open `keys/` omits `case-audit` (Task 18), whose mapping reader prompt holds the owner's words from the key. The mapping reader is an audit call, so the list (and the Task 4 test built on it) should name it. (origin probe, INV-004, confidence 0.5)
  - Evidence: `plan:76` "the case builder, `judge` pair building, `freeze`, `verify`, the leak tools and `score` may open keys" ; `plan:241` "The mapping reader's prompt holds the owner's words from the key" ; `plan:187` "no key bytes reach any child argument, environment value or prompt" ; `source:286` "its prompt holds the owner's words from the key"
  - Repair: Task 4 in the plan file: add `case-audit` to the key openers.
- M18 Medium: The LR-0 check that the text of `CLAUDE.md` and of the auto-memory folder does not appear in a call needs "a planted marker line in each", but the plan does not say where the markers are planted or that they are removed. Read literally, a marker goes into the owner's real `CLAUDE.md` and memory folder and stays there. (origin probe, INV-005, confidence 0.5)
  - Evidence: `plan:230` "a planted marker line in each is not echoed" ; `plan:230` "text of `CLAUDE.md` and of the auto-memory folder does not appear in the call"
  - Repair: Task 17 in the plan file: plant the markers in copies under the private root (or a test HOME) and say they are removed afterwards.

## Findings: Note

- M09 Note: (Wording ambiguity: plan:33 states the `_proc.py` exception, and the direct reading of the test passes; regraded from Medium to Note after the evidence gate.) The layer test is worded "walks the imports of every CORE module" and names no exception for the helper `_proc.py`, which the same task says CORE modules must use. Under a transitive reading it fails on every module that uses `_proc.py` and on `freeze.py`, which reuses `sha256_json` from `panel.py`, and `panel.py` imports `subprocess`. Under a direct reading it passes. The spec allows "one named helper module". (origin B, C-013, confidence 0.55)
  - Evidence: `plan:38` "walks the imports of every CORE module and fails if one imports a LIVE module" ; `plan:33` "they reach `gh`, `git` and `panel resolve` only through `_proc.py`" ; `plan:159` "reuse `sha256_json`, `panel.py` line 579" ; `src/superclaude/cli/review/panel.py:19` "import subprocess" ; `source:302` "except through one named helper module"
  - Repair: Task 1 in the plan file: say whether the walk is direct or transitive and name `_proc.py` and the `panel.py` helper as the allowed exceptions.
- M19 Note: Task 13 says "R is 3 repeats fixed in `study.json`" while the pilot runs 1 repeat. The pilot has its own `study.json`, so it can hold 1; the sentence should say R is fixed per study. Both advocates reduce the point to wording. (origin A, C-003, confidence 0.7)
  - Evidence: `plan:183` "R is 3 repeats fixed in `study.json`" ; `plan:254` "run those arms with 1 repeat each" ; `plan:254` "state in the note that one repeat cannot make a case comparable"
  - Repair: Task 13 in the plan file: "R is fixed in a study's `study.json`".
- M20 Note: Task 20 lists "then run `eval freeze`" before the sentence that runs the full decide tests, while the parenthesis says the tests must pass before the freeze. The rule is stated, so the sentence order is the slip. (origin A+B, C-005, confidence 0.75)
  - Evidence: `plan:266` "then run `eval freeze` to write `resolved/` and `freeze.json`" ; `plan:266` "it must pass before the freeze, NFR-A-009"
  - Repair: Task 20 in the plan file: move the pytest sentence before the freeze.
- M21 Note: Task 17's acceptance says arms are "removed from `arms.json` for study 1", but that file is created in Task 20, which already creates it "less any arm removed in Task 17". The behaviour is present; the verb names a file that does not exist yet. (origin B, C-009, confidence 0.7)
  - Evidence: `plan:235` "are removed from `arms.json` for study 1" ; `plan:266` "less any arm removed in Task 17"
  - Repair: Task 17 in the plan file: say the arms are excluded from the arms of study 1.
- M23 Note: The Constraints list of stop rules omits the calibration-failure stop, which Task 21 states itself. (origin B, C-022, confidence 0.7)
  - Evidence: `plan:26` "a smoke failure of the baseline, judge, reader or main-comparison model (Task 17)" ; `plan:280` "on fail the plan stops with one `DECISION NEEDED:` line"
  - Repair: Constraints in the plan file: add the calibration stop (Task 21).
- M24 Note: `resume` is used as if it were a command (Tasks 13 and 19), but the fifteen eval subcommands do not include it; Task 22 says only that the run is resumable. It is a mechanism, not a missing recovery. (origin B, C-023, confidence 0.65)
  - Evidence: `plan:183` "`resume` skips only cells whose completion record exists" ; `plan:288` "the run is resumable at any point"
  - Repair: Task 13 in the plan file: say that `run` resumes on its own, or name the command.
- M25 Note: `--study` is written as a folder (`--study <dir>`) in some tasks and as an id (`--study owner30-s1`) in others, and Task 20 runs `freeze` in the committed folder while keys and frozen copies sit in the private root of the same name. (origin probe, INV-006, confidence 0.5)
  - Evidence: `plan:100` "`eval leak-guard --study <dir>`" ; `plan:276` "`eval calibrate --study owner30-s1`" ; `plan:266` "Create `.dev/decide-eval/studies/owner30-s1/`"
  - Repair: Task 1 in the plan file: define what `--study` takes and how the committed folder and the private root are tied.
- M26 Note: Task 17 keeps "9 to 27 calls" for nine models and then adds one case-sized prompt per model besides the tiny prompt, which makes at least 18. (origin probe, INV-007, confidence 0.5)
  - Evidence: `plan:230` "9 to 27 calls" ; `plan:230` "measured on one case-sized prompt of about 100 KB per model besides the tiny prompt"
  - Repair: Task 17 in the plan file: restate the call range.

## Dismissed

- T1-F2 | origin: A | dismissed | reason: The seat models of `panel-small3` are known before the smoke gate: Task 10 resolves the template with the same flags and `--run-id`, and Task 17 depends on Task 10. Advocate A's refutation stands; advocate B did not raise it. | evidence: plan:151 "the resolution holds three distinct models and none of class gpt or muse" ; plan:228 "Depends on: Task 13, Task 10, Task 15, Task 3"
- T1-F5 | origin: B | dismissed | reason: Task 13's size alone shows no wrong behaviour (the same ground on which run 1 dismissed its C-017). B confirmed it as a Note; no cited source requires a smaller task. | evidence: t1-card.md:17 "it is the largest task of the plan"

## Sufficiency verdict

Claim tested: fixing the Blocking findings of this review makes the plan executable and safe. Verdict: not falsified (INV-009). With the pilot freeze path (M01), the preflight path (M02), the replacement build and check (M03) and the command entries (M04) repaired, the defects left are ones the plan's own gates surface before any paid scored call and that its repair clauses cover: the layer test and the frozen-copy test (Tasks 1 and 11), the call-environment and marker checks (LR-0, Task 17) and the report fields (the pilot, Task 19). No trace was found that needs none of the Blocking fixes and still stops the plan or exposes private data.

## Shared assumptions

- A-001 | outcome: the Revision 1 rules and the requirements are binding, with `source.md` winning where they differ | basis: `plan:19` "Where it differs from the design, the Revision wins for this plan"; both advocates ACCEPT or QUALIFY (A 100, B 85). M11, M12, M13 and M04 fail if only the design body binds the plan.
- A-002 | outcome: acceptance lines are read literally; `Depends on:` lines and prose stop rules are both read, and a gap between them is Medium | basis: advocate A QUALIFY 99, advocate B QUALIFY 70 ("a prose stop rule binds an executor that reads the whole task"). Used for M14, M06 and M20.
- A-003 | outcome: rejected as stated: neither card walked the Revision 1 rules M12 to M37 one by one | basis: both advocates MIX in round 2. The orchestrator walked them (invariant probe INV-008): all have a matching task text; the gaps found are M05 (M18 of the first review), M09 (M15) and M20 (M35 order).

## Unresolved

- C-014 (M10) and C-018 (M14): advocate A MIX against advocate B B in round 2. Both graded Medium by the consequence rule. An executor that treats the spec's "must not repeat" list as binding would raise M10 to Blocking; this review does not.
- Disagreements with the advocates' own grade remarks (the winner words do not carry grades): both advocates called the changed-byte tests (inside M04) and the private-path guard (M08) Blocking; M04 stays Blocking because the command entries have no owner, M08 stays Medium because the matcher's behaviour is not verified.
- Not checked by the cards or here: whether a pre-commit hook would stop staged private text (M08); whether `CLAUDE_CONFIG_DIR` is set in the launching environment (M05); the contract file itself (`.dev/issues/917/spec/contract.md`) against Task 2's field list (M12).
- Probe rows: INV-001, INV-008 and INV-009 ADDRESSED; INV-002 is carried in M07, INV-003 inside M01, INV-004 to INV-007 are M17, M18, M25, M26. No HIGH row.

## Coverage matrix (Step 1B.0)

Parsed rows (Pass 1, `ID_REGEX`): REQ-917001 to REQ-917004 matched Task 24; REQ-917005 and REQ-917007 matched Task 2; REQ-917006 matched Task 2 and Task 12. Parsed coverage is 7 of 7. Inferred rows (Pass 2): 48, of which 40 matched at containment 0.6 and 8 did not (below). Union coverage `coverage_pct_union` 0.8545; `S_dev_density` 0.1455.

## Inferred requirements (Pass 2)

Each row is a verbatim quote of the spec with its `source.md` line; a quote that does not occur at its line is dropped at emission (none dropped). Match = case-folded content-word containment of at least 0.6 against one task body.

| id | spec line | quote | match |
|---|---|---|---|
| INF-001 | 13 | freezes cases, arms and scorers by hash before any scored call | Task 11 (0.625) |
| INF-002 | 19 | the panel arm is a setting resolved through the existing panel resolver, so it runs before Track B exists | none (best Task 13, 0.545) |
| INF-003 | 20 | Headline number is the not-worse rate Q, with the better, worse, equal counts for differing cases | Task 9 (0.8) |
| INF-004 | 21 | Freeze manifest, verifier called before every stage, scores written once | Task 23 (0.667) |
| INF-005 | 22 | Holdback by construction: separate key folder, no tools in arm processes, one loader that cannot open keys | Task 4 (0.692) |
| INF-006 | 23 | Real case text and keys live outside every git checkout; only hashes and aggregates are committed | Task 4 (0.818) |
| INF-007 | 24 | One extension seam: a new arm kind is one entry in the arm registry; scoring reads only `result.json` and the model-evidence file | Task 13 (0.615) |
| INF-008 | 25 | v0 and the pipeline both return the `decisions[]` row; exit codes 0, 20, 21, 22, 1, 2 | Task 2 (0.8) |
| INF-009 | 50 | CORE imports nothing that launches a process, and LIVE may import CORE | Task 13 (0.857) |
| INF-010 | 63 | use only the standard library (requirements, section 2), so their frozen copy can run alone | Task 8 (0.778) |
| INF-011 | 88 | T0 adds one name to the tuple and creates the two files. | none (best Task 8, 0.5) |
| INF-012 | 92 | Until Track B registers the configuration the runner refuses the arm. | Task 13 (0.714) |
| INF-013 | 100 | `config` is always written as `v0`; a request with no `config` exits 2 until the merge step defines the depth default | none (best Task 13, 0.5) |
| INF-014 | 101 | rejects forbidden fields (`recommendation`, `pick`, `classification`, `prior_verdict`, `answer`, `owner_answer`, `human_answer`) at any depth with exit 2 | Task 2 (1.0) |
| INF-015 | 102 | a bad row becomes `failed` with its cause, nothing is repaired; writes `result.json` atomically | Task 2 (0.7) |
| INF-016 | 103 | its sha256 is pinned by a test | Task 4 (0.667) |
| INF-017 | 120 | Eval commands exit 0 on success, 1 on a named error, 2 on usage, and never use Decide's own 20, 21, 22 | none (best Task 2, 0.5) |
| INF-018 | 124 | Each eval template has exactly one `fixed` slot, because the validator requires it | Task 10 (0.889) |
| INF-019 | 126 | every seat runs the v0 prompt independently, then a chair call reads the seats' rows as evidence, not votes, and returns the arm's row | Task 13 (0.733) |
| INF-020 | 152 | a call is **VALID** only if process exit is 0, the stream result is complete | Task 12 (0.857) |
| INF-021 | 152 | are retried at most twice, after 60 s and 300 s, with identical inputs, all attempts kept | Task 13 (0.7) |
| INF-022 | 169 | One supervisor owns a study (exclusive lock file; a second supervisor exits 1). | Task 13 (0.778) |
| INF-023 | 169 | `score` refuses to open the key folder while any call is pending or running | Task 4 (0.75) |
| INF-024 | 173 | At most `proxy_slots` (3) calls run at once, each with its own proxy port and log file | Task 13 (0.8) |
| INF-025 | 177 | Each pair is judged by both judges in both orders (4 calls). | Task 8 (0.8) |
| INF-026 | 177 | `unjudged` and `insufficient_evidence` never count as equal or as success | Task 8 (0.667) |
| INF-027 | 181 | The report never says "equivalent" | Task 9 (0.75) |
| INF-028 | 185 | `scores.json` is written once (`E-ALREADY-SCORED`) | Task 23 (0.75) |
| INF-029 | 185 | At freeze the scorer modules, prompts and the proxy copy are copied into `frozen/` | Task 11 (0.875) |
| INF-030 | 197 | a unit test patches `open` and fails if any touches a `keys/` path | Task 4 (1.0) |
| INF-031 | 199 | `cutoff_at` is the owner's answer time; owner-typed turns between ask and answer are dropped | Task 4 (1.0) |
| INF-032 | 201 | every eval command exits 1 with `E-PRIVATE-ROOT` if the root or any ancestor holds a `.git` entry | Task 6 (1.0) |
| INF-033 | 260 | the plan stops before the freeze if E is below 30; the owner picks n (OQ-A-3); no padding | none (best Task 5, 0.5) |
| INF-034 | 273 | T0 scaffold first (serial; it owns every shared registration file) | Task 1 (0.625) |
| INF-035 | 274 | The owner approves live runs that are part of a plan, so no cost gate applies. | none (best Task 6, 0.333) |
| INF-036 | 275 | `calibrate` passes before LR-4; the hash-only `freeze.json` is committed before the first scored call. | Task 11 (0.6) |
| INF-037 | 285 | the pilot study is a study of its own with its own `freeze_root` | Task 13 (1.0) |
| INF-038 | 286 | Functions on the model-input path (request builder, runner call path, judge-input builder, panel seat and chair prompt builders) never open a path under `keys/` | Task 4 (0.875) |
| INF-039 | 287 | owner-typed turns between the ask and the answer dropped | Task 4 (1.0) |
| INF-040 | 288 | a subcommand `eval case-audit` runs the LR-1 reader audits | Task 6 (0.714) |
| INF-041 | 289 | the baseline model failing stops the plan | none (best Task 11, 0.4) |
| INF-042 | 290 | one interactive run of the installed `/sc:decide` command on a synthetic request | Task 17 (1.0) |
| INF-043 | 291 | `leak-guard` exits 1 with `E-NOTHING-STAGED` when the staged diff is empty | Task 6 (1.0) |
| INF-044 | 292 | E is counted after harvest (Task for harvest) and counted again after the LR-1 audits | Task 18 (0.857) |
| INF-045 | 294 | The score module owns `assert_not_scored` | none (best Task 1, 0.5) |
| INF-046 | 295 | a task defines the probe schema (`decide-eval-probe/1`) | Task 4 (0.8) |
| INF-047 | 299 | the runner dispatches on the arm `kind` | Task 13 (1.0) |
| INF-048 | 315 | the supervisor lock is an advisory `flock` released at process death | Task 13 (0.857) |

Disposition of the unmatched rows: read against the plan, seven are covered in substance; the Tier 1 card's claim that all eight are covered is wrong for INF-035 (spec line 274, the live run LR-5), which is finding M13. The independent fault-finder (reviewer-2) also noted that the table has no inferred rows for spec line 276 (the acceptance line) or the Revision 1 Medium and Note lists; that remark was dropped as a finding (M22), because it concerns this review's own table and not the plan, and it is kept here as a limit of the coverage figure.

## Grounding gaps

None written (`grounding_gaps_path: null`). Not checked in this run: how a real `leak-guard` path matcher behaves (M08); whether `CLAUDE_CONFIG_DIR` is set in the launching environment (M05); `.dev/issues/917/spec/contract.md` against Task 2's field list (M12); the Tier 1 coverage table rows outside the files given to the validator.

## Process notes

- Calibrators saw the cards only and verified no citation; every claim was re-read by the merge agent and again by an independent evidence validator.
- Messaging running agents is blocked in this environment, so every debate round used fresh sub-agents with earlier rounds passed by file path.
- The merge was written by the debate orchestrator itself (not the merge-executor agent) because each finding's quotes had to be re-read; the quote matcher in `adversarial/adversarial/scripts/quant2.py` was adapted for YAML-doubled apostrophes and ellipses.
- Remediation route for these counts (3 Blocking, 0 label-high, 14 Medium, a regeneration already run): `escalate`. The package is marked `review_verdict: FAIL` with open blockers M01, M03, M04 and `/sc:implement` refuses it.
