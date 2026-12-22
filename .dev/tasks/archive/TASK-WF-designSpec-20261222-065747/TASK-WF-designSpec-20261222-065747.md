---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-065747
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Issue 1453: cross-repository split and estimate checkout agreement

Source: ./source.md
Goal: A claim that starts in a checkout whose folder is not the checkout root is refused by the estimate preflight with one named cause, a claim from the right folder still produces its estimate output and guard log, and a request that needs changed work in a second repository is split by the filing and claiming guidance into one linked issue per repository with the merge order stated, using per-repository handoff files and no write outside the origin repository.

## Constraints

- Scope (owner, 2026-12-22, quoted): "1453 - limit it to the two parts you recommended". The two parts are the estimate checkout agreement and the cross-repository split. The sizing rubric, the complexity classifier and any rule that makes mechanical replacements Simple are out of scope (they overlap issue 1545) and are recorded, not built.
- Only these files change: `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `tests/skills/test_issue_estimate_preflight.py`, `tests/skills/test_issue_estimate_claim_wiring.py` and `tests/skills/test_issue_protocol.py`, plus evidence files under `./artifacts/` in this package. These are not edited: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`, `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, `tests/hooks/test_estimate_agent_guard.py`, `tests/estimate/test_classify_paths.py`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, everything under `src/superclaude/skills/sc-issue-protocol/templates/`, `src/superclaude/agents/issue-worker-t1.md`, `src/superclaude/agents/issue-worker-t2.md` and `src/superclaude/agents/issue-worker-t3.md`. The guard script stays byte-identical to the integration branch.
- Edit `src/superclaude/` only. The `.claude/` development copies come from `make sync-dev` and are never edited by hand. Installed primitives must not tell an agent to read a path under `src/superclaude/`.
- The skill touches only the origin repository: no `gh` command and no `repos/` path naming another repository in any new text, except the printed, never-run back-link line; no issue-body edit after creation; no native cross-repository dependency; no `gh repo view` call.
- Fixed strings (exact; tests pin them). Cause K is `not run, the claim's working folder is not the checkout root given as --root`. The repository root definition contains `git rev-parse --show-toplevel` and `computed once`. The no-`cd` sentence is `Run the preflight, steps a to e and the spawn from the claim session's own working folder, with no cd from session start to the spawn.` The step d hint is `(possible causes: estimator started outside the root, hook disabled, or workspace not trusted)` appended after `estimate job: guard hook did not run`, which stays intact. The claim spawn sentence is `For each repository other than <R> that the issue asks to change (not one it only cites), add under the summary title one line: Cross-repository: <owner/repo>; linked: <companion issue URL, pending, or none>; part: <one line>`. The create spawn sentence is `Draft only <R>'s work; list each other repository's work under New material as Moved to <owner/repo>: <text>`.
- Fixed strings, continued. Body lines in `## Fix approach`: `Merge order: <a/x> -> <b/y> [-> <c/z>]` or `Merge order: any (no dependency): <reason>`, exactly one per body, and `Linked issue: <owner/repo> <URL or pending>`, one per companion. Split file name `split-<owner>--<repo>.md` (owner and repo each match `[A-Za-z0-9._-]+`; a name with any other character is refused with a warning and the run continues); its first line is `Split from <first issue URL>` (or `Split from pending` until create step 6c fills it). Printed lines: `cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`; `cross-repo back-link: in a checkout whose origin is <first owner/repo>, run: gh issue comment <n> --repo <first owner/repo> --body-file <file>` (printed, never run); `cross-repo handoff unwritten: <reason>` (a warning, never a STOP); `cross-repo handoff: <path> (no issue created)` (on a stop branch).
- Test labels: a test written to fail on the integration branch before the change and pass after is labelled "fails before"; a regression test is labelled "passes before and after". For each "fails before" test, run it once before the code or text change and once after, and keep only the summary and failure lines of each run as evidence under `./artifacts/` (never a whole verbose log).
- Line budget: the whole change stays under 200 changed lines, helper changes counted. If it would pass 200, drop in this order: the negative pins, then the shell-split check of the quoted root, then trim the two-checkout hook test to its three essential asserts. Never drop the refusal test, the precedence test, the wrong-root test or the text pins on the split.
- Run Python through `uv run` only (never `python -m`, bare `pip` or `python script.py`). After the last edit to `src/superclaude/`, `make sync-dev` and `make verify-sync` must exit 0.
- Existing pins stay valid: 7 files in `src/superclaude/skills/sc-issue-protocol/refs/`, the `SKILL.md` origin-only line, the hash pins of claim Wave 5 steps 1, 2, 4 and 5, the step-number tests of create Wave 5 (a new step takes the letter suffix 6c), and every existing preflight and wiring assertion except the one preflight text pin that Task 2 updates.

