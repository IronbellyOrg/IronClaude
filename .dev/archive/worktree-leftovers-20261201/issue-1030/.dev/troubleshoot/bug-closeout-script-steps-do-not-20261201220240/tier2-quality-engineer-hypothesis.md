# Hypothesis: settle.sh has no merged gate in any of its five steps, and the test harness can already express the open and closed-unmerged PR states the gate needs

**Agent**: quality-engineer (Tier 2 lens: edge cases and tests; troubleshoot-analyst worker)
**Tier**: 2
**Timestamp**: 2026-12-01T22:13:00Z
**Cause class**: Logic regression (missing guard); the guard was never there.
**Claim class**: `mixed` (missing guard is static; printed result and writes on an open PR are runtime behaviour)
**Evidence class**: `source_static` (nothing executed)
**Verdict direction**: `AFFIRM` (agrees with Tier 1 on the cause), with three corrections to Tier 1's fix placement
**Consistency with docs**: conflicts (Tier 1 cites D3 and `SKILL.md:62-63`; not re-read here)
runs-in=not required (execution-locus SAME-ENV: yes, per Tier 1)

## Claim

Tier 1's root cause stands: `settle.sh` reads `mergedAt` at `:763` (`load_pr`) and `:956` (`cmd_evidence`) but never tests it; `cmd_entry` (`:1084-1137`) and `cmd_task` (`:1158-1253`) never read the target PR. The existing test harness can already express every state the regression needs, except `mergedAt` as an empty string. The existing suite also pins several behaviours that a naive gate placement would break.

## Evidence

- Fixture knob: `tests/skills/test_closeout_protocol.py:665-684`, `Scratch.add_pr(number, *, state="MERGED", ..., merged_at="2026-11-19T12:00:00Z")` stores `"mergedAt": merged_at if state == "MERGED" else None`, so `state="OPEN"` and `"CLOSED"` give `mergedAt` null. `make_world` (`:1103-1127`) calls `s.add_pr(PR_N, merge=..., ...)` with no `state`, so the target PR is always MERGED; its `state=` argument (`:1110`, written at `:1126`) is the ISSUE state, and the `[CLOSED, OPEN]` parametrisations at `:3914` and `:4112` vary the issue, not the PR. To get an open or closed-unmerged PR call `make_world(...)` then `s.add_pr(PR_N, state="OPEN"|"CLOSED", files=[...], closing=[(REPO_SLUG, ISSUE_N)])` (`:708` overwrites `state["prs"]["34"]`), or mutate with `load_state`/`save_state` (`:539-544`).
- Fake gh `pr view` (`:186-197`): an unknown PR number returns a GraphQL "Could not resolve" failure (`:190-193`); otherwise `pick(pr, PR_FIELDS)`; `pick` (`:108-116`) returns `{name: obj.get(name)}`, so `mergedAt` is always present, as JSON `null` for OPEN or CLOSED. The fake cannot return an absent key (an absent key reads as null in jq anyway); an empty string needs a direct state edit (`state["prs"]["34"]["mergedAt"] = ""`). Any `--json` name outside `PR_FIELDS` (`:81-85`) makes the fake fail with "Unknown JSON field" (`:195-196`): `isDraft` is not in that set, so a fix requesting it makes every step unreadable; `state` and `mergedAt` are. The fake also fails any `pr`/`issue` call without `--repo` (`:184-185`).
- Unreadable PR: the `rules` hook (`:173-182`) as at `:989-1001`: `{"match": "pr view 34", "exit": 1}` or `{"match": "pr view 34", "exit": 0, "stdout": "this is not json\n"}`; an absent PR number also fails.
- `WRITE_VERBS` (`:1072-1077`) is only `issue comment/close/edit/reopen`, so `writes()` (`:1209-1210`) sees no `pr`, `api`, orca or `superclaude` write. A "no write happened" proof also needs `update_calls(s) == []` (`:2914`), `s.orca_calls_list() == []`, `s.sc_log.read_text() == ""` (`:3141`), `comments_of(s)` unchanged (`:1213`), the issue still open (`s.load_state()["issues"]["12"]["state"] == "OPEN"`), no `sc-closeout-*` dir under `s.tmp`, and `{tuple(c[:2]) for c in s.gh_calls()} <= {("pr", "view")}`.
- Source-scan facts: `:1259-1262` requires `--repo` on every `gh (issue|pr) ...` fragment except `gh issue comment`; `:3736-3750` and `:1235-1249` list forbidden words; `:4129-4136` pins exactly one line containing `PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json ` and forbids the substrings `gh `, `orca` and `git ` inside the `cmd_audit` body; `:4106-4109` pins the set of `why=` tokens printed by `issue_out` in `cmd_audit`/`load_pr`/`find_issue`/`read_issue` to `AUDIT_WHY_TOKENS` (`:4026-4034`); `:2548-2608` pins evidence's first five gh calls: `issue view`, `pr view`, `api` timeline, two `pr list` calls.
- `ev_fail` (`settle.sh:906-913`) already does `rm -rf "$EV_DIR"` and prints `EVIDENCE fail why=gh_failed`; the evidence directory is created at `:947`, before the `tpr` read at `:956`.
- behaviour-definition: row 1, as Tier 1 cites it.

