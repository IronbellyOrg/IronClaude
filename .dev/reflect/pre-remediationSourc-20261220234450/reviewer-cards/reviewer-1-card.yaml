reviewer: 1
reviewer_id: t5a-1
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
reviewer_model_self_report: claude-gw-tier1b (Claude, run as the analyzer reviewer for reflect-pre).
verdict: FAIL
findings:
- id: F1
  severity: MAJOR
  blocking: true
  category: contradiction
  lens: reflect-pre
  claim: Source acceptance says the change is limited to the listed Files, but Task 2 edits test_conflicts_core.py and Task 4 edits test_conflict_sync_protocol.py, neither of which is listed.
  refs: []
  citations:
  - role: spec
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md
    line_start: 32
    line_end: 32
    quote: The change is limited to the files listed under Files
  - role: spec
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md
    line_start: 9
    line_end: 22
  - role: plan
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
    line_start: 41
    line_end: 41
  - role: plan
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
    line_start: 68
    line_end: 68
- id: F2
  severity: MAJOR
  blocking: false
  category: unpassable-check
  lens: reflect-pre
  claim: Task 4 quotes the fenced remote read without the git word; a fence line starting ls-remote fails test_allowed_tools_cover_every_program, which allows only git, gh, uv, make, jq as first words.
  refs: []
  citations:
  - role: plan
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
    line_start: 68
    line_end: 68
  - role: plan
    path: tests/pr_submit/test_conflict_sync_protocol.py
    line_start: 724
    line_end: 746
  - role: plan
    path: tests/pr_submit/test_conflict_sync_protocol.py
    line_start: 40
    line_end: 40
    quote: ALLOWED_PROGRAMS = frozenset({"git", "gh", "uv", "make", "jq"})
- id: F3
  severity: MAJOR
  blocking: false
  category: missing-requirement
  lens: reflect-pre
  claim: No task cites REQ-1153001 or REQ-1153002, so per-criterion delivery cannot be traced.
  refs:
  - REQ-1153001
  - REQ-1153002
  citations:
  - role: spec
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md
    line_start: 26
    line_end: 27
- id: F4
  severity: MAJOR
  blocking: false
  category: missing-requirement
  lens: reflect-pre
  claim: Source requires no new lint or type errors, but no task or acceptance line runs a lint or type check.
  refs: []
  citations:
  - role: spec
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md
    line_start: 33
    line_end: 33
    quote: No new lint or type errors introduced
- id: F5
  severity: MINOR
  blocking: false
  category: other
  lens: reflect-pre
  claim: Task 6 says the driver reads state through the fake gh with the json state field, but the fake pr view ignores --json and -q and prints the whole view.json, so the driver must parse JSON.
  refs: []
  citations:
  - role: plan
    path: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
    line_start: 93
    line_end: 93
  - role: plan
    path: tests/pr_submit/test_set_draft_state.py
    line_start: 41
    line_end: 46