## Phase 1: Preflight refuses a wrong working folder

## Task 1: Add the checkout-root condition to preflight and its tests

Covers: REQ-1453003

In `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, function `preflight(root, home, jq)` (about line 1823), add one condition after the `guard hook not installed` check (about lines 1854 to 1855) and before the `try:` block (about line 1856). It returns the existing `skip(...)` result with cause K (Constraints) when `root` is empty, or `Path(root)` is not absolute, or `Path.cwd().resolve() != Path(root).resolve()`. Keep it outside the `try:` block, so a deleted working folder makes the script exit non-zero (failure rule f of `refs/claim.md` then applies) and never prints the false cause `not run, cannot read the estimator copies`. Add no parameter and no command-line flag (`build_parser` about lines 1958 to 1968 keeps `--root`, `--home`, `--jq`); extend the docstring sentence that lists the skip rules. `preflight` has one caller, `cmd_preflight` (about line 1944); no test calls it in process.

In `tests/skills/test_issue_estimate_preflight.py`: change `World.run` (about line 70) so it takes an optional `cwd` keyword that defaults to the fixture's checkout root and is passed to `subprocess.run`; no existing assertion changes. Add a parametrized refusal test with the case ids `empty-root`, `relative-root`, `descendant-folder`, `sibling-folder`, `shared-prefix` (a root `/a/root2` against `/a/root`), `missing-root` and `file-root`, valid hook, jq and user copy, asserting the result equals `{"run": False, "copy": "", "cause": K}` (fails before). Add a test where a wrong working folder and a project copy that differs from the user copy still return that same dictionary (fails before). Add a test that an exact root, a root path containing a space and a symlink alias of the root each return `{"run": True, "copy": "user", "cause": None}` (passes before and after). Add a test that a wrong working folder with a missing hook returns the cause `guard hook not installed` (passes before and after). Keep `test_preflight_writes_nothing` unchanged.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_preflight.py -v` passes after the change, including every existing test with its original assertions.
- For each of the seven refusal cases the preflight returns exactly the refusal dictionary with cause K; a subfolder of the root, a sibling checkout and a shared-prefix lookalike are all refused, and a symlink alias of the root runs.
- The estimate preflight keeps its hook and jq precedence: with a missing hook the cause is still `guard hook not installed` whatever the working folder is, and the twenty bad-copy cases keep their existing causes.
- No `cwd` parameter and no new command-line flag exist in `estimate_lookup.py`; `git diff` shows no change to `estimate_filter.py` or the guard script.
- Evidence: `./artifacts/t1-fails-before.log` holds only the summary and failure lines of the new refusal and precedence tests run before the condition was added (they fail), and `./artifacts/t1-pass.log` holds only the summary line of the run after it.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1944

## Phase 2: The claim names, quotes and pins the checkout root

## Task 2: Define the repository root and the preflight text in refs/claim.md, with text pins

Covers: REQ-1453003

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (find each place by its quoted text; the line numbers are those of the integration branch). In the definitions line (line 3) add that `<repository root>` is the absolute output of `git rev-parse --show-toplevel` run in the claim session's own working folder, that Wave 0 step 5 computes it once and every later step reuses that value, and that it is never taken from issue text, `scout.md` or another checkout. In Wave 0 step 5 (line 21, "Create `<D>`") add one clause that computes and keeps it there; add no new step number. In Wave 4 step 4b change `--root <repository root>` to `--root "<repository root>"` (double quotes) at the four command sites: the preflight (line 72), the filter (line 80), `classify` (line 84) and `apply` (line 85). In the preflight skip-cause list (lines 73 to 76) add cause K as a skip cause with the rule "the working folder is not the checkout root", and add the no-`cd` sentence (Constraints). In step d (line 82) append the hint (Constraints) after `estimate job: guard hook did not run`, keeping that text intact.