## Proposed Fix

Keep Tier 1's `not_merged` token and gate, with three placement corrections because existing tests pin the alternatives:
1. Evidence: gate on the `tpr` already read at `settle.sh:956-958`, after the `jq -e` object check and before the timeline read; `rm -rf "$EV_DIR"` as `ev_fail` does, print `EVIDENCE escalated why=not_merged`, exit 1. An extra read before `mktemp` inserts a call ahead of `:2607 calls[:5] == EXPECTED_EVIDENCE_CALLS` and breaks it. The issue read at `:953` still runs first and is read-only, so the evidence assertion is "no write, no evidence dir", not "one gh call".
2. Entry: add `--pr N` as an optional flag at parse time; require it with `setfail usage` only after the `--match differs` check (`:1103`). `:2905` and `:3134` run `entry --key k --match differs` with no `--pr` and expect `merge_differs` (exit 1), not a usage failure (exit 2). The gate runs before the `--issue-open` early return (`:1107-1110`).
3. Task: place the gate after `resolve_repo` and after the `not_reached` branch (`:1194-1197`), before `make_work` and the orca checks. `:3013-3019` runs `task` with no PR in the world and expects `not_reached` with zero orca calls; a gate before `:1194` flips it to `task_lookup_failed`. `--dispatch` skips the `not_reached` branch, so it reaches the gate and is parametrised separately.
4. Audit: keep the gate function outside `cmd_audit`; the `cmd_audit` body may only contain `require_merged "$PRJ"`, with no comment mentioning `gh `, `orca` or `git `; no second `PRJ=$(gh pr view ...` line.

Regression matrix (new section in `tests/skills/test_closeout_protocol.py`):
- Open and closed-unmerged: steps `issue, audit, evidence, entry, task, task_dispatch, entry_issue_open` x `OPEN, CLOSED`. Setup: `make_world(s)`, then `s.add_pr(PR_N, state=pr_state, files=["a.py","b.py"], closing=[(REPO_SLUG, ISSUE_N)])`, `s.install_orca(tasks=[dict(TASK_ROW)], workers=[dict(WORKER_ROW)])`, `s.install_superclaude()`, `s.clear_calls()`. For issue and audit also run once with a done verdict and `--dir` built on the merged world before flipping the PR (the `:1650-1653` pattern), and once with no verdict to prove the gate precedes `no_verdict`. Assert code 1, `<STEP> escalated`, `why == "not_merged"`, the no-write checks above, no `sc-closeout-*` under `s.tmp`, and `check` accepts the line once `not_merged` is in `refs/settle.md`.
- Unreadable PR (rule exit 1, rule non-JSON stdout, PR absent): each step keeps its own lookup token (issue and audit `issue_lookup_failed`; evidence `EVIDENCE fail why=gh_failed`; task `task_lookup_failed`; entry `entry_command_failed`), never `not_merged`, no write.
- Differs precedence: PR OPEN plus `--match differs` on every step gives `merge_differs`, `gh_calls() == []`, `orca_calls_list() == []` (the `:1648-1658`, `:3124-3141`, `:4001-4006` pattern); add `entry --issue-open --match differs` (`:2905`).
- Merged happy path: existing tests with `--pr 34` added to entry and a PR in the world for task; `entry --issue-open --pr 34` on a merged PR still prints `already_final how=issue_open` with `gh_calls() == [["pr","view","34","--repo",REPO_SLUG,"--json","mergedAt"]]`; merged-case evidence call order unchanged (`:2607`).
- `mergedAt` shapes: a merged-state PR whose `mergedAt` is `""` is refused with `not_merged`; a merged PR with populated `mergedAt` passes; a draft PR is the OPEN case (the fake has no `isDraft`; real draft PRs have `mergedAt` null).

