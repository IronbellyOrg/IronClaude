<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa lens, opus class, model claude-gw-tier1a) -->
<!-- Merge date: 2026-12-01 -->

<!-- Source: Base (original) -->
persona: qa
model_class: opus
model: claude-gw-tier1a

# Pre-execution re-review of the issue 790 tasklist (regenerated plan)

<!-- Source: Base (original, modified) - verdict and counts restated for the merged findings per Change #1 -->
Verdict: PASS. No Blocking finding stands.

finding_counts: {blocking: 0, medium: 4, note: 8}

What stands: 4 Medium (M1, M2, M3, M4) and 8 Note (N1 to N8). The plan fixes all four earlier Blocking findings (F1, F2, F4, F5) and answers every earlier Medium and Note. It keeps F3's zero-failure baseline. None of the findings makes an acceptance check impossible when the plan is read sensibly, and the stop-and-report rule (PLAN:29) covers an executor who reads them strictly.

<!-- Source: Incorporated from refactor-plan.md per Change #14 -->
Grading: one scale only, Blocking, Medium and Note; no other severity word is used. M1 to M4 and N1 to N8 are this card's own ids. Invariant probe ids (INV-nnn) appear only in the evidence column.

<!-- Source: Base (original) -->
Path key: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md, SRC = source.md in the same folder, SPEC = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md, LP = src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md, ORCA = src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, TIP = tests/skills/test_issue_protocol.py, TOW = tests/skills/test_issue_orca_worktree.py, TWC = tests/skills/test_worker_contract.py (all under /home/coder/workspaces/worktrees/IronClaude/issue-790/).

## Findings