In `tests/skills/test_issue_estimate_claim_wiring.py`: update the existing text pin at about line 78 from `estimate_lookup.py" preflight --root <repository root> --jq` to the quoted spelling `estimate_lookup.py" preflight --root "<repository root>" --jq`, changing nothing else that is pinned. Add text pins (fail before) for the definition (`git rev-parse --show-toplevel`, `computed once`), the no-`cd` sentence, cause K in the cause list, and the hint with the intact `estimate job: guard hook did not run` substring. Add a test (fails before) that each of the four command sites holds `--root "<repository root>"` and that, after substituting a root path that contains a space and splitting the line as a shell does with `shlex.split`, the token after `--root` equals the whole path.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_protocol.py -v` passes, including the hash pins of claim Wave 5 steps 1, 2, 4 and 5 and the existing Wave 4 text pins.
- `refs/claim.md` defines `<repository root>` once, computes it once at Wave 0 step 5, passes it quoted at all four sites, lists cause K as a preflight skip cause, forbids a `cd` from session start to the spawn, and names the possible causes of a missing `guard.log` in step d.
- The new text pins and the quoted-root test fail on the unedited `refs/claim.md` and pass after the edit; evidence `./artifacts/t2-fails-before.log` and `./artifacts/t2-pass.log` hold only summary and failure lines.
- The claim rubric table, the effort rules and the Wave 5 steps are unchanged; `git diff` shows no edit to the "Effort and complexity rubric" section.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:72

## Task 3: Add the two-checkout wiring tests

Covers: REQ-1453003

Depends on: Task 1, Task 2

In `tests/skills/test_issue_estimate_claim_wiring.py` change the helper `_script` (about line 327) to take an optional `cwd` argument passed to the subprocess (keep its `-I` flag). Add two tests built on the existing fixtures (`_claim`, `_step_b`, the failure-file and `apply` pattern of `test_failure_rule_a_not_valid_validated_file_gives_the_estimate_job_basis`). First, a two-checkout chain labelled "passes before and after": checkout A holds a stale active-run pointer from an older run, checkout B is the claim session; run the preflight with working folder B and `--root` B (result `run: true`), run the real filter with working folder B so it writes B's pointer, then run the real guard script `src/superclaude/hooks/scripts/estimate-agent-guard.sh` through a copy of the `run_hook` pattern of `tests/hooks/test_estimate_agent_guard.py` (about lines 85 to 99; copy it, do not import it or edit that file) with hook input `cwd` B, and assert: a Read of B's `input` is allowed, a Write of B's `output` is allowed, a Write to A's `output` is refused, B's `guard.log` exists with the allow lines, and A's pointer bytes are unchanged; skip when the tools the guard needs are missing, as the guard tests do. Second, a wrong-root test labelled "fails before": session B with `--root` A makes the preflight return cause K, and the cause goes through the existing failure-file and `apply` pattern so the summary basis equals `estimate job: ` followed by K and the headline lines are unchanged.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py -v` passes with both new tests and every existing test.
- The estimate runs when a claim starts from another checkout: with working folder and root both B, the chain produces B's `guard.log` and allows the output write, and A's stale pointer is neither read nor changed.
- The wrong-root test fails on the integration branch code (the preflight returned `run: true`) and passes after Task 1; evidence `./artifacts/t3-fails-before.log` and `./artifacts/t3-pass.log` hold only summary and failure lines.
- `tests/hooks/test_estimate_agent_guard.py` is not edited and the guard script is byte-identical to the integration branch.

## Phase 3: The claim splits a cross-repository issue

## Task 4: Add the split rule to refs/claim.md and pin it

Covers: REQ-1453001

