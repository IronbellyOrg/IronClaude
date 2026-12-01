281e76a9320146f76d3b4fa7e38676dd55d3b67a
Review one task for spec compliance.

Task brief: ## Task 13: Draft the pre-registration and run the baseline arm

Depends on: Task 11

Create `.dev/estimation/preregistration.draft.json`, `.dev/estimation/tools/backtest_baseline.py`, `.dev/estimation/tools/test_backtest_baseline.py` and `.dev/estimation/evidence/baseline-arm0.md`. The draft names: the sample rule and the exclusion counts per reason from `rejects.jsonl` (counts only for non-public repositories) (M-1); the arms (the recorded claim estimate; the whole shipping rule as one arm; the class median alone as a reported arm only); the measures (median absolute log2 factor error, the share within a factor of 2 and of 4, signed log2 bias, coverage of the p25 to p75 range, launch agreement, and the predicted-versus-actual confusion table on `complex` and `not-complex`); the idle-threshold sensitivity rule (a decision that flips between thresholds is `threshold-sensitive`); the evaluation order (prospective shadow records primary, rolling-origin replay secondary, leave-one-out a sensitivity row); and the acceptance fields margin M, confusion cap, minimum evaluable coverage and primary T, each stored as an object with `"owner_value": true` and no illustration chosen. The draft also names the standard allowance (A-5), stored with `"owner_value": true`, `illustration: null` and no value chosen, like the acceptance fields, and the interruption bound (A-4), stored with `"owner_value": true` and its illustration of 7200 seconds, exactly as Task 1 and the Constraints say (R2-2, Q-5). The baseline script computes only arm 0, the recorded estimate against measured elapsed and active hours, with n per class and per threshold, using the latest snapshot. It also reports arm 0 against active hours plus the three overhead components of Task 8, with n per class and per threshold, next to the active-hours comparison (R2-2).