| id | Grade | claim | evidence (file:line read) | consequence if uncorrected |
|---|---|---|---|---|
| M1 | Medium | <!-- Source: Base (original, modified) - "never specified" narrowed to "never assigned to a task" and the exit-2 trap evidence added, per Change #2 --> The command-line refusal part of T10 is never assigned to a task. Task 9's first bullet depends on "the refusal part" of T10 (a refusal prints `{"status": "failed", ...}` and writes no file), and SPEC:254 states that outcome, but no task tells the executor to write that case, and Task 9 does not edit tests. Task 6 tells the executor to write only two kinds of T10 case: direct calls that raise `ValueError`, and flag values that go through `module.main([...])` and exit 2. That instruction is wrong for three of the ten listed cases: round 2 with no prior, round 1 with a prior and a repeated prior all parse through `issue_number`, which rejects only non-digit text and values below 1, then reach `render_prompt`, and come back as `{"status": "failed"}` with return code 0, because `emit` always returns 0. An executor who asserts exit 2 for them passes at Task 6 (argparse rejects the then-unknown `--round` with exit 2) and goes red at Task 9, and PLAN:29 forbids weakening the assertion, so the run stops. The spec's "no file written" clause for T10 is also missing from Task 6. | PLAN:98, :102, :128, :140, :29; SPEC:254; ORCA:1973-1976, :906-913, `emit` at ORCA:209-212; TOW:1208; INV-003, INV-019(a) | Task 9's refusal check has no test behind it, or a literal test of it stops the run at Task 9. Fix: in Task 6, list T10's three command-line refusal cases (round 2 with no prior, round 1 with a prior, a repeated prior), each expecting `status: failed` and no `--out` file. Change Task 8's bullet to "T10's direct-call assertions pass (T10 as a whole passes at Task 9)". |
| M2 | Medium | <!-- Source: Base (original) per Change #3 --> T13 does not say which level it renders. The spec's T13 is "`--round 2` with and without `--submit`: none of `PR_TOKENS` outside the `submit` text". At level `worktree`, the prohibition line holds `git commit`, `git push` and `/sc:pr-submit`. The existing `test_pr4` exempts that line for this reason. If T13 renders level `worktree`, it can never pass, and Task 8's "T13 passes" stalls. | PLAN:98, :128; SPEC:257; LP:27; TOW:1182-1193; INV-004 | An executor who reads "without `--submit`" as "every level" writes a test that cannot pass. Fix: in Task 6, say that T13 renders level `full` both with and without `--submit`. |
| M3 | Medium | <!-- Source: Base (original, modified) - narrowed to the gap between the Goal and Task 10, per Change #4 --> The final checks are weaker than the Goal. The Goal says "every existing pinned test still passes", but Task 10 runs only six named files. The one confirmed outside reader, tests/skills/test_issue_worker_agents.py:495-503, scans every template for an old path only, and nothing in the new text breaks it; no actual break was found. Separately, "no test id that passed ... fails or is skipped" does not catch a test id that disappears, and Task 7 may rename one. | PLAN:15, :111, :150, :155; tests/skills/test_issue_worker_agents.py:495-503; INV-010 | The run cannot prove its own Goal, and a vanished baseline id passes the check. Fix: add `uv run pytest tests/skills tests/commands tests/hooks -q` to Task 10, and require each baseline id to be present except the one rename Task 7 allows. |
| M4 | Medium | <!-- Source: Incorporated from invariant-probe.md (INV-005, INV-019(b)) per Change #5 --> Task 6 does not say which route the round tests take. SPEC:241 says the prompt tests "drive the script through its `prompt` subcommand", but the `--round` and `--prior-pr` flags arrive only in Task 9, so a spec-faithful command-line test fails at Task 8 with exit 2 and contradicts Task 8's "T1, T8, T9, T11, T12, T13, T15 and T16 pass". The intended route can be inferred: Task 1 names direct `render_prompt` calls, and source.md C-2 says the new file "calls `render_prompt` directly, with `main` only for flag refusals". | PLAN:35, :98, :128, :137; SPEC:241; SRC:33; INV-005, INV-019(b) | An executor who follows the spec's route cannot meet Task 8's bullet before Task 9. Fix: in Task 6, say that T1, T8, T9, T11, T12, T13, T15 and T16 call `render_prompt` directly, and only T10's flag cases and T14 use the command line. |
| N1 | Note | <!-- Source: Base (original) per Change #7 --> One line-shift range in the Constraints is off. It says Task 7 moves test_issue_protocol.py lines "below line 309" down by one. Inserting "round" after "full" (line 298) moves every line from 299 down. No later task cites lines 299 to 309. | PLAN:28; TIP:298-299; INV-017 | Wording only. |
| N2 | Note | <!-- Source: Base (original) per Change #7 --> The naming rule ("round2"/"round3" only with "handback") is checked at the wrong time. The bullet sits in Task 1, where no round test exists yet. The names Task 6 spells out already comply. | PLAN:44, :98; SRC:35 | The check is empty when it runs. |
| N3 | Note | <!-- Source: Base (original) per Change #7 --> The rename condition in Task 7 cannot be met as worded. Task 7 renames the block-list test only if "nothing else cites it". The plan, the spec, source.md and older .dev/ logs all cite the name, so the rename never happens. Keeping the name "ten_blocks" with 14 blocks breaks no test. | PLAN:111; INV-015 | The test name stays out of date. Fix: say whether .dev/ mentions count. |
| N4 | Note | <!-- Source: Base (original) per Change #7 --> T2 drops one spec duty. The spec says T2 states that the "with issue <N>" ban does not forbid `fix` as a conventional-commit type. Task 1's description of T2 leaves this out. | SPEC:164; PLAN:37 | A clarifying assertion or comment from the spec is lost. |
| N5 | Note | <!-- Source: Base (original) per Change #7 --> Two task cross-references are loose. (a) The render matrix in Tasks 7 and 8 includes worktree with `--submit`, which only a direct `render_prompt` call can produce (`main` refuses it). (b) Task 6's "every test of Task 1 that passed" could mean passed at Task 1 or passed now. | PLAN:103, :109, :123; ORCA:2037-2038 | Wording only. |
| N6 | Note | <!-- Source: Base (original, modified) - base M4 regraded from Medium to Note and renumbered, per Change #6 --> One Task 11 check asks for an issue number that does not exist. Task 11's bullet says "It names each deferred item with its issue number". The task text itself lists the closeout audit as "a new issue for the closeout audit pending ruling R4", which has no number. | PLAN:161, :165; SPEC:325; INV-011 | A strict checker cannot meet the bullet for the audit item and would stop under PLAN:29; a sensible one reads :165 against :161. Fix: "names #792, #733 and #799 with their deferred items, and the closeout audit as a new issue pending ruling R4". |
| N7 | Note | <!-- Source: Incorporated from invariant-probe.md (INV-006) per Change #8 --> Task 6's "all tests added here fail" bullet does not hold for two halves. T16's template half ("`<ROUND>` and `<PRS>` occur only inside `block:round`") passes vacuously before Task 7, because the tokens occur nowhere. T8's no-argument half passes at Task 6 if written without `round_no`. The bullet is true only if each of these tests also carries a round 2 or `round_no=1` call. | PLAN:101; SPEC:252, :260; INV-006 | A test that passes early proves less than the plan says. Fix: in Task 6, require T8 and T16 to include a round 2 or `round_no=1` call. |
| N8 | Note | <!-- Source: Incorporated from invariant-probe.md (INV-009) per Change #8 --> Task 10's grep has no baseline. It asks for justification of "every new hit" of `src/superclaude` in installed primitives, but no task records the grep output before any edit, unlike the test baseline of Task 1. | PLAN:150, :39; INV-009 | "New" cannot be told apart from existing hits. Fix: save the grep output in Task 1, or judge new hits with `git diff`. |

