9e67dfc783264f8e0ac777c0ca1042f209688794
Review one task for spec compliance.

Task brief: ## Task 14: Implement the report renderer

Depends on: Task 9

Write `src/superclaude/cli/review/decide/eval/report.py` and `tests/review/decide/eval/test_report.py`. `report --study <dir>` renders from the scores: `report.md` and `summary-<arm_id>.md` in the private root (the summary lists, per differing case, the arm's pick, the owner's pick, the combined verdict, each judge's `decisive_factor` and reason, then the arm's own rationale shown after the verdict) and `report-public.md` with aggregates and opaque case ids only. `report.md`, every summary and `report-public.md` record the scores file's `freeze_root` (M10). Every report prints the "What the eval can and cannot show at n = 30" text of requirements section 10 verbatim with the minimum significant split of each comparison, each arm's Q with its intervals, agreement, better, worse, equal and unknown counts, failed and INVALID counts (AC-A-18; M11), the all-repeats-agree share per arm (FR-A-056; aggregates only, no case text; GAP-3), substitution rate and timeout count, same-pick ties and judged-equal ties as separate counts, the equal share per judge and combined, the position-flip rate per judge, results on `later_reversed` cases separately, how often the owner followed the removed recommendation and how often each arm matched it (all read from `scores-private.json`, Task 9), the stability range per arm, and the line "Not an equivalence result; offloading is the owner's call." Cost warnings and cost-based route choices never appear; call counts are reported as facts (NFR-A-007).

Acceptance criteria:
- Tests render a synthetic scores file and assert the limits text is present verbatim, that `report.md`, each summary and `report-public.md` record the scores file's `freeze_root` (M10), the public report contains no excerpt, key quote or per-case reason (a planted sentence is absent), and the committed `scores/scores.json` copy keeps only opaque case ids.
- A test asserts no output contains the word "equivalent" or any cost warning, and that the `later_reversed` and recommendation-follow sections render from a synthetic `scores-private.json`, and that the per-arm items named above (Q with intervals, agreement, the four counts, failed and INVALID counts) render from a synthetic scores file (M11), and that the all-repeats-agree share is present and correct in `report.md` and each `summary-<arm_id>.md` on that file (GAP-3).
- `uv run pytest tests/review/decide/eval/test_report.py -v` passes.

