model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Met (review-2.md:7). The one-seat test compares the called seat with a written-in model name (attempt-2.diff:1138), which review-2.md:16 blocks. | Expect the seat the resolver gives for slot `quick`. Keep the call and reservation counts (attempt-2.diff:1137). |
| T8.AC2 | Met (review-2.md:8). The test names no model (attempt-2.diff:1202-1211). | None. Restore as it was. |
| T8.AC3 | Met (review-2.md:9). The ready-run test expects a written-in seat name in the `panel` block (attempt-2.diff:1189). | Expect the resolved `quick` seat there. |
| T8.AC4 | Met (review-2.md:10). The write-set test and the brief test name no model (attempt-2.diff:1271-1296). | None. Restore `decider.md` as it was (attempt-2.diff:976-983). |
| T8.AC5 | Met (review-2.md:11). The review missed one more dependency on the tier file: attempt-2.diff:1309 requires the `direct-t3` smoke call to equal the `quick-t3` one. The direct seat is fixed (src/superclaude/cli/review/decide/pipeline/resolve.py:38), but the quick seat comes from the tier file (src/superclaude/cli/review/data/review-tiers.default.json:9). A new first Tier 3 model would break the test with correct code. | Replace that equality with step 5: each route's smoke call must equal the call a panel run makes for that same seat. Read the direct seat from `rs.DIRECT_SEATS` at attempt-2.diff:1313 and 1316. Its literal name stays pinned in tests/review/decide/test_preflight.py:424. |
| T8.AC6 | Met (review-2.md:12). The test of the rows' tokens, time and served model writes in the picker id and model (attempt-2.diff:1437-1438 and 1446). | Read the model from the resolved seat and the picker id from that seat's agent file. |
| T8.AC7 | Met (review-2.md:13). The disagreement test uses a written-in peer seat (attempt-2.diff:1128, used at 1331) and a written-in anchor seat (attempt-2.diff:1336). | Delete `DUO_PEER`. Use the resolved `peer1` and `quick` seats. |
| T8.AC8 | Met (review-2.md:14). The test names no model (attempt-2.diff:1371-1385). | None. Restore as it was. |
| T8.AC9 | Met (review-2.md:15). The test names no model (attempt-2.diff:1388-1397). | None. Restore as it was. |

differs-by: every seat, model and picker id the tests expect is read at test time from the resolver, `rs.DIRECT_SEATS` or the seat's agent file, so no test holds a model name or assumes that the direct seat and the quick panel's seat are the same model.

steps:
1. Restore only these three files with `git show 48ba17fa885d315d473da712ef54e2853ace6f5e:<path>`:
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/quick.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_quick_pipeline.py`

   First check with `git ls-tree` that their blob ids start with `14678f666`, `8e813c121` and `d56c8920d` (attempt-2.diff:180, 972 and 999). I could not read git objects, so this is unconfirmed. Leave `quick.py` and `decider.md` unchanged after that. Do not touch the release-test catalogue or `docs/testing/release/G03-review-reflect.md`, which belong to Task 4.
2. In the test file, import `preflight as pf` and `resolve as rs` from `superclaude.cli.review.decide.pipeline`, beside `quick`. Delete `DUO_PEER` and put these helpers in its place:
   ```python
   def panel_model(path: Path, slot: str = "quick") -> str:
       """The model the tier file gives a slot of the request's panel today."""
       request = json.loads(path.read_text())
       resolution, _ = rs.resolve_panel(request["config"], run_id=request["run_id"])
       return {r["slot_id"]: r["model"] for r in resolution["reviewers"]}[slot]


   def panel_seat(path: Path, slot: str = "quick") -> str:
       return rs.seat_agent(panel_model(path, slot))
   ```
   Call them only inside tests that use the `repo` fixture, so they look in the same folders as the command.
3. Replace the panel literals:
   - One-seat test: `== {panel_seat(path)}`.
   - Ready-run test: `["seat_agent"] == panel_seat(path)`.
   - Disagreement test: `answer(calls, {panel_seat(path, "peer1"): "o2"})` and `entry["agent"] == panel_seat(path)`.
4. In the tokens, time and served-model test, set `model = panel_model(path)` and `picker = pf.picker_of(AGENTS / f"{panel_seat(path)}.md")`. Write the log lines as `REQUEST alias={picker} -> real={model}` and `RESPONSE backend served model={model}`, and expect `"served_model": model`. Keep the `gateway` and `served` checks.
5. In the direct-route test, set `seat = rs.DIRECT_SEATS["direct-t3"]` and use it for the called agent and the brief's first line. Replace the `smoke` dictionary, its loop and the equality with:
   ```python
   for config in ("quick-t3", "direct-t3"):
       path = make_request(repo, config=config, output_dir=str(repo / config))
       out = cli("preflight", "--request", str(path))
       assert out.exit_code == 0, out.output
       (call,) = json.loads(out.stdout.splitlines()[-1])["smoke"]
       agent = seat if config == "direct-t3" else panel_seat(path)
       assert call["agent"] == agent
       assert rs.seat_agent(call["requested_model"]) == agent
       # the call a panel run makes for this seat, which passes the model by name
       assert [call] == pf.smoke_plan(
           [(agent, call["requested_model"])], pf.default_agent_dirs()
       )
   ```
   Keep the rest of the test, including the check that no `panel-resolution.json` exists.
6. Run `grep -nEi 'glm|qwen|gpt-|muse|grok|opus|sonnet|haiku|claude-gw|decide-seat-[a-z]' tests/review/decide/test_quick_pipeline.py`. It must print nothing.
7. Run `make sync-dev`, `make verify-sync`, `make lint`, and `uv run pytest tests/review/decide/test_quick_pipeline.py tests/review/decide/test_subcommand_registry.py tests/review/decide/test_preflight.py -v`. Never stage `.claude/`.
8. Prove the blocker is gone. Copy `src/superclaude/cli/review/data/review-tiers.default.json` to a temporary folder outside the repository and swap the two `tier3` models in the copy. Run `SUPERCLAUDE_REVIEW_TIERS=<copy> uv run pytest tests/review/decide/test_quick_pipeline.py -v`. Every test must pass. The engine reads that variable (src/superclaude/cli/review/panel.py:409-413). Delete the copy and do not edit the real tier file.
9. Leave the minor finding at review-2.md:17 (the summary reason can name the wrong cause when one decision id ends another) as logged follow-up, so `quick.py` stays as reviewed. If the parent wants it fixed now, put `"; "` in front of both strings in the replacement at attempt-2.diff:904-906 and add a test with ids `d1` and `xd1`. I ran no tests: this advice comes from reading the files only.