<!-- Source: Base (original, modified) - one line added to separate earlier ids from this card's ids, per Change #11 -->
## Earlier findings

The ids in this section are the earlier review's ids, not this card's.

- F1: resolved. PLAN:42 now says T2, T4, T5, T6 and T17 fail because the text is absent, and T3, T7 and T18 pass before any edit and still pass after Task 3. Checked against LP:13-77.
- F2: resolved. PLAN:70 names the two write-verb tests plus T17. PLAN:27 adds the numeric-order rule.
- F3: kept as refuted. PLAN:43 still requires zero failures in the baseline.
- F4: resolved. PLAN:68 compares template line with template line through `git show HEAD:`, and rendered line with the committed line after replacing `<R>`. LP:39 is step 1 and holds no `<N>`.
- F5: resolved. PLAN:98 spells the eighth anchor out; the rendered step 6 reads "Run `/sc:pr-submit --monitor 3 --head <branch> ..." (LP:42).
- N1: resolved in wording (PLAN:102, :140). The leftover gap is M1.
- N3: resolved (PLAN:131). N4: resolved (PLAN:116). N5: resolved (PLAN:98). N6: resolved (PLAN:154). N7: resolved (PLAN:21). N8: resolved (PLAN:28; one range slightly off, new Note N1). N9: resolved (PLAN:39, :155). N10: resolved (PLAN:109, :123). N11: resolved (PLAN:29). N12: resolved (PLAN:116).

<!-- Source: Base (original, modified) - Task order bullet qualified by "(except the two halves in N7)" so it does not contradict N7, per Change #8 -->
## What I checked and found no defect in

- Line citations: every one the plan uses is correct for the committed files (LP 1-11, 22, 24, 27, 39; ORCA 853-889, 892-914, 893-905, 908, 912-913, 2007-2016; WORKER-CONTRACT.md 341-350; test_brief.py 252-276; TWC 484-490, 870-914, 2211-2214, 3465-3496; TIP 295-309, 317-328; TOW 2487-2491, 2494-2503; SKILL.md 92).
- Block count: 13 blocks today, so adding round makes 14, matching PLAN:114.
- Write-verb scan covers only skills, commands and agents (TWC:2203-2207); only the two keys in Task 4 change.
- Task order: at the end of Task 6 every new test fails for want of the round block, the arguments or the flags (except the two halves in N7); Task 7 leaves round-1 renders byte-identical; Task 8 keeps the six positional arguments; T14's fixtures exist, and the keep check looks at the `--out` file (ORCA:903).
- T1 anchors appear exactly once, in the stated order, in a full + submit + plan + round 2 render.
- Other pinned tests (test_st8, test_pr4, test_r23, test_st12, test_brief.py) stay green with the new text.
- Plan gate: no numbered or checkbox lines, no absolute paths, every Depends-on names a lower task, code spans balanced.
- Coverage: D1 to D6, E1 to E12, T1 to T18, B1 to B8 and C-1 to C-4 each land in a task.
- Not checked, because I run nothing: whether the baseline files and `make lint` are green today.

