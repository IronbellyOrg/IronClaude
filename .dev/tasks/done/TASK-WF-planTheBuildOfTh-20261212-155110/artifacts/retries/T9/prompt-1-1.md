80203811a611b8c8f126de14974745bb80f2aa8c
Review one task for spec compliance.

Task brief: ## Task 9: Reword the golden-rule reference so it no longer names workstream D or E

Depends on: Task 5

Covers design section 2.3 row E13 in `src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md`.

Replace the rule that names workstreams D and E with `In every workstream, every claim about behavior (an expected result, a usage line) must trace to source`, replace the sentence about workstream E finding no sysop surface with `A repo having no-install-surface is a correct outcome stated plainly`, and delete the sysop example line. Leave the three plain-word lines the design names as unchanged.

Acceptance criteria:
- The file has no `Workstream E`, no `workstreams D and E` and no `sysop` example line, and still holds its honesty rules about never fabricating coverage or results.

AC ids (task T9):
T9.AC1: The file has no `Workstream E`, no `workstreams D and E` and no `sysop` example line, and still holds its honesty rules about never fabricating coverage or results.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 80203811a611b8c8f126de14974745bb80f2aa8c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md b/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
index 5bf29aff3..2206f9eda 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
@@ -12,16 +12,15 @@ So the incentive is inverted from what it feels like: reporting a gap or a red i
 
 1. **Never fabricate coverage.** If a feature has no doc/guide, the coverage matrix says `missing`. Don't write a thin doc just to turn a cell green.
 2. **Never fabricate an e2e pass.** Workstream C is "done" only with a real green transcript behind it. No transcript, no "validated." A red run is reported as red, with the failure point and the evidence.
-3. **Expected results come from real code, never guesses.** In workstreams D and E, every "expected result" must trace to source — the handler's actual output, the command's real `--help`, the observed behavior. If you can't derive it, mark it `UNVERIFIED` and say why; don't invent a plausible-sounding result.
+3. **Expected results come from real code, never guesses.** In every workstream, every claim about behavior (an expected result, a usage line) must trace to source — the handler's actual output, the command's real `--help`, the observed behavior. If you can't derive it, mark it `UNVERIFIED` and say why; don't invent a plausible-sounding result.
 4. **Every claim carries evidence.** Doc updates, staleness verdicts, feature inventories, install steps — each cites the source it came from (file:line, `--help` output, a run transcript). "Evidence-based or marked unverified" — there is no third state.
 5. **Gaps are first-class deliverables.** The gap list is not a confession of incompleteness; it's a core output. A run that honestly reports "3 features undocumented, install red at step 4, no sysop surface" is a *successful* run that gives maintainers exactly what they need.
-6. **"None" is a valid, complete answer.** Workstream E finding no sysop surface, or a repo having no-install-surface, are correct outcomes stated plainly — never backfilled with invented coverage to look thorough.
+6. **"None" is a valid, complete answer.** A repo having no-install-surface is a correct outcome stated plainly — never backfilled with invented coverage to look thorough.
 
 ## How to phrase honestly in the report
 
 - Good: "Feature `--watch` (added in `<version>`, `cli/watch.py:40`) has no user documentation — **gap**, proposed `docs/user-guide/watch.md`."
 - Good: "Install reached step 3 then failed: `ModuleNotFoundError: app.storage` — transcript at `.../c-e2e-transcript.txt`. Workstream C **not complete**; root cause looks like a missing dependency pin in the package manifest."
-- Good: "No sysop-only capabilities found in `<version>` (searched for role gates, admin/debug flags, privileged commands). Workstream E: nothing to author."
 - Bad (fabricated): "All features documented and install validated." — when a cell is `missing` or no transcript exists.
 - Bad (guessed): an expected-result line in a test guide with no code citation behind it.
 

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
