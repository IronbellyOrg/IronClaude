# Scoring digest

Purpose: facts about how other IronClaude skills score and grade, to compare with a release-testing scorecard (weights 3/2/1 from a blocks column hard|yes|no, pass mark 90, hard rows never waivable, waivers only on yes rows, waived rows count 0).

Paths: A = /home/coder/.claude/skills/sc-adversarial-protocol; R = /home/coder/.claude/skills/sc-reflect-protocol; T = /home/coder/.claude/skills/sc-troubleshoot-protocol; S = /home/coder/.claude/skills/sc-spec-panel-stoprule-protocol; P = /home/coder/workspaces/worktrees/IronClaude/release-testing-skill/src/superclaude/output-styles/pragmatic.md (the installed /home/coder/.claude/output-styles/pragmatic.md carries the same rule on the same lines 241 to 245).

## a. sc-adversarial-protocol (base selection)

1. What is scored: each input variant (artifact) in a debate, to pick a base variant. Source: A/refs/scoring-protocol.md:3; A/SKILL.md:209 (Step 3).
2. Scale: weights plus a binary rubric, combined.
   - Quantitative layer is 50 percent: five metrics with weights 0.30, 0.25, 0.15, 0.15, 0.15 (scoring-protocol.md:13 to 19; formula at :24). All metrics are in 0.0 to 1.0 and computed deterministically with no LLM judgment (:9).
   - Qualitative layer is 50 percent: 6 dimensions x 5 binary criteria = 30 (scoring-protocol.md:108 to 156); `qual_score = total_criteria_met / 30` (:178). No partial credit (:171).
   - Combined: `variant_score = (0.50 x quant_score) + (0.50 x qual_score)` (scoring-protocol.md:191; SKILL.md:261).
3. Blocking versus average: there is no blocking class, but one floor exists. Variants scoring under 1/5 on Invariant and Edge Case Coverage are ineligible as base (scoring-protocol.md:156; SKILL.md:249 to 252). The floor is suspended with a warning when all variants score 0/5 (scoring-protocol.md:156). Separately, HIGH unaddressed invariants block debate convergence regardless of score (SKILL.md:1418, 1472).
4. Pass or fail rule: none. It ranks and selects the highest `variant_score` (SKILL.md:1793 to 1794). Debate convergence has a threshold: default 0.80, configurable 0.50 to 0.99 (SKILL.md:334, 1395 to 1396). Non-convergence is not a failure: "Force-select by score, document non-convergence" and flag for user review (SKILL.md:411 to 414).
5. Caps: debate rounds are capped by `--depth` quick/standard/deep = 1/2/3 rounds (SKILL.md:333). Early-stop and max-round termination at SKILL.md:1438 to 1452. No waivers.
6. Reason or evidence per item: yes. Every criterion uses Claim-Evidence-Verdict: CLAIM, EVIDENCE (quote or "No evidence found, searched sections ..."), VERDICT MET or NOT MET (scoring-protocol.md:104, 160 to 166). Rule: if the evaluator cannot cite evidence for MET, it defaults to NOT MET (:172 to 173).
7. Unknown and tie-break:
   - Missing evidence defaults to NOT MET (scoring-protocol.md:172 to 173): this is the opposite of "unknown is not no".
   - Tiebreaker when the top two are within 0.05: (1) debate points won, (2) higher Correctness criteria count, (3) input order, "arbitrary but deterministic" (scoring-protocol.md:197 to 201; SKILL.md:1796 to 1812).
   - Position-bias passes: qualitative evaluation runs twice per variant, forward and reverse order; disagreement triggers a re-evaluation whose verdict is final (scoring-protocol.md:207 to 215; SKILL.md:254 to 258).

## b. sc-reflect-protocol (deviation taxonomy and reflection rubric)

1. What is graded:
   - Each diff hunk (or per-file summary) is classified into one of 4 deviation classes: Authorized, Necessary, Drift, Regression (R/refs/deviation-taxonomy.md:5, 26 to 84).
   - Each reflection card gets a calibrated confidence C (R/refs/reflection-rubric.md:11).
2. Scale:
   - Taxonomy is a fixed categorical rubric with a fixed precedence: "Regression > Drift > Necessary > Authorized" (deviation-taxonomy.md:90). A file's class is the max-precedence class over its hunks (:15, 98). Above 100 hunks it aggregates per file (:13).
   - Confidence C is an unweighted arithmetic mean of 5 dimensions, each 0.00 to 1.00 with anchored bands (reflection-rubric.md:11, 17 to 69).
