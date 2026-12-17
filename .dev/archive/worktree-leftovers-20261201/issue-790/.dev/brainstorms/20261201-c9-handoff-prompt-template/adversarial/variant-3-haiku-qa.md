# C9 requirements variant: QA-first, narrow release

## 1. Decision and release boundary

This is a proposed requirements specification, not an owner approval or an implementation report.
Choose the cut-down C9: protect the PR-writing path first, without changing worker authority.
Use the existing launched-agent template; do not introduce a third prompt carrier.
Reject the nine-section adoption for this release; preserve the supervised worker brief layout.
Ship exact Fixes/Refs and no-secrets instructions, a conditional regression instruction, and tests.
Defer round rendering and its loop to #799, message validation to #792, and implement-worker execution to #733.
Place the future Fixes audit in closeout, not sweep, but exclude its implementation from this C9 release.
Do not describe the original issue as fully delivered unless the owner accepts this reduced scope.

Priority is prevention of accidental issue closure, then preserving launch permissions and report formats.
A text test proves instructions reached the prompt; it does not prove an agent obeyed them or judged scope correctly.
No test here authorizes a real push, merge, issue write, worker launch, or paid evaluation.

## 2. Verified baseline and evidence limits

- The supervised builder accepts issue, stage, route and nonce; stages exclude implement, and route/nonce failures have closed reasons. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/cli/issue_pipeline/brief.py:49-80.
- It is explicitly level-none only, permits no issue text, and stops before implementation. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/cli/issue_pipeline/brief.py:3-9.
- The launched-agent common block forbids merging and issue writes; only its submit block supplies commit, push and PR instructions. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20-42.
- The launched-agent result is exactly three lines, so adding a regression-result key would change its contract. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:68-77.
- Contrary to an enrichment uncertainty, executable launch-prompt tests already cover level isolation, submit inclusion, rejected worktree submit, and origin substitution. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/tests/skills/test_issue_orca_worktree.py:1143-1248.
- An existing closeout test asserts `already_final`, `how=already_closed`, and no writes for a closed issue. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/tests/skills/test_closeout_protocol.py:1269-1278.
- The round-two review reports nine-section adoption conflicts with R38, and the post-merge audit has no owner item. These are review findings, not independently verified owner records. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/issuecleanup/b/3/790/findings.md:10-18.

Evidence method: direct Read and Grep, not codegraph; no fresh index envelope was supplied.
No Git commands, live GitHub checks, tests, or production actions were run for this specification.
Repository-wide absence of an audit and current owner approval remain UNVERIFIED beyond the supplied findings.
All test names introduced below are proposed requirements, not claims that those functions already exist.

## 3. Scope and open-question decisions

| Surface | Decision | Reason and acceptance boundary |
|---|---|---|
| Carrier | IN: launched-agent template common and submit blocks | Reach the session writing PR text; no new carrier. |
| Fixes/Refs policy | IN: submit block and skill explanation | Human/model scope judgment, never issue-text classification by script. |
| No-secrets sentence | IN: both active prompt carriers | Protect every launch route, including supervised level none. |
| Nine-section structure | OUT of C9 | Do not replace the accepted brief layout to deliver a PR-body safeguard. |
| Orca task field names | OUT | UNVERIFIED; do not turn design labels into an invented Orca schema. |
| Regression instruction | IN: conditional prose only | No new command, automatic execution permission, or result key. |
| Regression result validation | DEFER to #792 | Own the message schema, rejection policy and validation tests there. |
| Supervised implement execution | DEFER to #733 | No implement row, commit right or PR right added here. |
| Round block and loop | DEFER to #799 | Keep re-approval and launch gating together; no inert runtime option now. |
| Post-merge Fixes audit | DEFER, owner must assign follow-up | Select closeout as home; not falsely included under #797 or sweep. |
| Closeout already_closed | IN: regression verification only | Existing behavior must not be rewritten as new delivery. |
| Secret scanning | DEFER to #802 | A sentence is not a detector; avoid a second hygiene framework. |
| Coordinator brief CLI | OUT of C9 | No PR protection depends on inventing a new verb for level-none dispatch. |

