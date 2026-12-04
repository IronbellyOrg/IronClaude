077ef7981eb947dbfb0835bc5cbe976cea9efc71
Review one task for spec compliance.

Task brief: ## Task 3: Create the Stoprule command with the nine-hunk edits (row 4)

Depends on: Task 1

Create `src/superclaude/commands/spec-panel-stoprule.md` by copying the archived command (source sha256 `c3f7377b8e422849369f0a1c1c53c5d0b71d1928ca60e45200b3cfd4e3b090ee`, 481 lines), then apply only these hunks of the nine-hunk table in findings.md (Stoprule record, field 4; the full diff is `.dev/research/spec-panel-variants-877/work/diff-stoprule.diff` against `src/superclaude/commands/spec-panel.md` on `origin/integration`; re-derive each hunk from that diff, and re-run the diff against today's command first because it may have changed since the findings):
- Hunk 1: restore today's `mcp-servers: [litellm, context7]`; keep the stoprule `name`, `description`, title and `## Activation` (naming the skill and `E-SKILL-MISSING`); keep the one disclaimer line that the variant does not accept `--unattended`.
- Hunk 2: restore `--target-release`, `--output` and `--improve` in the usage lines; do not restore `--unattended` or `--report-dir`.
- Hunk 3: adopt today's wording of steps 6b and 6d (today's `--target-release` sentence and roadmap frontmatter wording).
- Hunk 4: keep the eight stoprule Review Loop bullets exactly as they are; do not copy today's `## Review-loop prompts (hard gate)` section (blocked owner choice).
- Hunk 5: adopt today's table-template wording ("one row per input class that applies to the guard; the six classes below are the menu, not a quota").
- Hunk 6: keep FR-8 and FR-9 as they are (they point at the frozen rubric B1 to B3); restore today's FR-10 clause that every input class gets a row or a one-line reason.
- Hunk 7: remove the two `sc:roadmap` integration rows (SP-4 to RM-3 and SP-2 to RM-2), because `src/superclaude/commands/` has no roadmap command.
- Hunk 8: keep the renamed example commands (`/sc:spec-panel-stoprule`).
- Hunk 9: promote without `## Unattended mode`.
No other edit. No hunk that changes a rule the frozen rubric controls is adopted. The path `src/superclaude/examples/release-spec-template.md` stays as in the archive.

Acceptance criteria:
- The first line of `src/superclaude/commands/spec-panel-stoprule.md` is exactly `---` and its front matter closes with a second `---` (the check issue 878 asks for; issue 878 was OPEN at the grounding check).
- `grep -c -- '--unattended'` on the file prints 1 and that line contains `does not accept`; `grep -n '^## Unattended mode'` prints nothing; `grep -n 'Review-loop prompts (hard gate)'` prints nothing.
- `diff` of the new command against the archived command shows only the hunks 1, 2, 3, 5, 6 (FR-10 clause) and 7 listed above and no other line.
- `grep -c -- '--report-dir'` on the file prints 0 (read the printed count and ignore the exit status, because `grep -c` exits 1 when it prints 0).
- `diff` of the new command against `src/superclaude/commands/spec-panel.md` shows only stoprule's own differences: name, description, title, Activation, disclaimer, the usage rename and the two dropped flags, hunk 4 (the eight stoprule bullets and the absent hard-gate section), FR-8 and FR-9, the examples rename and the absent Unattended mode.
- The file still names the skill `sc-spec-panel-stoprule-protocol` and the text `at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings` (the cap text the copied test pins).


AC ids: Ti.ACk are the bullets under "Acceptance criteria:" of Task 3 in order: T3.AC1 is the first bullet, T3.AC2 the second, and so on.
Global constraints: 
- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.
Start sha: 077ef7981eb947dbfb0835bc5cbe976cea9efc71
Diff against the start snapshot: Task T3 created one new untracked file: src/superclaude/commands/spec-panel-stoprule.md (481 lines). It is the archived command .dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md (sha256 c3f7377b8e422849369f0a1c1c53c5d0b71d1928ca60e45200b3cfd4e3b090ee) plus the edits shown below. Read the new file at /home/coder/workspaces/worktrees/IronClaude/issue-877/src/superclaude/commands/spec-panel-stoprule.md. Today's command is /home/coder/workspaces/worktrees/IronClaude/issue-877/src/superclaude/commands/spec-panel.md; the saved nine-hunk diff is /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/research/spec-panel-variants-877/work/diff-stoprule.diff.
Task-owned evidence, all taken after the edit: /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/t3-checks.log (cite as ./artifacts/t3-checks.log:<line>); it holds the line count, delimiter lines, grep counts, the diff archived->new and the diff today->new.

