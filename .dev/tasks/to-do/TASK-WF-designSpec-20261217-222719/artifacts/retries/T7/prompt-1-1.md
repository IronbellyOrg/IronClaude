1f21be7c0541fbb1784f29150f39cf128d9fa869
Review one task for spec compliance.

Task brief: ## Task 7: Implement the statistics module with pinned values

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/stats.py` (standard library only) and `tests/review/decide/eval/test_stats.py`: `wilson(k, n)` with z = 1.959964 and the formula of requirements section 8.1 (null interval when n is 0); `sign_test(a, b)` exact two-sided, ties dropped, `p = min(1, 2 * sum_{i=0}^{min(a,b)} C(a+b, i) / 2^(a+b))`; `clopper_pearson(k, n)` exact 95 percent interval (null when n is 0); `bootstrap(cases, fn, seed, n=10000)` case-resampling percentile interval with a frozen seed and 2.5 and 97.5 percentile endpoints; a `min_split(total)` helper returning the smallest lopsided split with p below 0.05.

Acceptance criteria:
- The pinned tests pass first: `wilson(20, 30)` = (0.488, 0.808), `wilson(15, 30)` = (0.332, 0.668), `wilson(24, 30)` = (0.627, 0.905), `sign_test(6, 0)` = 0.03125, `sign_test(8, 1)` = 0.0391, `sign_test(7, 1)` = 0.0703, `sign_test(0, 0)` = 1.0, and the reference p values 5-0 0.0625, 8-0 0.0078, 9-1 0.0215, 10-2 0.039, 9-3 0.146.
- The bootstrap with the same seed gives byte-identical endpoints on two runs; a Clopper-Pearson check on one hand-computed value is included.
- `uv run pytest tests/review/decide/eval/test_stats.py -v` passes and the module imports only the standard library.

AC ids (in the order of the Acceptance criteria list): T7.AC1, T7.AC2, T7.AC3
Global constraints: - Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.
Start sha: 1f21be7c0541fbb1784f29150f39cf128d9fa869
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/stats.py b/src/superclaude/cli/review/decide/eval/stats.py
index b940eca0a..3da6970b6 100644
--- a/src/superclaude/cli/review/decide/eval/stats.py
+++ b/src/superclaude/cli/review/decide/eval/stats.py
@@ -1,4 +1,139 @@
-"""Statistics for the score formulas (CORE layer).
+"""Statistics for the score formulas (CORE layer, standard library only).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Formulas are those of requirements section 8.1. Every function is deterministic: the same
+inputs (and, for the bootstrap, the same seed) give the same bytes, so a frozen copy of this
+module reproduces a study's numbers.
 """
+
+from __future__ import annotations
+
+import math
+import random
+from collections.abc import Callable, Sequence
+from math import comb
+
+Z = 1.959964  # 97.5th percentile of the standard normal (two-sided 95 percent)
+ALPHA = 0.05
+
+
+def _check(k: int, n: int) -> None:
+    if not (0 <= k <= n):
+        raise ValueError(f"need 0 <= k <= n, got k={k}, n={n}")
+
+
+def wilson(k: int, n: int) -> tuple[float, float] | None:
+    """Wilson 95 percent interval for k of n; None (null) when n is 0.
+
+    p = k/n, d = 1 + z^2/n, centre = (p + z^2/(2n)) / d,
+    half = (z/d) * sqrt(p(1-p)/n + z^2/(4n^2)); interval = centre -/+ half, kept in [0, 1].
+    """
+    _check(k, n)
+    if n == 0:
+        return None
+    p = k / n
+    d = 1 + Z * Z / n
+    centre = (p + Z * Z / (2 * n)) / d
+    half = (Z / d) * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
+    return max(0.0, centre - half), min(1.0, centre + half)
+
+
+def sign_test(a: int, b: int) -> float:
+    """Exact two-sided sign test of a against b (ties already dropped).
+
+    p = min(1, 2 * sum_{i=0}^{min(a,b)} C(a+b, i) / 2^(a+b)); 1.0 when a + b is 0.
+    Integer arithmetic until the final division, so the result is exact to one float rounding.
+    """
+    if a < 0 or b < 0:
+        raise ValueError("counts must be non-negative")
+    total = a + b
+    tail = sum(comb(total, i) for i in range(min(a, b) + 1))
+    return min(1.0, 2 * tail / 2**total)
+
+
+def min_split(total: int) -> tuple[int, int] | None:
+    """Least lopsided split (a, b) of `total`, a >= b, whose sign-test p is below 0.05.
+
+    Returns None when even (total, 0) cannot reach p < 0.05 (total below 6).
+    """
+    if total < 0:
+        raise ValueError("total must be non-negative")
+    for b in range(total // 2, -1, -1):  # from the most even split toward the most lopsided
+        if sign_test(total - b, b) < ALPHA:
+            return total - b, b
+    return None
+
+
+def _log_pmf(i: int, n: int, p: float) -> float:
+    return (
+        math.lgamma(n + 1)
+        - math.lgamma(i + 1)
+        - math.lgamma(n - i + 1)
+        + i * math.log(p)
+        + (n - i) * math.log1p(-p)
+    )
+
+
+def _tail(lo: int, hi: int, n: int, p: float) -> float:
+    """P(lo <= X <= hi) for X ~ Binomial(n, p), 0 < p < 1."""
+    return math.fsum(math.exp(_log_pmf(i, n, p)) for i in range(lo, hi + 1))
+
+
+def clopper_pearson(k: int, n: int) -> tuple[float, float] | None:
+    """Exact (Clopper-Pearson) 95 percent interval for k of n; None (null) when n is 0.
+
+    Method: the interval is the pair of beta quantiles, found here without a beta function
+    by bisection (200 halvings of [0, 1], then the midpoint) on the binomial tail sums.
+    The lower bound is the p where P(X >= k | p) = 0.025 (0 when k = 0); the upper bound is
+    the p where P(X <= k | p) = 0.025 (1 when k = n). The first tail rises with p and the
+    second falls, so each bisection is monotone. Closed forms for the edges: k = 0 gives
+    upper 1 - 0.025^(1/n); k = n gives lower 0.025^(1/n).
+    """
+    _check(k, n)
+    if n == 0:
+        return None
+    half = ALPHA / 2
+
+    def solve(rising: bool, lo_i: int, hi_i: int) -> float:
+        a, b = 0.0, 1.0
+        for _ in range(200):
+            mid = (a + b) / 2
+            if mid <= a or mid >= b:
+                break
+            t = _tail(lo_i, hi_i, n, mid)
+            if (t < half) == rising:
+                a = mid
+            else:
+                b = mid
+        return (a + b) / 2
+
+    lower = 0.0 if k == 0 else solve(True, k, n)
+    upper = 1.0 if k == n else solve(False, 0, k)
+    return lower, upper
+
+
+def _rank_index(n: int, per_mille: int) -> int:
+    """Nearest-rank index: ceil(per_mille/1000 * n) - 1, in integers (no float rounding)."""
+    return (per_mille * n + 999) // 1000 - 1
+
+
+def bootstrap(
+    cases: Sequence,
+    fn: Callable[[list], float],
+    seed: int,
+    n: int = 10000,
+) -> tuple[float, float] | None:
+    """Case-resampling percentile interval of fn(cases); None (null) when cases is empty.
+
+    Draws n resamples of len(cases) cases with replacement from random.Random(seed). Each
+    index is int(rng.random() * len(cases)): Mersenne Twister random() is the same stream on
+    every Python version, unlike randrange, choices or shuffle, whose draw rules have changed
+    between versions. The n values fn(resample) are sorted; the endpoints use the nearest-rank
+    rule: low = sorted[ceil(0.025 n) - 1], high = sorted[ceil(0.975 n) - 1] (for n = 10000,
+    indexes 249 and 9749). Same cases, fn, seed and n give byte-identical endpoints.
+    """
+    m = len(cases)
+    if m == 0:
+        return None
+    rng = random.Random(seed)
+    values = sorted(fn([cases[int(rng.random() * m)] for _ in range(m)]) for _ in range(n))
+    return values[_rank_index(n, 25)], values[_rank_index(n, 975)]
diff --git a/tests/review/decide/eval/test_stats.py b/tests/review/decide/eval/test_stats.py
new file mode 100644
index 000000000..115113763
--- /dev/null
+++ b/tests/review/decide/eval/test_stats.py
@@ -0,0 +1,177 @@
+"""Tests for the statistics module (Task 7). Pinned values come from requirements section 8.1;
+all data here is invented."""
+
+from __future__ import annotations
+
+import ast
+import json
+import math
+import sys
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.decide.eval import stats
+
+
+def r3(pair):
+    return tuple(round(v, 3) for v in pair)
+
+
+# ---------------------------------------------------------------- pinned values (first)
+
+
+def test_wilson_pinned_values():
+    assert r3(stats.wilson(20, 30)) == (0.488, 0.808)
+    assert r3(stats.wilson(15, 30)) == (0.332, 0.668)
+    assert r3(stats.wilson(24, 30)) == (0.627, 0.905)
+
+
+def test_sign_test_pinned_values():
+    assert stats.sign_test(6, 0) == 0.03125
+    assert round(stats.sign_test(8, 1), 4) == 0.0391
+    assert round(stats.sign_test(7, 1), 4) == 0.0703
+    assert stats.sign_test(0, 0) == 1.0
+
+
+@pytest.mark.parametrize(
+    ("a", "b", "p", "places"),
+    [(5, 0, 0.0625, 4), (8, 0, 0.0078, 4), (9, 1, 0.0215, 4), (10, 2, 0.039, 3), (9, 3, 0.146, 3)],
+)
+def test_sign_test_reference_p_values(a, b, p, places):
+    assert round(stats.sign_test(a, b), places) == p
+    assert stats.sign_test(a, b) == stats.sign_test(b, a)  # two-sided: order does not matter
+
+
+def test_sign_test_even_split_is_capped_at_one():
+    assert stats.sign_test(5, 5) == 1.0
+
+
+# ---------------------------------------------------------------- null intervals
+
+
+def test_null_intervals_when_n_is_zero():
+    assert stats.wilson(0, 0) is None
+    assert stats.clopper_pearson(0, 0) is None
+
+
+def test_wilson_edges_stay_inside_unit_interval():
+    lo, hi = stats.wilson(0, 10)
+    assert lo == 0.0 or lo < 1e-12
+    assert 0 < hi < 1
+    lo, hi = stats.wilson(10, 10)
+    assert 0 < lo < 1
+    assert hi == 1.0 or hi > 1 - 1e-12
+
+
+# ---------------------------------------------------------------- Clopper-Pearson
+
+
+def test_clopper_pearson_zero_successes_hand_computed():
+    # k=0: lower 0; upper solves (1-p)^n = 0.025, so p = 1 - 0.025^(1/n).
+    # n=10: 0.025^(0.1) = exp(ln(0.025)/10) = exp(-3.688879/10) = 0.69151, upper = 0.30849.
+    lo, hi = stats.clopper_pearson(0, 10)
+    assert lo == 0.0
+    assert hi == pytest.approx(1 - 0.025 ** (1 / 10), abs=1e-9)
+    assert round(hi, 4) == 0.3085
+
+
+def test_clopper_pearson_all_successes_hand_computed():
+    # k=n: upper 1; lower solves p^n = 0.025, so p = 0.025^(1/n). n=10: 0.69151.
+    lo, hi = stats.clopper_pearson(10, 10)
+    assert hi == 1.0
+    assert lo == pytest.approx(0.025 ** (1 / 10), abs=1e-9)
+    assert round(lo, 4) == 0.6915
+
+
+def test_clopper_pearson_middle_value_brackets_the_point_estimate():
+    lo, hi = stats.clopper_pearson(5, 10)
+    assert round(lo, 4) == 0.1871  # published exact interval for 5 of 10: 0.187 to 0.813
+    assert round(hi, 4) == 0.8129
+    assert lo < 0.5 < hi
+
+
+def test_clopper_pearson_rejects_bad_counts():
+    with pytest.raises(ValueError):
+        stats.clopper_pearson(11, 10)
+    with pytest.raises(ValueError):
+        stats.wilson(-1, 10)
+
+
+# ---------------------------------------------------------------- min_split
+
+
+def test_min_split_totals():
+    assert stats.min_split(0) is None
+    assert stats.min_split(5) is None  # 5-0 gives 0.0625
+    assert stats.min_split(6) == (6, 0)  # 0.03125
+    assert stats.min_split(7) == (7, 0)  # 6-1 gives 0.125
+    assert stats.min_split(8) == (8, 0)  # 7-1 gives 0.0703
+    assert stats.min_split(10) == (9, 1)  # 0.0215; 8-2 gives 0.109
+    assert stats.min_split(12) == (10, 2)  # 0.0386; 9-3 gives 0.146
+    for total in range(6, 40):
+        a, b = stats.min_split(total)
+        assert a + b == total
+        assert stats.sign_test(a, b) < 0.05
+        if b + 1 <= a - 1:  # the next less lopsided split must not reach 0.05
+            assert stats.sign_test(a - 1, b + 1) >= 0.05
+
+
+# ---------------------------------------------------------------- bootstrap
+
+
+def _mean(values):
+    return sum(values) / len(values)
+
+
+CASES = [0.0, 1.0, 1.0, 0.5, 1.0, 0.0, 1.0, 1.0, 0.5, 1.0]
+
+
+def test_bootstrap_same_seed_is_byte_identical():
+    first = json.dumps(stats.bootstrap(CASES, _mean, 20261218, n=500))
+    second = json.dumps(stats.bootstrap(CASES, _mean, 20261218, n=500))
+    assert first == second
+
+
+def test_bootstrap_different_seed_differs():
+    a = stats.bootstrap(CASES, _mean, 1, n=500)
+    b = stats.bootstrap(CASES, _mean, 2, n=500)
+    assert json.dumps(a) != json.dumps(b)
+
+
+def test_bootstrap_endpoints_bracket_the_statistic_and_use_nearest_rank():
+    lo, hi = stats.bootstrap(CASES, _mean, 7, n=1000)
+    assert lo <= _mean(CASES) <= hi
+    # nearest-rank index rule: lo = sorted[ceil(0.025 n) - 1], hi = sorted[ceil(0.975 n) - 1]
+    assert stats._rank_index(1000, 25) == 24
+    assert stats._rank_index(1000, 975) == 974
+    assert stats._rank_index(10000, 25) == 249
+    assert stats._rank_index(10000, 975) == 9749
+
+
+def test_bootstrap_constant_and_empty_inputs():
+    assert stats.bootstrap([1.0, 1.0, 1.0], _mean, 3, n=100) == (1.0, 1.0)
+    assert stats.bootstrap([], _mean, 3, n=100) is None
+
+
+def test_bootstrap_default_resample_count_is_ten_thousand():
+    import inspect
+
+    assert inspect.signature(stats.bootstrap).parameters["n"].default == 10000
+
+
+# ---------------------------------------------------------------- standard library only
+
+
+def test_module_imports_only_the_standard_library():
+    tree = ast.parse(Path(stats.__file__).read_text(encoding="utf-8"))
+    roots = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            roots |= {alias.name.split(".")[0] for alias in node.names}
+        elif isinstance(node, ast.ImportFrom):
+            assert node.level == 0, "relative imports are not allowed"
+            roots.add((node.module or "").split(".")[0])
+    assert roots, "expected at least one import"
+    assert roots <= set(sys.stdlib_module_names) | {"__future__"}
+    assert math.isfinite(stats.Z)

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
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