Open questions are decided by this table: launch carrier, cut-down structure, existing renderer reachability,
closeout audit home, and explicit split across #799/#792/#733. Approval of the scope cut remains an owner ruling.
No nine section headings or order are adopted or pinned; tests pin the selected block composition instead.
The original section-order and round-two done-when criteria must be amended or remain outstanding, never marked passed.

## 4. Template wording and placement

The following quoted sentences are normative and must be checked word for word, after identifier substitution.
Put this PR policy in the launched-agent `submit` block immediately before the PR submission instruction:

> Write `Fixes <R>#<N>` in the pull request body only when this pull request fully delivers every requirement of the issue; otherwise write `Refs <R>#<N>`.
> If scope is partial or uncertain, use `Refs <R>#<N>`; do not use `Fixes`, `Closes` or `Resolves` for that issue.
> A closing keyword can close the issue at merge without a coordinator write; choosing `Fixes` is not permission to merge.

Put this explanatory sentence in the issue skill, not as a claim of mechanical protection:

> The worker or an explicit approved plan decision chooses Fixes or Refs; no script checks whether the pull request fully delivers the issue.

For a supervised run the coordinator, not the worker, must carry the same policy into any later authorized PR-writing session.
Do not put a PR submission command or any new outward permission into the level-none brief.
Put this identical secrets sentence in launched-agent `common`, supervised brief head, and contract section 5:

> Never print or commit secrets, tokens or credentials; report only that sensitive material was found, without quoting it.

Put this conditional gate sentence in launched-agent `common`, supervised brief head, and contract section 5:

> If this task changes implementation and authorizes test execution, run the repository's documented regression gate and report its command, result and evidence path in your completion report; if it cannot run, report not run and why, never a pass.

Follow it with this reporting distinction, using each carrier's existing reporting channel:

> In a supervised worker session, include the gate result in the `worker_done` body after its required first sentence; in a launched-agent session, put it in an evidence file and list that file in the existing artifacts line.

C9 defines no new `worker_done` field and no fourth result-file line. Non-code work may report not applicable.
Do not infer that a research/spec/plan task authorizes implementation or repository test execution.
A missing documented gate is not permission to invent a command; identify that gap in the completion evidence.
A failed gate stays failed even if the command's own execution contract says it ran successfully.
Secret-bearing gate output must be redacted before it reaches reports, logs copied into chat, or tracked evidence.

## 5. Builder reachability and compatibility

C9's PR path must use the existing `prompt` operation, not the supervised `brief.build` API.
`render_prompt` assembles common, level, optional submit, optional stage, result, substitutes identifiers,
and is called by `cmd_prompt` before an atomic write. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:853-914.
Test the operation through its real argument parser and written file, not only by searching source text.
Preserve result-last ordering and all existing level/stage boundaries, including unsupported submit rejection.
The kept-prompt branch must remain unchanged; a live launch is not silently rewritten with new instructions.
That branch returns `kept` before rendering when its existing-record conditions hold. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:892-905.
Release notes must say existing sessions need an approved new launch to receive the new prompt rules.

For supervised dispatch, the coordinator reaches `brief.build(issue, stage, route, nonce)` as the existing Python API,
then passes its returned string as the Task spec; document this interface, not an imaginary CLI verb.
The contract already requires this builder and then `worker-start --spec`. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/core/WORKER-CONTRACT.md:315-317.
An executable production bridge from the coordinator is UNVERIFIED; this release does not claim to build one.
Therefore supervised rule reachability requires a documented dispatch example and a builder-output test,
while an observed coordinator launch remains an integration gap, not a passing acceptance result.

Keep the existing function signature, stage set, nonce behavior and command rows unchanged.
The signature and no-implementation constraints are already pinned. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/tests/issue_pipeline/test_brief.py:209-239.
Extend contract/template equality checks to the new safety and gate sentences; preserve the original five lines.
Those five prefixes and marker placement are already checked. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/tests/issue_pipeline/test_brief.py:252-308.
Canonical edits must stay in source; development mirrors must be regenerated and verified before delivery.

