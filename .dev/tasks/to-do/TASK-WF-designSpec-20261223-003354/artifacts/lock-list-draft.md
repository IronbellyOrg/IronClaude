# Drafts for after Stage 0 (no code changed yet)

Coordinator rulings q-e1ebab and its additions, 2026-12-23. Apply the lock list after the Stage 0 probes pass and before the final lock. Leave the first (preliminary) lock as it is.

## 1. Lock list

Source of the list: the module-level and in-function imports of `eval/score.py`, `eval/judge.py`, `decide/eval/evidence.py`, `handoff_cmd.py`, `assemble.py`, `accept.py` and `engine.py`, plus `report.py` and `stats.py`. Paths are under `src/superclaude/`.

### Already locked

`cli/review/handoff/eval/score.py`, `cli/review/handoff/contract.py`, `cli/review/handoff/safety.py`, `cli/audit/credential_scanner.py` (and the briefs, data files and study files).

### Add to the lock (21)

| File | Why |
|---|---|
| `cli/review/handoff/eval/judge.py` | turns judge replies into votes; builds the judge's prompt |
| `cli/review/handoff/eval/report.py` | holds the 0.85 recall, 20% INVALID and 0.8 time limits |
| `cli/review/decide/eval/evidence.py` | validity rules; the scorer imports it (moves from recorded only to locked) |
| `cli/review/decide/eval/stats.py` | the intervals and sign test in the report |
| `skills/ccsession-tag/models.py` | loaded by path inside `evidence.py`; decides which names are one model |
| `cli/review/handoff_cmd.py` | the steps that build what each model is given |
| `cli/review/handoff/assemble.py` | the writer's and reviser's input, including part of the rewrite instruction |
| `cli/review/handoff/accept.py` | accepts or refuses replies; writes the repair request |
| `cli/review/handoff/engine.py` | reviewer input, exclusions and rounds |
| `cli/review/handoff/intake.py` | cuts the log down before any model sees it |
| `cli/review/handoff/chunking.py` | what each reader is given |
| `cli/review/handoff/facts.py` | the facts block in the writer's input and the document |
| `cli/review/handoff/publish.py` | builds the final document that is scored |
| `cli/review/handoff/roles.py` | limits and seat choice |
| `cli/review/handoff/runstate.py` | the run record the later steps and Stage P read |
| `cli/review/handoff/policy.py` | decides whether an earlier run is reused |
| `cli/review/panel.py` | picks the reviewers |
| `cli/review/findings.py` | reads the reviser's fix list |
| `cli/review/findings_v2.py` | reads reviewer findings |
| `cli/review/ledger.py` | findings carried into the next round |
| `cli/review/manifest.py` | writes the review files |

### Recorded by hash only (launchers)

`eval/runner.py`, `eval/probes.py`, `eval/stagep.py`, `decide/eval/proxy.py`, `decide/eval/calls.py`, `decide/eval/runner_env.py` (as now); add `eval/cli.py` (chooses the judge pair and runs the stages), `cli/pipeline/process.py` (starts each model call) and `skills/ccsession-tag/local-gateway-alias-proxy.py` (the proxy itself).

Two launchers hold thresholds: `stagep.py` (the 0.05 Stage P drop) and `probes.py` (2 of 3 needles, 38 of 40 judge probes). They stay unlocked, as ruled; the values are written in the locked analysis plan.

### Left out

| File | Why |
|---|---|
| `cli/review/verify_cmd.py` | the handoff code reads only its format tag |
| `cli/review/cluster_cmd.py`, `card_convert.py` | reached only through `verify_cmd.py` |
| `eval/cases.py`, `eval/combos.py` | what they build (case files, `arms.json`) is locked |
| `eval/freeze.py` | the lock check itself |
| `decide/eval/calls.py` | the validity check reads only its list of role names (stays recorded) |
| package `__init__.py` files | no logic that reaches a score or a prompt |
| `skills/sc-handoff-protocol/SKILL.md`, `commands/handoff.md`, the 8 `agents/handoff-*.md` | not modules; Stage P runs them; MR 7.6 does not list them |

## 2. The first lock still passes

`verify_study` compares a record with today's list, so a longer list would fail the first lock. Change in `eval/freeze.py`, for the preliminary record only:

```python
    items = _items(study, private, _study_key(private, create=False), package)
    if kind == "preliminary":  # made before the list grew: its own file names only
        items = {
            n: v for n, v in items.items() if n in record["items"] or n not in FROZEN_FILES
        }
```

The final and post-study checks stay strict.

## 3. Tests (in `tests/review/test_review_handoff_eval_freeze.py`)

- Add the 21 names to the existing edit-then-verify parameter list: each edit after a final lock must fail `verify` and name the file.
- New: make a preliminary lock with the short list, lengthen `FROZEN_FILES`, and `verify --kind preliminary` still passes; editing one of the original files still fails it.

## 4. Unencrypted connection: no switch

Draft dropped on 2026-12-23. The owner, chat, 2026-12-23 14:46Z (relayed by the coordinator): 'yes our tests can always run on our unencrypted servers. everything is local and on-prem and behind tail scale. never need to ask about this ever again.' Pull request 1698 changes the one shared check (`_upstream_is_safe` in `runner_env.py`). The coordinator brings integration with it into this checkout before the final lock, then runs the Stage 0 probe.
