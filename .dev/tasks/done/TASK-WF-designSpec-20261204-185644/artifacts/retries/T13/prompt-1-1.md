231a32211b09c74b17039514b862c2e7352e8c86
Review one task for spec compliance.

Task brief: 
## Task 13: Regenerate the shipped reference table after the last edit of the definitions file

Depends on: Task 12

Every other edit task is done, in particular Task 5 (header fill) and Task 6 (the last edit of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`); any later edit of that file repeats this task. From the repository root run:

```bash
uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median
```

(the source commit is the value the shipped header holds; keeping it keeps every `Estimate basis:` line `snapshot 2026-11-30 bc5a7a4` byte-equal). If the build refuses, stop, record the exact refusal text in `./artifacts/t13-table-refusal.txt`, report it to the coordinator as a blocker, never hand-edit the JSON and never keep the Task 6 edits without a matching table. Otherwise save the output of this acceptance block, run from the repository root, to `./artifacts/t13-table-acceptance.txt`:

```bash
T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
BASE=$(git merge-base HEAD origin/integration)
F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
diff <(git show "$BASE:$T" | jq -S "$F") <(jq -S "$F" "$T") && echo NO_OTHER_CHANGE
jq -c '.header.policies | {primary_idle_s, clock_end, range_quantiles}' "$T"
```

Acceptance criteria:
- T13.AC1: `./artifacts/t13-table-acceptance.txt` holds `NO_OTHER_CHANGE` and then `{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}`.
- T13.AC2: `uv run pytest tests/estimate/test_estimate_table.py tests/skills/test_issue_estimate_apply.py -v` passes, including the shipped-table hash tests (`test_shipped_table_matches_the_registry_and_the_definitions`, line 225 of the table test file, and the apply test around lines 593 to 596).
- T13.AC3: `uv run pytest tests/skills/test_issue_estimate_record.py -v` passes in full, including `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` with the Task 11 overhead assertion.
- T13.AC4: `git diff --stat` lists `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` as changed, and a claim-side lookup no longer reports `no table: definitions changed since table`.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 231a32211b09c74b17039514b862c2e7352e8c86
Diff against the start snapshot: 
NOTE: the raw git diff of src/superclaude/skills/sc-issue-protocol/data/estimate-table.json is one 166 KB line replaced by another (the file is a single JSON line), so this is the field-by-field diff of the header and a check of the families, made with jq -S:
--- old header (HEAD) / +++ new header
4c4
<   "definitions_sha256": "f592cc55fc4bc3a9b520f70ecc75a678e276f009e9b1b792605bd53d6890f6b9",
---
>   "definitions_sha256": "6066f324967eff10be564e79989e1492c011f3dd3eb0941d785ea6a880fe2a2e",
6c6
<     "clock_end": null,
---
>     "clock_end": "merge",
13c13
<     "primary_idle_s": null,
---
>     "primary_idle_s": 900,
16d15
<       "p50",
--- families identical to HEAD:
YES
--- families identical to merge-base:
YES
--- acceptance output:
NO_OTHER_CHANGE
{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}
--- source file ends with one newline:
0a
0a
--- definitions hash now equals the live file hash:
True


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: no symbol changed; the shipped data file src/superclaude/skills/sc-issue-protocol/data/estimate-table.json was regenerated by the project's own command (`uv run superclaude estimate build-table`, exit 0, "snapshot 2026-11-30, 25 classes") and not edited by hand. Readers of the file: estimate_lookup.py (check_table hash check, class lookup), estimate_table.py, and the tests in tests/estimate/test_estimate_table.py, tests/skills/test_issue_estimate_apply.py, tests/skills/test_issue_estimate_record.py and the claim-wiring test. The three target test files ran together: 236 passed, including the two tests that were red since Task 6 (`test_shipped_table_matches_the_registry_and_the_definitions` and `test_cli_record_against_the_shipped_files_when_the_real_registry_exists`). The shipped file is a single 166 KB JSON line, so the Q2 diff file holds a jq field-by-field comparison instead of the raw diff (stated at its top). Per the M-1 item the acceptance output was written to the explicit package path `.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/t13-table-acceptance.txt`; no refusal occurred, so no `t13-table-refusal.txt` exists. The wider suites (tests/skills, tests/estimate, tests/issue_pipeline in one run) were started and stopped because they ran past the tool time limit; the full suite is run in Task 15.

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