## 6. Deferred round-block contract

This is the contract #799 must satisfy, not dormant options to implement in C9.
Inputs: validated issue/repository identity, round integer, ordered earlier PR integers, and a remaining-items file.
The remaining file is selected by the coordinator from admitted closeout evidence, never supplied as issue prose.
Round 1 accepts no history/file and renders no round block; round 2 requires history and a remaining file.
Reject inconsistent combinations, duplicate PR numbers, zero, negatives, booleans, floats, numeric strings,
overflow, line breaks, shell fragments, URLs masquerading as numbers, and unknown fields.
For PR numbers reuse the integer-only boundary pattern, not its issue-specific name as a semantic guarantee.
The existing number validator rejects bool and accepts only bounded integers. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/cli/issue_watch/predicates.py:63-65.
Preserve PR order; do not infer that one PR equals one round, and do not silently truncate history.
Choose a bounded input size with #799; its numeric cap is UNVERIFIED and is not invented here.

The future block has three labels: `Round:`, `Earlier pull requests:`, `Remaining items file:`.
Use a coordinator-generated repo-relative path under the current issue's local evidence directory.
Reject absolute paths, traversal, control characters, arbitrary slugs, missing files and symlink escapes;
resolve containment before reading, and send only the validated path, never the file contents.
The exact filename, path pattern and builder entry point are UNVERIFIED and must be specified by #799 before implementation.
Fixed prose tells the worker to read that file as data; no issue title, criterion, comment or PR title is interpolated.
SEC-16 excludes quoted GitHub text; the analysis explicitly favors naming files instead. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/implement/reference-our-research-a-3463b8ef/sections/section-04.md:222-228.
A later builder must produce only template literals plus validated identifiers and the generated file reference.
Do not add `Round n of at most 4`: cap enforcement belongs to the loop's approved policy, not prompt arithmetic.
The source records the hand-back cap as unmeasured and requires re-approval before sending round two. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/implement/reference-our-research-a-3463b8ef/sections/section-04.md:230-239.
No valid round block alone authorizes launch: earlier task settlement, re-plan, person re-approval and start gates remain required.

## 7. Closeout and post-merge audit

C9 makes no closeout code change: the audit is assigned and designed here, not shipped.
Confirm `already_closed` via existing tests; cite regression coverage rather than adding features.
An existing test already pins the closed-issue no-write behavior. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/tests/skills/test_closeout_protocol.py:1269-1278.
A genuine `already_closed` regression would need a live merge observation; keep that an owner-run check.

The post-merge audit belongs in the closeout skill as a read-only flagging extension.
Its home decision is taken by this spec, but any implementation work remains excluded and unbuilt.
Rationale: closeout already owns the merged-PR truth check and issue evidence; sweep is periodic and advisory.
Round 2 reports AU1-AU8 not built with no open owner. Source: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/issuecleanup/b/3/790/findings.md:16.
The follow-up issue must name its component as closeout and explicitly correct any merge-gate misassignment.

- Required audit acceptance: a `Fixes`-flagged merged PR, whose issue closeout judges still-open, is flagged to a person.
- It never closes, reopens, edits or writes anything itself, and never rewords the delivered body.
- Use the merged PR body and an admitted remaining-items verdict as data; no ambient issue-text scanning.
- A clear PR whose issue is fully done must not flag; avoid noise that trains people to ignore flags.
- Both body and criteria unavailable is escalated, not silently skipped or reported as a pass.
- It is invoked after the merged verdict, under the same repository and evidence bounds as existing settlement.
- Do not claim PR-body reading is impossible because a completion verb avoids it; that verb is outside closeout.
- An actual live-merge run of the future audit is an owner-run end-to-end check, not an automated unit test.

## 8. Golden tests and acceptance criteria

Test-surface risk: an assertion that greps an installed file only proves text presence, not invocation or obedience.
Every golden test below renders or builds through the real production entry points, including argument validation.
All names are proposals; none exist today. Run with the repository's approved commands; no live GitHub calls in unit tests.