Acceptance criteria:
- T13.AC1: The draft is named `preregistration.draft.json` and the baseline script refuses to treat it as a final pre-registration (a test shows that a file with unset acceptance fields makes the script print `draft: no verdict` and exit without a pass or fail).
- T13.AC2: `baseline-arm0.md` reports each measure for arm 0 with n and threshold, shows thin status at the illustration floors 5, 10 and 15 (owner value O-3), and says which comparisons cannot be made yet because there is no prospective data.
- T13.AC3: Tests cover the factor-error computation on hand-computed pairs, the within-2x and within-4x shares, the signed bias and the coverage measure.
- T13.AC4: `baseline-arm0.md` also reports arm 0 against active hours plus the three overhead components, with n per class and per threshold, next to the active-hours comparison (R2-2).
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: 281e76a9320146f76d3b4fa7e38676dd55d3b67a
Diff against the start snapshot: diff --git a/.dev/estimation/preregistration.draft.json b/.dev/estimation/preregistration.draft.json
new file mode 100644
index 000000000..d02527e25
--- /dev/null
+++ b/.dev/estimation/preregistration.draft.json
@@ -0,0 +1,235 @@
+{
+  "schema": "preregistration-draft/1",
+  "status": "draft",
+  "status_note": "A draft for Clay. It is not a final pre-registration and it chooses no owner value. The measurement script prints 'draft: no verdict' and gives neither a pass nor a fail while any acceptance field has no value or this status is not 'final'. A change after measuring has started makes a new version with a reason.",
+  "snapshot": {
+    "id": "4ee616f7a807",
+    "raw_data_captured": "2026-11-30",
+    "policy_sha256": "449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780",
+    "dataset_sha256": "816b71584fd58c5f742a8d2c7efe9f9ebc2b8ecb5ee4a3ebbd27cccab1e75a10",
+    "manifest_sha256": "a7e864a648114d5e5872fe3f5ff3dbbc8bdec1116163a32c19cbe4b1bd4c67a7",
+    "rejects_sha256": "c680fe05d4cf297228fc5a006272aba36d82200bdfb1346da1c331cc7cf6a924"
+  },
+  "sample_rule": {
+    "population": "One record per closed issue of an in-scope repository (a repository with at least one claim comment) that carries a claim comment with a parseable effort estimate.",
+    "inclusion": [
+      "the issue is closed and was not closed as not planned or as a duplicate",
+      "the issue has a claim comment that holds the claim marker and an effort estimate in hours",
+      "the repository is in scope: the claim survey found at least one claim comment there"
+    ],
+    "exclusion_reasons_fixed_list": {
+      "excluded": [
+        "no-claim-comment",
+        "not-planned",
+        "duplicate",
+        "no-completion-evidence",
+        "outside-in-scope-repositories"
+      ],
+      "rejected": [
+        "invalid-json",
+        "impossible-event-order",
+        "conflicting-identity",
+        "negative-duration",
+        "non-finite-value",
+        "claim-estimate-unparseable"
+      ]
+    },
+    "data_cutoff": {
+      "basis": "the raw data capture date of the snapshot",
+      "value": "2026-11-30"
+    },
+    "replay_inputs": {
+      "issue_list": "dataset/4ee616f7a807/dataset.jsonl (record keys)",
+      "raw_data_hashes": {
+        "raw/IronbellyOrg/IronClaude": "966c00563dff35efe5b03c57b96338dd13195c3b3b6a6b188dff783d58d65ab1"
+      },
+      "query_text_sha256": "f3165f978a890cce9154037378d21f4396f8e8f89dfc41ff981a6cb8cd610afb",
+      "query_text": "dataset/4ee616f7a807/manifest.json, field queries"
+    },
+    "records": {
+      "included_public": 55,
+      "excluded_public": 143
+    }
+  },
+  "exclusions": {
+    "public_repositories": {
+      "list_file": "dataset/4ee616f7a807/rejects.jsonl",
+      "list_sha256": "c680fe05d4cf297228fc5a006272aba36d82200bdfb1346da1c331cc7cf6a924",
+      "counts_by_reason": {
+        "no-claim-comment": 61,
+        "not-planned": 81,
+        "duplicate": 1,
+        "no-completion-evidence": 0,
+        "outside-in-scope-repositories": 0,
+        "invalid-json": 0,
+        "impossible-event-order": 0,
+        "conflicting-identity": 0,
+        "negative-duration": 0,
+        "non-finite-value": 0,
+        "claim-estimate-unparseable": 0
+      }
+    },
+    "non_public_repositories": {
+      "counts_only": true,
+      "repositories": 2,
+      "included": 7,
+      "excluded": 86,
+      "counts_by_reason": {
+        "no-claim-comment": 78,
+        "not-planned": 7,
+        "duplicate": 1,
+        "no-completion-evidence": 0,
+        "outside-in-scope-repositories": 0,
+        "invalid-json": 0,
+        "impossible-event-order": 0,
+        "conflicting-identity": 0,
+        "negative-duration": 0,
+        "non-finite-value": 0,
+        "claim-estimate-unparseable": 0
+      }
+    }
+  },
+  "arms": [
+    {
+      "id": "arm_0_recorded_estimate",
+      "name": "the recorded claim estimate",
+      "description": "The effort hours that the claim comment states (after the switch: the estimate stored in the launch entry). It is the reference every other arm is compared with. It states no range.",
+      "can_ship": false,
+      "role": "reference"
+    },
+    {
+      "id": "arm_shipping_rule",
+      "name": "the whole shipping rule, as one arm",
+      "description": "The class rule that would ship: the p50 of the most specific class key that reaches the sample floor, then coarser keys, then the breakdown total. It is adopted for all classes or for none.",
+      "can_ship": true,
+      "role": "candidate"
+    },
+    {
+      "id": "arm_class_median_alone",
+      "name": "the class median alone",
+      "description": "The median of the class with no fallback. It is reported only and cannot ship.",
+      "can_ship": false,
+      "role": "reported only"
+    }
+  ],
+  "arms_in_requirements_not_named_here": [
+    "the breakdown total as an arm of its own",
+    "the probability form of the launch rule (reported only)"
+  ],
+  "measures": [
+    {
+      "id": "median_abs_log2_error",
+      "definition": "The nearest-rank median over records of the absolute value of log2(estimate / measured hours). Zero is a perfect estimate; one is a factor of two off."
+    },
+    {
+      "id": "share_within_2x",
+      "definition": "The share of records whose estimate and measured hours differ by at most a factor of two, inclusive."
+    },
+    {
+      "id": "share_within_4x",
+      "definition": "The share of records whose estimate and measured hours differ by at most a factor of four, inclusive."
+    },
+    {
+      "id": "signed_log2_bias",
+      "definition": "The nearest-rank median of log2(estimate / measured hours). Above zero means estimates run high; below zero means they run low."
+    },
+    {
+      "id": "coverage_p25_p75",
+      "definition": "The share of records whose measured hours lie inside the stated p25 to p75 range of the record's class. Only an arm that states a range has it; arm zero states none."
+    },
+    {
+      "id": "launch_agreement",
+      "definition": "For features only: the share whose launch level from the arm's estimate equals the launch level computed from the measured hours under today's launch rule."
+    },
+    {
+      "id": "confusion_complex_not_complex",
+      "definition": "The predicted-versus-actual table on the key complex or not-complex, with the disagreement share. On prospective records it is compared with the confusion cap; on replay it is a sensitivity row only."
+    }
+  ],
+  "measure_reporting": "Each measure is reported per arm, per class and at each idle threshold, with n and the thin status at the sample floors that policy.json shows as an illustration.",
+  "idle_thresholds": {
+    "id": "O-1",
+    "owner_value": true,
+    "illustration": [
+      300,
+      900,
+      1800
+    ],
+    "note": "5, 15 and 30 minutes, the research example in the requirements; reported side by side, never chosen"
+  },
+  "threshold_sensitivity_rule": "Every decision is computed at each idle threshold of policy.json. A decision that flips between thresholds is reported as 'threshold-sensitive', and the launch rule does not change on it.",
+  "evaluation_order": [
+    {
+      "rank": 1,
+      "evaluation": "prospective shadow records",
+      "role": "primary"
+    },
+    {
+      "rank": 2,
+      "evaluation": "rolling-origin replay of past claims",
+      "role": "secondary"
+    },
+    {
+      "rank": 3,
+      "evaluation": "leave-one-out",
+      "role": "sensitivity row of the replay"
+    }
+  ],
+  "evaluation_order_owner_decision": "O-8: the order is a recommendation that Clay decides",
+  "acceptance_rule": "An arm is adopted only if, at the primary T: its median absolute log2 error beats arm zero's by at least margin M; its bias is closer to zero than arm zero's; its launch agreement is no lower than arm zero's; the predicted-versus-actual disagreement share is at or below the confusion cap; and the number of tested issues whose class reaches the floor meets the minimum evaluable coverage. A missing field forbids a pass.",
+  "acceptance_fields": {
+    "margin_m": {
+      "id": "O-9",
+      "owner_value": true,
+      "illustration": null,
+      "value": null,
+      "reason": "no source proposes a value"
+    },
+    "confusion_cap": {
+      "id": "O-9",
+      "owner_value": true,
+      "illustration": null,
+      "value": null,
+      "reason": "no source proposes a value"
+    },
+    "minimum_evaluable_coverage": {
+      "id": "O-9",
+      "owner_value": true,
+      "illustration": null,
+      "value": null,
+      "reason": "no source proposes a value"
+    },
+    "primary_t": {
+      "id": "O-1",
+      "owner_value": true,
+      "illustration": null,
+      "value": null,
+      "reason": "no source proposes a value",
+      "choose_from": "idle_thresholds.illustration"
+    }
+  },
+  "standard_allowance": {
+    "id": "A-5",
+    "owner_value": true,
+    "illustration": null,
+    "illustration_rule": "median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify",
+    "reason": "no source proposes a value",
+    "value": null
+  },
+  "interruption_bound": {
+    "id": "A-4",
+    "owner_value": true,
+    "illustration": 7200,
+    "note": "a gap longer than this is an interruption, not a wait for a human reply"
+  },
+  "sample_floor": {
+    "id": "O-3",
+    "owner_value": true,
+    "illustration": [
+      5,
+      10,
+      15
+    ],
+    "note": "thin status is shown at each of these, labelled illustration; no single floor is applied"
+  }
+}
diff --git a/.dev/estimation/tools/backtest_baseline.py b/.dev/estimation/tools/backtest_baseline.py
new file mode 100644
index 000000000..55fce2898
--- /dev/null
+++ b/.dev/estimation/tools/backtest_baseline.py
@@ -0,0 +1,691 @@
+"""Draft the back-test pre-registration and compute arm zero of the back-test (the recorded claim estimate).
+
+Run from the repository root; every command prints one line and works on the latest snapshot under ``dataset/``:
+
+    uv run python -I .dev/estimation/tools/backtest_baseline.py draft     # writes preregistration.draft.json
+    uv run python -I .dev/estimation/tools/backtest_baseline.py report    # writes evidence/baseline-arm0.md, prints the verdict line
+    uv run python -I .dev/estimation/tools/backtest_baseline.py check     # machine check of both files
+    uv run python -I .dev/estimation/tools/backtest_baseline.py verdict   # prints the verdict line of the pre-registration only
+
+Only arm zero is computed: the recorded claim estimate (``claim_estimate_hours``) against measured hours: elapsed hours at
+the merge end and at the close end, active hours at each idle threshold, and active hours plus the three overhead
+components (human wait, interruption, downtime; other idle time is not overhead) at each idle threshold. No other arm is
+computed here, and no value that belongs to Clay is chosen.
+
+The pre-registration file is a draft. ``verdict`` (and ``report``, which ends with it) prints ``draft: no verdict`` whenever
+the file is not marked ``final`` or any acceptance field (margin M, confusion cap, minimum evaluable coverage, primary T)
+has no ``value``; it then gives neither a pass nor a fail. A missing file stops the run.
+
+Committed output uses the public records of the snapshot only (``dataset/<id>/dataset.jsonl``). Non-public repositories
+appear as counts only. The markdown is written from ``TEMPLATE`` (prose without digits) plus computed text, and
+``findings_figures.check`` (the lint of the findings file) is the machine check: it fails on any number the script did not
+produce and on any figure without its n, its source file and its thin status at the floors.
+"""
+from __future__ import annotations
+
+import json
+import sys
+from decimal import ROUND_HALF_UP, Decimal, localcontext
+from pathlib import Path
+
+try:
+    from tools import active_time, build_dataset
+    from tools import findings_figures as ff
+    from tools import table as tb
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import active_time, build_dataset
+    from tools import findings_figures as ff
+    from tools import table as tb
+
+PREREG_FILE = "preregistration.draft.json"
+REPORT_FILE = "baseline-arm0.md"
+ACCEPTANCE_FIELDS = ("margin_m", "confusion_cap", "minimum_evaluable_coverage", "primary_t")
+DRAFT_VERDICT = "draft: no verdict"
+FINAL_NOTE = "final pre-registration read; arm zero is the reference arm and no other arm is computed here, so no arm is judged"
+LOG_Q = Decimal("0.000001")
+FULL, WORKTREE = "full", "worktree"
+WORDS = ("simple", "medium", "complex")
+EXTRACTOR = "backtest_baseline-1"
+POOLED = "All records"
+ELAPSED_BASES = (("merge", "elapsed hours at merge"), ("close", "elapsed hours at close"))
+ACTIVE_BASES = (("active", "active hours"), ("overhead", "active hours plus overhead"))
+BASIS_LABEL = dict(ELAPSED_BASES + ACTIVE_BASES)
+
+
+class BaselineError(Exception):
+    """An input the baseline refuses to use."""
+
+
+# ---- the measures (hand-checked in test_backtest_baseline.py) ----
+
+def log2_factor(estimate, actual):
+    """log2(estimate / actual) as a Decimal with six decimals; both hours must be above zero."""
+    e, a = Decimal(estimate), Decimal(actual)
+    if e <= 0 or a <= 0:
+        raise ValueError(f"a factor error needs hours above zero: estimate {e}, actual {a}")
+    with localcontext() as ctx:
+        ctx.prec = 40
+        value = ((e / a).ln() / Decimal(2).ln()).quantize(LOG_Q, rounding=ROUND_HALF_UP)
+    return abs(value) if value == 0 else value  # no "-0.000000"
+
+
+def within_factor(estimate, actual, factor):
+    """True when the two hours differ by at most ``factor`` (the factor itself counts); exact, not from the rounded logarithm."""
+    e, a = Decimal(estimate), Decimal(actual)
+    return e <= factor * a and a <= factor * e
+
+
+def measures(pairs):
+    """n, the nearest-rank median of |log2 error|, the counts within a factor of 2 and of 4, and the median signed log2 (bias).
+
+    ``pairs`` are (estimate hours, actual hours), both above zero.
+    """
+    logs = [log2_factor(e, a) for e, a in pairs]
+    return {"n": len(pairs), "median_abs_log2": tb.stats([abs(x) for x in logs])["p50"],
+            "within_2": sum(within_factor(e, a, 2) for e, a in pairs), "within_4": sum(within_factor(e, a, 4) for e, a in pairs),
+            "median_signed_log2": tb.stats(logs)["p50"]}
+
+
+def coverage(rows):
+    """Coverage of a stated range: ``rows`` are (low, high, actual); n and how many actuals lie inside [low, high]."""
+    inside = 0
+    for low, high, actual in rows:
+        if Decimal(low) > Decimal(high):
+            raise ValueError(f"a range runs from low to high: {low}, {high}")
+        inside += Decimal(low) <= Decimal(actual) <= Decimal(high)
+    return {"n": len(rows), "inside": inside}
+
+
+def launch_level(issue_type, word, hours):
+    """Today's launch rule for a feature (merged requirements, launch rule section): complex gives worktree; simple or medium
+    gives full at or under the line and worktree above it. None for anything that is not a feature with a known word."""
+    if issue_type != "Feature" or word not in WORDS or hours is None:
+        return None
+    if word == "complex":
+        return WORKTREE
+    return FULL if ff.side(hours) == "under" else WORKTREE
+
+
+def predicted_word(word):
+    """The complex or not-complex key a recorded complexity word predicts (simple and medium give not-complex)."""
+    return {"complex": "complex", "simple": "not-complex", "medium": "not-complex"}.get(word)
+
+
+# ---- the snapshot ----
+
+def latest_snapshot(root):
+    """The snapshot folder that no other snapshot names as its input and whose raw data is newest (ties: the larger id)."""
+    found = {}
+    for path in sorted((Path(root) / "dataset").glob("*/manifest.json")):
+        data = json.loads(path.read_text(encoding="utf-8"))
+        if data.get("snapshot_id") == path.parent.name and (path.parent / "dataset.jsonl").is_file():
+            found[path.parent.name] = data
+    inputs = {d.get("input_snapshot") for d in found.values()}
+    leaves = [(d["raw_data_captured"], k) for k, d in found.items() if k not in inputs]
+    if not leaves:
+        raise BaselineError(f"no finalized snapshot under {Path(root) / 'dataset'}")
+    return max(leaves)[1]
+
+
+def estimate_of(rec):
+    value = rec["claim_estimate_hours"]
+    return None if value is None else Decimal(str(value))
+
+
+def actual_of(fig, basis, idle):
+    """Measured hours of one record on one basis (``tb.figures`` output), or None when it has none."""
+    if basis in ("merge", "close"):
+        return fig[basis]
+    cell = fig["by_threshold"].get(idle)
+    if cell is None:
+        return None
+    return cell["active_hours"] if basis == "active" else cell["active_hours"] + cell["overhead_hours"]
+
+
+def pairs_of(recs, figs, basis, idle=None):
+    """(estimate, actual, record) for records with both numbers above zero, and the count left out for a zero."""
+    usable, zero = [], 0
+    for r in recs:
+        est, act = estimate_of(r), actual_of(figs[r["record_key"]], basis, idle)
+        if est is None or act is None:
+            continue
+        if active_time.to_seconds(est) <= 0 or active_time.to_seconds(act) <= 0:
+            zero += 1
+            continue
+        usable.append((est, act, r))
+    return usable, zero
+
+
+def class_groups(family, recs, thresholds):
+    """(label, records) of each class of a family, in the order of table.py."""
+    classes = tb.family_table(family, recs, thresholds)[0]
+    groups = {}
+    for r in recs:
+        groups.setdefault(family["class_of"](r), []).append(r)
+    return [(tb.label(c), groups[(c["issue_type"], c["complexity"])]) for c in classes]
+
+
+# ---- the pre-registration draft ----
+
+def read_lines(path):
+    return [json.loads(ln) for ln in Path(path).read_text(encoding="utf-8").splitlines() if ln.strip()]
+
+
+def reason_counts(rows, policy, allowed_repos=None):
+    """Counts per reason of the fixed list of policy.json; an unknown reason, or a repository not in ``allowed_repos``, stops."""
+    counts = dict.fromkeys([*policy["exclusion_reasons"], *policy["rejection_reasons"]], 0)
+    for row in rows:
+        if row["reason"] not in counts:
+            raise BaselineError(f"reason {row['reason']!r} is not on the fixed list of policy.json")
+        if allowed_repos is not None and row["record_key"].split("#")[0] not in allowed_repos:
+            raise BaselineError("a rejects file lists a repository that is not public; it must hold counts only")
+        counts[row["reason"]] += 1
+    return counts
+
+
+def json_text(obj):
+    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"
+
+
+def owner_object(policy_item, **extra):
+    """An owner value of policy.json copied as stored, plus the draft's own fields."""
+    return {**policy_item, **extra}
+
+
+def build_prereg(root, snapshot=None):
+    """The draft pre-registration as a dict. It names no owner value: each acceptance field has ``"value": null``."""
+    root = Path(root).resolve()
+    snapshot = snapshot or latest_snapshot(root)
+    folder = root / "dataset" / snapshot
+    policy, policy_sha, _ = build_dataset.check_policy(root)
+    manifest = ff.load_json(folder / "manifest.json")
+    repos = manifest["repositories"]
+    public = [r for r in repos if r["visibility"] == "public"]
+    other = [r for r in repos if r["visibility"] != "public"]
+    public_names = {r["repository"].lower() for r in public}
+    public_counts = reason_counts(read_lines(folder / "rejects.jsonl"), policy, public_names)
+    if sum(public_counts.values()) != sum(r["excluded"] for r in public):
+        raise BaselineError("rejects.jsonl and the manifest disagree on the number of excluded public records")
+    local = root / "local" / snapshot / "rejects.jsonl"
+    other_excluded = sum(r["excluded"] for r in other)
+    if local.is_file():
+        other_counts = reason_counts(read_lines(local), policy)
+        if sum(other_counts.values()) != other_excluded:
+            raise BaselineError("the local rejects file and the manifest disagree on the number of excluded non-public records")
+        non_public = {"counts_only": True, "repositories": len(other), "included": sum(r["included"] for r in other),
+                      "excluded": other_excluded, "counts_by_reason": other_counts}
+    else:
+        non_public = {"counts_only": True, "repositories": len(other), "included": sum(r["included"] for r in other),
+                      "excluded": other_excluded,
+                      "counts_by_reason": "not available on this host: the local rejects file is not present"}
+    queries = manifest["queries"]
+    raw_hashes = {k: v for k, v in sorted(manifest["source_hashes"].items())
+                  if k.startswith("raw/") and k[len("raw/"):].lower() in public_names}
+    thresholds = policy["idle_thresholds_seconds"]
+    unset = {"owner_value": True, "illustration": None, "value": None, "reason": "no source proposes a value"}
+    return {
+        "schema": "preregistration-draft/1",
+        "status": "draft",
+        "status_note": ("A draft for Clay. It is not a final pre-registration and it chooses no owner value. The measurement "
+                       "script prints 'draft: no verdict' and gives neither a pass nor a fail while any acceptance field has "
+                       "no value or this status is not 'final'. A change after measuring has started makes a new version with "
+                       "a reason."),
+        "snapshot": {"id": snapshot, "raw_data_captured": manifest["raw_data_captured"], "policy_sha256": policy_sha,
+                     "dataset_sha256": build_dataset.file_hash(folder / "dataset.jsonl"),
+                     "manifest_sha256": build_dataset.file_hash(folder / "manifest.json"),
+                     "rejects_sha256": build_dataset.file_hash(folder / "rejects.jsonl")},
+        "sample_rule": {
+            "population": ("One record per closed issue of an in-scope repository (a repository with at least one claim "
+                           "comment) that carries a claim comment with a parseable effort estimate."),
+            "inclusion": ["the issue is closed and was not closed as not planned or as a duplicate",
+                          "the issue has a claim comment that holds the claim marker and an effort estimate in hours",
+                          "the repository is in scope: the claim survey found at least one claim comment there"],
+            "exclusion_reasons_fixed_list": {"excluded": policy["exclusion_reasons"], "rejected": policy["rejection_reasons"]},
+            "data_cutoff": {"basis": "the raw data capture date of the snapshot", "value": manifest["raw_data_captured"]},
+            "replay_inputs": {"issue_list": f"dataset/{snapshot}/dataset.jsonl (record keys)",
+                              "raw_data_hashes": raw_hashes,
+                              "query_text_sha256": build_dataset.sha256_bytes(build_dataset.dumps(queries).encode("utf-8")),
+                              "query_text": f"dataset/{snapshot}/manifest.json, field queries"},
+            "records": {"included_public": sum(r["included"] for r in public), "excluded_public": sum(r["excluded"] for r in public)},
+        },
+        "exclusions": {
+            "public_repositories": {"list_file": f"dataset/{snapshot}/rejects.jsonl",
+                                    "list_sha256": build_dataset.file_hash(folder / "rejects.jsonl"),
+                                    "counts_by_reason": public_counts},
+            "non_public_repositories": non_public,
+        },
+        "arms": [
+            {"id": "arm_0_recorded_estimate", "name": "the recorded claim estimate",
+             "description": ("The effort hours that the claim comment states (after the switch: the estimate stored in the "
+                             "launch entry). It is the reference every other arm is compared with. It states no range."),
+             "can_ship": False, "role": "reference"},
+            {"id": "arm_shipping_rule", "name": "the whole shipping rule, as one arm",
+             "description": ("The class rule that would ship: the p50 of the most specific class key that reaches the sample "
+                             "floor, then coarser keys, then the breakdown total. It is adopted for all classes or for none."),
+             "can_ship": True, "role": "candidate"},
+            {"id": "arm_class_median_alone", "name": "the class median alone",
+             "description": "The median of the class with no fallback. It is reported only and cannot ship.",
+             "can_ship": False, "role": "reported only"},
+        ],
+        "arms_in_requirements_not_named_here": ["the breakdown total as an arm of its own",
+                                                "the probability form of the launch rule (reported only)"],
+        "measures": [
+            {"id": "median_abs_log2_error", "definition": ("The nearest-rank median over records of the absolute value of "
+                      "log2(estimate / measured hours). Zero is a perfect estimate; one is a factor of two off.")},
+            {"id": "share_within_2x", "definition": "The share of records whose estimate and measured hours differ by at most a factor of two, inclusive."},
+            {"id": "share_within_4x", "definition": "The share of records whose estimate and measured hours differ by at most a factor of four, inclusive."},
+            {"id": "signed_log2_bias", "definition": ("The nearest-rank median of log2(estimate / measured hours). Above zero means "
+                      "estimates run high; below zero means they run low.")},
+            {"id": "coverage_p25_p75", "definition": ("The share of records whose measured hours lie inside the stated p25 to p75 "
+                      "range of the record's class. Only an arm that states a range has it; arm zero states none.")},
+            {"id": "launch_agreement", "definition": ("For features only: the share whose launch level from the arm's estimate "
+                      "equals the launch level computed from the measured hours under today's launch rule.")},
+            {"id": "confusion_complex_not_complex", "definition": ("The predicted-versus-actual table on the key complex or "
+                      "not-complex, with the disagreement share. On prospective records it is compared with the confusion cap; "
+                      "on replay it is a sensitivity row only.")},
+        ],
+        "measure_reporting": ("Each measure is reported per arm, per class and at each idle threshold, with n and the thin status "
+                              "at the sample floors that policy.json shows as an illustration."),
+        "idle_thresholds": owner_object(thresholds),
+        "threshold_sensitivity_rule": ("Every decision is computed at each idle threshold of policy.json. A decision that flips "
+                                       "between thresholds is reported as 'threshold-sensitive', and the launch rule does not "
+                                       "change on it."),
+        "evaluation_order": [
+            {"rank": 1, "evaluation": "prospective shadow records", "role": "primary"},
+            {"rank": 2, "evaluation": "rolling-origin replay of past claims", "role": "secondary"},
+            {"rank": 3, "evaluation": "leave-one-out", "role": "sensitivity row of the replay"},
+        ],
+        "evaluation_order_owner_decision": "O-8: the order is a recommendation that Clay decides",
+        "acceptance_rule": ("An arm is adopted only if, at the primary T: its median absolute log2 error beats arm zero's by at "
+                            "least margin M; its bias is closer to zero than arm zero's; its launch agreement is no lower than "
+                            "arm zero's; the predicted-versus-actual disagreement share is at or below the confusion cap; and "
+                            "the number of tested issues whose class reaches the floor meets the minimum evaluable coverage. "
+                            "A missing field forbids a pass."),
+        "acceptance_fields": {
+            "margin_m": {"id": "O-9", **unset},
+            "confusion_cap": {"id": "O-9", **unset},
+            "minimum_evaluable_coverage": {"id": "O-9", **unset},
+            "primary_t": {"id": "O-1", **unset, "choose_from": "idle_thresholds.illustration"},
+        },
+        "standard_allowance": owner_object(policy["standard_allowance"], value=None),
+        "interruption_bound": owner_object(policy["interruption_bound_seconds"]),
+        "sample_floor": owner_object(policy["sample_floor"]),
+    }
+
+
+def load_prereg(path):
+    path = Path(path)
+    if not path.is_file():
+        raise BaselineError(f"the pre-registration file {path} is missing; the baseline refuses to run")
+    return json.loads(path.read_text(encoding="utf-8"))
+
+
+def unset_fields(prereg):
+    """The acceptance fields that have no value (a missing field counts as unset)."""
+    fields = prereg.get("acceptance_fields") or {}
+    return [f for f in ACCEPTANCE_FIELDS if not isinstance(fields.get(f), dict) or fields[f].get("value") is None]
+
+
+def is_draft(prereg):
+    return bool(unset_fields(prereg)) or prereg.get("status") != "final"
+
+
+def verdict_line(prereg):
+    """One line, never a pass or a fail: arm zero is the reference arm, and a draft gets no verdict at all."""
+    return DRAFT_VERDICT if is_draft(prereg) else FINAL_NOTE
+
+
+# ---- the report text ----
+
+TEMPLATE = """# Baseline of arm zero of the back-test
+
+This file reports arm zero of the back-test design for snapshot `{{snapshot}}`. Arm zero is the recorded claim estimate: the effort hours that the claim comment states. Here it is set against the time the work measurably took. Every other arm has to beat arm zero, so this file is the baseline and nothing more. It computes no other arm and gives no verdict: arm zero is the reference, so there is nothing here to judge it against, and the last section says what state the pre-registration is in. It is evidence for Clay, not a decision. It chooses no owner value: the idle thresholds and the sample floors are shown as illustrations, side by side.
+
+Every number in this file was written by `.dev/estimation/tools/backtest_baseline.py` from the snapshot files. The text is filled in from the computed figures by the same script, and a machine check fails on any number the script did not produce and on any figure that lacks its n, its source file or its thin status.
+
+```text
+uv run python -I .dev/estimation/tools/backtest_baseline.py draft
+uv run python -I .dev/estimation/tools/backtest_baseline.py report
+uv run python -I .dev/estimation/tools/backtest_baseline.py check
+```
+
+## Scope and how to read the figures
+
+- Population: the records of the snapshot that belong to public repositories. Records of non-public repositories are never in a figure and appear only as a count, next with its n.
+{{population}}
+- Every figure states n (the number of records or rows behind it), the file or table it was computed from, and its thin status at the illustration floors {{floors}}, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is {{n_only}} or less, and no figure of the measures is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
+- Idle thresholds ({{thresholds}} seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time, from session transcripts, and exist only for records whose transcript coverage is complete. Elapsed hours are wall-clock time, an upper bound of effort and never effort. They do not depend on an idle threshold, so their rows name none.
+- The error of one record is log2 of the estimate divided by the measured hours. It is zero for a perfect estimate, one when the estimate is double the measured hours, and minus one when it is half. The median absolute error and the bias are nearest-rank medians (the lower middle value when n is even). The share within a factor of two, or of four, counts the records whose estimate and measured hours differ by at most that factor, the factor itself included. A bias above zero means estimates run high, below zero that they run low.
+- The overhead components are the human wait, the interruptions and the downtime between sessions, as the dataset defines them. Other idle time is not overhead and is not added. Overhead exists only for records with complete coverage. UNVERIFIED: a long wait for a tool can be counted as a human wait, because the content of messages may not be read.
+- A record whose measured hours are zero has no logarithm and is left out of the measures:
+{{dropped}}
+
+Checks that the inputs are the ones the manifest names:
+
+{{integrity}}
+
+## Arm zero against elapsed hours
+
+Elapsed hours run from the resolved start of the claim to the merge of the last linked pull request, or to the close of the issue. They are an upper bound of effort, so an estimate below them is not an error of the estimate. A record with no merge end (a close-only issue, or an ambiguous link) has no row at the merge end.
+
+{{elapsed_tables}}
+
+## Arm zero against active hours, and against active hours plus overhead
+
+For each class and idle threshold the two bases are printed on adjacent rows: active hours, and active hours plus the three overhead components. Both rest on the same records, those with complete transcript coverage, so n is the same on both rows.
+
+{{active_tables}}
+
+## Launch agreement for features
+
+The launch level follows today's rule: a complex feature gets `worktree`; a simple or medium feature gets `full` at or under the {{line_hours}}-hour line and `worktree` above it. The level from the estimate uses the claim estimate. The level computed from actual time uses the same recorded complexity word with the measured hours in place of the estimate. The two levels can therefore differ only for a simple or medium feature whose estimate and measured hours lie on different sides of the line. The line is a fact of today's rule, not a value proposed here; the cutoff is an owner decision (O-10). Only records whose issue type is Feature are counted.
+
+{{launch}}
+
+## Recorded complexity against complexity at merge
+
+Arm zero also predicts a complexity: the recorded word complex predicts complex, and simple or medium predicts not-complex. The actual is the structural word that the path classifier gives from the paths of the merged pull requests. This table is a replay row and a sensitivity row only. The design computes the confusion table and its cap on prospective records, which hold the paths predicted at claim time, and none exist yet. A record with no linked merged pull request and no flag label has no structural word and is left out.
+
+{{confusion}}
+
+## Coverage of the p25 to p75 range
+
+{{coverage}}
+
+## Where only a few records exist
+
+{{few_text}}
+
+{{few_rows}}
+
+## What cannot be compared yet
+
+There are no prospective shadow records: no claim has yet written the shadow lines that the design makes the primary evaluation. So these comparisons cannot be made:
+
+- The primary evaluation of any arm. It needs prospective shadow records, and none exist.
+- The whole shipping rule and the class median alone against arm zero. They need class tables built only from issues that ended before each tested claim, and a shipped rule that does not exist yet. This script computes arm zero only; a rolling-origin replay of the other arms is the secondary evaluation and is not computed here.
+- The breakdown total, which needs the estimate agent that has not been built.
+- The confusion cap. The table above is a replay row; the cap is applied to prospective records.
+- Coverage of the p25 to p75 range for any arm. Arm zero states no range, and the other arms do not exist yet.
+- Any acceptance decision. The margin M, the confusion cap, the minimum evaluable coverage and the primary T are owner values that Clay has not set.
+
+## State of the pre-registration
+
+{{prereg_state}}
+"""
+
+
+def stated(value, population, source, floors):
+    return ff.fig(value, population, source, floors)
+
+
+def family_label(family, policy):
+    return " plus ".join(k.replace("_", " ") for k in policy["class_keys"][family["name"]])
+
+
+def row_cells(m):
+    """The four figure cells of a measure row; ``n only`` in place of every figure for a small n."""
+    if m["n"] <= tb.N_ONLY:
+        return ["n only"] * 4
+    return [tb.fmt(m["median_abs_log2"]), ff.pct(m["within_2"], m["n"]), ff.pct(m["within_4"], m["n"]), tb.fmt(m["median_signed_log2"])]
+
+
+def build_rows(groups, figs, bases, idles):
+    """Measure rows: class by class, and for every idle threshold the bases on adjacent rows (``idles`` None: no threshold)."""
+    rows, zero_pairs = [], 0
+    for label, group in groups:
+        for idle in idles:
+            for basis, _ in bases:
+                pairs, zero = pairs_of(group, figs, basis, idle)
+                zero_pairs += zero
+                rows.append({"class": label, "basis": basis, "idle": idle, "records": group, "zero": zero,
+                             "total": len(pairs) + zero, **measures([(e, a) for e, a, _ in pairs])})
+    return rows, zero_pairs
+
+
+def measure_table(rows, with_idle, floors, ftext, ds, title):
+    """A markdown block: heading, Source line, table of the rows with n >= 1, and a stated line for the classes left out."""
+    headers = ["Class", *(["Idle seconds"] if with_idle else []), "Basis", "n", f"Thin status of n (floors {ftext})",
+               "Median abs log2 error", "Within 2x (percent)", "Within 4x (percent)", "Median signed log2 (bias)"]
+    body = [[r["class"], *([r["idle"]] if with_idle else []), BASIS_LABEL[r["basis"]], r["n"], ff.status(r["n"], floors), *row_cells(r)]
+            for r in rows if r["n"] >= 1]
+    left = {}
+    for r in rows:
+        if r["n"] == 0:
+            left.setdefault(f"{r['class']} on {BASIS_LABEL[r['basis']]}", r["records"])
+    lines = [f"### {title}", "", f"Source: `{ds}`, the field `claim_estimate_hours` against the measured hours of the same records.", "",
+             *ff.table_lines(headers, body), ""]
+    if left:
+        records = list({r["record_key"]: r for group in left.values() for r in group}.values())
+        lines += [stated("Rows with no record that has a measured value, so no row is printed: " + "; ".join(left),
+                         records, ds, floors), ""]
+    return lines
+
+
+def compute(root, snapshot=None):
+    """All figures of the report: ``{"meta": ..., "text": {placeholder: text}}`` (text holds every number)."""
+    root = Path(root).resolve()
+    snapshot = snapshot or latest_snapshot(root)
+    folder = root / "dataset" / snapshot
+    policy, policy_sha, _ = build_dataset.check_policy(root)
+    manifest = ff.load_json(folder / "manifest.json")
+    if manifest["snapshot_id"] != snapshot or manifest["policy_sha256"] != policy_sha:
+        raise BaselineError(f"{folder}: the manifest does not match policy.json or the folder name")
+    recs = tb.load(folder / "dataset.jsonl")
+    public = {r["repository"].lower() for r in manifest["repositories"] if r["visibility"] == "public"}
+    if any(r["repo"].lower() not in public for r in recs):
+        raise BaselineError("the dataset holds a record of a repository that is not public; only public records may be reported")
+    floors = list(policy["sample_floor"]["illustration"])
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    bound = policy["interruption_bound_seconds"]["illustration"]
+    ftext = ff.floors_text(floors)
+    ds, mf = f"dataset/{snapshot}/dataset.jsonl", f"dataset/{snapshot}/manifest.json"
+    tj, pr = f"dataset/{snapshot}/table.json", PREREG_FILE
+    figs = {r["record_key"]: tb.figures(r, thresholds) for r in recs}
+    non_public = ff.counted(sum(r["included"] for r in manifest["repositories"] if r["visibility"] != "public"), "non-public record")
+    text = {"snapshot": snapshot, "floors": ftext, "thresholds": ", ".join(str(t) for t in thresholds), "n_only": str(tb.N_ONLY),
+            "line_hours": str(ff.LINE_HOURS)}
+    text["population"] = "\n".join([
+        "  - " + stated(f"Records of public repositories in this snapshot: {len(recs)}", recs, ds, floors),
+        "  - " + stated(f"Records of non-public repositories, held back so that no figure of them is stored here: {len(non_public)}",
+                        non_public, mf, floors)])
+    table_path = folder / "table.json"
+    lines = []
+    if table_path.is_file():
+        same = build_dataset.dumps(tb.build_table(recs, policy, manifest)) + "\n" == table_path.read_text(encoding="utf-8")
+        if not same:
+            raise BaselineError("table.json does not equal the table rebuilt from dataset.jsonl")
+        lines.append("- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.")
+    lines.append("- The manifest holds the hash of the `policy.json` in force: yes.")
+    text["integrity"] = "\n".join(lines)
+
+    # classes, per family
+    families = [f for f in tb.FAMILIES if "applies" not in f or f["applies"](recs)]
+    elapsed_lines, active_lines, all_rows, zero_total, pair_total = [], [], [], 0, 0
+    for k, family in enumerate(families):
+        groups = ([(POOLED, recs)] if k == 0 else []) + class_groups(family, recs, thresholds)
+        title = f"By {family_label(family, policy)}"
+        er, _ = build_rows(groups, figs, ELAPSED_BASES, [None])
+        ar, _ = build_rows(groups, figs, ACTIVE_BASES, thresholds)
+        for rows in (er, ar):
+            all_rows += [dict(r, family=family_label(family, policy)) for r in rows]
+        if k == 0:  # the pooled rows hold every record once per basis, so they give the totals
+            zero_total += sum(r["zero"] for r in er + ar if r["class"] == POOLED)
+            pair_total += sum(r["total"] for r in er + ar if r["class"] == POOLED)
+        elapsed_lines += measure_table(er, False, floors, ftext, ds, title)
+        active_lines += measure_table(ar, True, floors, ftext, ds, title)
+    text["elapsed_tables"] = "\n".join(elapsed_lines).rstrip("\n")
+    text["active_tables"] = "\n".join(active_lines).rstrip("\n")
+    text["dropped"] = "  - " + stated(
+        f"Pairs of a record and a basis left out for measured hours of zero: {zero_total} of {pair_total}",
+        [None] * pair_total, ds, floors)
+
+    # launch agreement for features
+    feats = [r for r in recs if r["issue_type"] == "Feature" and r["claim_complexity"] in WORDS]
+    launch_groups = [("Feature / all words", feats), *[(f"Feature / {w}", [r for r in feats if r["claim_complexity"] == w]) for w in WORDS]]
+    launch_rows = []
+    for label, group in launch_groups:
+        for basis, idle in [(b, None) for b, _ in ELAPSED_BASES] + [(b, t) for t in thresholds for b, _ in ACTIVE_BASES]:
+            pairs, _ = pairs_of(group, figs, basis, idle)
+            if not pairs:
+                continue
+            levels = [(launch_level(r["issue_type"], r["claim_complexity"], e), launch_level(r["issue_type"], r["claim_complexity"], a))
+                      for e, a, r in pairs]
+            agree = sum(p == q for p, q in levels)
+            launch_rows.append([label, BASIS_LABEL[basis], idle if idle else "none", len(pairs), ff.status(len(pairs), floors),
+                                "n only" if len(pairs) <= tb.N_ONLY else ff.pct(agree, len(pairs)),
+                                sum(p == FULL and q == WORKTREE for p, q in levels), sum(p == WORKTREE and q == FULL for p, q in levels)])
+    text["launch"] = "\n".join([
+        f"Source: `{ds}`, the fields `issue_type`, `claim_complexity` and `claim_estimate_hours` against the measured hours of the same records.", "",
+        *ff.table_lines(["Class", "Basis", "Idle seconds", "n", f"Thin status of n (floors {ftext})", "Agreement (percent)",
+                         "Estimate full, actual worktree", "Estimate worktree, actual full"], launch_rows)])
+
+    # complex or not-complex
+    structural = [r for r in recs if r.get("subsystems") and r["subsystems"].get("structural") and predicted_word(r["claim_complexity"])]
+    if len(structural) == 0 or not all(r.get("subsystems") for r in recs):
+        text["confusion"] = ("This table cannot be made for this snapshot: its records do not all carry the structural word that "
+                             "the path classifier writes.")
+    else:
+        kinds = [r["issue_type"] for r in structural]
+        types = sorted({t for t in kinds if t}) + (["no type"] if None in kinds else [])
+        rows = []
+        for label in ["All issue types", *types]:
+            group = [r for r in structural if label == "All issue types" or (r["issue_type"] or "no type") == label]
+            cell = {(p, a): 0 for p in ("complex", "not-complex") for a in ("complex", "not-complex")}
+            for r in group:
+                cell[(predicted_word(r["claim_complexity"]), r["subsystems"]["structural"])] += 1
+            n = len(group)
+            wrong = cell[("complex", "not-complex")] + cell[("not-complex", "complex")]
+            rows.append([label, n, ff.status(n, floors), cell[("complex", "complex")], cell[("complex", "not-complex")],
+                         cell[("not-complex", "complex")], cell[("not-complex", "not-complex")],
+                         "n only" if n <= tb.N_ONLY else ff.pct(wrong, n)])
+        kept = {r["record_key"] for r in structural}
+        left_out = [r for r in recs if r["record_key"] not in kept]
+        text["confusion"] = "\n".join([
+            f"Source: `{ds}`, the fields `claim_complexity` and `subsystems` of the same records.", "",
+            *ff.table_lines(["Issue type", "n", f"Thin status of n (floors {ftext})", "Predicted complex, actual complex",
+                             "Predicted complex, actual not-complex", "Predicted not-complex, actual complex",
+                             "Predicted not-complex, actual not-complex", "Disagreement (percent)"], rows), "",
+            stated(f"Records left out because they have no structural word: {len(left_out)} of {len(recs)}", recs, ds, floors)])
+
+    text["coverage"] = "\n".join([
+        "Coverage is the share of records whose measured hours lie inside the stated range. The recorded claim estimate is one number "
+        "and states no range, so coverage cannot be computed for arm zero; the measure is written and tested, and waits for an arm "
+        "that states a range.", "",
+        stated("Records whose recorded claim estimate is one number, so that no p25 to p75 range is stated: "
+               f"{sum(estimate_of(r) is not None for r in recs)} of {len(recs)}", recs, ds, floors)])
+
+    # where only a few records exist
+    complete = [r for r in recs if r["active_coverage"] == "complete"]
+    few, seen = [], set()
+    for r in all_rows:
+        key = (r["family"], r["class"], r["basis"])
+        if key in seen:
+            continue
+        seen.add(key)
+        same = [x for x in all_rows if (x["family"], x["class"], x["basis"]) == key]
+        n = min(x["n"] for x in same)
+        if 1 <= n <= tb.N_ONLY:
+            few.append([r["family"], r["class"], BASIS_LABEL[r["basis"]], n, ff.status(n, floors)])
+    text["few_text"] = "\n".join([
+        "- " + stated(f"Public records with complete coverage, the whole sample behind every active hours row: {len(complete)}",
+                      complete, ds, floors),
+        "- " + stated(f"Public records of features with complete coverage, the sample behind the launch rows on active hours: "
+                      f"{sum(1 for r in feats if r['active_coverage'] == 'complete')}",
+                      [r for r in feats if r["active_coverage"] == "complete"], ds, floors),
+        "", "Every class row against active hours rests on a part of that sample, so most are thin at every floor. The rows below have "
+        "n of two or less, so no figure is printed for them in the tables above. For the active bases n is the smallest n over "
+        "the idle thresholds."])
+    text["few_rows"] = "\n".join(
+        [f"Source: `{ds}`, the rows of the tables above with n of {tb.N_ONLY} or less.", "",
+         *ff.table_lines(["Family", "Class", "Basis", "n", f"Thin status of n (floors {ftext})"], few)]
+        if few else ["No row of the tables above has so few records."])
+
+    # the draft state
+    prereg = load_prereg(root / PREREG_FILE)
+    missing = unset_fields(prereg)
+    names = {"margin_m": "margin M", "confusion_cap": "confusion cap",
+             "minimum_evaluable_coverage": "minimum evaluable coverage", "primary_t": "primary T"}
+    if is_draft(prereg):
+        text["prereg_state"] = " ".join([
+            f"The pre-registration `{pr}` is a draft: its acceptance fields without a value are "
+            + (", ".join(names[f] for f in missing) or "none") + ". Its sample rule, arms, measures, threshold rule and evaluation "
+            "order are named, and its owner values carry no chosen value.",
+            f"While it is a draft, `backtest_baseline.py report` and `backtest_baseline.py verdict` print `{DRAFT_VERDICT}` and give "
+            "neither a pass nor a fail. Arm zero is the reference arm; no arm is judged against it in this file."])
+    else:
+        text["prereg_state"] = (f"The pre-registration `{pr}` is marked final and every acceptance field has a value. Arm zero is the "
+                                "reference arm; no arm is judged against it in this file.")
+    meta = {"snapshot_id": snapshot, "extractor": EXTRACTOR, "floors": floors, "thresholds": thresholds,
+            "interruption_bound_seconds": bound, "line_hours": ff.LINE_HOURS, "n_only": tb.N_ONLY, "records_public": len(recs),
+            "source_files": [ds, mf, tj, pr]}
+    return {"meta": meta, "text": text}
+
+
+def render(figures):
+    return ff.render(figures, TEMPLATE)
+
+
+def check_report(report_text, figures):
+    """Problems of the report file: the lint of the findings file plus byte equality with a fresh render."""
+    problems = ff.check(report_text, figures, TEMPLATE)
+    if report_text != render(figures):
+        problems.append("the file differs from the rendering of the computed figures")
+    return problems
+
+
+# ---- command line ----
+
+def main(argv=None, root=None):
+    argv = list(sys.argv[1:] if argv is None else argv)
+    root = Path(root) if root else Path(__file__).resolve().parents[1]
+    command = argv[0] if argv else "report"
+    prereg_path = Path(argv[argv.index("--prereg") + 1]) if "--prereg" in argv else root / PREREG_FILE
+    out = root / "evidence" / REPORT_FILE
+    try:
+        if command == "draft":
+            draft = build_prereg(root)
+            prereg_path.write_text(json_text(draft), encoding="utf-8")
+            print(f"pre-registration draft of snapshot {draft['snapshot']['id']} written to {prereg_path.name}")
+            return 0
+        if command == "verdict":
+            print(verdict_line(load_prereg(prereg_path)))
+            return 0
+        if command == "report":
+            figures = compute(root)
+            out.parent.mkdir(parents=True, exist_ok=True)
+            out.write_text(render(figures), encoding="utf-8")
+            print(f"arm zero of snapshot {figures['meta']['snapshot_id']}: report written to evidence/{REPORT_FILE}")
+            print(verdict_line(load_prereg(prereg_path)))
+            return 0
+        if command == "check":
+            figures = compute(root)
+            problems = check_report(out.read_text(encoding="utf-8"), figures)
+            draft = build_prereg(root)
+            fresh = json_text(draft)
+            stored = prereg_path.read_text(encoding="utf-8")
+            if fresh != stored:
+                a, b = json.loads(stored), draft
+                if not isinstance(draft["exclusions"]["non_public_repositories"]["counts_by_reason"], str):
+                    problems.append(f"{prereg_path.name} differs from a fresh draft")
+                else:  # the local rejects file is absent on this host: compare everything else
+                    a["exclusions"].pop("non_public_repositories", None)
+                    b["exclusions"].pop("non_public_repositories", None)
+                    if a != b:
+                        problems.append(f"{prereg_path.name} differs from a fresh draft")
+            if not stored.endswith("\n") or stored.endswith("\n\n") or any(ln != ln.rstrip() for ln in stored.splitlines()):
+                problems.append(f"{prereg_path.name} does not end with exactly one newline or has trailing spaces")
+            print(f"machine check: {len(problems)} problems")
+            for p in problems:
+                print(f"  {p}")
+            return 1 if problems else 0
+    except BaselineError as exc:
+        print(f"refused: {exc}")
+        return 2
+    print("usage: backtest_baseline.py draft|report|check|verdict [--prereg <file>]")
+    return 2
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/.dev/estimation/tools/test_backtest_baseline.py b/.dev/estimation/tools/test_backtest_baseline.py
new file mode 100644
index 000000000..56419f154
--- /dev/null
+++ b/.dev/estimation/tools/test_backtest_baseline.py
@@ -0,0 +1,515 @@
+import itertools
+import json
+import re
+import shutil
+from datetime import datetime, timedelta
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import backtest_baseline as bb
+from tools import build_dataset as bd
+from tools import findings_figures as ff
+from tools import table as tb
+
+ESTIMATION = Path(__file__).resolve().parents[1]
+POLICY = json.loads((ESTIMATION / "policy.json").read_text())
+THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]
+FLOORS = POLICY["sample_floor"]["illustration"]
+SID = "abc123def456"
+D = Decimal
+EM_DASH = chr(0x2014)
+MUTATIONS = itertools.count()
+
+
+def dec(x):
+    return D(str(x)).quantize(tb.Q)
+
+
+def stamp(hours):
+    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+# ---- the measures, by hand ----
+
+def test_log2_factor_on_hand_computed_pairs():
+    assert bb.log2_factor(8, 2) == D("2.000000")      # a factor of 4 high
+    assert bb.log2_factor(2, 8) == D("-2.000000")     # a factor of 4 low
+    assert bb.log2_factor(1, 4) == D("-2.000000")
+    assert bb.log2_factor(3, 3) == D("0.000000") and str(bb.log2_factor(3, 3)) == "0.000000"  # never "-0.000000"
+    assert bb.log2_factor("0.5", 1) == D("-1.000000")
+    assert bb.log2_factor(3, 2) == D("0.584963")      # log2(1.5)
+    assert bb.log2_factor(1, 5) == D("-2.321928")     # log2(0.2)
+    assert bb.log2_factor("0.25", 8) == D("-5.000000")
+
+
+@pytest.mark.parametrize("estimate,actual", [(0, 1), (1, 0), (-1, 2), (2, "-3")])
+def test_log2_factor_refuses_hours_that_are_not_above_zero(estimate, actual):
+    with pytest.raises(ValueError):
+        bb.log2_factor(estimate, actual)
+
+
+def test_within_factor_is_inclusive_and_exact():
+    assert bb.within_factor(2, 1, 2) and bb.within_factor(1, 2, 2)           # exactly a factor of two
+    assert not bb.within_factor(D("2.000001"), 1, 2) and not bb.within_factor(1, D("2.000001"), 2)
+    assert bb.within_factor(8, 2, 4) and bb.within_factor(2, 8, 4)           # exactly a factor of four
+    assert not bb.within_factor(5, 1, 4)
+    assert bb.within_factor(3, 3, 2)
+
+
+def test_measures_on_five_hand_computed_pairs():
+    # |log2|: 2, 2, 0, 0.584963, 2.321928 (sorted 0, 0.584963, 2, 2, 2.321928); signed sorted -2.321928, -2, 0, 0.584963, 2
+    m = bb.measures([(8, 2), (2, 8), (3, 3), (3, 2), (1, 5)])
+    assert m["n"] == 5
+    assert m["median_abs_log2"] == D("2.000000")
+    assert m["within_2"] == 2          # (3,3) and (3,2) only
+    assert m["within_4"] == 4          # a ratio of exactly four counts; (1,5) is a factor of five
+    assert m["median_signed_log2"] == D("0.000000")
+
+
+def test_signed_bias_sign_and_even_n_takes_the_lower_middle_value():
+    high = bb.measures([(8, 2), (4, 2), (2, 1)])               # always above the actual
+    assert high["median_signed_log2"] == D("1.000000") and high["median_abs_log2"] == D("1.000000")
+    low = bb.measures([(1, 4), (2, 4), (1, 2)])                # always below
+    assert low["median_signed_log2"] == D("-1.000000") and low["median_abs_log2"] == D("1.000000")
+    even = bb.measures([(2, 1), (4, 1)])                       # logs 1 and 2: nearest rank floor((2-1)*0.5) = element 0
+    assert even["median_abs_log2"] == D("1.000000") and even["median_signed_log2"] == D("1.000000")
+
+
+def test_measures_with_no_pairs():
+    m = bb.measures([])
+    assert m["n"] == 0 and m["median_abs_log2"] is None and m["within_2"] == 0 and m["median_signed_log2"] is None
+
+
+def test_coverage_counts_actuals_inside_the_range_inclusive():
+    rows = [(1, 3, 2), (1, 3, 3), (1, 3, "3.5"), (2, 2, 2), (5, 6, 4)]
+    assert bb.coverage(rows) == {"n": 5, "inside": 3}
+    assert bb.coverage([]) == {"n": 0, "inside": 0}
+    with pytest.raises(ValueError):
+        bb.coverage([(4, 2, 3)])
+
+
+def test_launch_level_follows_todays_rule_in_whole_seconds():
+    assert bb.launch_level("Feature", "complex", 1) == "worktree"
+    assert bb.launch_level("Feature", "complex", 100) == "worktree"
+    assert bb.launch_level("Feature", "simple", 16) == "full"           # at the line
+    assert bb.launch_level("Feature", "medium", D("16.0001")) == "full"  # 57600.36 s floors to 57600
+    assert bb.launch_level("Feature", "medium", D("16.000278")) == "worktree"
+    assert bb.launch_level("Feature", "medium", 17) == "worktree"
+    assert bb.launch_level("Bug", "simple", 1) is None and bb.launch_level(None, "simple", 1) is None
+    assert bb.launch_level("Feature", "weird", 1) is None and bb.launch_level("Feature", "simple", None) is None
+
+
+def test_predicted_word_maps_the_recorded_word_to_the_structural_key():
+    assert [bb.predicted_word(w) for w in ("complex", "medium", "simple", "other", None)] == ["complex", "not-complex", "not-complex", None, None]
+
+
+# ---- fixture snapshot ----
+
+def rec(n, est=8, merge=2, close=3, active=None, wait=0, intr=0, down=0, itype="Feature", word="medium", entries=1, repo="o/pub"):
+    """A record that starts at hour 0; ``merge`` None is a close-only record; ``active`` None is partial coverage."""
+    complete = active is not None
+
+    def per(field, value):
+        return [{"idle_seconds": T, field: dec(value) if complete else None} for T in THRESHOLDS]
+
+    return {
+        "schema_version": "1", "record_key": f"{repo}#{n}", "repo": repo, "issue_number": n, "issue_type": itype, "claim_complexity": word,
+        "claim_estimate_hours": None if est is None else dec(est), "start_at": stamp(0), "closed_at": stamp(close),
+        "end_at": stamp(close if merge is None else merge), "end_kind": "close" if merge is None else "last-linked-pr-merge",
+        "elapsed_hours": dec(close if merge is None else merge), "active_coverage": "complete" if complete else "partial",
+        "active_hours_by_threshold": [{"idle_seconds": T, "union_hours": dec(active) if complete else None,
+                                       "summed_hours": dec(active) if complete else None} for T in THRESHOLDS],
+        "human_wait_hours_by_threshold": per("hours", wait), "interruption_hours_by_threshold": per("hours", intr),
+        "downtime_hours_by_threshold": per("hours", down),
+        "subsystems": {"basis": "paths", "entry_count": entries, "flag_labels": [], "structural": "complex" if entries >= 2 else "not-complex"},
+    }
+
+
+def population():
+    """Five features with estimates 8, 2, 4, 6, 3 against merge hours 2, 8, 4, 3, 6 (hand-computed in the tests below)."""
+    return [
+        rec(1, est=8, merge=2, close=3, active=2, wait=1, intr=0, down=1, word="medium", entries=1),   # log2 = 2
+        rec(2, est=2, merge=8, close=9, active=4, wait=0, intr=0, down=0, word="simple", entries=2),   # -2
+        rec(3, est=4, merge=4, close=5, word="complex", entries=2),                                    # 0
+        rec(4, est=6, merge=3, close=4, word="medium", entries=1),                                     # 1
+        rec(5, est=3, merge=6, close=7, word="simple", entries=1),                                     # -1
+        rec(6, est=5, merge=None, close=10, itype="Bug", word="simple", entries=1),                    # close-only
+        rec(7, est=None, merge=2, close=3, itype=None, word="medium", entries=1),                      # a range: no numeric estimate
+    ]
+
+
+def reject_rows(repo, reasons):
+    return "".join(json.dumps({"record_key": f"{repo}#{i}", "kind": "excluded", "reason": r, "detail": "", "locator": ""}) + "\n"
+                   for i, r in enumerate(reasons, 1))
+
+
+def make_root(tmp_path, recs=None, sid=SID, input_snapshot=None, local=True):
+    recs = population() if recs is None else recs
+    root = tmp_path / "estimation"
+    folder = root / "dataset" / sid
+    folder.mkdir(parents=True)
+    shutil.copy(ESTIMATION / "policy.json", root / "policy.json")
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
+    manifest = {"snapshot_id": sid, "policy_sha256": digest, "raw_data_captured": "2026-01-02", "input_snapshot": input_snapshot,
+                "queries": {"o/pub": {"issues": ["gh api repos/<repo>/issues --method GET"]}},
+                "source_hashes": {"raw/o/pub": "aa", "raw/o/priv": "bb", "survey-local.json": "cc", "survey.json": "dd"},
+                "repositories": [{"repository": "o/pub", "visibility": "public", "included": len(recs), "excluded": 3},
+                                 {"repository": "o/priv", "visibility": "non_public", "included": 4, "excluded": 2}]}
+    (folder / "manifest.json").write_text(json.dumps(manifest))
+    (folder / "dataset.jsonl").write_text(bd.jsonl(recs))
+    (folder / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment", "not-planned", "not-planned"]))
+    if local:
+        (root / "local" / sid).mkdir(parents=True)
+        (root / "local" / sid / "rejects.jsonl").write_text(reject_rows("o/priv", ["no-claim-comment", "duplicate"]))
+    return root
+
+
+def drafted(tmp_path, **kw):
+    root = make_root(tmp_path, **kw)
+    assert bb.main(["draft"], root=root) == 0
+    return root
+
+
+# ---- the snapshot ----
+
+def test_latest_snapshot_is_the_one_no_other_snapshot_names_as_input(tmp_path):
+    root = make_root(tmp_path, sid="aaaaaaaaaaaa")
+    second = root / "dataset" / "bbbbbbbbbbbb"
+    second.mkdir()
+    first = json.loads((root / "dataset" / "aaaaaaaaaaaa" / "manifest.json").read_text())
+    (second / "manifest.json").write_text(json.dumps({**first, "snapshot_id": "bbbbbbbbbbbb", "input_snapshot": "aaaaaaaaaaaa"}))
+    (second / "dataset.jsonl").write_text("")
+    assert bb.latest_snapshot(root) == "bbbbbbbbbbbb"
+    (root / "dataset" / "pending").mkdir()   # a folder without a manifest is not a snapshot
+    assert bb.latest_snapshot(root) == "bbbbbbbbbbbb"
+
+
+def test_latest_snapshot_without_any_snapshot_stops(tmp_path):
+    (tmp_path / "dataset").mkdir()
+    with pytest.raises(bb.BaselineError):
+        bb.latest_snapshot(tmp_path)
+
+
+def test_the_live_latest_snapshot_is_found():
+    assert (ESTIMATION / "dataset" / bb.latest_snapshot(ESTIMATION) / "dataset.jsonl").is_file()
+
+
+def test_pairs_skip_records_without_both_numbers_and_count_zero_hours():
+    recs = [rec(1, est=8, merge=2), rec(2, est=None, merge=2), rec(3, est=4, merge=None), rec(4, est=4, merge=0, close=1), rec(5, est=1, merge=1)]
+    figs = {r["record_key"]: tb.figures(r, THRESHOLDS) for r in recs}
+    usable, zero = bb.pairs_of(recs, figs, "merge")
+    assert [(e, a) for e, a, _ in usable] == [(D(8), dec(2)), (D(1), dec(1))]
+    assert zero == 1                                          # record 4: merge at hour 0
+    usable, _ = bb.pairs_of(recs, figs, "close")
+    assert len(usable) == 4                                   # every record with a numeric estimate and a close
+
+
+def test_overhead_basis_adds_exactly_the_three_components_and_not_other_idle():
+    r = rec(1, est=8, merge=10, close=10, active=2, wait=1, intr="0.5", down="0.25")
+    fig = tb.figures(r, THRESHOLDS)
+    assert bb.actual_of(fig, "active", 900) == dec(2)
+    assert bb.actual_of(fig, "overhead", 900) == dec("3.75")
+    r["other_idle_hours_by_threshold"] = [{"idle_seconds": T, "hours": dec(99)} for T in THRESHOLDS]
+    assert bb.actual_of(tb.figures(r, THRESHOLDS), "overhead", 900) == dec("3.75")
+    assert bb.actual_of(tb.figures(rec(2, active=None), THRESHOLDS), "overhead", 900) is None
+
+
+# ---- the draft pre-registration ----
+
+def test_draft_acceptance_fields_are_owner_values_with_no_illustration_and_no_value(tmp_path):
+    draft = bb.build_prereg(make_root(tmp_path))
+    assert set(draft["acceptance_fields"]) == set(bb.ACCEPTANCE_FIELDS)
+    for name, item in draft["acceptance_fields"].items():
+        assert item["owner_value"] is True and item["illustration"] is None and item["value"] is None, name
+        assert item["reason"] == "no source proposes a value"
+    assert draft["status"] == "draft"
+
+
+def test_draft_names_the_allowance_and_the_interruption_bound_as_the_policy_does(tmp_path):
+    draft = bb.build_prereg(make_root(tmp_path))
+    allowance = draft["standard_allowance"]
+    assert allowance["id"] == "A-5" and allowance["owner_value"] is True and allowance["illustration"] is None
+    assert allowance["value"] is None and allowance["illustration_rule"] == POLICY["standard_allowance"]["illustration_rule"]
+    bound = draft["interruption_bound"]
+    assert bound["id"] == "A-4" and bound["owner_value"] is True and bound["illustration"] == 7200
+    assert bound == POLICY["interruption_bound_seconds"]
+    assert draft["idle_thresholds"]["illustration"] == THRESHOLDS and draft["sample_floor"]["illustration"] == FLOORS
+
+
+def test_draft_names_arms_measures_order_and_threshold_rule(tmp_path):
+    draft = bb.build_prereg(make_root(tmp_path))
+    assert [a["id"] for a in draft["arms"]] == ["arm_0_recorded_estimate", "arm_shipping_rule", "arm_class_median_alone"]
+    assert draft["arms"][2]["can_ship"] is False and draft["arms"][2]["role"] == "reported only"
+    assert [m["id"] for m in draft["measures"]] == [
+        "median_abs_log2_error", "share_within_2x", "share_within_4x", "signed_log2_bias", "coverage_p25_p75", "launch_agreement",
+        "confusion_complex_not_complex"]
+    assert [(e["rank"], e["role"]) for e in draft["evaluation_order"]] == [(1, "primary"), (2, "secondary"), (3, "sensitivity row of the replay")]
+    assert "threshold-sensitive" in draft["threshold_sensitivity_rule"]
+
+
+def test_draft_exclusion_counts_per_reason_come_from_the_rejects_files(tmp_path):
+    draft = bb.build_prereg(make_root(tmp_path))
+    public = draft["exclusions"]["public_repositories"]["counts_by_reason"]
+    assert public["no-claim-comment"] == 1 and public["not-planned"] == 2 and sum(public.values()) == 3
+    assert list(public) == [*POLICY["exclusion_reasons"], *POLICY["rejection_reasons"]]    # the fixed list, zeros included
+    other = draft["exclusions"]["non_public_repositories"]
+    assert other["counts_only"] is True and other["counts_by_reason"]["duplicate"] == 1 and sum(other["counts_by_reason"].values()) == 2
+    assert other["included"] == 4 and other["excluded"] == 2
+
+
+def test_draft_holds_no_non_public_name_or_record_key(tmp_path):
+    text = bb.json_text(bb.build_prereg(make_root(tmp_path)))
+    assert "o/priv" not in text and "priv" not in text
+    assert "o/pub#" not in text and "record_key" not in text
+
+
+def test_draft_without_the_local_rejects_file_says_so_and_keeps_the_manifest_totals(tmp_path):
+    other = bb.build_prereg(make_root(tmp_path, local=False))["exclusions"]["non_public_repositories"]
+    assert other["excluded"] == 2 and isinstance(other["counts_by_reason"], str) and "not available" in other["counts_by_reason"]
+
+
+def test_draft_refuses_a_reason_outside_the_fixed_list_and_a_non_public_key_in_the_public_file(tmp_path):
+    root = make_root(tmp_path)
+    folder = root / "dataset" / SID
+    (folder / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment", "made-up", "not-planned"]))
+    with pytest.raises(bb.BaselineError, match="fixed list"):
+        bb.build_prereg(root)
+    (folder / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment", "not-planned"]) + reject_rows("o/priv", ["duplicate"]))
+    with pytest.raises(bb.BaselineError, match="not public"):
+        bb.build_prereg(root)
+
+
+def test_draft_refuses_counts_that_disagree_with_the_manifest(tmp_path):
+    root = make_root(tmp_path)
+    (root / "dataset" / SID / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment"]))
+    with pytest.raises(bb.BaselineError, match="disagree"):
+        bb.build_prereg(root)
+
+
+def test_draft_is_byte_identical_on_two_runs(tmp_path):
+    root = make_root(tmp_path)
+    assert bb.main(["draft"], root=root) == 0
+    first = (root / bb.PREREG_FILE).read_bytes()
+    assert bb.main(["draft"], root=root) == 0
+    assert (root / bb.PREREG_FILE).read_bytes() == first
+    text = first.decode()
+    assert text.endswith("\n") and not text.endswith("\n\n") and all(ln == ln.rstrip() for ln in text.splitlines()) and EM_DASH not in text
+
+
+# ---- no verdict for a draft ----
+
+def prereg_with(root, values=None, status="draft"):
+    data = json.loads((root / bb.PREREG_FILE).read_text())
+    data["status"] = status
+    for name, value in (values or {}).items():
+        data["acceptance_fields"][name]["value"] = value
+    path = root / "prereg-variant.json"
+    path.write_text(json.dumps(data))
+    return path
+
+
+def test_a_draft_prints_no_verdict_and_exits_without_a_pass_or_fail(tmp_path, capsys):
+    root = drafted(tmp_path)
+    capsys.readouterr()
+    assert bb.main(["verdict", "--prereg", str(root / bb.PREREG_FILE)], root=root) == 0
+    out = capsys.readouterr().out
+    assert out.strip() == "draft: no verdict"
+    assert "pass" not in out.lower() and "fail" not in out.lower()
+
+
+@pytest.mark.parametrize("values,status", [
+    ({}, "final"),                                                                      # nothing set
+    ({"margin_m": 1, "confusion_cap": 1, "minimum_evaluable_coverage": 1}, "final"),    # the primary T is unset
+    ({"margin_m": 1, "confusion_cap": 1, "minimum_evaluable_coverage": 1, "primary_t": 900}, "draft"),  # all set, still a draft
+])
+def test_unset_fields_or_a_draft_status_give_no_verdict(tmp_path, capsys, values, status):
+    root = drafted(tmp_path)
+    capsys.readouterr()
+    assert bb.main(["verdict", "--prereg", str(prereg_with(root, values, status))], root=root) == 0
+    assert capsys.readouterr().out.strip() == "draft: no verdict"
+
+
+def test_a_complete_final_file_is_read_but_still_gives_neither_pass_nor_fail(tmp_path, capsys):
+    root = drafted(tmp_path)
+    capsys.readouterr()
+    full = {"margin_m": 1, "confusion_cap": 1, "minimum_evaluable_coverage": 1, "primary_t": 900}
+    assert bb.unset_fields(json.loads(prereg_with(root, full, "final").read_text())) == []
+    assert bb.main(["verdict", "--prereg", str(prereg_with(root, full, "final"))], root=root) == 0
+    out = capsys.readouterr().out
+    assert out.strip() == bb.FINAL_NOTE and "pass" not in out.lower() and "fail" not in out.lower()
+
+
+def test_a_missing_acceptance_field_counts_as_unset():
+    assert bb.unset_fields({}) == list(bb.ACCEPTANCE_FIELDS)
+    assert bb.unset_fields({"acceptance_fields": {"margin_m": {"value": 0}}})[0] == "confusion_cap"   # a value of zero is a value
+
+
+def test_a_missing_pre_registration_stops_the_run(tmp_path, capsys):
+    root = make_root(tmp_path)
+    assert bb.main(["verdict"], root=root) == 2
+    assert "refuses to run" in capsys.readouterr().out
+    assert bb.main(["report"], root=root) == 2         # the report reads the draft state too
+    assert not (root / "evidence" / bb.REPORT_FILE).exists()
+
+
+# ---- the report ----
+
+def report_text(root):
+    return bb.render(bb.compute(root))
+
+
+def test_report_command_ends_with_the_draft_line_and_writes_the_file(tmp_path, capsys):
+    root = drafted(tmp_path)
+    capsys.readouterr()
+    (root / "evidence").mkdir()
+    assert bb.main(["report"], root=root) == 0
+    out = capsys.readouterr().out.strip().splitlines()
+    assert out[-1] == "draft: no verdict" and (root / "evidence" / bb.REPORT_FILE).is_file()
+
+
+def test_report_pooled_merge_row_matches_the_hand_computation(tmp_path):
+    root = drafted(tmp_path)
+    text = report_text(root)
+    # estimates 8, 2, 4, 6, 3 against merge hours 2, 8, 4, 3, 6: |log2| 2, 2, 0, 1, 1 -> median 1; within 2x: 3 of 5; within 4x: 5 of 5; bias 0
+    assert "| All records | elapsed hours at merge | 5 | thin at 10, 15 | 1.000 | 60.0 | 100.0 | 0.000 |" in text
+    # close ends for the six records with a numeric estimate and a close: 8/3, 2/9, 4/5, 6/4, 3/7, 5/10
+    assert "| All records | elapsed hours at close | 6 |" in text
+
+
+def test_report_active_and_overhead_rows_sit_side_by_side_with_the_same_n(tmp_path):
+    root = drafted(tmp_path)
+    text = report_text(root)
+    # records 1 and 2 have complete coverage: estimates 8 and 2; active 2 and 4; active plus overhead 4 and 4
+    rows = [ln for ln in text.splitlines() if ln.startswith("| All records | 900 |")]
+    assert rows == ["| All records | 900 | active hours | 2 | n only | n only | n only | n only | n only |",
+                    "| All records | 900 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |"]
+    assert bb.measures([(8, 2), (2, 4)])["median_abs_log2"] == D("1.000000")       # |2|, |-1| -> the lower middle value of 1, 2
+    assert bb.measures([(8, 4), (2, 4)])["median_abs_log2"] == D("1.000000")
+
+
+def test_report_statuses_follow_table_flag_for_every_row(tmp_path):
+    root = drafted(tmp_path)
+    checked = 0
+    for line in report_text(root).splitlines():
+        if not line.startswith("| ") or line.startswith("| ---"):
+            continue
+        cells = ff.split_cells(line)
+        header = [i for i, c in enumerate(cells) if c == "n"]
+        if header:
+            continue
+        for i, c in enumerate(cells):
+            if c.isdigit() and i + 1 < len(cells) and re.fullmatch(r"n only|not thin|thin at [\d, ]+", cells[i + 1]):
+                assert cells[i + 1] == tb.flag(int(c), FLOORS), line
+                checked += 1
+    assert checked > 10
+
+
+def test_report_is_byte_identical_on_two_runs(tmp_path):
+    root = drafted(tmp_path)
+    (root / "evidence").mkdir()
+    assert bb.main(["report"], root=root) == 0
+    first = (root / "evidence" / bb.REPORT_FILE).read_bytes()
+    assert bb.main(["report"], root=root) == 0
+    assert (root / "evidence" / bb.REPORT_FILE).read_bytes() == first
+    assert report_text(root).encode() == first
+
+
+def test_report_passes_the_machine_check_and_holds_no_non_public_data(tmp_path):
+    root = drafted(tmp_path)
+    figures = bb.compute(root)
+    text = bb.render(figures)
+    assert bb.check_report(text, figures) == []
+    assert "o/priv" not in text and "record_key" not in text and "o/pub#" not in text
+    assert EM_DASH not in text and all(ln == ln.rstrip() for ln in text.splitlines()) and text.endswith("\n") and not text.endswith("\n\n")
+    assert "Records of non-public repositories, held back so that no figure of them is stored here: 4. n 4;" in text
+
+
+def test_machine_check_command_passes_then_fails_on_a_hand_edit(tmp_path, capsys):
+    root = drafted(tmp_path)
+    (root / "evidence").mkdir()
+    assert bb.main(["report"], root=root) == 0
+    capsys.readouterr()
+    assert bb.main(["check"], root=root) == 0 and "0 problems" in capsys.readouterr().out
+    path = root / "evidence" / bb.REPORT_FILE
+    path.write_text(path.read_text().replace("| 60.0 |", "| 61.0 |", 1))
+    assert bb.main(["check"], root=root) == 1
+    assert "problems" in capsys.readouterr().out
+
+
+def mutated(tmp_path, old, new, count=1):
+    root = drafted(tmp_path / f"m{next(MUTATIONS)}")
+    figures = bb.compute(root)
+    text = bb.render(figures)
+    assert old in text, old
+    return bb.check_report(text.replace(old, new, count), figures)
+
+
+def test_check_fails_on_a_table_row_with_the_wrong_thin_status(tmp_path):
+    problems = mutated(tmp_path, "| 5 | thin at 10, 15 |", "| 5 | not thin |")
+    assert any("does not follow from n 5" in p for p in problems)
+
+
+def test_check_fails_on_a_stated_figure_without_its_annotation(tmp_path):
+    stripped = mutated(tmp_path, "Records of public repositories in this snapshot: 7. n 7; source dataset/abc123def456/dataset.jsonl; "
+                       "thin status at the floors 5, 10 and 15: thin at 10, 15.", "Records of public repositories in this snapshot: 7.")
+    assert any("has no n, source and thin status" in p for p in stripped)
+    no_source = mutated(tmp_path, "n 7; source dataset/abc123def456/dataset.jsonl; thin status", "n 7; source dataset/abc123def456/dataset; thin status")
+    assert any("is not a file" in p for p in no_source)
+
+
+def test_check_fails_on_a_wrong_status_beside_a_stated_n(tmp_path):
+    problems = mutated(tmp_path, "n 7; source dataset/abc123def456/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.",
+                       "n 7; source dataset/abc123def456/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.")
+    assert any("does not follow from n 7" in p for p in problems)
+
+
+def test_check_fails_on_a_typed_number_and_on_a_table_without_n(tmp_path):
+    problems = mutated(tmp_path, "Elapsed hours run from", "Elapsed hours of 777 run from")
+    assert any("777" in p for p in problems)
+    problems = mutated(tmp_path, "| Class | Basis | n | Thin status of n (floors 5, 10 and 15) |", "| Class | Basis | Count | Thin status of n (floors 5, 10 and 15) |")
+    assert problems
+
+
+def test_check_fails_when_the_file_differs_from_the_rendering(tmp_path):
+    problems = mutated(tmp_path, "This file reports arm zero", "This file reports the arm zero")
+    assert any("differs from the rendering" in p for p in problems)
+
+
+def test_template_holds_no_typed_number():
+    stripped = ff.PLACEHOLDER.sub("", bb.TEMPLATE)
+    assert ff.number_tokens(ff.outside_fences(stripped)) == set()
+    assert EM_DASH not in bb.TEMPLATE
+
+
+def test_report_refuses_a_dataset_with_a_non_public_record(tmp_path):
+    root = drafted(tmp_path)
+    bad = population() + [rec(9, repo="o/priv")]
+    (root / "dataset" / SID / "dataset.jsonl").write_text(bd.jsonl(bad))
+    with pytest.raises(bb.BaselineError, match="not public"):
+        bb.compute(root)
+
+
+def test_report_checks_table_json_when_it_is_present(tmp_path):
+    root = drafted(tmp_path)
+    folder = root / "dataset" / SID
+    policy = json.loads((root / "policy.json").read_text())
+    manifest = json.loads((folder / "manifest.json").read_text())
+    recs = tb.load(folder / "dataset.jsonl")
+    (folder / "table.json").write_text(bd.dumps(tb.build_table(recs, policy, manifest)) + "\n")
+    assert "- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes." in report_text(root)
+    (folder / "table.json").write_text("{}\n")
+    with pytest.raises(bb.BaselineError, match="table.json"):
+        bb.compute(root)
+
+
+def test_launch_and_confusion_tables_are_hand_computed(tmp_path):
+    root = drafted(tmp_path)
+    text = report_text(root)
+    # features 1 to 5 (est 8, 2, 4, 6, 3; merge 2, 8, 4, 3, 6): all at or under 16 hours, so simple, medium and complex agree on both sides
+    assert "| Feature / all words | elapsed hours at merge | none | 5 | thin at 10, 15 | 100.0 | 0 | 0 |" in text
+    # predicted from the word (medium, simple, complex, medium, simple, simple, medium): complex only for record 3 (structural complex)
+    # actual: records 2 and 3 complex (two entries), the others not-complex: 1 complex-complex, 0 complex/not, 1 not/complex, 5 not/not
+    assert "| All issue types | 7 | thin at 10, 15 | 1 | 0 | 1 | 5 | 14.3 |" in text
diff --git a/.dev/estimation/evidence/baseline-arm0.md b/.dev/estimation/evidence/baseline-arm0.md
new file mode 100644
index 000000000..d370b7d66
--- /dev/null
+++ b/.dev/estimation/evidence/baseline-arm0.md
@@ -0,0 +1,298 @@
+# Baseline of arm zero of the back-test
+
+This file reports arm zero of the back-test design for snapshot `4ee616f7a807`. Arm zero is the recorded claim estimate: the effort hours that the claim comment states. Here it is set against the time the work measurably took. Every other arm has to beat arm zero, so this file is the baseline and nothing more. It computes no other arm and gives no verdict: arm zero is the reference, so there is nothing here to judge it against, and the last section says what state the pre-registration is in. It is evidence for Clay, not a decision. It chooses no owner value: the idle thresholds and the sample floors are shown as illustrations, side by side.
+
+Every number in this file was written by `.dev/estimation/tools/backtest_baseline.py` from the snapshot files. The text is filled in from the computed figures by the same script, and a machine check fails on any number the script did not produce and on any figure that lacks its n, its source file or its thin status.
+
+```text
+uv run python -I .dev/estimation/tools/backtest_baseline.py draft
+uv run python -I .dev/estimation/tools/backtest_baseline.py report
+uv run python -I .dev/estimation/tools/backtest_baseline.py check
+```
+
+## Scope and how to read the figures
+
+- Population: the records of the snapshot that belong to public repositories. Records of non-public repositories are never in a figure and appear only as a count, next with its n.
+  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - Records of non-public repositories, held back so that no figure of them is stored here: 7. n 7; source dataset/4ee616f7a807/manifest.json; thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Every figure states n (the number of records or rows behind it), the file or table it was computed from, and its thin status at the illustration floors 5, 10 and 15, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is 2 or less, and no figure of the measures is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
+- Idle thresholds (300, 900, 1800 seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time, from session transcripts, and exist only for records whose transcript coverage is complete. Elapsed hours are wall-clock time, an upper bound of effort and never effort. They do not depend on an idle threshold, so their rows name none.
+- The error of one record is log2 of the estimate divided by the measured hours. It is zero for a perfect estimate, one when the estimate is double the measured hours, and minus one when it is half. The median absolute error and the bias are nearest-rank medians (the lower middle value when n is even). The share within a factor of two, or of four, counts the records whose estimate and measured hours differ by at most that factor, the factor itself included. A bias above zero means estimates run high, below zero that they run low.
+- The overhead components are the human wait, the interruptions and the downtime between sessions, as the dataset defines them. Other idle time is not overhead and is not added. Overhead exists only for records with complete coverage. UNVERIFIED: a long wait for a tool can be counted as a human wait, because the content of messages may not be read.
+- A record whose measured hours are zero has no logarithm and is left out of the measures:
+  - Pairs of a record and a basis left out for measured hours of zero: 0 of 145. n 145; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+Checks that the inputs are the ones the manifest names:
+
+- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.
+- The manifest holds the hash of the `policy.json` in force: yes.
+
+## Arm zero against elapsed hours
+
+Elapsed hours run from the resolved start of the claim to the merge of the last linked pull request, or to the close of the issue. They are an upper bound of effort, so an estimate below them is not an error of the estimate. A record with no merge end (a close-only issue, or an ambiguous link) has no row at the merge end.
+
+### By issue type plus recorded complexity word
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| All records | elapsed hours at merge | 48 | not thin | 1.149 | 43.8 | 75.0 | 0.199 |
+| All records | elapsed hours at close | 55 | not thin | 1.153 | 41.8 | 70.9 | 0.014 |
+| Bug / simple | elapsed hours at merge | 1 | n only | n only | n only | n only | n only |
+| Bug / simple | elapsed hours at close | 1 | n only | n only | n only | n only | n only |
+| Bug / medium | elapsed hours at merge | 4 | thin at 5, 10, 15 | 2.161 | 25.0 | 25.0 | -2.161 |
+| Bug / medium | elapsed hours at close | 4 | thin at 5, 10, 15 | 2.207 | 25.0 | 25.0 | -2.207 |
+| Bug / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 1.172 | 33.3 | 66.7 | 1.172 |
+| Bug / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 0.702 | 66.7 | 66.7 | 0.702 |
+| Feature / simple | elapsed hours at merge | 2 | n only | n only | n only | n only | n only |
+| Feature / simple | elapsed hours at close | 2 | n only | n only | n only | n only | n only |
+| Feature / medium | elapsed hours at merge | 6 | thin at 10, 15 | 1.020 | 33.3 | 83.3 | 0.467 |
+| Feature / medium | elapsed hours at close | 6 | thin at 10, 15 | 0.467 | 66.7 | 100.0 | 0.198 |
+| Feature / complex | elapsed hours at merge | 10 | thin at 15 | 0.517 | 80.0 | 90.0 | 0.517 |
+| Feature / complex | elapsed hours at close | 11 | thin at 15 | 0.873 | 63.6 | 90.9 | 0.516 |
+| Task / simple | elapsed hours at merge | 2 | n only | n only | n only | n only | n only |
+| Task / simple | elapsed hours at close | 2 | n only | n only | n only | n only | n only |
+| Task / medium | elapsed hours at merge | 1 | n only | n only | n only | n only | n only |
+| Task / medium | elapsed hours at close | 1 | n only | n only | n only | n only | n only |
+| no type / simple | elapsed hours at close | 5 | thin at 10, 15 | 1.185 | 20.0 | 60.0 | 1.185 |
+| no type / medium | elapsed hours at merge | 8 | thin at 10, 15 | 0.484 | 75.0 | 87.5 | -0.419 |
+| no type / medium | elapsed hours at close | 8 | thin at 10, 15 | 0.572 | 62.5 | 87.5 | -0.422 |
+| no type / complex | elapsed hours at merge | 11 | thin at 15 | 1.643 | 27.3 | 81.8 | 1.643 |
+| no type / complex | elapsed hours at close | 12 | thin at 15 | 1.536 | 25.0 | 58.3 | -0.868 |
+
+Rows with no record that has a measured value, so no row is printed: no type / simple on elapsed hours at merge. n 5; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### By issue type plus complex or not complex
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / not-complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 2.207 | 33.3 | 33.3 | -2.207 |
+| Bug / not-complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 2.207 | 33.3 | 33.3 | -2.207 |
+| Bug / complex | elapsed hours at merge | 5 | thin at 10, 15 | 2.161 | 20.0 | 40.0 | 1.172 |
+| Bug / complex | elapsed hours at close | 5 | thin at 10, 15 | 2.263 | 40.0 | 40.0 | 0.702 |
+| Feature / not-complex | elapsed hours at merge | 2 | n only | n only | n only | n only | n only |
+| Feature / not-complex | elapsed hours at close | 2 | n only | n only | n only | n only | n only |
+| Feature / complex | elapsed hours at merge | 16 | not thin | 0.618 | 62.5 | 81.3 | 0.199 |
+| Feature / complex | elapsed hours at close | 16 | not thin | 0.690 | 62.5 | 87.5 | 0.199 |
+| Feature / no-paths | elapsed hours at close | 1 | n only | n only | n only | n only | n only |
+| Task / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 1.700 | 0.0 | 66.7 | -1.700 |
+| Task / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 1.700 | 0.0 | 66.7 | -1.700 |
+| no type / not-complex | elapsed hours at merge | 5 | thin at 10, 15 | 0.590 | 80.0 | 100.0 | -0.590 |
+| no type / not-complex | elapsed hours at close | 7 | thin at 10, 15 | 1.185 | 28.6 | 85.7 | -0.023 |
+| no type / complex | elapsed hours at merge | 14 | thin at 15 | 1.544 | 35.7 | 78.6 | 1.544 |
+| no type / complex | elapsed hours at close | 14 | thin at 15 | 1.031 | 42.9 | 64.3 | -0.312 |
+| no type / no-paths | elapsed hours at close | 4 | thin at 5, 10, 15 | 1.536 | 25.0 | 50.0 | -1.536 |
+
+Rows with no record that has a measured value, so no row is printed: Feature / no-paths on elapsed hours at merge; no type / no-paths on elapsed hours at merge. n 5; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+## Arm zero against active hours, and against active hours plus overhead
+
+For each class and idle threshold the two bases are printed on adjacent rows: active hours, and active hours plus the three overhead components. Both rest on the same records, those with complete transcript coverage, so n is the same on both rows.
+
+### By issue type plus recorded complexity word
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Idle seconds | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| All records | 300 | active hours | 7 | thin at 10, 15 | 1.477 | 28.6 | 71.4 | 1.477 |
+| All records | 300 | active hours plus overhead | 7 | thin at 10, 15 | 0.829 | 57.1 | 71.4 | -0.249 |
+| All records | 900 | active hours | 7 | thin at 10, 15 | 1.362 | 42.9 | 71.4 | 1.362 |
+| All records | 900 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
+| All records | 1800 | active hours | 7 | thin at 10, 15 | 1.285 | 42.9 | 71.4 | 1.285 |
+| All records | 1800 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
+| Bug / medium | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / medium | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / medium | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / medium | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / medium | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / medium | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Feature / medium | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| Feature / medium | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Feature / medium | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| Feature / medium | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Feature / medium | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| Feature / medium | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Feature / complex | 300 | active hours | 2 | n only | n only | n only | n only | n only |
+| Feature / complex | 300 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |
+| Feature / complex | 900 | active hours | 2 | n only | n only | n only | n only | n only |
+| Feature / complex | 900 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |
+| Feature / complex | 1800 | active hours | 2 | n only | n only | n only | n only | n only |
+| Feature / complex | 1800 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |
+| no type / medium | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / medium | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / medium | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / medium | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / medium | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / medium | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+
+Rows with no record that has a measured value, so no row is printed: Bug / simple on active hours; Bug / simple on active hours plus overhead; Feature / simple on active hours; Feature / simple on active hours plus overhead; Task / simple on active hours; Task / simple on active hours plus overhead; Task / medium on active hours; Task / medium on active hours plus overhead; no type / simple on active hours; no type / simple on active hours plus overhead. n 11; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
+
+### By issue type plus complex or not complex
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Idle seconds | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / not-complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / not-complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / not-complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / not-complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / not-complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / not-complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| Bug / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| Feature / complex | 300 | active hours | 3 | thin at 5, 10, 15 | 1.477 | 0.0 | 100.0 | 1.477 |
+| Feature / complex | 300 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.530 | 100.0 | 100.0 | 0.530 |
+| Feature / complex | 900 | active hours | 3 | thin at 5, 10, 15 | 1.362 | 33.3 | 100.0 | 1.362 |
+| Feature / complex | 900 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.521 | 100.0 | 100.0 | 0.521 |
+| Feature / complex | 1800 | active hours | 3 | thin at 5, 10, 15 | 1.285 | 33.3 | 100.0 | 1.285 |
+| Feature / complex | 1800 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.521 | 100.0 | 100.0 | 0.521 |
+| no type / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / no-paths | 300 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / no-paths | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / no-paths | 900 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / no-paths | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+| no type / no-paths | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
+| no type / no-paths | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
+
+Rows with no record that has a measured value, so no row is printed: Feature / not-complex on active hours; Feature / not-complex on active hours plus overhead; Feature / no-paths on active hours; Feature / no-paths on active hours plus overhead; Task / complex on active hours; Task / complex on active hours plus overhead; no type / not-complex on active hours; no type / not-complex on active hours plus overhead. n 13; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
+
+## Launch agreement for features
+
+The launch level follows today's rule: a complex feature gets `worktree`; a simple or medium feature gets `full` at or under the 16-hour line and `worktree` above it. The level from the estimate uses the claim estimate. The level computed from actual time uses the same recorded complexity word with the measured hours in place of the estimate. The two levels can therefore differ only for a simple or medium feature whose estimate and measured hours lie on different sides of the line. The line is a fact of today's rule, not a value proposed here; the cutoff is an owner decision (O-10). Only records whose issue type is Feature are counted.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the fields `issue_type`, `claim_complexity` and `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Basis | Idle seconds | n | Thin status of n (floors 5, 10 and 15) | Agreement (percent) | Estimate full, actual worktree | Estimate worktree, actual full |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| Feature / all words | elapsed hours at merge | none | 18 | not thin | 88.9 | 2 | 0 |
+| Feature / all words | elapsed hours at close | none | 19 | not thin | 89.5 | 2 | 0 |
+| Feature / all words | active hours | 300 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
+| Feature / all words | active hours plus overhead | 300 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
+| Feature / all words | active hours | 900 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
+| Feature / all words | active hours plus overhead | 900 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
+| Feature / all words | active hours | 1800 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
+| Feature / all words | active hours plus overhead | 1800 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
+| Feature / simple | elapsed hours at merge | none | 2 | n only | n only | 0 | 0 |
+| Feature / simple | elapsed hours at close | none | 2 | n only | n only | 0 | 0 |
+| Feature / medium | elapsed hours at merge | none | 6 | thin at 10, 15 | 66.7 | 2 | 0 |
+| Feature / medium | elapsed hours at close | none | 6 | thin at 10, 15 | 66.7 | 2 | 0 |
+| Feature / medium | active hours | 300 | 1 | n only | n only | 0 | 0 |
+| Feature / medium | active hours plus overhead | 300 | 1 | n only | n only | 0 | 0 |
+| Feature / medium | active hours | 900 | 1 | n only | n only | 0 | 0 |
+| Feature / medium | active hours plus overhead | 900 | 1 | n only | n only | 0 | 0 |
+| Feature / medium | active hours | 1800 | 1 | n only | n only | 0 | 0 |
+| Feature / medium | active hours plus overhead | 1800 | 1 | n only | n only | 0 | 0 |
+| Feature / complex | elapsed hours at merge | none | 10 | thin at 15 | 100.0 | 0 | 0 |
+| Feature / complex | elapsed hours at close | none | 11 | thin at 15 | 100.0 | 0 | 0 |
+| Feature / complex | active hours | 300 | 2 | n only | n only | 0 | 0 |
+| Feature / complex | active hours plus overhead | 300 | 2 | n only | n only | 0 | 0 |
+| Feature / complex | active hours | 900 | 2 | n only | n only | 0 | 0 |
+| Feature / complex | active hours plus overhead | 900 | 2 | n only | n only | 0 | 0 |
+| Feature / complex | active hours | 1800 | 2 | n only | n only | 0 | 0 |
+| Feature / complex | active hours plus overhead | 1800 | 2 | n only | n only | 0 | 0 |
+
+## Recorded complexity against complexity at merge
+
+Arm zero also predicts a complexity: the recorded word complex predicts complex, and simple or medium predicts not-complex. The actual is the structural word that the path classifier gives from the paths of the merged pull requests. This table is a replay row and a sensitivity row only. The design computes the confusion table and its cap on prospective records, which hold the paths predicted at claim time, and none exist yet. A record with no linked merged pull request and no flag label has no structural word and is left out.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the fields `claim_complexity` and `subsystems` of the same records.
+
+| Issue type | n | Thin status of n (floors 5, 10 and 15) | Predicted complex, actual complex | Predicted complex, actual not-complex | Predicted not-complex, actual complex | Predicted not-complex, actual not-complex | Disagreement (percent) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| All issue types | 50 | not thin | 23 | 1 | 15 | 11 | 32.0 |
+| Bug | 8 | thin at 10, 15 | 3 | 0 | 2 | 3 | 25.0 |
+| Feature | 18 | not thin | 10 | 0 | 6 | 2 | 33.3 |
+| Task | 3 | thin at 5, 10, 15 | 0 | 0 | 3 | 0 | 100.0 |
+| no type | 21 | not thin | 10 | 1 | 4 | 6 | 23.8 |
+
+Records left out because they have no structural word: 5 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+## Coverage of the p25 to p75 range
+
+Coverage is the share of records whose measured hours lie inside the stated range. The recorded claim estimate is one number and states no range, so coverage cannot be computed for arm zero; the measure is written and tested, and waits for an arm that states a range.
+
+Records whose recorded claim estimate is one number, so that no p25 to p75 range is stated: 55 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+## Where only a few records exist
+
+- Public records with complete coverage, the whole sample behind every active hours row: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Public records of features with complete coverage, the sample behind the launch rows on active hours: 3. n 3; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+
+Every class row against active hours rests on a part of that sample, so most are thin at every floor. The rows below have n of two or less, so no figure is printed for them in the tables above. For the active bases n is the smallest n over the idle thresholds.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the rows of the tables above with n of 2 or less.
+
+| Family | Class | Basis | n | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| issue type plus recorded complexity word | Bug / simple | elapsed hours at merge | 1 | n only |
+| issue type plus recorded complexity word | Bug / simple | elapsed hours at close | 1 | n only |
+| issue type plus recorded complexity word | Feature / simple | elapsed hours at merge | 2 | n only |
+| issue type plus recorded complexity word | Feature / simple | elapsed hours at close | 2 | n only |
+| issue type plus recorded complexity word | Task / simple | elapsed hours at merge | 2 | n only |
+| issue type plus recorded complexity word | Task / simple | elapsed hours at close | 2 | n only |
+| issue type plus recorded complexity word | Task / medium | elapsed hours at merge | 1 | n only |
+| issue type plus recorded complexity word | Task / medium | elapsed hours at close | 1 | n only |
+| issue type plus recorded complexity word | Bug / medium | active hours | 1 | n only |
+| issue type plus recorded complexity word | Bug / medium | active hours plus overhead | 1 | n only |
+| issue type plus recorded complexity word | Bug / complex | active hours | 1 | n only |
+| issue type plus recorded complexity word | Bug / complex | active hours plus overhead | 1 | n only |
+| issue type plus recorded complexity word | Feature / medium | active hours | 1 | n only |
+| issue type plus recorded complexity word | Feature / medium | active hours plus overhead | 1 | n only |
+| issue type plus recorded complexity word | Feature / complex | active hours | 2 | n only |
+| issue type plus recorded complexity word | Feature / complex | active hours plus overhead | 2 | n only |
+| issue type plus recorded complexity word | no type / medium | active hours | 1 | n only |
+| issue type plus recorded complexity word | no type / medium | active hours plus overhead | 1 | n only |
+| issue type plus recorded complexity word | no type / complex | active hours | 1 | n only |
+| issue type plus recorded complexity word | no type / complex | active hours plus overhead | 1 | n only |
+| issue type plus complex or not complex | Feature / not-complex | elapsed hours at merge | 2 | n only |
+| issue type plus complex or not complex | Feature / not-complex | elapsed hours at close | 2 | n only |
+| issue type plus complex or not complex | Feature / no-paths | elapsed hours at close | 1 | n only |
+| issue type plus complex or not complex | Bug / not-complex | active hours | 1 | n only |
+| issue type plus complex or not complex | Bug / not-complex | active hours plus overhead | 1 | n only |
+| issue type plus complex or not complex | Bug / complex | active hours | 1 | n only |
+| issue type plus complex or not complex | Bug / complex | active hours plus overhead | 1 | n only |
+| issue type plus complex or not complex | no type / complex | active hours | 1 | n only |
+| issue type plus complex or not complex | no type / complex | active hours plus overhead | 1 | n only |
+| issue type plus complex or not complex | no type / no-paths | active hours | 1 | n only |
+| issue type plus complex or not complex | no type / no-paths | active hours plus overhead | 1 | n only |
+
+## What cannot be compared yet
+
+There are no prospective shadow records: no claim has yet written the shadow lines that the design makes the primary evaluation. So these comparisons cannot be made:
+
+- The primary evaluation of any arm. It needs prospective shadow records, and none exist.
+- The whole shipping rule and the class median alone against arm zero. They need class tables built only from issues that ended before each tested claim, and a shipped rule that does not exist yet. This script computes arm zero only; a rolling-origin replay of the other arms is the secondary evaluation and is not computed here.
+- The breakdown total, which needs the estimate agent that has not been built.
+- The confusion cap. The table above is a replay row; the cap is applied to prospective records.
+- Coverage of the p25 to p75 range for any arm. Arm zero states no range, and the other arms do not exist yet.
+- Any acceptance decision. The margin M, the confusion cap, the minimum evaluable coverage and the primary T are owner values that Clay has not set.
+
+## State of the pre-registration
+
+The pre-registration `preregistration.draft.json` is a draft: its acceptance fields without a value are margin M, confusion cap, minimum evaluable coverage, primary T. Its sample rule, arms, measures, threshold rule and evaluation order are named, and its owner values carry no chosen value. While it is a draft, `backtest_baseline.py report` and `backtest_baseline.py verdict` print `draft: no verdict` and give neither a pass nor a fail. Arm zero is the reference arm; no arm is judged against it in this file.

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