Depends on: Task 2

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` in three places. First, append the claim spawn sentence (Constraints) to the Wave 4 spawn paragraph that names the accuracy job and its T2 retry (line 62), stating that every spawn prompt of that job, the T2 retry included, carries it; the worker adds zero or more `Cross-repository:` lines under the summary title and the worker's verdict stays its normal one (the split never sets `out_of_date`, which would start an analyze pass). Second, add one paragraph headed "Cross-repository split (orchestrator)" right after the "Acceptance criteria handoff" paragraph (line 92): for every `Cross-repository:` line in `<D>/issue-summary.md` whose `linked:` value is `none` or `pending`, the orchestrator writes `<D>/split-<owner>--<repo>.md` from `templates/description.md` (name rule and character check from Constraints), whose first line is `Split from <claimed issue URL>`, followed by the heading line of the template and the part the line names; it holds the handoff line (`cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`) and it holds every `Cross-repository:` line; it reads no issue body and no comment, writes no `Merge order:` line (the companion's own create run infers the order and records an `Assumption:` line), makes no GitHub call for another repository, edits no issue body, computes no completion, pending or mismatch state, and a failed write is the warning `cross-repo handoff unwritten: <reason>`, never a STOP. The summary covers only the claimed repository's part; Wave 7 copies the split files into the worktree with the rest of `<D>`. Third, in Final output item 4 (line 210) add that every held `Cross-repository:` line and every held `cross-repo handoff:` line is printed with the other held warnings; `next-steps.md` is not changed.

In `tests/skills/test_issue_protocol.py` add text pins (fail before) on the claim side: the spawn sentence inside the Wave 4 section including the T2 retry clause; the orchestrator paragraph with the `Cross-repository:` shape, the file name `split-<owner>--<repo>.md`, its character check, `Split from `, the held lines in Final output item 4, and that the paragraph says no GitHub call for another repository; and a negative pin (passes before and after) that the new paragraph holds no completion claim and no `gh repo view` text (scope the check to the new paragraph, because `refs/claim.md` line 20 already holds an unrelated `gh repo view <R>` call). Keep every existing pin in that file.

Acceptance criteria:
- A request that needs changed work in two repositories produces, in claim mode, one split file per other repository with the stated first line, and the claim prints the `cross-repo handoff:` and `Cross-repository:` lines in Final output item 4; the guidance preserves origin-only access because nothing reads or writes another repository.
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_estimate_claim_wiring.py -v` passes, including the claim Wave 5 hash pins, and the rubric section of `refs/claim.md` is unchanged.
- The new pins fail on the unedited `refs/claim.md` and pass after; evidence `./artifacts/t4-fails-before.log` and `./artifacts/t4-pass.log` hold only summary and failure lines.
- The worker agent files, `SKILL.md`, the templates and `next-steps.md` are unchanged, and `refs/` still holds exactly 7 files.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:62

## Phase 4: Filing drafts only the origin repository's work

## Task 5: Add the create-mode split subsection and clauses to refs/create.md, with pins

Covers: REQ-1453001

Depends on: Task 4

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`. Add a Wave 4 subsection headed "Cross-repository requests (orchestrator)" before "### Required plan sections" (about line 84) stating: the orchestrator reads the description as the person gave it (the first line of the `@file` or of the typed text, not line 1 of `<D>/description.md`, which is the template heading) before the body worker is spawned; a description whose first line starts `Split from ` is a companion run that never splits again; otherwise a repository other than `<R>` counts only when the request needs changed work in it (a repository that is only cited is not split, a repository the project's own instructions forbid interacting with is never a target, the text names no project and adds no `gh repo view` or other call to decide); the body worker's spawn prompt, at quick, standard and deep depth and in the T2 retry, carries the create spawn sentence (Constraints); after the worker returns the orchestrator appends to `## Fix approach` of `<D>/issue-body.md` exactly one `Merge order:` line (provider first, also written as an `Assumption:` line when inferred; `any (no dependency): <reason>` when none; a stated order the code contradicts goes to the existing contradiction question) and one `Linked issue:` line per companion (on a companion run the line names the first repository with the URL from the `Split from` line, and a `Merge order:` line in the description is copied, not inferred); at the end of Wave 4, before Wave 5 step 0, the orchestrator writes one `<D>/split-<owner>--<repo>.md` per companion from `templates/description.md` (first line `Split from pending`, the heading line of the template, the companion's work, then the identical `Merge order:` line; name rule and character check from Constraints). Also add the create spawn sentence reference to the Wave 4 paragraph about the worker (about line 80) and, in the contradiction rule (about line 109), the sentence "work moved by the cross-repository split is New material, not a dropped requirement", so moved work never triggers the contradiction question.

In `tests/skills/test_issue_protocol.py` add text pins (fail before) on the create side: the subsection heading; the companion trigger `Split from `; the reference-only and forbidden-target exclusions; the create spawn sentence including the retry and all three depths; the `Merge order:` and `Linked issue:` forms in `## Fix approach`; writing the split files before the stop branches; the file name and its character check; and the moved-work clause at the contradiction rule. Add a negative pin (passes before and after) that the new subsection has no completion claim and no `gh repo view` call.

Acceptance criteria:
- In create mode a two-repository request yields a body for the origin repository that describes only its own work, one `Merge order:` line and one `Linked issue:` line per other repository in `## Fix approach` (the merge order stated, the link `pending` until the companion exists), and one split file per other repository.
- A repository that is only cited gets no split file, and the subsection names no project and adds no GitHub call.
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes with every existing pin (7 files in `refs/`, the step-number tests, the consent and overlap-count tests).
- The new pins fail on the unedited `refs/create.md` and pass after; evidence `./artifacts/t5-fails-before.log` and `./artifacts/t5-pass.log` hold only summary and failure lines.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:80