- test_submit_prompt_carries_fixes_refs_policy: render `full --submit` via the script; after `<R>`/`<N>` substitution the body contains the exact Fixes/Refs sentences, including no-merge wording, with no angle-bracket placeholders left.
- test_no_submit_prompt_has_no_pr_policy: render both levels without `--submit` and every stage; assert no Fixes/Refs tokens appear, so PR-body rules never leak into non-PR sessions.
- test_submit_rejected_at_worktree_level_unchanged: the existing parser exit is preserved, and no prompt file is written.
- test_common_block_has_secrets_and_gate_sentences: every level, stage and submit combination contains both sentences before the level block; secrets wording must not authorize any new action.
- test_result_file_still_three_lines: rendered prompts still end with the unchanged three-line result contract and nothing appended.
- test_level_none_brief_head_has_secrets_and_gate: `build` output for every stage, with and without a nonce, contains both new sentences exactly once, before the first command line.
- test_level_none_brief_forbidden_commands_unchanged: no row gains commit, push, submit or implement tokens; forbidden list unchanged.
- test_brief_signature_and_closed_sets_unchanged: parameter list, stage set, route set and nonce pattern are unchanged by the additions.
- test_contract_template_includes_safety_and_gate_lines: contract section 5 and brief output now match word for word on the new sentences, and the original fixed lines still match.
- test_brief_output_stays_template_only: allowed characters, closed reasons and replacement behavior all continue to hold for random issue numbers.
- test_skill_states_no_script_checks_scope: an installed skill reference names the no-script-check sentence verbatim.
- test_regression_gate_outcome_not_misread: a `failed` gate in evidence does not coerce to `succeeded`; this is a reporting-mapping test only.
- test_keep_rule: the existing contract and boundary tests continue to pass unchanged.

Implementation is acceptable when all selected tests pass through real entry points and every existing prompt,
boundary and closeout test still passes. Tests must not be weakened to accommodate new template text.
Coverage gap: agent behavior is untestable here; a manual, owner-run launch is the only real end-to-end confirmation.
A passing suite never implies production launch, merge or closure behavior has been observed.

## 9. Risks and owner rulings

| Risk | Impact | Mitigation |
|---|---|---|
| Instruction not obeyed; model writes a closing keyword anyway | Wrong auto-close persists | Default wording plus person-run post-merge audit; never claim the prompt is enforcement |
| Model misjudges full delivery | Fixes on a partial PR | Bias-to-Refs wording and explicit partial/uncertain guidance |
| Scope creep into #799/#792/#733 | Late release, unresolved loops, authority violations | C9 hard boundary: no new flags, fields, loops or workers |
| Existing launch tests fail on new text | Broken release | Run prompt suites before and after; position additions before the level block |
| Duplicate secrets guidance drifts | Inconsistent rules | One canonical sentence copied to all carriers; equality tests |
| Gate sentence read as authority to run tests | Outward actions from analysis stages | Conditional wording tied to task type; no new permissions granted |
| Supervised bridge remains unobserved | Untested dispatch path | Documented example and builder test; labeled integration gap, never claimed as done |
| Superseded worker permissions change | Elevated authority without ruling | No signature or permission edits; any change requires an owner ruling |
| Audit assigned but never built | Silent residual close risk | Explicit unbuilt status with named owner follow-up, not a false done |
| Fixed wording becomes stale vs closing keywords | Missed bypass forms | List alternative closing keywords in the sentence and revisit on policy change |

Owner rulings required before implementation: approve the reduced C9 scope; approve exact sentences;
confirm no worker authority or launch-permission change is implied; assign the deferred audit follow-up;
choose a sweep-versus-closeout home if my closeout preference is rejected; accept agent-behavior risk as
unverified outside automated tests. An UNVERIFIED marker on any fact means no file, live record or owner
answer confirms it today. Remaining source document paths: seed brief, enrichment, round 2 findings,
issue summary, worker contract, protocol templates and scripts, test suites, and referenced plan rows.