## Confidence

Self-reported: 0.7.
- Evidence grounding: 1.0. Every line cited was read in this session.
- Runtime check: 0.5. Nothing was executed.
- Symptom coverage: 1.0.
- Reproducibility fit: 0.5.
- Fix directness: 0.75.
- Domain coherence: 1.0.

## Risks

- Entry and task tests with no world need a PR added. Entry calls at `:2886` (5 params), `:2894`, `:2901`, `:2905`, `:3099`, `:3118`, `:3134`, `:3173`, `:3628`, `:3784`; task calls at `:2919`, `:2925`, `:2938`, `:2967`, `:2976`, `:2978`, `:3006`, `:3016`, `:3030`, `:3037`, `:3047`, `:3059`, `:3069`, `:3079`, `:3100`, `:3135`, `:3174`, `:3629`, `:3719`, `:3785`. Many have no `make_world`, so they need `s.add_pr(34)` or fail with a lookup token.
- `SKILL.md:66` and the plugin copy must follow the entry call shape (`--pr`); the parity test (`tests/commands/test_closeout_command.py:135-152`) compares every file of the skill tree; src and plugin already differ per Tier 1 (not re-verified here).
- `AUDIT_WHY_TOKENS` and the four-file token test (`:4026`, `:4058`) need `not_merged` if the token is printed from `load_pr`, `cmd_audit`, `find_issue` or `read_issue`.
- New messages and comments must contain no em or en dash, `/home/`, `src/superclaude`, `gh pr merge` or `--method` (`:1250-1252`, `:1235-1249`, `:3736-3750`).

## If I'm wrong, it's probably because...

The gate belongs in the skill's calling contract (`SKILL.md:62`), not in the script, so `branch-landed.sh` stays the only merge decision.

## Falsification standard

Run `uv run pytest tests/skills/test_closeout_protocol.py -k "not_merged"` after adding the matrix. These results refute the placements above: an OPEN-PR evidence run passes `:2607`; the `:3013` not_reached test fails with a gate placed after `:1197`; `:4129` fails with the gate in a separate function. A recorded `settle.sh task 34 --dispatch ctx_1` against an OPEN PR that does not reach `task-update` would refute the claim that task needs a gate.

## Evidence classification

- **Claim class**: `mixed`.
- **Evidence class**: `source_static`.
- **Runtime check performed?**: no. This worker cannot execute; the parent can run the matrix.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- Gate inside `load_pr` only: rejected; evidence reads its own copy and entry and task never call `load_pr`.
- A new `gh pr view` before `mktemp` in evidence (Tier 1): rejected; breaks `:2607` and `EXPECTED_EVIDENCE_CALLS` at `:2548`.
- `entry --pr` required at parse time: rejected; breaks `:2905` and `:3134`, which rely on `merge_differs` winning without `--pr`.

## Grounding gaps

- No test was executed; whether existing tests pass today is not observed.
- `settle.sh` `:1-250`, `find_issue`, `read_issue`, the plugin copy and `refs/settle.md` were not read by this worker; `tests/skills/test_closeout_protocol.py` `:2630-2870` and `:3189-3600` were not read.
- "Real gh gives `mergedAt` null for draft, open and closed PRs" is an external-primitive claim bound by behaviour-definition row 1.
