# Code analysis: coordinator skill verb scan (#787)

Target: `src/superclaude/skills/sc-coordinator-protocol/` and `tests/skills/test_coordinator_protocol.py`, at fetched `origin/integration` commit `d069282115aff1fa55c341a5182660a022f1fc75`.

Method: followed the Discover, Scan, Evaluate, Recommend and Report flow of the installed `/sc:analyze` command, at standard depth (no depth flag). Static inspection only. Git show/git grep were used for the newer integration tree; local Read/Grep/Glob were used for the issue review and protocol inputs. No source was changed and no code was executed.

Codegraph: index_state=stale, checked_at=2026-12-03T22:14:02Z; degraded: graph:stale

Readiness: no codegraph MCP tools are exposed to this worker. CLI version is 1.6.2, but the readiness process check found running init/index processes, so status was skipped according to the guide. No graph lookup, init, sync or index was run. Auggie tools are also unavailable. The local graph would in any case describe the older checkout, not the requested integration revision.

## Discover

The target is a Markdown skill with refs/templates, one Bash guide loader, and Python static tests. It now has ten numbered waves; bodies 0 and 9 are built and the others are explicitly scaffolding. It contains a file table, wave table and error table, but no allowed-Orca-command table.

The existing protocol tests provide `_skill_md`, `_section` and `_files`. `check_codes` reads SKILL.md plus the enumerated files and compares error-code tokens with the declared table. Negative tests copy the skill to a temporary directory, alter one item, and assert the same checker fails. This is the appropriate existing mechanism to extend, not a reason to introduce a separate scanner package.

## Scan and evaluate

| Severity | Finding | Evidence and impact |
|---|---|---|
| Medium | C6's requested command coverage is absent | Current SKILL.md has no verb table; existing `check_text_rules`/`check_refs` reject certain git/gh writes and forbidden prose, but do not compare Orca commands with an allowed table. New commands can therefore escape C6's intended check. This is a missing static policy check, not a demonstrated runtime exploit. |
| Medium | Scanning only Markdown or only the orchestration command family misses a real call | SKILL.md and `refs/start-worker.md` name `orca orchestration worker-start`; `scripts/load-guide.sh` executes `orca skills get orchestration` inside `timeout` and command substitution. `_files` already enumerates the script, so preserve that coverage when extending the readers. |
| Medium | A blanket token deny list would reject legitimate coordinator commands | The coordinator itself must name `worker-start`. The issue forbids that command only from a worker; it forbids `run-create` only without the owner's line and terminal send only to a worker. Static text needs explicit actor/approval/target context or a documented conservative rule. Do not claim that source text proves a live approval exists. |
| Low | Policy vocabulary differs between neighboring components | The observer's forbidden prefixes include run-use/run-create; sweep permits selected read commands and defaults to `orca-ide`; the skill uses `orca`. These lists are useful references, not interchangeable authority. Copying their restrictions into the coordinator would block intended behavior. |
| Low | Generic prose can be mistaken for a complete command | `refs/watch.md` says “orca orchestration” check and wait as planned prose, whereas the wave table contains a complete inline command. A scanner must distinguish explanatory text, denied examples, table declarations and executable command examples, or state a conservative syntax convention. |

## Recommendations

1. Keep the owner's reduced acceptance criterion: one allowed-command table in SKILL.md and one scanner/checker integrated with the existing code-table readers. Do not rebuild per-wave lists, `refuse(argv)` or runtime permission enforcement.
2. Inventory actual commands across SKILL.md, refs, templates and the loader. Record full command families, so `skills get orchestration` is not confused with `orchestration worker-start`. Treat new Run verbs from #786 as later table updates, not commands to implement now.
3. Reuse one file enumeration/text-reading path for code and command checks. Extract only the documented command-example forms. Use a small local helper if necessary, not a general shell-language parser. Explicitly cover the loader's wrapper form.
4. Define the short deny list in terms of the static text's actor, target and approval wording. Label the remaining assumption: runtime identity and the authenticity of an owner's answer remain governed by the worker contract/guards, not this lint test.
5. Decide and document binary recognition. Assumption for planning: match the skill's present `orca` forms and add a test proving what happens to `orca-ide`; do not silently inherit sweep's separate binary policy.

## Test plan

Extend the existing positive-skill check and negative-copy fixture pattern. Include: an unlisted Orca command in a ref; an unlisted command in the loader under `timeout`; a `skills get` command; a deny-listed worker-stop command; worker-directed terminal send; run-create without its required owner context; worker-side task-create and worker-start; legitimate coordinator worker-start; explanatory/denied examples not counted as executable commands; binary recognition; and unchanged STOP-code equality behavior.

Run the focused coordinator protocol, guide-load and startup-contract tests in an updated implementation worktree, then the normal skill tests and sync checks. No tests ran during this accuracy pass: the local checkout is older and this worker was assigned read-only inspection rather than implementation. A passing static scan must not be reported as proof of runtime authorization.

## Effort and scope

Estimate: 6 hours, medium, one skill/test area. Assumption: roughly 1 hour to settle extraction/context conventions and the table, 3 hours for shared scanning plus negative fixtures, and 2 hours for regressions and sync checks. The review's 1–2-hour option-C estimate predates the merged loader and omits explicit contextual-denial fixtures; use the larger estimate until those details are agreed.

No issue-specific #787 tasklist was identified. Searches found shared design work and completed #782/#785 packages mentioning #787 as related work, not an implementation package for C6. The shared unification spec is background, not an approved tasklist for this reduced scope.

## Limits

No live Orca calls, dynamic authorization checks, runtime performance measurements or full repository test run. No independent reconstruction of the historical “about 30 verbs” count or the unresolved TRO reference. No observed data-loss or credential-exposure incident established by this pass. The result is an implementation input for the narrow static check, not a security audit of Orca.
