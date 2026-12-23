model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | Why the earlier attempt did or did not miss it | Change |
|---|---|---|
| T8.AC1 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:7). Its one-seat test does write the GLM seat name in as the expected agent (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1138). | Expect the seat of the resolved `quick-t3` panel. The duo and trio count test stays as it is. |
| T8.AC2 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:8). The test names no model (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1202-1211). | None: restore as is. |
| T8.AC3 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:9). The ready-run test compares the panel's first seat with a fixed GLM name (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1189). | Compare it with the resolved `quick` seat. |
| T8.AC4 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:10). The write-set and brief tests name no model (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1271-1296). | None: restore as is, with `decider.md`. |
| T8.AC5 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:11). It has a hidden version dependency the finding does not name. The test requires the direct and quick smoke calls to be equal (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1309). The direct seat is fixed in code (/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/resolve.py:37-40), while the quick seat follows the tier file (/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/data/review-tiers.default.json:9). A tier change would break the test although the code is right. | Keep the exact equality, but compare both routes on the same seat (step 5). Read the direct seat name from `rs.DIRECT_SEATS`. |
| T8.AC6 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:12). The cost test on `models.jsonl` rows writes the picker id (the model name the Agent tool is given) and the model into the canned log and the expected row (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1437-1446). | Take the model from the resolved seat and the picker id from that seat's agent file. |
| T8.AC7 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:13). The second duo seat is a fixed Qwen name (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1128) and the reconciling seat a fixed GLM name (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1336). | Remove the constant. Use the resolved `peer1` and `quick` seats. |
| T8.AC8 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:14). The test names configurations only (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1371-1385). | None: restore as is. |
| T8.AC9 | Not missed (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/review-2.md:15). The test names no model (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T8/attempt-2.diff:1388-1397). | None: restore as is. |

differs-by: the tests read every expected seat, model and picker id at run time (from the resolved panel, the seat file or `rs.DIRECT_SEATS`) instead of writing any of them in, and a run with a reordered tier file proves it.

steps:
1. Restore three files from tree `48ba17fa885d315d473da712ef54e2853ace6f5e` with `git show <tree>:<path>`:
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/quick.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_quick_pipeline.py`

   Confirm with `git hash-object` that their hashes start with `14678f666`, `8e813c121` and `d56c8920d`, in that order (the hashes in attempt-2.diff). If one differs, take that file's content from attempt-2.diff. Do not touch the release-test catalogue or `G03-review-reflect.md`: they belong to the Task 4 fix.

2. Leave `quick.py` and `decider.md` unchanged. A search of the current `quick.py` found no model name, and the brief as shown in attempt-2.diff has none.

3. In the test file, change the import to `from superclaude.cli.review.decide.pipeline import preflight as pf, quick, resolve as rs` (let ruff order it). Move the run id string in `make_request` into a constant `RUN_ID`. Delete `DUO_PEER` and put these helpers in its place:
   ```python
   def panel_models(config: str) -> dict[str, str]:
       """Slot id to model, as the tier file resolves the panel today."""
       resolution, _ = rs.resolve_panel(config, run_id=RUN_ID)
       return {r["slot_id"]: r["model"] for r in resolution["reviewers"]}


   def panel_seats(config: str) -> dict[str, str]:
       return {slot: rs.seat_agent(m) for slot, m in panel_models(config).items()}
   ```
   Call them only inside tests that use the `repo` fixture, never at module level. At import time the real home and working folder could supply other panel or tier files.

4. Replace the panel-seat literals (line numbers are those of the restored test file):
   - Line 136: `== {panel_seats("quick-t3")["quick"]}`.
   - Line 187: `== panel_seats("quick-t3")["quick"]`.
   - Duo disagreement test: set `seats = panel_seats("quick-duo")`, answer with `{seats["peer1"]: "o2"}`, and at line 334 expect `seats["quick"]`.

5. In the direct-route test, add the `monkeypatch` argument and set `own = rs.DIRECT_SEATS["direct-t3"]`. Move the preflight call into a small helper `smoke_of(repo, config)` that keeps the exit-code check and the separate output folder per configuration. Replace the equality at line 309 with:
   ```python
   assert [s["agent"] for s in smoke_of(repo, "direct-t3")] == [own]
   with monkeypatch.context() as patch:  # one seat on both routes, whatever the tier file names
       patch.setitem(rs.DIRECT_SEATS, "direct-t3", panel_seats("quick-t3")["quick"])
       assert smoke_of(repo, "direct-t3") == smoke_of(repo, "quick-t3")
   ```
   Run the rest of the test after the `with` block, so it uses the real mapping. Use `own` at lines 311 and 314. The fixed direct names stay pinned by the existing test at `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_preflight.py:423-433`.

6. In the cost test, set `model = panel_models("quick-t3")["quick"]` and `picker = pf.picker_of(AGENTS / f"{rs.seat_agent(model)}.md")`. Write the log lines as `REQUEST alias={picker} -> real={model}` and `RESPONSE backend served model={model}`, and expect `"served_model": model`. Keep `"proof": "gateway"` and `"status": "served"`.

7. Search the test file, `quick.py` and `decider.md` with `grep -nEi 'glm|qwen|gpt|luna|terra|sonnet|opus|haiku|muse|grok|claude-gw'`. Expect no match in any of the three.

8. Prove the fix. Copy `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/data/review-tiers.default.json` to a temporary folder outside the checkout and reverse the two `tier3` models in the copy. Run `SUPERCLAUDE_REVIEW_TIERS=<copy> uv run pytest tests/review/decide/test_quick_pipeline.py -v`. Every test must pass. The old literals and the old smoke equality would fail here. Do not edit the packaged tier file.

9. Run `make sync-dev`, `make verify-sync` and `make lint`. Then run `uv run pytest tests/review/decide tests/skills/test_model_alias_policy.py -v` without the override. Do not stage anything under `.claude/`.

Skipped: the minor finding F2.5 (the summary reason can name the wrong cause when one decision id ends another). It does not block and is already logged in the retry notes, so `quick.py` stays as reviewed.
Not checked: I could not run git or the tests, so the tree's contents and the step 8 result are unconfirmed.