AC ids (in the order of the Acceptance criteria list): T14.AC1, T14.AC2, T14.AC3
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
Start sha: 9e67dfc783264f8e0ac777c0ca1042f209688794
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/data/limits-text.md b/src/superclaude/cli/review/decide/eval/data/limits-text.md
new file mode 100644
index 000000000..db9d3df96
--- /dev/null
+++ b/src/superclaude/cli/review/decide/eval/data/limits-text.md
@@ -0,0 +1,21 @@
+**It can show:**
+- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
+- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
+- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
+- Stability: how often an arm's three repeats agree.
+
+**It cannot show:**
+- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 30 is about ±0.17 at 15 of 30 (0.33 to 0.67) and the interval for 20 of 30 is 0.49 to 0.81; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
+- That a judge's "better" is truly better. Two small judges are a signal, checked by probes and by the `later_reversed` cases, not ground truth; Zheng et al. put a strong judge's agreement with humans at about 80 percent (research-deep, finding 2).
+- Truth: the owner may have been wrong; agreement is a parity measure, and "better or worse" is one judge pair's opinion. The two judges' agreement and flip rates are reported so the reader can weigh it.
+- Whether a decision turned out well later: the judge sees only pre-cutoff context, so it judges the decision on what was known (ex ante), by design, to avoid hindsight.
+- Context gathering. Arms receive the context inlined (FR-A-050); in real use v0 and the pipeline must find their own sources. The eval measures deciding from given evidence, not collecting it.
+- Generality beyond this owner and this repository, or beyond decisions that were documented before they were made (outside-information cases are excluded, E7).
+- Small differences in tokens or time as a cost of quality: they are reported, not weighed.
+- Batched use: every eval request holds one decision, while real runs send 5 to 40.
+- Shared judge errors: one cached verdict serves every arm that chose the same options, so arms share judge mistakes by design and results are not independent samples of judge noise.
+- The write-up: the judge compares the picks as option texts, not the rationales.
+- Serving as deployed: substituted calls are INVALID, so an outcome covers models served as requested (each arm's substitution rate is printed).
+- Interactive v0: the eval runs v0 fresh and tool-free on pasted context, while interactive v0 gathers its own (FR-A-019).
+
+**Too small to call:** any per-arm rate difference under about 0.20 (6 cases of 30); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above.
diff --git a/src/superclaude/cli/review/decide/eval/report.py b/src/superclaude/cli/review/decide/eval/report.py
index 1f12d1907..5f9bc3cea 100644
--- a/src/superclaude/cli/review/decide/eval/report.py
+++ b/src/superclaude/cli/review/decide/eval/report.py
@@ -1,16 +1,462 @@
-"""Public and private reports (CORE layer).
+"""Private and public reports rendered from the scores files (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: AC-A-18, FR-A-056, FR-A-063, FR-A-067, FR-A-073, FR-A-075, section 10, NFR-A-007.
+
+`report --study <private root> [--public-dir <committed study folder>]` reads only
+`scores/scores-private.json` (private root) and `scores/scores.json` (public dir, default the
+private root). It never opens `keys/`: the owner's picks come from the private scores file.
+
+Written:
+
+- private root: `report.md` and `summary-<arm_id>.md` (per-case judge reasons and the arm's own
+  rationale live only here);
+- public dir: `report-public.md` (aggregates and opaque case ids only; no option text, no
+  excerpt, no owner words, no raw reply and no per-case reason). The public dir may be a git
+  checkout, so no checkout guard runs on it; the private root is guarded first.
+
+Every file records the scores file's `freeze_root` (M10) and prints the section 10 text from
+`data/limits-text.md` byte for byte. The output is deterministic (no clock, no random order).
+Exit 0; 1 with a code (`E-NO-SCORES`, `E-NO-FREEZE-ROOT`, `E-FREEZE-ROOT`, `E-SCORES`,
+`E-PILOT`); 2 on usage. Cost warnings never appear; call counts are facts (NFR-A-007).
 """
 
 from __future__ import annotations
 
+import argparse
+import json
+import re
 import sys
+from collections.abc import Mapping, Sequence
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.decide.eval import leak, score
+
+DATA_DIR = Path(__file__).resolve().parent / "data"
+LIMITS_FILE = "limits-text.md"
+LIMITS_HEADING = "What the eval can and cannot show at n = 30"
+_ARM_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
+_JUDGE_META = ("split_rate", "combined_equal_share")
+_OUTCOME_KEYS = ("agree", "better", "worse", "equal", "unknown", "failed")
+
+
+class ReportError(Exception):
+    def __init__(self, message: str, code: str = "E-SCORES") -> None:
+        super().__init__(message)
+        self.code = code
+
+
+def limits_text() -> str:
+    """The section 10 text, as stored (UTF-8, no newline translation)."""
+    return (DATA_DIR / LIMITS_FILE).read_bytes().decode("utf-8").rstrip("\n")
+
+
+# ---------------------------------------------------------------- loading
+
+
+def _read(path: Path, missing: str = "E-NO-SCORES") -> dict[str, Any]:
+    if not path.is_file():
+        raise ReportError(f"{path.name} is missing: run score first", missing)
+    try:
+        obj = json.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError) as exc:
+        raise ReportError(f"cannot read {path.name}: {exc}") from exc
+    if not isinstance(obj, dict):
+        raise ReportError(f"{path.name} is not a JSON object")
+    return obj
+
+
+def load_scores(
+    study: Path, public_dir: Path | None = None
+) -> tuple[dict[str, Any], dict[str, Any]]:
+    """(public scores, private scores), checked: schema, `freeze_root` present and equal."""
+    public = _read((public_dir or study) / "scores" / "scores.json")
+    private = _read(study / "scores" / "scores-private.json")
+    if public.get("schema") != score.SCORES_SCHEMA:
+        raise ReportError(f"scores.json schema is not {score.SCORES_SCHEMA}")
+    if private.get("schema") != score.PRIVATE_SCHEMA:
+        raise ReportError(f"scores-private.json schema is not {score.PRIVATE_SCHEMA}")
+    for name, obj in (("scores.json", public), ("scores-private.json", private)):
+        root = obj.get("freeze_root")
+        if not (isinstance(root, str) and root):
+            raise ReportError(f"{name} has no freeze_root", "E-NO-FREEZE-ROOT")
+    if public["freeze_root"] != private["freeze_root"]:
+        raise ReportError(
+            "scores.json and scores-private.json have different freeze_root values",
+            "E-FREEZE-ROOT",
+        )
+    if public.get("pilot"):
+        raise ReportError("a pilot's scores are never reported as a result", "E-PILOT")
+    for arm in public.get("arms", []):
+        if not _ARM_ID_RE.fullmatch(str(arm.get("arm_id"))):
+            raise ReportError("an arm id is not a plain name")
+    return public, private
+
+
+# ---------------------------------------------------------------- small formatters
+
+
+def _f(value: Any) -> str:
+    if value is None:
+        return "n/a"
+    if isinstance(value, bool):
+        return "yes" if value else "no"
+    if isinstance(value, float):
+        return f"{value:.3f}"
+    return str(value)
+
+
+def _span(lo: Any, hi: Any) -> str:
+    return "n/a" if lo is None or hi is None else f"{_f(lo)} to {_f(hi)}"
+
+
+def _rate(rate: Mapping[str, Any] | None) -> str:
+    """`k of n (value, Wilson lo to hi)` for a `{k, n, value, lo, hi}` rate."""
+    if not rate:
+        return "n/a"
+    return (
+        f"{rate['k']} of {rate['n']} ({_f(rate['value'])}, "
+        f"95 percent Wilson interval {_span(rate['lo'], rate['hi'])})"
+    )
+
+
+def _one_line(value: Any) -> str:
+    text = " ".join(str(value).split()) if value not in (None, "") else ""
+    return text or "none recorded"
+
+
+# ---------------------------------------------------------------- sections
+
+
+def _head(title: str, public: Mapping[str, Any]) -> list[str]:
+    gates = public.get("gates", {})
+    return [
+        f"# {title}",
+        "",
+        f"freeze_root: {public['freeze_root']}",
+        f"study_id: {_f(public.get('study_id'))}",
+        f"scored_at: {_f(public.get('scored_at'))}",
+        f"Cases (n): {_f(public.get('n'))}; eligible cases (E): {_f(public.get('E'))}",
+        f"Judge calibration passed: {_f(gates.get('calibration_passed'))}; "
+        f"isolation ok: {_f(gates.get('isolation_ok'))}",
+        "",
+    ]
+
+
+def _limits_block(public: Mapping[str, Any]) -> list[str]:
+    lines = [f"## {LIMITS_HEADING}", "", limits_text(), ""]
+    lines += ["### Minimum significant split of each comparison", ""]
+    for comp in public.get("comparisons", []):
+        total = comp["k_plus"] + comp["k_minus"]
+        split = comp["min_split"]
+        floor = "none (no split reaches it)" if split is None else f"{split[0]} to {split[1]}"
+        lines.append(
+            f"- {comp['y']} against {comp['x']}: k+ + k- = {total}; "
+            f"smallest split that reaches p < 0.05: {floor}"
+        )
+    if not public.get("comparisons"):
+        lines.append("- No comparison in this study.")
+    return [*lines, ""]
+
+
+def _cells(private: Mapping[str, Any], arm: str) -> tuple[int, int]:
+    rows = [r for r in private.get("rows", []) if r["arm_id"] == arm]
+    return len(rows), sum(1 for r in rows if r["valid"])
+
+
+def _arm_section(
+    arm: Mapping[str, Any], private: Mapping[str, Any], level: str = "###"
+) -> list[str]:
+    q, agree, bwe = arm["q"], arm["agreement"], arm["bwe"]
+    inv, stab = arm["invalid"], arm["stability"]
+    n_valid = arm["valid_cases"]
+    cells, valid_cells = _cells(private, arm["arm_id"])
+    out = [
+        f"{level} Arm {arm['arm_id']}",
+        "",
+        f"- Valid cases: {n_valid}",
+        f"- Q (not-worse rate): {_f(q['value'])}; 95 percent bootstrap interval "
+        f"{_span(q['boot_lo'], q['boot_hi'])}; bounds with every unknown counted as a failure "
+        f"and as a success: {_span(q['unknown_lo'], q['unknown_hi'])}",
+        "- Q per repeat (diagnostic): "
+        + "; ".join(f"r{p['repeat']} {_rate(p)}" for p in q.get("per_repeat", [])),
+        f"- Agreement with the owner: mean {_f(agree['mean'])}; "
+        + "; ".join(f"r{p['repeat']} {_rate(p)}" for p in agree["per_repeat"]),
+        f"- Differing calls: better {bwe['b']}, worse {bwe['w']}, equal {bwe['e']}, "
+        f"unknown {bwe['u']} (differing {bwe['differing']})",
+    ]
+    for rep in bwe["per_repeat"]:
+        rates = rep.get("rates")
+        tail = (
+            "; ".join(f"{k} {_rate(v)}" for k, v in rates.items())
+            if rates
+            else "counts only (fewer than 10 differing calls)"
+        )
+        out.append(
+            f"  - r{rep['repeat']}: better {rep['b']}, worse {rep['w']}, equal {rep['e']}, "
+            f"unknown {rep['u']}; {tail}"
+        )
+    out += [
+        f"- Failed rows: {arm['failed']}",
+        f"- INVALID: cases {inv['cases']}, calls {inv['calls']}, substitution rate "
+        f"{_f(inv['substitution_rate'])}, timeouts {inv['timeouts']}",
+        f"- Calls recorded: {cells} (arm, case, repeat) cells, {valid_cells} valid, "
+        f"{cells - valid_cells} INVALID",
+        f"- All repeats agree: {stab['all_agree_cases']} of {n_valid} valid cases "
+        f"(share {_f(stab['all_agree_share'])})",
+        f"- Stability range: per-repeat agreement {_f(stab['repeat_min'])} to "
+        f"{_f(stab['repeat_max'])} (range {_f(stab['repeat_range'])})",
+    ]
+    if stab.get("range_exceeds_flag"):
+        out.append(
+            "  - The range exceeds 0.20 (6 cases): differences between this arm and any "
+            "other below that size cannot be called."
+        )
+    out += [
+        f"- Tokens per case: {_f(arm['tokens_per_case'])}; "
+        f"seconds per case: {_f(arm['seconds_per_case'])}",
+        "",
+    ]
+    return out
+
+
+def _comparison_section(
+    comp: Mapping[str, Any], arms: Mapping[str, Mapping[str, Any]]
+) -> list[str]:
+    reading = f"; read as {comp['reading']}" if comp.get("reading") else ""
+    md = comp["mean_direct"]
+    out = [
+        f"### {comp['y']} against {comp['x']} ({comp['role']}{reading})",
+        "",
+        f"- k+ = {comp['k_plus']}, k- = {comp['k_minus']}; exact two-sided sign test "
+        f"p = {_f(comp['p_sign'])}",
+        *[f"- {line}" for line in score.comparison_lines(comp)],
+        f"- Mean direct score (a separate statistic): {_f(md['value'])}; paired "
+        f"bootstrap interval {_span(md['boot_lo'], md['boot_hi'])}",
+    ]
+    value = md["value"]
+    if value is not None and (
+        (comp["k_plus"] > comp["k_minus"] and value < 0)
+        or (comp["k_minus"] > comp["k_plus"] and value > 0)
+    ):
+        out.append(
+            "  - The sign-test split and the mean direct score point opposite ways; "
+            "both are shown and neither is called the result."
+        )
+    out += [
+        f"- Same-pick ties: {comp['same_pick_ties']}",
+        f"- Judged-equal ties: {comp['judged_equal_ties']}",
+        f"- Both-failed ties: {comp['both_failed_ties']}",
+        f"- Comparable cases: {comp['comparable']} (at least {comp['comparable_needed']} needed); "
+        f"not comparable: {len(comp['non_comparable'])}",
+        *[f"  - {n['case_id']}: {n['reason']}" for n in comp["non_comparable"]],
+        f"- Unresolved pairs: {comp['unresolved_pairs']} of {comp['required_pairs']} required "
+        f"(share {_f(comp['unresolved_share'])}); equal share of required pairs "
+        f"{_f(comp['equal_share'])}",
+    ]
+    for label, key in (("as k-", "as_k_minus"), ("as k+", "as_k_plus")):
+        w = comp["worst_case"][key]
+        out.append(
+            f"- Worst case, every non-comparable case counted {label}: {w['outcome']} "
+            f"(k+ {w['k_plus']}, k- {w['k_minus']}, p = {_f(w['p_sign'])})"
+        )
+    if comp.get("no_verdict_reasons"):
+        out.append("- NO VERDICT because: " + "; ".join(comp["no_verdict_reasons"]))
+    for side in (comp["y"], comp["x"]):
+        inv = arms.get(side, {}).get("invalid")
+        if inv:
+            out.append(
+                f"- {side}: substitution rate {_f(inv['substitution_rate'])}, "
+                f"timeouts {inv['timeouts']}"
+            )
+    return [*out, ""]
+
+
+def _judges_section(public: Mapping[str, Any]) -> list[str]:
+    judges = public.get("judges", {})
+    out = ["## Judges", ""]
+    for name in sorted(k for k in judges if k not in _JUDGE_META):
+        j = judges[name]
+        out.append(
+            f"- {name}: position-flip rate {_f(j['flip_rate'])}; "
+            f"equal share {_f(j['equal_share'])}"
+        )
+    out += [
+        f"- Combined equal share: {_f(judges.get('combined_equal_share'))}",
+        f"- Judges split: {_f(judges.get('split_rate'))}",
+        "",
+    ]
+    return out
+
+
+def _recommendation_section(private: Mapping[str, Any]) -> list[str]:
+    rec = private["recommendation"]
+    with_rec = rec["cases_with_recommendation"]
+    return [
+        "## The removed recommendation",
+        "",
+        f"- The owner followed it in {rec['owner_followed']} of {with_rec} cases that had one.",
+        *[
+            f"- {arm} matched it: {_rate(rate)}"
+            for arm, rate in sorted(rec["arms"].items())
+        ],
+        "",
+    ]
+
+
+def _later_reversed_section(private: Mapping[str, Any], *, ids: bool) -> list[str]:
+    out = ["## Cases the owner later reversed (reported separately)", ""]
+    for arm, res in sorted(private["later_reversed"].items()):
+        counts = ", ".join(f"{k} {res[k]}" for k in _OUTCOME_KEYS)
+        line = (
+            f"- {arm}: {len(res['cases'])} case(s), {res['calls']} call(s); {counts}; "
+            f"Q on these calls {_f(res['q'])}"
+        )
+        if ids and res["cases"]:
+            line += f"; cases {', '.join(res['cases'])}"
+        out.append(line)
+    if not private["later_reversed"]:
+        out.append("- No arm in this study.")
+    return [*out, ""]
+
+
+def _closing() -> list[str]:
+    return [score.NOT_EQUIVALENCE_LINE, ""]
+
+
+# ---------------------------------------------------------------- documents
+
+
+def render_report(
+    public: Mapping[str, Any], private: Mapping[str, Any], *, is_public: bool
+) -> str:
+    arms = {a["arm_id"]: a for a in public["arms"]}
+    title = "Decide eval report (public)" if is_public else "Decide eval report"
+    out = _head(title, public)
+    if not is_public:
+        out += ["## Per-arm summaries (private)", ""]
+        out += [f"- summary-{a}.md" for a in sorted(arms)]
+        out.append("")
+    out += _limits_block(public)
+    out += ["## Arms", ""]
+    for arm_id in sorted(arms):
+        out += _arm_section(arms[arm_id], private)
+    out += ["## Comparisons", ""]
+    for comp in public["comparisons"]:
+        out += _comparison_section(comp, arms)
+    out += _judges_section(public)
+    out += _recommendation_section(private)
+    out += _later_reversed_section(private, ids=not is_public)
+    out += _closing()
+    return "\n".join(out)
+
+
+def _differing_block(
+    arm_id: str, private: Mapping[str, Any]
+) -> list[str]:
+    cases = private["cases"]
+    pairs = {(v["case_id"], v["pair_key"]): v for v in private["verdicts"]}
+    rows = [
+        r
+        for r in private["rows"]
+        if r["arm_id"] == arm_id and r["outcome"] not in (None, "agree")
+    ]
+    out = ["## Differing cases", ""]
+    if not rows:
+        return [*out, "No call of this arm differed from the owner.", ""]
+    for case_id in sorted({r["case_id"] for r in rows}):
+        out += [f"### {case_id}", "", f"- Owner's pick: {cases[case_id]['human_option_id']}"]
+        mine = sorted((r for r in rows if r["case_id"] == case_id), key=lambda r: r["repeat"])
+        groups: dict[tuple[Any, ...], list[Mapping[str, Any]]] = {}
+        for r in mine:
+            groups.setdefault((r["pair_key"], r["outcome"], r["pick_option_id"]), []).append(r)
+        for (pair_key, outcome, pick), members in groups.items():
+            reps = ", ".join(str(r["repeat"]) for r in members)
+            pick_txt = pick if pick is not None else "none (failed row)"
+            out.append(
+                f"- Repeat(s) {reps}: arm's pick {pick_txt}; combined verdict "
+                f"{_f(members[0]['verdict'])} (outcome for the arm: {outcome})"
+            )
+            entry = pairs.get((case_id, pair_key)) if pair_key else None
+            if entry:
+                out.append(
+                    f"  - Order-sensitive: {_f(entry['order_sensitive'])}; "
+                    f"judges split: {_f(entry['judges_split'])}"
+                )
+                for judge_id, orders in sorted(entry["detail"].items()):
+                    for o in orders:
+                        out.append(
+                            f"  - Judge {judge_id}, order {o['order']}: verdict {_f(o['verdict'])}; "
+                            f"decisive factor: {_one_line(o['decisive_factor'])}; "
+                            f"reason: {_one_line(o['reason'])}"
+                        )
+            out.append("  - The arm's own rationale, after the verdict:")
+            out += [
+                f"    - Repeat {r['repeat']} (pick {_f(r['pick_option_id'])}): "
+                f"{_one_line(r['rationale'])}"
+                for r in members
+            ]
+        out.append("")
+    return out
+
+
+def render_summary(
+    arm_id: str, public: Mapping[str, Any], private: Mapping[str, Any]
+) -> str:
+    arms = {a["arm_id"]: a for a in public["arms"]}
+    out = _head(f"Decide eval summary: {arm_id}", public)
+    out += _arm_section(arms[arm_id], private, level="##")
+    out += _limits_block(public)
+    out += ["## Comparisons that name this arm", ""]
+    mine = [c for c in public["comparisons"] if arm_id in (c["y"], c["x"])]
+    for comp in mine:
+        out += _comparison_section(comp, arms)
+    if not mine:
+        out += ["- None.", ""]
+    out += _differing_block(arm_id, private)
+    out += _closing()
+    return "\n".join(out)
+
+
+def _write(path: Path, text: str) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_bytes(text.encode("utf-8"))
+
+
+def render_study(study: Path, public_dir: Path | None = None) -> list[Path]:
+    """Write the three kinds of report; returns the paths written. Raises `ReportError`."""
+    public, private = load_scores(study, public_dir)
+    written = [study / "report.md"]
+    _write(written[0], render_report(public, private, is_public=False))
+    for arm in sorted(a["arm_id"] for a in public["arms"]):
+        path = study / f"summary-{arm}.md"
+        _write(path, render_summary(arm, public, private))
+        written.append(path)
+    path = (public_dir or study) / "report-public.md"
+    _write(path, render_report(public, private, is_public=True))
+    return [*written, path]
+
 
-import click
+# ---------------------------------------------------------------- entry
 
 
-def report_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+def report_main(args: Sequence[str]) -> None:
+    """`report --study <private root> [--public-dir <committed study folder>]`; exit 0, 1 or 2."""
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide eval report", allow_abbrev=False
+    )
+    parser.add_argument("--study", required=True, help="the private root")
+    parser.add_argument("--public-dir", help="where scores.json lives (default --study)")
+    ns = parser.parse_args(list(args))
+    study = Path(ns.study)
+    leak.assert_private_root(study)
+    if not study.is_dir():
+        parser.error(f"--study is not a folder: {study}")
+    try:
+        written = render_study(study, Path(ns.public_dir) if ns.public_dir else None)
+    except ReportError as exc:
+        print(f"{exc.code}: {exc}", file=sys.stderr)
+        sys.exit(1)
+    for path in written:
+        print(path)
+    sys.exit(0)
diff --git a/tests/review/decide/eval/test_report.py b/tests/review/decide/eval/test_report.py
new file mode 100644
index 000000000..3b4bc8be9
--- /dev/null
+++ b/tests/review/decide/eval/test_report.py
@@ -0,0 +1,510 @@
+"""Tests for the report renderer (Task 14). Every study here is synthetic: invented case ids,
+option texts, picks, rationales and judge reasons; no owner text. The planted sentences below
+are invented text used to prove what the public report leaves out."""
+
+from __future__ import annotations
+
+import ast
+import hashlib
+import json
+import re
+import shutil
+import sys
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))
+
+import synthetic_study as syn  # noqa: E402
+
+from superclaude.cli.main import main  # noqa: E402
+from superclaude.cli.review.decide.eval import report, score  # noqa: E402
+
+NOW = "2026-02-02T00:00:00Z"
+V0, PANEL = "v0-t1b", "panel-small3"
+PLANT_REASON = "PLANTED-REASON the invented queue is full of invented items."
+PLANT_RATIONALE = "PLANTED-RATIONALE the invented arm preferred the invented small queue."
+LIMITS_SHA256 = "b1afad7516d4a6c4e4335d59f44acc936e56b581054bda5aff2a0594d0ef4c7d"
+REQUIREMENTS = (
+    Path(__file__).resolve().parents[4]
+    / ".dev/issues/917/tracks/track-a/merged-requirements.md"
+)
+COST_WORDS = re.compile(r"(?i)\b(cost|costs|price|prices|dollars?|budget|expensive|spend)\b")
+
+
+def build(root: Path, *, reversed_cases=(), recommended=None):
+    """A scored synthetic study. Returns (private root, committed folder, public scores, private scores).
+
+    v0-t1b: c01 agrees with the owner (o3); c02 better; c03 worse; c04 equal; c05 unknown;
+    c06 agrees once then two failed rows. panel-small3 varies its pick on c03 and c05."""
+    picks: dict = {}
+    for r in (1, 2, 3):
+        for n, pick in ((1, "o3"), (2, "o1"), (3, "o2"), (4, "o1"), (5, "o1")):
+            picks[(V0, n, r)] = pick
+        for n, pick in ((1, "o3"), (2, "o3"), (4, "o2"), (6, "o3")):
+            picks[(PANEL, n, r)] = pick
+    picks[(V0, 6, 1)] = "o3"
+    picks.update({(PANEL, 3, 1): "o1", (PANEL, 3, 2): "o1", (PANEL, 3, 3): "o2"})
+    picks.update({(PANEL, 5, 1): "o2", (PANEL, 5, 2): "o2", (PANEL, 5, 3): "o3"})
+    study = syn.make_study(
+        root / "private",
+        n_cases=6,
+        picks=picks,
+        arms=(V0, PANEL),
+        cell_options={
+            (V0, 6, 2): {"failed": True},
+            (V0, 6, 3): {"failed": True},
+            (V0, 1, 2): {"state": "complete-invalid"},
+            (V0, 1, 3): {"state": "complete-invalid"},
+        },
+        verdicts={
+            (2, "o1-vs-o3"): syn.agree("o1"),
+            (3, "o2-vs-o3"): syn.agree("o3"),
+            (3, "o1-vs-o3"): syn.agree("equal"),
+            (3, "o1-vs-o2"): syn.agree("o1"),
+            (4, "o1-vs-o3"): syn.agree("equal"),
+            (4, "o2-vs-o3"): syn.agree("o3"),
+            (4, "o1-vs-o2"): syn.agree("o2"),
+            (5, "o1-vs-o3"): {"J1": ("unjudged", "unjudged"), "J2": ("equal", "equal")},
+            (5, "o2-vs-o3"): syn.agree("o2"),
+            (5, "o1-vs-o2"): syn.agree("equal"),
+        },
+        reversed_cases=reversed_cases,
+        recommended=recommended,
+    )
+    # Plant one reason and one rationale (invented) where the private summary must show them.
+    syn.write_json(
+        study / "judgments/c02/o1-vs-o3/J1-1/verdict.json",
+        {
+            "freeze_root": syn.FREEZE_ROOT,
+            "verdict": "o1",
+            "decisive_factor": "planted factor",
+            "reason": PLANT_REASON,
+        },
+    )
+    result = study / f"runs/{V0}/c02/run-1/out/result.json"
+    obj = json.loads(result.read_text(encoding="utf-8"))
+    obj["decisions"][0]["rationale"] = PLANT_RATIONALE
+    syn.write_json(result, obj)
+    committed = root / "committed"
+    committed.mkdir()
+    public = score.score_study(
+        study,
+        syn.FREEZE_ROOT,
+        calibration_passed=True,
+        isolation_ok=True,
+        public_dir=committed,
+        plan=syn.PLAN,
+        now=NOW,
+    )
+    private = json.loads((study / "scores/scores-private.json").read_text(encoding="utf-8"))
+    return study, committed, public, private
+
+
+@pytest.fixture
+def scored(tmp_path):
+    return build(tmp_path)
+
+
+def outputs(study: Path, committed: Path) -> dict[str, str]:
+    """Every report file by name, after rendering."""
+    paths = report.render_study(study, committed)
+    return {p.name: p.read_text(encoding="utf-8") for p in paths}
+
+
+def arm_of(public, arm_id):
+    (found,) = [a for a in public["arms"] if a["arm_id"] == arm_id]
+    return found
+
+
+# ---------------------------------------------------------------- what is written
+
+
+def test_writes_the_report_each_summary_and_the_public_report(scored):
+    study, committed, public, _ = scored
+    got = report.render_study(study, committed)
+    assert [p.name for p in got] == [
+        "report.md",
+        f"summary-{PANEL}.md",
+        f"summary-{V0}.md",
+        "report-public.md",
+    ]
+    assert (study / "report.md").is_file() and (study / f"summary-{V0}.md").is_file()
+    assert (committed / "report-public.md").is_file()
+    assert not (study / "report-public.md").exists()
+    assert not (committed / "report.md").exists()
+
+
+# ---------------------------------------------------------------- the limits text (AC-A-18)
+
+
+def test_limits_data_file_is_pinned_and_matches_the_requirements():
+    raw = (report.DATA_DIR / report.LIMITS_FILE).read_bytes()
+    assert hashlib.sha256(raw).hexdigest() == LIMITS_SHA256
+    if not REQUIREMENTS.is_file():
+        pytest.skip("the requirements file is not in this checkout")
+    text = REQUIREMENTS.read_text(encoding="utf-8")
+    start = text.index("**It can show:**")
+    end = text.index("<!-- Source", start)
+    assert report.limits_text() == text[start:end].rstrip("\n")
+
+
+def test_every_report_prints_the_limits_text_verbatim(scored):
+    study, committed, _, _ = scored
+    text = report.limits_text()
+    assert "**Too small to call:**" in text and "Equivalence." in text
+    for name, body in outputs(study, committed).items():
+        assert f"## {report.LIMITS_HEADING}\n\n{text}\n" in body, name
+        assert "Minimum significant split of each comparison" in body, name
+
+
+def test_each_comparison_prints_its_minimum_significant_split(scored):
+    study, committed, public, _ = scored
+    (comp,) = public["comparisons"]
+    body = outputs(study, committed)["report.md"]
+    total = comp["k_plus"] + comp["k_minus"]
+    assert f"- {PANEL} against {V0}: k+ + k- = {total}; smallest split" in body
+    for line in score.comparison_lines(comp):
+        assert f"- {line}" in body
+    assert score.COVERAGE_LINE in body
+
+
+def test_the_mandated_line_ends_every_report_and_no_word_equivalent_appears(scored):
+    study, committed, _, _ = scored
+    for name, body in outputs(study, committed).items():
+        assert body.rstrip("\n").endswith(score.NOT_EQUIVALENCE_LINE), name
+        assert not re.search(r"(?i)equivalent", body), name
+
+
+def test_no_cost_warning_in_any_output(scored):
+    study, committed, _, _ = scored
+    for name, body in outputs(study, committed).items():
+        # The verbatim section 10 text says tokens and time "are reported, not weighed".
+        assert not COST_WORDS.search(body.replace(report.limits_text(), "")), name
+
+
+# ---------------------------------------------------------------- freeze_root (M10)
+
+
+def test_every_output_records_the_scores_file_freeze_root(scored):
+    study, committed, public, _ = scored
+    root = json.loads((committed / "scores/scores.json").read_text())["freeze_root"]
+    assert root == public["freeze_root"] == syn.FREEZE_ROOT
+    for name, body in outputs(study, committed).items():
+        assert f"freeze_root: {root}" in body, name
+
+
+# ---------------------------------------------------------------- what the public side leaves out
+
+
+def test_public_report_has_no_planted_text_option_text_or_reason(scored):
+    study, committed, _, _ = scored
+    body = outputs(study, committed)["report-public.md"]
+    for needle in (
+        PLANT_REASON,
+        PLANT_RATIONALE,
+        "planted factor",
+        "Synthetic",  # invented owner words, rationales, reasons, excerpts
+        "synthetic factor",
+        "queue",  # option and excerpt text
+        "decisive factor",
+        "Judge J1, order",
+        "Differing cases",
+    ):
+        assert needle not in body, needle
+
+
+def test_private_summary_shows_the_reason_and_then_the_rationale_after_the_verdict(scored):
+    study, committed, _, private = scored
+    body = outputs(study, committed)[f"summary-{V0}.md"]
+    assert PLANT_REASON in body and PLANT_RATIONALE in body
+    assert "decisive factor: planted factor" in body
+    block = body[body.index("### c02") : body.index("### c03")]
+    assert "Owner's pick: o3" in block
+    assert "arm's pick o1" in block and "combined verdict o1 (outcome for the arm: better)" in block
+    assert (
+        block.index("combined verdict")
+        < block.index(PLANT_REASON)
+        < block.index("The arm's own rationale, after the verdict")
+        < block.index(PLANT_RATIONALE)
+    )
+    assert private["cases"]["c02"]["human_option_id"] == "o3"
+    # An agreeing case is not a differing case; a failed row is listed as failed.
+    assert "### c01" not in body
+    assert "none (failed row)" in body
+
+
+def test_committed_scores_copy_keeps_only_opaque_case_ids(scored):
+    _, committed, _, _ = scored
+    raw = (committed / "scores/scores.json").read_text(encoding="utf-8")
+    ids: list[str] = []
+
+    def walk(node):
+        if isinstance(node, dict):
+            ids.extend(v for k, v in node.items() if k == "case_id")
+            for v in node.values():
+                walk(v)
+        elif isinstance(node, list):
+            for v in node:
+                walk(v)
+
+    walk(json.loads(raw))
+    assert ids and all(re.fullmatch(r"c[0-9]{2}", i) for i in ids)
+    for needle in (PLANT_REASON, PLANT_RATIONALE, "Synthetic", "queue", "owner words"):
+        assert needle not in raw
+    assert not (committed / "scores/scores-private.json").exists()
+
+
+# ---------------------------------------------------------------- per-arm items (M11) and stability (GAP-3)
+
+
+def test_per_arm_items_render_from_the_scores_file(scored):
+    study, committed, public, private = scored
+    out = outputs(study, committed)
+    for arm in public["arms"]:
+        q, bwe, inv = arm["q"], arm["bwe"], arm["invalid"]
+        cells = [r for r in private["rows"] if r["arm_id"] == arm["arm_id"]]
+        wanted = [
+            f"### Arm {arm['arm_id']}",
+            f"- Q (not-worse rate): {q['value']:.3f}; 95 percent bootstrap interval "
+            f"{q['boot_lo']:.3f} to {q['boot_hi']:.3f}",
+            f"{q['unknown_lo']:.3f} to {q['unknown_hi']:.3f}",
+            f"- Agreement with the owner: mean {arm['agreement']['mean']:.3f}",
+            f"- Differing calls: better {bwe['b']}, worse {bwe['w']}, equal {bwe['e']}, "
+            f"unknown {bwe['u']} (differing {bwe['differing']})",
+            f"- Failed rows: {arm['failed']}",
+            f"- INVALID: cases {inv['cases']}, calls {inv['calls']}, substitution rate "
+            f"{inv['substitution_rate']:.3f}, timeouts {inv['timeouts']}",
+            f"- Calls recorded: {len(cells)} (arm, case, repeat) cells",
+            f"- Valid cases: {arm['valid_cases']}",
+        ]
+        for name in ("report.md", "report-public.md"):
+            for item in wanted:
+                assert item in out[name], (name, item)
+        summary = out[f"summary-{arm['arm_id']}.md"]
+        for item in wanted[1:]:
+            assert item in summary.replace("### Arm", "## Arm"), item
+    v0 = arm_of(public, V0)
+    assert v0["failed"] == 2 and v0["bwe"]["b"] == 3
+    assert v0["valid_cases"] == 5 and v0["invalid"]["cases"] == 1 and v0["invalid"]["calls"] == 2
+    assert "counts only (fewer than 10 differing calls)" in out["report.md"]
+    judges = public["judges"]
+    for name in ("J1", "J2"):
+        j = judges[name]
+        assert (
+            f"- {name}: position-flip rate {j['flip_rate']:.3f}; equal share {j['equal_share']:.3f}"
+            in out["report-public.md"]
+        )
+    assert f"- Combined equal share: {judges['combined_equal_share']:.3f}" in out["report.md"]
+
+
+def expected_all_agree(private, arm_id):
+    """Recomputed from the private rows: valid cases whose valid repeats hold no failed row
+    and one single pick."""
+    by_case: dict[str, list] = {}
+    for r in private["rows"]:
+        if r["arm_id"] == arm_id and r["valid"]:
+            by_case.setdefault(r["case_id"], []).append(r)
+    valid = [c for c, rows in by_case.items() if len(rows) >= 2]
+    agree = [
+        c
+        for c in valid
+        if not any(r["failed"] for r in by_case[c])
+        and len({r["pick_option_id"] for r in by_case[c]}) == 1
+    ]
+    return len(agree), len(valid)
+
+
+@pytest.mark.parametrize(("arm_id", "agree", "valid"), [(V0, 4, 5), (PANEL, 4, 6)])
+def test_all_repeats_agree_share_is_present_and_correct(scored, arm_id, agree, valid):
+    study, committed, _, private = scored
+    assert expected_all_agree(private, arm_id) == (agree, valid)
+    line = f"- All repeats agree: {agree} of {valid} valid cases (share {agree / valid:.3f})"
+    out = outputs(study, committed)
+    for name in ("report.md", f"summary-{arm_id}.md", "report-public.md"):
+        assert line in out[name], name
+    assert "Stability range: per-repeat agreement" in out["report.md"]
+
+
+def test_range_flag_line_appears_only_when_the_score_file_flags_it(scored):
+    study, committed, public, _ = scored
+    body = outputs(study, committed)["report.md"]
+    flagged = [a for a in public["arms"] if a["stability"]["range_exceeds_flag"]]
+    marker = "cannot be called."
+    assert body.count(marker) == len(flagged)
+
+
+# ---------------------------------------------------------------- later reversed and the recommendation
+
+
+def test_later_reversed_and_recommendation_sections_render_from_the_private_file(tmp_path):
+    study, committed, public, private = build(
+        tmp_path, reversed_cases=(2, 3), recommended={1: "o3", 2: "o1", 4: "o3"}
+    )
+    out = outputs(study, committed)
+    rec = private["recommendation"]
+    assert (rec["cases_with_recommendation"], rec["owner_followed"]) == (3, 2)
+    for name in ("report.md", "report-public.md"):
+        body = out[name]
+        assert "The owner followed it in 2 of 3 cases that had one." in body
+        for arm, rate in rec["arms"].items():
+            assert (
+                f"- {arm} matched it: {rate['k']} of {rate['n']} ({rate['value']:.3f}"
+            ) in body
+        for arm, res in private["later_reversed"].items():
+            assert res["cases"] == ["c02", "c03"] and res["calls"] == 6
+            assert f"- {arm}: 2 case(s), 6 call(s);" in body
+            assert f"Q on these calls {res['q']:.3f}" in body
+    assert "cases c02, c03" in out["report.md"]
+    assert "cases c02, c03" not in out["report-public.md"]
+
+
+def test_a_study_without_later_reversed_cases_says_zero_cases(scored):
+    study, committed, _, _ = scored
+    assert "- v0-t1b: 0 case(s), 0 call(s);" in outputs(study, committed)["report.md"]
+
+
+# ---------------------------------------------------------------- determinism
+
+
+def test_same_inputs_give_the_same_bytes(scored):
+    study, committed, _, _ = scored
+    first = {p.name: p.read_bytes() for p in report.render_study(study, committed)}
+    for p in list(study.glob("report.md")) + list(study.glob("summary-*.md")):
+        p.unlink()
+    (committed / "report-public.md").unlink()
+    second = {p.name: p.read_bytes() for p in report.render_study(study, committed)}
+    assert first == second
+
+
+# ---------------------------------------------------------------- the entry: refusals and exits
+
+
+def run_main(*args: str) -> int:
+    with pytest.raises(SystemExit) as info:
+        report.report_main(list(args))
+    return info.value.code
+
+
+def test_report_main_writes_and_exits_0(scored, capsys):
+    study, committed, _, _ = scored
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 0
+    printed = capsys.readouterr().out.split()
+    assert printed[-1] == str(committed / "report-public.md")
+    assert (study / "report.md").is_file()
+
+
+def test_the_click_group_routes_report_to_report_main(scored):
+    study, committed, _, _ = scored
+    result = CliRunner().invoke(
+        main,
+        ["review", "decide", "eval", "report", "--study", str(study), "--public-dir", str(committed)],
+    )
+    assert result.exit_code == 0, result.output
+    assert (committed / "report-public.md").is_file()
+
+
+def test_usage_error_exits_2(capsys):
+    assert run_main() == 2
+
+
+def test_missing_scores_file_exits_1_with_a_code(tmp_path, capsys):
+    study = tmp_path / "empty"
+    study.mkdir()
+    assert run_main("--study", str(study)) == 1
+    assert "E-NO-SCORES" in capsys.readouterr().err
+
+
+def test_missing_private_scores_file_exits_1(scored, capsys):
+    study, committed, _, _ = scored
+    (study / "scores/scores-private.json").unlink()
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
+    assert "E-NO-SCORES" in capsys.readouterr().err
+
+
+@pytest.mark.parametrize("which", ["public", "private"])
+def test_missing_freeze_root_exits_1(scored, capsys, which):
+    study, committed, _, _ = scored
+    path = (
+        committed / "scores/scores.json"
+        if which == "public"
+        else study / "scores/scores-private.json"
+    )
+    obj = json.loads(path.read_text())
+    del obj["freeze_root"]
+    path.write_text(json.dumps(obj))
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
+    assert "E-NO-FREEZE-ROOT" in capsys.readouterr().err
+    assert not (study / "report.md").exists()
+
+
+def test_scores_files_with_different_freeze_roots_exit_1(scored, capsys):
+    study, committed, _, _ = scored
+    path = committed / "scores/scores.json"
+    obj = json.loads(path.read_text())
+    obj["freeze_root"] = "another-root"
+    path.write_text(json.dumps(obj))
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
+    assert "E-FREEZE-ROOT" in capsys.readouterr().err
+
+
+def test_a_pilot_scores_file_is_refused(scored, capsys):
+    study, committed, _, _ = scored
+    path = committed / "scores/scores.json"
+    obj = json.loads(path.read_text())
+    obj["pilot"] = True
+    path.write_text(json.dumps(obj))
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
+    assert "E-PILOT" in capsys.readouterr().err
+
+
+def test_the_private_root_inside_a_checkout_is_refused(tmp_path, capsys):
+    repo = tmp_path / "repo"
+    (repo / ".git").mkdir(parents=True)
+    study = repo / "study"
+    study.mkdir()
+    assert run_main("--study", str(study)) == 1
+    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
+
+
+def test_the_public_report_may_be_written_into_a_checkout(tmp_path):
+    study, committed, _, _ = build(tmp_path)
+    (committed / ".git").mkdir()  # the committed folder is part of a checkout: no guard on it
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 0
+    assert (committed / "report-public.md").is_file()
+    assert not list(committed.glob("summary-*")) and not (committed / "report.md").exists()
+
+
+# ---------------------------------------------------------------- keys and layers
+
+
+def test_report_never_needs_the_key_folder(tmp_path):
+    study, committed, _, _ = build(tmp_path)
+    shutil.rmtree(study / "keys")
+    shutil.rmtree(study / "cases")
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 0
+
+
+def test_report_module_names_no_key_folder_and_imports_no_live_module():
+    source = Path(report.__file__).read_text(encoding="utf-8")
+    tree = ast.parse(source)
+    assert not any(
+        isinstance(n, ast.Constant) and n.value == "keys" for n in ast.walk(tree)
+    )
+    assert not any(isinstance(n, ast.Name) and n.id == "KEYS_DIRNAME" for n in ast.walk(tree))
+    pkg = "superclaude.cli.review.decide.eval"
+    banned = {
+        f"{pkg}.{m}"
+        for m in ("runner", "runner_env", "runner_supervisor", "runner_judge", "evidence", "proxy", "case_audit")
+    } | {"superclaude.cli.pipeline.process", "subprocess"}
+    seen: set[str] = set()
+    for n in ast.walk(tree):
+        if isinstance(n, ast.Import):
+            seen.update(a.name for a in n.names)
+        elif isinstance(n, ast.ImportFrom):
+            assert n.level == 0, "a relative import"
+            seen.add(n.module or "")
+            seen.update(f"{n.module}.{a.name}" for a in n.names)
+    assert not seen & banned
diff --git a/tests/review/decide/test_layers.py b/tests/review/decide/test_layers.py
index d2e0a979f..ba507da17 100644
--- a/tests/review/decide/test_layers.py
+++ b/tests/review/decide/test_layers.py
@@ -27,7 +27,15 @@ CORE = (
     "freeze",
     "report",
 )
-LIVE = ("runner", "evidence", "proxy", "case_audit")
+LIVE = (
+    "runner",
+    "runner_env",
+    "runner_judge",
+    "runner_supervisor",
+    "evidence",
+    "proxy",
+    "case_audit",
+)
 FORBIDDEN_MODULES = {f"{PKG}.{m}" for m in LIVE} | {
     "superclaude.cli.pipeline.process",
     "subprocess",
@@ -191,6 +199,6 @@ def test_eval_help_lists_all_fifteen_subcommands():
 
 
 def test_unbuilt_subcommand_exits_2_and_says_so():
-    out = CliRunner().invoke(main, ["review", "decide", "eval", "report"])
+    out = CliRunner().invoke(main, ["review", "decide", "eval", "case-audit"])
     assert out.exit_code == 2
     assert "not built yet" in out.output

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