## Phase 5: Posting fills the link and prints the handoff

## Task 6: Add create step 6c, the stop-branch prints and the step 8 lines, with pins

Covers: REQ-1453001

Depends on: Task 5

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` Wave 5. Add a new step 6c between step 6b (Prepare, about line 123) and step 7 (about line 124): after the issue exists and `<D>` has been renamed to `.dev/issues/<N>/` (step 4), replace `pending` in the first line of each split file with the new issue's URL, then say that each `Linked issue: <owner/repo> pending` line in the filed body stays as filed because the body is not edited after creation. In the step 0 stop branches (Duplicate stop and the comment-instead branch, about line 115) and in step 3 failure (`E-CREATE-FAILED`, about line 118) add that the draft directory keeps its split files and the run prints `cross-repo handoff: <path> (no issue created)` for each. In step 8 (about line 125) add the print lines: `cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>` for each split file; on a companion run (description first line starts `Split from `) the line `cross-repo back-link: in a checkout whose origin is <first owner/repo>, run: gh issue comment <n> --repo <first owner/repo> --body-file <file>` with the words "print, never run" and `--repo` inside the same code span; and `cross-repo handoff unwritten: <reason>` as a warning that never stops the run. The skill never runs the back-link command and makes no GitHub call for another repository.

In `tests/skills/test_issue_protocol.py` add text pins (fail before) for step 6c (heading `6c`, placed after 6b and before 7), the stop-branch prints, the step 8 lines, "print, never run" and the `--repo` inside the back-link span; extend the existing order check only if needed so that 6, 6a, 6b, 6c, 7 stay in order; keep every existing step-number, consent, overlap-count and fork-safety pin passing (the scan that every `gh` span names `--repo` stays satisfied).

Acceptance criteria:
- `refs/create.md` has step 6c after 6b and before 7, the stop branches keep and print the split files, and step 8 prints the handoff line for each split file, the printed back-link line on a companion run, and the warning line.
- The merge order is stated in both filed bodies (the origin body states it when filed; the companion body copies the `Merge order:` line of its split file), and each body carries a `Linked issue:` line, so one linked issue per repository exists with reciprocal links once the companion run prints its back-link command.
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_estimate_preflight.py -v` passes, and `uv run pytest tests/hooks/test_estimate_agent_guard.py tests/estimate/test_classify_paths.py -v` passes unchanged.
- After the last edit, `make sync-dev` then `make verify-sync` exit 0 (the `.claude/` copies are regenerated, not edited by hand), and the whole change touches only the files named in Constraints and stays under 200 changed lines.
- The new pins fail on the unedited `refs/create.md` and pass after; evidence `./artifacts/t6-fails-before.log` and `./artifacts/t6-pass.log` hold only summary and failure lines.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:125

## Phase 6: Out-of-scope criteria are recorded, not built

## Task 7: Record the out-of-scope criteria and the unchanged rubric

Covers: REQ-1453002

Depends on: Task 6

Write `./artifacts/out-of-scope.md` in this package. It quotes the owner's scope instruction ("1453 - limit it to the two parts you recommended", 2026-12-22) and states, in the plan author's own words, that mechanical ID, version and configuration replacements being Simple regardless of file or repository count is not built, that the "sized Simple" clause of the cross-repository criterion and the "covering the rubric" clause of the estimate criterion are not built, that all three overlap the central complexity work of issue 1545, and that the sizing rubric table in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, the complexity classifier and `tests/estimate/test_classify_paths.py` are unchanged. The file also lists the limits the change leaves: the estimator still sizes the full body of an already-combined issue (`apply` replaces the `Effort estimate:` line and the criteria handoff re-reads the original body), the start folder of the spawned estimator is unverified, and no test proves that a worker follows a spawn sentence.

Acceptance criteria:
- `./artifacts/out-of-scope.md` exists and names each out-of-scope item: mechanical replacements Simple regardless of file or repository count, the "sized Simple" clause, the "covering the rubric" clause, the rubric table, the classifier and its test file.
- `git diff` against the integration branch shows no change to the "Effort and complexity rubric" section of `refs/claim.md`, to `tests/estimate/test_classify_paths.py`, or to any file under `src/superclaude/skills/sc-issue-protocol/templates/`; the three limits above are listed in the file.

