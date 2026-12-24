pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 1 vs 0 review findings cited
## Task 8: Build the quick pipeline and the decider brief
Acceptance criteria:
- T8.AC1: One call per decision (a five-decision request makes five calls on a one-seat panel), no batching; a duo or trio request makes one call per seat per decision plus at most one reconciliation per decision; a test counts the calls `--prepare` builds and reserves (F2).
- T8.AC2: A row with an unknown option id becomes `failed` with its cause and no invented pick; `pick_option_id` is `null` and `pick_text` is empty for it; the run state is PARTIAL exit 20.
- T8.AC3: `result.json` validates against the Task 1 contract rules, `pack_path` is non-null and the pack header is present; a request carrying `answer`, `owner_answer` or `human_answer` is refused at intake.
- T8.AC4: The write-set test passes for READY, PARTIAL and EMPTY runs; `refs/roles/decider.md` names the tools `Read`, `Grep`, `Glob` and no owner-authority wording.
- T8.AC5: A `direct-t3` request runs with no resolve and no panel file, makes the same smoke call and uses the same decider brief, and its briefs name its seat file directly (a test) (M01).
- T8.AC6: A test runs `quick-run --prepare` and `quick-run --finish` through `click.testing.CliRunner` with canned seat outputs (no dispatcher) and finds the `models.jsonl` rows and `result.json` they write (M03, F2).
- T8.AC7: A duo request with disagreeing canned picks exits 3 on the first `--finish` with `reconcile-needed.json` and no `result.json`; with canned reconciliation output the second `--finish --reconciled <folder>` writes `result.json`; a duo request with agreeing picks needs no second run; one test for each (M1).
- T8.AC8: A test runs intake and then `quick-run --prepare` on the real intake output (no hand-built `run-clock.json`), finds `first_call_reserved` written by `--prepare`, and finds `timings.panel_s` equal to its difference from `intake_start`; a `direct-t3` run gets its own measured value (M02, F1, M2).
- T8.AC9: A quick run with no `run-clock.json` writes `timings.panel_s` null with `timings.panel_s_reason` "no run clock", never 0 (a test, N1).
Steps:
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
differs-by: every seat, model and picker id the tests expect is read at test time from the resolver, `rs.DIRECT_SEATS` or the seat's agent file, so no test holds a model name or assumes that the direct seat and the quick panel's seat are the same model.