3. Blocking versus average:
   - Regression is the one class that unconditionally triggers Tier 3 remediation and forces Tier 2 escalation (deviation-taxonomy.md:84).
   - Reflect's review severity rule (blocking, Medium, Note) is written in the reviewer agent, not in the two refs: R refs do not contain it. See /home/coder/.claude/agents/reflect-reviewer.md:119 to 122. Blocking needs Decision, Missing or Safety (:119). Medium is a real defect nothing named rests on; Note is form only (:120). "Only blocking findings produce FAIL" (:120). Deviation rows must start with the grade, for example `Blocking (Decision):` (:122).
4. Pass or fail rule and thresholds:
   - C >= 0.90 is the strict Tier 1 ceiling; C >= 0.85 is the medium-confidence floor; "C < 0.85 is an automatic ESCALATE" (reflection-rubric.md:80).
   - Structural signals add escalation triggers: S_domains >= 3 is an automatic ESCALATE (:110); S_dev_density > 0.20 is an automatic ESCALATE (:122).
   - Coverage floor default 0.90 (R/SKILL.md:449). Pre-filter: coverage_undefined or coverage_degraded means no STOP row may fire, and 0/0 cannot pass vacuously (R/SKILL.md:282, 451).
   - Exit-code mapping: a non-zero verification exit is not uniformly a Regression; unmapped exits default to Grounding Gap, "conservative" (deviation-taxonomy.md:102 to 112).
5. Caps: review loop runs at most 2 fix cycles (3 reviews), then escalate to the user; never a fourth review, never pass open blocking findings (reflect-reviewer.md:121). No waiver mechanism found in the two refs.
6. Reason or evidence per item:
   - Unclassifiable hunks go to a separate artifact `grounding-gaps.yaml` with required fields hunk_ref, evidence_missing, why_not_classifiable, next_evidence_needed, owner (deviation-taxonomy.md:133 to 146). A non-empty file forces `status: partial` and `needs_human_decision: true` (:148 to 152).
   - There is "no `unknown` deviation class" (deviation-taxonomy.md:131): unknown goes to a parallel artifact, not into the average.
   - Advisory no-spec correctness gaps go to `correctness-gaps.yaml` and never gate (deviation-taxonomy.md:162).
7. Unknown is not no / tie-break:
   - reflect-reviewer.md:119 says "Unknown is not no" and tags unresolved consumers `consumer-unknown` (see f).
   - Precedence is the tie-break between classes (deviation-taxonomy.md:90, 94 to 96): rationale does not authorise contradiction.

## c. sc-troubleshoot-protocol escalation rubric and confidence-calibrator

1. What is scored: a hypothesis card (a proposed root cause), re-graded independently of the agent's own confidence (T/refs/escalation-rubric.md:7; /home/coder/.claude/agents/confidence-calibrator.md:25).
2. Scale: 6 dimensions, each 0.0 / 0.5 / 1.0, then averaged (escalation-rubric.md:9, 11 to 18): Evidence grounding, Symptom coverage, Reproducibility fit, Fix directness, Domain coherence, Runtime check. Unweighted mean, but with min-gates (below). Runtime check is derived from a claim_class by evidence_class cross-tab (escalation-rubric.md:39 to 48).
3. Blocking versus average (gated minimum, not a plain mean): "Confidence = min(arithmetic_mean(all_six_dimensions), evidence_grounding + 0.30, runtime_check + 0.30)" (escalation-rubric.md:20). Effect: a 0.5 dimension caps the composite at 0.80, below the 0.85 gate; a 0.0 dimension hard-caps it at 0.30 (:22). Extra caps: runtime_behavior claims with runtime_check < 1.0 are capped at 0.70 (REFUTE) or 0.84 (AFFIRM) (:28 to 35). Structural C-rule caps of 0.3 and 0.5 are applied after the formula (confidence-calibrator.md:69, 110).
4. Pass or fail rule: STOP at Tier 1 only if confidence >= 0.85 AND single-domain AND reproducible (escalation-rubric.md:72 to 73); otherwise ESCALATE. Rules apply "in order. The first matching rule wins" (:54). Security: `--type security` AND confidence < 0.95 escalates (:68). The 0.85 gate "is calibrated, not arbitrary" and changes only on eval data (:77 to 79). A Reproducibility 0.0 escalates (:67).
5. Caps: no retry or waiver cap in these two files. Hard stops: `--no-escalate` and `--depth quick` stop at Tier 1 (escalation-rubric.md:56 to 58); the calibrator's C1 recommendation does not authorize escalation under those flags (confidence-calibrator.md:117 to 118). The calibrator itself has `maxTurns: 25` (confidence-calibrator.md:7).
6. Reason or evidence per item: yes. Each dimension row needs a justification citing card content; a Stage-2 trace table shows each gate (confidence-calibrator.md:84 to 104); the calibrator must Read each cited file:line to spot-check (:64). Remote URLs are recorded as `spot_check_unverifiable` and not capped (:65).
7. Unknown and tie-break:
   - Missing evidence scores 0.0: "absence of evidence is not weak evidence; it is no evidence" (confidence-calibrator.md:158). Defaults: missing claim_class becomes runtime_behavior, missing evidence_class becomes none (:63).
   - The calibrator may not decide the verdict from intuition; rules in order decide (confidence-calibrator.md:152).
   - "Divergence between self-reported and calibrated is a signal, not an error" (confidence-calibrator.md:43).