Diff, archived command -> new command (diff output, "<" archived, ">" new):
6c6
< mcp-servers: [context7]
---
> mcp-servers: [litellm, context7]
30a31
> /sc:spec-panel-stoprule [specification_content|@file] [--target-release <release>] [--output <file>] [--improve]
44c45,46
< 6b. **Downstream Roadmap Frontmatter** (conditional — output intended for sc:roadmap): If the user's intent is to feed the output into sc:roadmap (indicated by user instruction or by `--downstream roadmap` flag), ensure the output document contains the following frontmatter fields populated from the TDD frontmatter or computed from TDD content analysis: `spec_type` (copy from TDD; if absent, infer from content), `complexity_score` (copy if populated; else leave as placeholder), `complexity_class` (copy if populated; else leave as placeholder), `target_release` (copy from TDD), `feature_id` (copy from TDD).
---
>     When `--target-release <release>` is passed (in any run), that value is used as the target release and the question above is not asked.
> 6b. **Downstream Roadmap Frontmatter** (conditional — output intended for roadmap generation): If the user's intent is to feed the output into roadmap generation (indicated by user instruction or by `--downstream roadmap` flag), ensure the output document contains the following frontmatter fields populated from the TDD frontmatter or computed from TDD content analysis: `spec_type` (copy from TDD; if absent, infer from content), `complexity_score` (copy if populated; else leave as placeholder), `complexity_class` (copy if populated; else leave as placeholder), `target_release` (copy from TDD), `feature_id` (copy from TDD).
46c48
< 6d. **Downstream Roadmap Frontmatter for PRD** (conditional — PRD output intended for sc:roadmap): Ensure the output document contains: `spec_type: "product-requirements"`, `complexity_score` (computed from PRD scope breadth), `target_audience` (derived from User Personas), `success_metrics_count` (count from Success Metrics section). Expert panel adjustments: Wiegers emphasizes traceability from user stories to FRs, Cockburn validates user story structure (actor-goal-acceptance_criteria), Adzic checks metric measurability, Fowler/Newman assess architectural sufficiency for stated product scope.
---
> 6d. **Downstream Roadmap Frontmatter for PRD** (conditional — PRD output intended for roadmap generation): Ensure the output document contains: `spec_type: "product-requirements"`, `complexity_score` (computed from PRD scope breadth), `target_audience` (derived from User Personas), `success_metrics_count` (count from Success Metrics section). Expert panel adjustments: Wiegers emphasizes traceability from user stories to FRs, Cockburn validates user story structure (actor-goal-acceptance_criteria), Adzic checks metric measurability, Fowler/Newman assess architectural sufficiency for stated product scope.
320c322
< **Template** (7 columns, minimum 6 input condition rows per guard):
---
> **Template** (7 columns, one row per input class that applies to the guard; the six classes below are the menu, not a quota, so leave out a class that cannot occur for the guard and say why in one line):
337c339
< 3. **FR-10: Synthesis-Blocking Gate**: The Guard Condition Boundary Table MUST be complete (all cells populated, all guards enumerated) before synthesis output is generated. An incomplete table blocks synthesis output. This is a hard gate, not advisory.
---
> 3. **FR-10: Synthesis-Blocking Gate**: The Guard Condition Boundary Table MUST be complete (all cells populated, all guards enumerated, and every input class either given a row or left out with its one-line reason) before synthesis output is generated. An incomplete table blocks synthesis output. This is a hard gate, not advisory.
408,409d409
< | SP-4 (Quantity Flow Diagram) | `sc:roadmap` RM-3 | Risk input | Dimensional mismatches inform risk-weighted roadmap prioritization |
< | SP-2 (Whittaker Assumptions) | `sc:roadmap` RM-2 | Assumption input | Identified assumptions feed roadmap assumption tracking |

Hunk headers of diff today's command -> new command (each hunk is stoprule's own difference): 2,3c2,3 10c10,18 22,23c30,31 258,268c266,273 332,333c337,338 412c417 415c420 418c423 421c426 424c429 452,463d456 

Codegraph context
index_state: fresh
checked_at: 2026-12-01T20:40:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: no existing symbol's definition, signature or behaviour changed (new file only); no dependents to list.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
