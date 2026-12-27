Issue 1671, part 10, the runner: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build the program that sends each case to each review method through the existing call layer and hands saved records to the scorer, tested with a fake model and no paid call. Scope and acceptance: @.dev/issues/1671/sub-issues/10-runner.md ; rules: FR-14, FR-20, FR-24 to FR-28, FR-34 to FR-36, FR-38, FR-39 and NFR-06 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md and deliverable 10 of its section 6; layout: @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md ; call layer, imported and never edited: `src/superclaude/cli/review/decide/eval/`; known limits of earlier parts: @.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md and its README.md.

## Size and split

- The part's text says: about 8 hours, and if the plan shows more, the label sheet and the size report become their own pull request before work starts. Under 1,500 counted changed lines (without `.dev/tasks`) per change request. Estimate the lines first. If the whole part does not fit, split it into numbered change requests inside this part, say what each delivers and in what order, and plan only the first one.

## Fixed by earlier parts

- The record formats are `ftd/formats.py`; every call entry of a repeat row has `requested_model` and `served_model`; every failed attempt is listed among the calls of its repeat row with its own token counts, null when unknown.
- Part 02 and 03 logic is used, not rebuilt: prompts, reply readers, protection check, disprove step, grading. "Cites an added line" uses the same a/ and b/ path lookup as the diff reader.
- The one further ask on an unparseable reply (FR-14) is built here. Two finding lines with the same id are both kept in the reply; this part decides what a repeat row does with them.
- Every B-today finding that needs a label is on the label sheet.
- `ftd/freeze.py` (part 05): the runner calls `check_start` before a scored run and `verify` before every scored call and after the last, and writes the `ftd-check/1` records. The runner's own imports join the frozen set without a change there. The proxy may load a newer model list that was downloaded into the user's cache; this part settles that.
- The model is a named setting with no default written into code, a plan or a frozen file. No model name in code or tests. No GLM 5.4 anywhere; no large model in two seats.

## Scope of this plan

- Not in: any paid or real model call, any network call, the analysis plan, the pass-rule file, the arms file's real values, markers and the real freeze (part 11), real cases (parts 06 to 09), any change under `src/`.
- Name every point the documents leave open as a plan decision for the coordinator. SPEC.md wins over DESIGN.md.
- A part is named "issue 1671, part 10". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 10)" and uses no closing word.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. The part's text asks for `make test`; it is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged. The plan makes no commit, push or pull request.

## Blocking findings of the first plan, to fix (review .dev/reflect/coordinator-part10Request-20261227163100/REPORT.md; text the new plan must not repeat)

- B1. Blocking (Decision): a call entry cannot be built from complete.json and stdout.jsonl alone; requested model, step and ask are arguments, the served model is in proxy.log (evidence.read_log), timed_out follows from return code 124 and the seconds, and a stopped attempt has no complete.json and maybe only stdout.jsonl.part.
- B2. Blocking (Decision): the supervisor does not record a program that did not start; it raises E-LAUNCH with no complete.json, and on resume the empty stdout.jsonl reads as an arrived reply (runner_supervisor.py:621-637, 475-491).
- B3. Blocking (Decision): the time limit must be judged before a missing counter; only a finished reply without a counter is an outside fault; the timeout test uses a stream with no result line and a log with no served line.
- B4. Blocking (Decision): the reason given for P5 is false; an arrived reply with a completion record can be launched again (evidence.py:370-376).
- B5. Blocking (Missing): no line estimate for the part or for any of the three changes.
- Medium: M1 no rule that tells gateway error, rate limit and connection fault apart, and no reason word for some invalid results. M2 no change owns: listing generated files over 1,000 lines with sha256; two findings with one id in a row; saving claim and fix text privately for the label sheet. M3 the seen identifiers must exclude the current step on a rerun.
- Notes: N1 run the frozen-set check with freeze._imported, since frozen_set refuses on the real folder today. N2 Unit needs a model and a launch id.

## Revision 1

- Replaces package: TASK-WF-part10Request-20261227-163146 (archived under .dev/tasks/archive/TASK-WF-part10Request-20261227-163146/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/coordinator-part10Request-20261227163100/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