## d. sc-spec-panel-stoprule (B1 to B3 blocking rubric)

1. What is graded: each review claim (finding) from a spec review, one claim at a time, as blocking or not (S/refs/rubric.md:2; /home/coder/.claude/agents/finding-grader.md:16 to 17).
2. Scale: fixed binary rubric, no weights, no numeric score. Frozen: "RUBRIC v1 (frozen; a change is a new version and starts a new loop)" (rubric.md:1). Claim labels critical / major / minor are the reviewer's claim, then the grader decides blocking true or false (S/SKILL.md:41; finding-grader.md:29).
3. Blocking versus average: BLOCKING needs all of B1 (verbatim quote with span), B2 (a concrete wrong outcome by a named reader, implementer or test) and B3 (kind a to e) (rubric.md:2 to 9). "CRITICAL is BLOCKING under (e) or in a requirement the spec calls core" (rubric.md:10). MINOR is everything else (rubric.md:11 to 12). "Never a reason to be blocking" list: experts agree or disagree, the section is important, found late, a GAP or blank Boundary Table row (rubric.md:13 to 14).
4. Pass or fail rule: computed by script, not by the reviewer. In `compute_verdict` (S/scripts/stoprule.py:1162 to 1191): FAIL "confirmed" if any confirmed blocking group; else FAIL "unresolved-prior" if a prior blocking id is open; else FAIL "incomplete" if any claim is unconfirmed or pending, a hunk is uncovered, or no seal; else FAIL "incomplete" unless a valid PASS-time audit exists; else PASS. Order of checks is the order of precedence (stoprule.py:1179 to 1191). The code comment says "silence never passes" (stoprule.py:1189).
5. Caps: yes. Review cap default 3 (stoprule.py:1940); `CAP_SENTENCE` "at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings" (stoprule.py:1153). At the cap, `begin` exits 4 (HALT) and "Do not run a fourth review" (S/SKILL.md:55, 65). Grader reply invalid twice leaves claims `unconfirmed` and the verdict FAIL `incomplete` (S/SKILL.md:52; stoprule.py:691). A "repairable once" exit 3 is repaired once, the second run is final (S/SKILL.md:21, 54). No waivers.
6. Reason or evidence per item: yes. Each claim carries verbatim `quote`, `span`, `outcome` (>= 8 words) and `evidence` (S/SKILL.md:41). Each grader reply line needs `why` of at most 25 words (finding-grader.md:29, 35). Evidence marked `unverified` must be flagged in `why` (finding-grader.md:19). The report is tamper-sealed: hash chain and seal; a hand-typed `verdict:` line is refused (S/SKILL.md:56, 61 to 62).
7. Unknown and tie-break:
   - No unknown-is-no phrase here, but the same effect in code: unconfirmed or pending claims make the verdict FAIL `incomplete`, never PASS (stoprule.py:1175 to 1184).
   - Re-reviews record Q2 (same | different | na) "as data, never demotes" (rubric.md:15).
   - Defects linked to the same prior count once (stoprule.py:1156 to 1159).
   - The grader is blind: it "never sees the spec or the review report" (finding-grader.md:3).

## e. skill-eval

