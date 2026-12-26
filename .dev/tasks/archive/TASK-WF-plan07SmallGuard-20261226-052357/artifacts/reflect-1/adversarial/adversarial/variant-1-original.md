persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

SendMessage was blocked by the session's launch guard, so this card is returned only as my final reply, as the brief asks.

# Reflect Reviewer: Deviation Findings

**Reviewer persona**: analyzer (is the planned change correct against the real code)
**Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1766
**Diff scope**: none (the plan is audited before any code is written)
**Timestamp**: 2026-12-26
**Total deviations**: 4, plus 1 advisory correctness gap. Verdict: FAIL (3 blocking).

"Plan" below means /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md. "source.md" is the file beside it.

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| 1 | Drift | plan:80-100 | Blocking (Safety): affected action: `init-lite --scaffold` still writes into `.claude/` when `.claude` is itself a link. Setup: `.claude` links to folder D, `project-guidance/refs` links straight to `D/skills/x`, and `D/skills/x/README.md` is a link to somewhere outside. The old check follows `README.md` out of D and passes it. The new helper compares each step only with the spelled path `<root>/.claude`, never with D, so it passes too. The write then replaces the link inside `.claude/skills/x/`. The plan's stated limit ("a link inside `.claude/`") does not cover `.claude` itself. Fix: the helper also refuses a step under `claude.resolve()`, and a test case uses a linked `.claude`. That case also covers a second hole: all four planned cases pass a build that drops the old check altogether. | src/superclaude/cli/init_lite.py:206-216, 233; source.md:25, 111-128, 138 | HIGH |
| 2 | Drift | plan:26, 106, 111 | Blocking (Decision): the by-hand acceptance line cannot pass as written. The command prefix is `uv run env ... HOME=<seeded home>` with the cache-folder variable `XDG_CACHE_HOME` unset, and Task 2 then runs `uv run superclaude ...` under it. That second `uv` creates its cache at `<seeded home>/.cache/uv`, so the required "same listings before and after" for the seeded home differ. Fix: call `superclaude` directly after the prefix, or set `UV_CACHE_DIR` to the real cache. I did not run this. The repo's own codegraph spec sets `UV_CACHE_DIR` for this reason (.dev/codegraph-migration/specs/phase-2-codegraph-install-spec.md:337). The check passes only if the shell already sets `UV_CACHE_DIR`: I found no setting in /etc or the shell profiles and could not read the live environment. | plan:26, 106, 111; source.md:69-74 | MEDIUM |
| 3 | Drift | plan:61, 139, 146-147 | Blocking (Missing): no check covers the advice in the new agent and template note. A build that prints only "2 kept agent(s) differ from this version:" and the names passes every test and criterion, while "run with --force or `superclaude update`" and "saved as <name>.bak.<time> first" are missing. The source requires the core installer's note, and the only test of that advice covers core files. Fix: where a note is expected, also assert `"superclaude update" in message` and `"saved as <name>.bak.<time> first" in message`. | source.md:27; src/superclaude/cli/install_core.py:117-121; tests/cli/test_install_keep.py:437-443 | MEDIUM |
| 4 | Drift | plan:15, 161 | Medium: the Goal and changelog say the command refuses when the way to a scaffold file passes through `.claude/`. The helper walks only the file's folder (`target.parent`). If `project-guidance/SKILL.md` is itself a link that goes through `.claude/skills/x` (a link to an outside folder), it is not refused. Nothing is written into `.claude/`, because `os.replace` swaps the link itself, so only the claim is too wide. The source prescribes `target.parent`: narrow the sentence, or pass `target`. | src/superclaude/cli/init_lite.py:206, 233; plan:100 | LOW |

## Correctness gaps (advisory, non-gating)

| # | Correctness gap | Location | Sibling disagreement | Evidence (file:line) |
|---|-----------------|----------|----------------------|----------------------|
| 1 | The reuse path can delete the previous codegraph version in the same run. This happens when the receipt was complete and the links move back to an older listed folder (the pinned version is rolled back after an upgrade, before the next cleanup). `fresh`, the mark that keeps the previous version one more run, stays false, so cleanup removes the newer folder at once. The plan follows the source's rule word for word. Setting `fresh` true whenever a link actually moves would close it. The window is narrow. | plan:123 | The download path sets `fresh` true; the reuse path leaves it | src/superclaude/cli/install_codegraph.py:352, 368-404; source.md:147 |

## Adherence summary

- Spec units audited: 29 (3 rules, 2 acceptance checks, 4 planned tests, 9 safety rules, 11 repairs from the first review)
- Fully adherent: 26
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 4 | Regression: 0

## Notes

- All blocking and medium repairs from the first review, and the line-number note, are in the plan.
- Checked against the code and correct: the four-call reuse test (which copy is found, the links and the `fresh` mark), the stricter note-list assertions (the core case passes today and the first and last file order holds), the temporary-home fixtures, and the run without `--scaffold`.
- I traced the four scaffold cases by hand. All fail today and the printed helper refuses all four. `test_scaffold_partial_failure_prints_written_file` still ends in `FileExistsError`.
- The count of 7 failing and 5 passing cases is right. The files, lines and symbols I spot-checked match the code.
- Not checked: nothing was run (no test, linter, installer or `uv`). The lint results and the dependent test files passing are unverified. Case-insensitive file systems (macOS, a link spelled `.Claude`) were not analysed.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"If .claude is itself a link, a refs link straight into its real folder plus a README link leading out passes both checks, and the scaffold writes inside .claude/. The stated limit does not cover this.","refs":["C-0525"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":80,"line_end":100},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":107,"line_end":138},{"role":"spec","path":"src/superclaude/cli/init_lite.py","line_start":206,"line_end":233}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The by-hand run nests uv run under the seeded HOME, so uv writes .cache/uv there and the required identical before and after listings of that home cannot match.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":106,"line_end":111},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":69,"line_end":74}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"No test or criterion checks the advice in the new agent and template note (--force, superclaude update, .bak naming), so a note without it passes everything although the source requires the core note.","refs":["C-1239"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":139,"line_end":147},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":27,"line_end":27}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Goal and changelog say any way to a scaffold file through .claude/ is refused, but a scaffold file that is itself a link passing through .claude/ and ending outside is not. Nothing is written into .claude/.","refs":["C-0525"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":15,"line_end":15},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":161,"line_end":161}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Reuse with an already complete receipt leaves fresh false even when links move back to an older version, so cleanup can delete the newer version in the same run; the download path would keep it one run.","refs":["C-0526"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":123,"line_end":123},{"role":"spec","path":"src/superclaude/cli/install_codegraph.py","line_start":368,"line_end":404}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m] (the harness also names it Claude Fable 5.2)
