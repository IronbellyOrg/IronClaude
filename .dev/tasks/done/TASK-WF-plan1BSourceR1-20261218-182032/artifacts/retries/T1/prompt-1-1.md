812f29194e5127312ff102b1b631bd9f82ee6441
Review one task for spec compliance.

Task brief: ## Task 1: Add `--n` and a `relaxed` list to `eval select`

Change `select_main` and the `draw` call in `src/superclaude/cli/review/decide/eval/harvest.py` and add tests to `tests/review/decide/eval/test_harvest.py`. `select_main` accepts an optional `--n <k>`. Without it the behaviour is unchanged: `draw(rows, seed)` with `N = 30`, the quotas of FR-A-024 and the FR-A-026 stop line. With `--n k` (an integer from 1 up to the number of pool rows; anything else exits 2) it takes the first k candidates of the same seeded walk whatever the caps say, writes `selection.json` with `n` equal to k, the k ids in walk order in `chosen`, an empty `tail`, `beyond_drawn` 0 when k equals the pool size, and a new `relaxed` field: the sorted ids of every FR-A-024 quota the taken set breaks (the caps per source file or session, per ISO week, per domain and per issue number, the binary maximum, and the multi-option and override floors; the weekly cap is `Q-WEEK-MAX`). Each quota is judged as `draw` judges it: a floor is the smaller of its nominal value and the pool's own count of that kind (the override floor is `min(6, pool override count)`, so a pool with 2 override rows meets it), and a cap is broken only when the taken set exceeds it. The FR-A-026 stop line is not printed with `--n`; the command prints one line with the chosen count and the relaxed ids. The output is deterministic: the same pool bytes and the same k give a byte-identical `selection.json`. `cases.select_main` keeps forwarding to `harvest.select_main`.

Acceptance criteria:
- A test on a synthetic pool of 16 rows with 10 in one ISO week and `--n 16` gives 16 chosen ids and a `relaxed` list that equals `["Q-WEEK-MAX"]`; a second test pool with exactly 2 override rows shows the override floor not listed; two runs give byte-identical `selection.json`; `--n 0` and `--n 17` on that pool exit 2.
- Without `--n` the existing tests of `tests/review/decide/eval/test_harvest.py` pass unchanged, including the pool of 40 with 12 non-binary cases that gives a 24-case draw and the `DECISION NEEDED:` stop line, and the test that `cases.select_main` reaches `harvest.select_main`.
- `uv run pytest tests/review/decide/eval/test_harvest.py -v` passes and `harvest.py` still imports no LIVE module and no `subprocess`.

AC ids (in the order of the Acceptance criteria list): T1.AC1, T1.AC2, T1.AC3
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 812f29194e5127312ff102b1b631bd9f82ee6441
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/harvest.py b/src/superclaude/cli/review/decide/eval/harvest.py
index 49e39b768..2682387f1 100644
--- a/src/superclaude/cli/review/decide/eval/harvest.py
+++ b/src/superclaude/cli/review/decide/eval/harvest.py
@@ -869,6 +869,64 @@ def draw(rows: list[dict[str, Any]], seed: int, n: int = N) -> dict[str, Any]:
     }
 
 