<!-- Source: Incorporated from variant-1-original.md (task-by-task walk, U-001) per Change #12 -->
Task-by-task static walk (numeric order): after Task 1, T2, T4, T5, T6 and T17 fail and T3, T7 and T18 pass; after Task 2, T6 passes; after Task 3 only the two classification checks and T17 remain failing in the named scope; Tasks 4 and 5 repair them; at Task 6 the new round tests fail for absent interfaces; Task 7 adds the fourteenth block but the renderer does not select it, because `wanted` is a fixed list (ORCA:877-889); at Task 8 the direct round-rendering tests can pass; Task 9 adds the flags that make the command-line tests and T14 pass, provided Task 6 wrote them as M1 and M4 describe; Tasks 10 and 11 verify and draft the pull request body. The kept-prompt check examines the requested output file (ORCA:892-914). The two classification keys named by Task 4 exist (TWC:3465-3496).

<!-- Source: Incorporated from invariant-probe.md (INV-019) per Change #9 -->
## Residual risks

- R-1 (named risk, not counted as a finding): the claim "the plan is executable as written" has two falsifiers if M1 or M4 is read literally. (a) T10's three combination cases sent through `main` and asserted as exit 2 make Task 9's "flag part of T10 passes" (PLAN:140) impossible without the assertion edit that PLAN:29 forbids. (b) Command-line round tests that follow SPEC:241 make Task 8's bullet (PLAN:128) impossible before Task 9. A third falsifier is a red baseline: PLAN:43 requires zero failures and the plan cannot repair one. The stop rule at PLAN:29 is the backstop, and the first two are cleared by Task 6 wording; no design change is needed.

<!-- Source: Base (original, modified) - "What would make it PASS" replaced, since no Blocking row stands, per Change #10 -->
## What would make it better

No edit is needed for PASS: there is no Blocking row, so the plan can run as written. The recommended wording fixes, in this order, are:

1. M1: in Task 6, list T10's three command-line refusal cases with `status: failed` and no `--out` file; in Task 8, say "T10's direct-call assertions pass (T10 as a whole passes at Task 9)".
2. M4: in Task 6, say which round tests call `render_prompt` directly and that only T10's flag cases and T14 use the command line.
3. M2: in Task 6, say that T13 renders level `full` with and without `--submit`.
4. M3: in Task 10, add the wider pytest run and require each baseline id to be present except Task 7's one allowed rename.

None of these is applied through a plan edit: Medium and Note findings never start a fix pass.

<!-- Source: Incorporated from refactor-plan.md per Change #13 -->
confidence: to be set by the calibration step

<!-- Source: Incorporated from refactor-plan.md per Change #15 -->
## Evidence

- Base card (reviewer 2): /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/variant-2-original.md
- Other card (reviewer 1): /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/variant-1-original.md
- Debate, Round 1: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/round-1-advocate-1.md and /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/round-1-advocate-2.md
- Debate, Round 2: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/round-2-advocate-1.md and /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/round-2-advocate-2.md
- Debate transcript and scoring matrix: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/debate-transcript.md and /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/scoring-matrix.md
- Base selection: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/base-selection.md
- Invariant probe: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/invariant-probe.md
- Diff analysis: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/diff-analysis.md
- Refactor plan: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201073106/adversarial/refactor-plan.md
- Plan under review: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md
- Source of the plan: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/source.md
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md
- Script: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