card_markdown: "## Verdict\n\nFAIL. The plan's facts are true to the repository and the task order works. One real contradiction with the source's own acceptance list blocks it (F1).\n\n## What I checked\n\nI read the plan (`/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md`) and its source (`.../source.md`). I then checked these against the repository:\n\n- **`fsm.py`:** `_SHA40` is at 634 and `_BAD_BRANCH_NAMES` at 635. `pr_head_ok` ends at 689, and `worktree_same_repo` follows it at 692.\n- **`conflicts.py` and its test:** `HALT_REASONS` is at 151 and has no `pr_not_open`. Only `tests/pr_submit/test_conflicts_core.py:1305` reads it. No test or doc cross-checks it against the halt table, so Task 2 does not turn the suite red before Task 4.\n- **`SKILL.md`:**\n  - Line 338 is the Wave 6 bullet, 339 the Wave 6 merge guard bullet, 340 the Wave 6b bullet, and 384 the Error Handling heading.\n  - Line 327 (Branch B) and line 342 (Wave 8 CI push) both say the push runs the Wave 6 pre-push head guard, so one new bullet covers all three consumers.\n  - Every test that slices Wave 6 up to `\\n- **Wave 6b` still finds its fragments with the new bullet inside the slice. `_guard_bullet` matches the prefix `- **Wave 6 merge guard `, and the check at `test_merge_guard_protocol.py:718` only looks at lines starting `- **Wave 6 (L3 only):**`, so a bullet titled \"Wave 6 open check\" does not collide with either.\n- **`conflict-mechanical.md`:** the three-deltas wording is at 156, the 10(c) fence closes at 177, \"Every step 10 failure\" is at 179, the `sync_concluded` rule is at 284, and the `sync_base_moved` row is at 304. No test pins the \"three deltas\" wording or \"(X-009)\".\n- **`test_worker_contract.py`:** `AUDIT_ROOTS` covers `src` only, so the `.claude` mirror needs no keys. Keys are whole stripped lines with a verb string. The stale-key and unclassified checks work as the plan assumes. `git -C \"$WT\" ls-remote` is not a write verb.\n- **Fixtures:** `repro/live-merged-pr-observation.txt` and `repro/ls-remote-measure.txt` contain the exact values Task 1 quotes, including the decoy line.\n- **Scenario driver:** `tests/pr_submit/test_merge_guard_scenarios.py` has the `Guarded.__init__` shape, `script_calls`, the `fail_view` flag and the `HEAD`, `BRANCH` and `TARGET` constants. The off-mode tests at 884, 892 and 2468-2478 assert no gh calls, but they build their own `Guarded` runs, so new `open_check` tests cannot disturb them.\n- **Task order:** the `Depends on:` chain is sound. Task 4 needs Task 2, Task 5 needs Tasks 3 and 4, and Task 7 needs Tasks 1, 3 and 4.\n- **Tier 1 findings:** I confirmed both. The plan has no `REQ-1153001` or `REQ-1153002` token, and no lint or type step.\n\n## Findings\n\n**F1 (blocking, contradiction).** The source requires \"The change is limited to the files listed under Files\" (`source.md:32`). The Files list (`source.md:9-22`) names no `tests/pr_submit/test_conflicts_core.py` and no `tests/pr_submit/test_conflict_sync_protocol.py`. Task 2 (plan lines 39-41) adds a test to `test_conflicts_core.py`. Task 4 (plan line 68) adds step 10(d) pins to `test_conflict_sync_protocol.py`. Executed as written, the plan fails that acceptance line, and its post-execution scope check would fail too. The source puts the step 10(d) pins in `test_pr_open_check.py` and `test_static_grep.py`, so Task 4 can move them there. Task 2's membership test has no listed home, so the plan must either add `test_conflicts_core.py` to Files or drop the test.\n\n**F2 (major, not blocking, unpassable check).** Task 4 (plan line 68) and Task 3 (line 54) quote the remote read as `ls-remote origin \"refs/heads/<HEAD_BRANCH>\"`, with no `git` before it. The observation file says the word was left out only to keep a text search clean (`live-merged-pr-observation.txt:9`). In `refs/conflict-mechanical.md` the read goes in a fenced block. `test_allowed_tools_cover_every_program` (`tests/pr_submit/test_conflict_sync_protocol.py:724-746`) takes the first word of each fenced line and requires it to be in `{git, gh, uv, make, jq}` (line 40). A fence line starting `ls-remote` would turn that Task 4 acceptance test red. The fence line must read `git ls-remote origin ...`, and the plan should say so. In `SKILL.md` (prose) and in the SKILL bullet's required substring the form with `git` still contains the quoted text.\n\n**F3 (major, not blocking, missing-requirement).** Tier 1's finding 1 holds. No task cites `REQ-1153001` or `REQ-1153002` (`source.md:26-27`), so per-criterion delivery cannot be shown.\n\n**F4 (major, not blocking, missing-requirement).** Tier 1's finding 2 holds. `source.md:33` requires \"No new lint or type errors introduced\". No task or acceptance line in the plan runs a lint or type check, and Tasks 1, 6 and 7 add new Python.\n\n**F5 (minor).** Task 6 (plan line 93) says the driver reads the state \"through the fake gh (pr view with the json state field)\". The fake `pr view` in `tests/pr_submit/test_set_draft_state.py:41-46` ignores `--json` and `-q` and always prints all of `view.json`. The driver must parse that JSON and take `[\"state\"]`. It cannot treat stdout as the bare state word.\n\n## Findings block\n\n```findings-v2\n{\"id\":\"F1\",\"severity\":\"MAJOR\",\"blocking\":true,\"category\":\"contradiction\",\"lens\":\"reflect-pre\",\"claim\":\"Source acceptance says the change is limited to the listed Files, but Task 2 edits test_conflicts_core.py and Task 4 edits test_conflict_sync_protocol.py, neither of which is listed.\",\"refs\":[],\"citations\":[{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md\",\"line_start\":32,\"line_end\":32,\"quote\":\"The change is limited to the files listed under Files\"},{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md\",\"line_start\":9,\"line_end\":22},{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md\",\"line_start\":41,\"line_end\":41},{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md\",\"line_start\":68,\"line_end\":68}]}\n{\"id\":\"F2\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"unpassable-check\",\"lens\":\"reflect-pre\",\"claim\":\"Task 4 quotes the fenced remote read without the git word; a fence line starting ls-remote fails test_allowed_tools_cover_every_program, which allows only git, gh, uv, make, jq as first words.\",\"refs\":[],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md\",\"line_start\":68,\"line_end\":68},{\"role\":\"plan\",\"path\":\"tests/pr_submit/test_conflict_sync_protocol.py\",\"line_start\":724,\"line_end\":746},{\"role\":\"plan\",\"path\":\"tests/pr_submit/test_conflict_sync_protocol.py\",\"line_start\":40,\"line_end\":40,\"quote\":\"ALLOWED_PROGRAMS = frozenset({\\\"git\\\", \\\"gh\\\", \\\"uv\\\", \\\"make\\\", \\\"jq\\\"})\"}]}\n{\"id\":\"F3\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"missing-requirement\",\"lens\":\"reflect-pre\",\"claim\":\"No task cites REQ-1153001 or REQ-1153002, so per-criterion delivery cannot be traced.\",\"refs\":[\"REQ-1153001\",\"REQ-1153002\"],\"citations\":[{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md\",\"line_start\":26,\"line_end\":27}]}\n{\"id\":\"F4\",\"severity\":\"MAJOR\",\"blocking\":false,\"category\":\"missing-requirement\",\"lens\":\"reflect-pre\",\"claim\":\"Source requires no new lint or type errors, but no task or acceptance line runs a lint or type check.\",\"refs\":[],\"citations\":[{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md\",\"line_start\":33,\"line_end\":33,\"quote\":\"No new lint or type errors introduced\"}]}\n{\"id\":\"F5\",\"severity\":\"MINOR\",\"blocking\":false,\"category\":\"other\",\"lens\":\"reflect-pre\",\"claim\":\"Task 6 says the driver reads state through the fake gh with the json state field, but the fake pr view ignores --json and -q and prints the whole view.json, so the driver must parse JSON.\",\"refs\":[],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md\",\"line_start\":93,\"line_end\":93},{\"role\":\"plan\",\"path\":\"tests/pr_submit/test_set_draft_state.py\",\"line_start\":41,\"line_end\":46}]}\n```\n\nreviewer_model_self_report: claude-gw-tier1b (Claude, run as the analyzer reviewer for reflect-pre).\n"
calibrated_confidence: 0.75
calibration:
  per_finding:
    F1: 0.8
    F2: 0.75
    F3: 0.85
    F4: 0.8
    F5: 0.7
  calibrator_class: opus