No skill-eval score or grade definition exists in the repo or in /home/coder/.claude. Facts:
- There is no directory or file named `skill-eval*` or `skill_eval*`: `find / -xdev -name 'skill-eval*' -o -name 'skill_eval*'` (excluding node_modules, .git, file-history) printed nothing. `/home/coder/.claude/skills/skill-eval`, `.claude/skills/skill-eval` and `src/superclaude/skills/skill-eval` do not exist (ls failed for each). `.claude/skills` itself does not exist in this worktree.
- The three starting files do not define it:
  - src/superclaude/rules/core/report_templating.md:33 only lists a `source_references` path `.dev/tasks/to-do/skill-eval-harness/SPEC-1-templated-reports-canonical-rule-20260701.md`; that folder does not exist (`ls .dev/tasks/to-do/skill-eval-harness` failed).
  - src/superclaude/skills/sc-reflect-protocol/refs/ops-integration.md has no literal `skill-eval` (grep found none). Line 71 lists `make eval-skill SKILL=sc-reflect-protocol` as "Generic per-skill eval fallback".
  - src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md has no literal `skill-eval` (grep found none); a looser `skill.eval` match was only the words "SKILL evaluates" at line 47.
- src/superclaude/templates/modularization-template-review/INDEX.md:5 says an `ab-report_template.md` "has since GRADUATED to the eval skill" at `.claude/skills/skill-eval/templates/ab-report_template.md`. That path does not exist in this checkout.
- Makefile:495 to 503: `eval-skill` only creates `.dev/eval-workspaces/<SKILL>/` and prints the path. It defines no score or grade.
- Nearest real scoring code (not named skill-eval):
  - /home/coder/workspaces/worktrees/IronClaude/release-testing-skill/.dev/eval-workspaces/sc-reflect/grader.py: per-expectation `{text, passed, evidence}` and `pass_rate = passed_count / total` (grader.py:12, 476); a coverage assertion defaults to threshold 0.8 (grader.py:223). So it is binary pass per expectation, with evidence recorded per item, rate averaged, no weights found in the lines grepped (grep for weight returned no hit).
  - src/superclaude/skills/sc-cli-eval-protocol/refs/eval-contracts.md:31, 37: exit codes 0 success, 1 failures, 2 usage or harness or coverage gate, 3 interrupted; status enum of 8 values `PASS, FAIL, ERRORED, TIMEOUT, INTERRUPTED, SKIPPED, XFAIL, XPASS`; "SKIPPED is not PASS". sc-cli-eval-protocol/SKILL.md:169 to 170: any non-zero exit, FAIL, ERRORED or TIMEOUT is surfaced "as a result, never a silent pass". This is a pass or fail status per eval, no weights, no score threshold.

## f. The output-style grading rule