+def relaxed_quotas(taken: list[dict[str, Any]], rows: list[dict[str, Any]]) -> list[str]:
+    """Sorted ids of every FR-A-024 quota the `taken` set breaks, judged as `draw` judges it.
+
+    A cap is broken only when the set exceeds it; a floor is the smaller of its nominal
+    value and the pool's own count of that kind (`rows` is the whole pool).
+    """
+    broke: set[str] = set()
+    caps = (
+        ("Q-SESSION-MAX", CAP_SESSION, lambda r: r["session"]),
+        ("Q-WEEK-MAX", CAP_WEEK, lambda r: r["strata"]["week"]),
+        ("Q-DOMAIN-MAX", CAP_DOMAIN, lambda r: r["strata"]["domain"]),
+        ("Q-ISSUE-MAX", CAP_ISSUE, lambda r: r["issue"]),
+    )
+    for rule, cap, key in caps:
+        counted = Counter(key(r) for r in taken if key(r) is not None)
+        if any(c > cap for c in counted.values()):
+            broke.add(rule)
+    if sum(1 for r in taken if r["strata"]["binary"]) > CAP_BINARY:
+        broke.add("Q-BINARY-MAX")
+    if sum(_flags(r)[0] for r in taken) < min(FLOOR_MULTI, sum(_flags(r)[0] for r in rows)):
+        broke.add("Q-FLOOR-MULTI")
+    if sum(_flags(r)[1] for r in taken) < min(FLOOR_OVERRIDE, sum(_flags(r)[1] for r in rows)):
+        broke.add("Q-FLOOR-OVERRIDE")
+    return sorted(broke)
+
+
+def take_first(rows: list[dict[str, Any]], seed: int, k: int) -> dict[str, Any]:
+    """`select --n k`: the first k candidates of the seeded walk, whatever the quotas say."""
+    walk = shuffled(rows, seed)
+    taken = walk[:k]
+    got_multi = sum(_flags(r)[0] for r in taken)
+    got_override = sum(_flags(r)[1] for r in taken)
+    return {
+        "schema": SELECTION_SCHEMA,
+        "seed": seed,
+        "n": k,
+        "eligible": len(rows),
+        "chosen": [r["id"] for r in taken],
+        "walk_order": [r["id"] for r in walk],
+        "skipped": [],
+        "tail": [],
+        "beyond_drawn": len(rows) - k,
+        "relaxed": relaxed_quotas(taken, rows),
+        "floors": {
+            "multi": {
+                "nominal": FLOOR_MULTI,
+                "required": min(FLOOR_MULTI, sum(_flags(r)[0] for r in rows)),
+                "got": got_multi,
+            },
+            "override": {
+                "nominal": FLOOR_OVERRIDE,
+                "required": min(FLOOR_OVERRIDE, sum(_flags(r)[1] for r in rows)),
+                "got": got_override,
+            },
+        },
+    }
+
+
 def stop_line(drawn: int, eligible: int) -> str:
     """The one `DECISION NEEDED:` line of FR-A-026 (no quota relaxed, nothing padded)."""
     return (
@@ -947,8 +1005,10 @@ def harvest_main(args: list[str]) -> None:
 
 
 def select_main(args: list[str]) -> None:
-    """`select --pool <pool.jsonl> [--out <selection.json>]`: the seeded draw.
+    """`select --pool <pool.jsonl> [--out <selection.json>] [--n <k>]`: the seeded draw.
 
+    With `--n k` (1 up to the pool size) it takes the first k of the seeded walk, whatever
+    the quotas say, and lists the quotas that set breaks in `relaxed`; no stop line.
     Exit 0 (also when the draw is short: the `DECISION NEEDED:` line says so), 1 on a
     named error, 2 on usage.
     """
@@ -957,18 +1017,29 @@ def select_main(args: list[str]) -> None:
     )
     parser.add_argument("--pool", required=True)
     parser.add_argument("--out")
+    parser.add_argument("--n", type=int)
     ns = parser.parse_args(args)
     pool = Path(ns.pool)
     out = Path(ns.out) if ns.out else pool.with_name("selection.json")
     try:
         cases.assert_outside_git(out.parent)
         data = pool.read_bytes()
-        selection = draw(read_pool(data), seed_of(data))
+        rows = read_pool(data)
+        if ns.n is None:
+            selection = draw(rows, seed_of(data))
+        elif 1 <= ns.n <= len(rows):
+            selection = take_first(rows, seed_of(data), ns.n)
+        else:
+            print(f"--n must be from 1 to {len(rows)} (the pool size), got {ns.n}", file=sys.stderr)
+            sys.exit(2)
         selection["pool_sha256"] = hashlib.sha256(data).hexdigest()
         cases.write_json(out, selection)
     except (HarvestError, cases.CaseError, OSError) as exc:
         _fail(exc)
     drawn = len(selection["chosen"])
+    if ns.n is not None:
+        print(f"selection: {out}; chosen={drawn}; relaxed={json.dumps(selection['relaxed'])}")
+        sys.exit(0)
     print(f"selection: {out}; E={selection['eligible']}; drawn={drawn}; skipped={len(selection['skipped'])}")
     print(f"eligible decisions available beyond the drawn {N}: {selection['beyond_drawn']}")
     floors = selection["floors"]
diff --git a/tests/review/decide/eval/test_harvest.py b/tests/review/decide/eval/test_harvest.py
index e80486380..d7e5e7fc9 100644
--- a/tests/review/decide/eval/test_harvest.py
+++ b/tests/review/decide/eval/test_harvest.py
@@ -640,6 +640,69 @@ def test_select_is_reachable_through_cases_select_main(tmp_path, capsys):
     assert "DECISION NEEDED" not in capsys.readouterr().out
 
 
+# ---------------------------------------------------------------- select --n
+
+
+def pool16(*, override=0):
+    """16 rows: 10 in one ISO week, every other quota inside its cap; `override` override rows."""
+    return [
+        mk(i, override=i < override, week="2026-W20" if i < 10 else f"2026-W{30 + i}")
+        for i in range(16)
+    ]
+
+
+def run_select(tmp_path, rows, *extra, name="selection.json"):
+    pool = tmp_path / "pool.jsonl"
+    write_pool(pool, rows)
+    with pytest.raises(SystemExit) as stop:
+        harvest.select_main(["--pool", str(pool), "--out", str(tmp_path / name), *extra])
+    return stop.value.code
+
+
+def test_n_16_of_16_takes_all_and_relaxes_only_the_week_cap(tmp_path, capsys):
+    assert run_select(tmp_path, pool16(), "--n", "16") == 0
+    sel = json.loads((tmp_path / "selection.json").read_text(encoding="utf-8"))
+    out = capsys.readouterr().out
+    assert len(sel["chosen"]) == 16 and sorted(sel["chosen"]) == sorted(sel["walk_order"])
+    assert sel["chosen"] == sel["walk_order"]  # walk order
+    assert sel["n"] == 16 and sel["tail"] == [] and sel["beyond_drawn"] == 0
+    assert sel["relaxed"] == ["Q-WEEK-MAX"]
+    assert "chosen=16" in out and '["Q-WEEK-MAX"]' in out and "DECISION NEEDED" not in out
+
+
+def test_n_override_floor_is_the_pools_own_count(tmp_path):
+    assert run_select(tmp_path, pool16(override=2), "--n", "16") == 0
+    sel = json.loads((tmp_path / "selection.json").read_text(encoding="utf-8"))
+    assert sel["floors"]["override"] == {"nominal": 6, "required": 2, "got": 2}
+    assert "Q-FLOOR-OVERRIDE" not in sel["relaxed"] and sel["relaxed"] == ["Q-WEEK-MAX"]
+
+
+def test_n_two_runs_give_byte_identical_selection(tmp_path):
+    outs = []
+    for name in ("a.json", "b.json"):
+        assert run_select(tmp_path, pool16(override=2), "--n", "16", name=name) == 0
+        outs.append((tmp_path / name).read_bytes())
+    assert outs[0] == outs[1]
+
+
+@pytest.mark.parametrize("bad", ["0", "17", "-1", "x"])
+def test_n_out_of_range_exits_2_and_writes_nothing(tmp_path, bad):
+    assert run_select(tmp_path, pool16(), "--n", bad) == 2
+    assert not (tmp_path / "selection.json").exists()
+
+
+def test_n_smaller_than_the_pool_takes_a_walk_prefix_and_lists_every_broken_quota():
+    rows = [mk(i, binary=True, session="same", domain="tooling", issue=7, week="2026-W10") for i in range(14)]
+    sel = harvest.take_first(rows, 3, 13)
+    assert sel["chosen"] == sel["walk_order"][:13] and sel["beyond_drawn"] == 1
+    assert sel["relaxed"] == sorted(
+        ["Q-BINARY-MAX", "Q-DOMAIN-MAX", "Q-ISSUE-MAX", "Q-SESSION-MAX", "Q-WEEK-MAX"]
+    )  # no multi-option row in the pool, so that floor is 0 and not broken
+    # a floor is listed when the taken set falls short of min(nominal, pool count)
+    mixed = [mk(i, override=i < 8) for i in range(16)]
+    assert harvest.relaxed_quotas(mixed[8:], mixed) == ["Q-FLOOR-MULTI", "Q-FLOOR-OVERRIDE"]  # 8 taken < 10; 0 < 6
+
+
 # ---- real transcript text must never crash the option parser (regression) ----

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