Written in two places in the repo plus the installed copy, with the same text:
- /home/coder/workspaces/worktrees/IronClaude/release-testing-skill/src/superclaude/output-styles/pragmatic.md:241 (Blocking only when Decision, Missing or Safety; ends "Unknown is not no ... tag the row `consumer-unknown`").
- same file :242 (Minor never fails a review; Medium is a real defect nothing named rests on; Note is form only; "Only blocking findings produce FAIL"; Medium and Note are not rechecked in later rounds).
- same file :243 (cap: "at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings; never run a fourth review and never pass open blocking findings").
- same file :244 (a protocol with its own severity model, such as /sc:implement, keeps it) and :245 (label is information, not the grade; the review's own agent or skill definition wins over the session-wide output style).
- same file :246 (Medium findings are a warning listed under `follow-up candidates`; the session asks the user once per run whether to open an issue) and :247 (spec-panel scale: CRITICAL blocking; MAJOR blocking only if it names a concrete wrong outcome, else Medium).
- Installed copy /home/coder/.claude/output-styles/pragmatic.md has the rule at the same lines 241 to 245 (read and confirmed 241 to 245).
- Also copied into agents: /home/coder/.claude/agents/reflect-reviewer.md:119 to 121 (same text); `consumer-unknown` also appears in agents rf-qa.md:550 and rf-qa-qualitative.md:995 ("Unknown is not no: when in doubt whether a finding is blocking, keep your own grade, tag the row `consumer-unknown`"), per grep results; those two lines were not Read in full.
- A literal search for the phrase "Blocking only when" matches no repo file because the text is written as "**Blocking** only when".
- Lines 240 and 243 of the same file give the verdict form: binary PASS or FAIL, "no conditional pass and no partial pass" (pragmatic.md:240, read).

## Other waiver facts found (outside the requested list)

- /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/hardening-output-contract.md:68 to 73 and :29 to 39: a one-way `waiver_status` latch (none to latched, never resets). A waived or absent mandatory runtime probe latches it; once latched the verdict is only `blocked` or `advisory`, never `pass` (:70). A waiver without a rationale is invalid and maps to FAIL (:50). A FAIL "is sticky and outranks advisory waiver handling" (:29). Downstream stages may not turn blocked or advisory into pass or success (:54). No cap on the number of waivers was found. No per-commit binding of a waiver was found.
- /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:286: "FINAL is never waived" (found by grep, line 286 shown in grep output; file not otherwise Read).

## Comparison facts

- Use weights: sc-adversarial (0.30/0.25/0.15/0.15/0.15 quant; 50/50 quant and qual layers) (scoring-protocol.md:13 to 19, 191). The troubleshoot rubric and reflection rubric average dimensions with equal weight, no per-dimension weights (escalation-rubric.md:9; reflection-rubric.md:11).
- Use a fixed rubric or binary criteria: sc-adversarial qualitative 30 binary criteria (scoring-protocol.md:178); spec-panel-stoprule B1 to B3 frozen binary rubric (rubric.md:1 to 9); reflect 4-class taxonomy with fixed precedence (deviation-taxonomy.md:90); the output-style rule Decision/Missing/Safety (pragmatic.md:241).
- Use a 0.0 / 0.5 / 1.0 anchored scale with min-gates: troubleshoot escalation rubric (escalation-rubric.md:9, 20).
- Separate a blocking failure from an average:
  - Yes: troubleshoot (min-gates cap the mean, a 0.0 dimension caps C at 0.30; escalation-rubric.md:20 to 22); reflect (Regression unconditionally escalates, deviation-taxonomy.md:84; Blocking grade in reflect-reviewer.md:119); spec-panel-stoprule (any confirmed blocking group means FAIL, stoprule.py:1179 to 1180); the output-style rule (only blocking findings produce FAIL, pragmatic.md:242).
  - Partly: adversarial (edge-case floor makes a variant ineligible, scoring-protocol.md:156; HIGH unaddressed invariants block convergence, SKILL.md:1418), but no overall pass or fail.
  - No score threshold of 90 anywhere in the files read. Numeric thresholds found: 0.80 convergence, 0.05 tiebreak, 0.85 and 0.90 and 0.95 confidence, 0.90 coverage floor, 0.8 coverage assertion in sc-reflect grader.py.
- Cap rounds or retries:
  - Review loop cap 2 fix cycles (3 reviews): pragmatic.md:243, reflect-reviewer.md:121, stoprule.py:1153, 1940.
  - Adversarial debate rounds 1/2/3 by depth (SKILL.md:333).
  - Spec-panel-stoprule repairs and grader batch re-sends allowed once (S/SKILL.md:21, 25, 54).
  - No skill read caps the number of waivers. No skill read binds a waiver to a commit.
- Waivers: only the troubleshoot hardening contract has them (hardening-output-contract.md:50, 68 to 73); a waiver there downgrades the verdict to blocked or advisory and can never reach pass. This is different from the proposed rule (waived rows count 0 inside a score). sc-implement says FINAL is never waived (qa.md:286, grep only).
- Record a reason or evidence per item:
  - Yes: adversarial Claim-Evidence-Verdict (scoring-protocol.md:160 to 166); troubleshoot calibrator justification per dimension and a Stage-2 trace (confidence-calibrator.md:84 to 104); spec-panel-stoprule quote, span, outcome, evidence, and `why` (S/SKILL.md:41; finding-grader.md:29); reflect `grounding-gaps.yaml` required fields (deviation-taxonomy.md:137 to 146) and the reviewer rule that a Blocking finding names the affected action and evidence (reflect-reviewer.md:119); sc-reflect grader.py per-expectation evidence (grader.py:12).
  - Waiver reason: hardening contract requires rationale for waived or N/A items (hardening-output-contract.md:36, 50).
- "Unknown is not no" or equivalent:
  - Literal phrase "Unknown is not no": pragmatic.md:241, reflect-reviewer.md:119, rf-qa.md:550, rf-qa-qualitative.md:995; tag `consumer-unknown`.
  - Equivalent behavior: stoprule unconfirmed means FAIL incomplete, never PASS (stoprule.py:1175 to 1189); reflect unclassifiable goes to `grounding-gaps.yaml` and forces `status: partial` (deviation-taxonomy.md:148 to 150); hardening contract N/A without rationale is `blocked` (hardening-output-contract.md:36); calibrator scores missing evidence 0.0 (confidence-calibrator.md:158).
  - Opposite behavior: adversarial defaults unevidenced criteria to NOT MET (scoring-protocol.md:172 to 173).
- Tie-break rules: only adversarial has a numeric tiebreak ladder (scoring-protocol.md:197 to 201); reflect uses class precedence (deviation-taxonomy.md:90); troubleshoot uses first matching rule wins (escalation-rubric.md:54).
- skill-eval: no definition of a skill-eval score or grade exists in the repo or in /home/coder/.claude (see section e).
