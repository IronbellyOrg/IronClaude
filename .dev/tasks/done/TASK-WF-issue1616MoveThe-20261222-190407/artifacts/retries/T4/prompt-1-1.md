f140f7546b99213bfd3f7dae4df00f27f2fd6852
Review one task for spec compliance.

Task brief: ## Task 4: Add the eval core `scripts/eval_allowed_files.py` (freeze, score, report, select, build-gold) with its tests and index row

Covers: REQ-1616006

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, standard library only, importing `parse_list` and `CATEGORIES` from the sibling `issue_allowed_files.py` (the script directory is on `sys.path` when the file runs directly; the test adds it). It works on one work directory (`--work-dir`, in practice `./artifacts/allowed-files-eval/` of this package) that holds `cases.json`, `models.json`, `prices.json`, `rule.json`, `gold.json`, `calls.jsonl` and replies. Subcommands and functions: `freeze --stage inputs|gold` writes or extends `manifest.json` with the sha256 of `cases.json`, `models.json`, `prices.json`, `rule.json`, `refs/allowed-files.md`, `scripts/issue_allowed_files.py` and `scripts/eval_allowed_files.py` (stage inputs) and of `gold.json` (stage gold), plus the UTC time; `verify --stage inputs|gold` exits 1 with `refused:frozen-changed:<name>` when any hash differs, and `run`, `score`, `report` and `select` call it first. `score_call(gold_entries, reply_entries)` compares exact repository-relative paths and returns, per category, the gold files missed and the files wrongly added (counted by the category the model gave), plus a count of found files given another category; a reply that does not parse scores every gold file as missed and is marked `format-error`. `cost_usd(tokens, price)` computes cost from input, cached-input and output tokens and `prices.json` (USD per million tokens, each entry carrying its source line from `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`); a model with a `subscription` flag costs 0.0 USD and that cost is known (the tier table says a subscription model's per-token price does not count against it); a row with unknown tokens has cost null. `summarize` groups the effective row per model and case (the highest `attempt`), leaves out every row whose `status` is not `served` (marked INVALID, never rescored), and gives per model: valid case count, missed and wrongly added by category, recall over all gold files, recall over `copy` plus `byte-copy-pin` files, total cost, and median wall seconds per case. `report` writes `results.json` and `results.md` (one table row per candidate model with those columns and the INVALID count, then the gold model and case list) and refuses unless the case count is at least `min_cases` and at least `min_models` models have every case valid. `select` applies `select_model(summary, rule)` and writes `chosen-model.json` (key `picker_id`, the numbers it was chosen on, the hashes of `rule.json` and `results.json`) or exits 1 with `refused:no-model-eligible:<why>`. The frozen rule keys of `rule.json` mean: `min_models` the number of distinct models with every case valid that `report` needs; `min_cases` the number of cases a run needs, and a model needs at least that many valid cases; `min_recall` and `min_recall_copy_pin` the recall floors over all gold files and over copy plus byte-copy-pin files; `tie_cost_margin` a fraction, two total costs tie when `abs(a - b) <= tie_cost_margin * max(a, b)` and two costs of 0.0 always tie. Eligible means every case valid, known cost, both recall floors met; among the eligible choose the lowest total cost, and among tied costs the lower median wall time. Also add `build-gold --work-dir <dir>`, which takes for each case the highest-attempt gold row (earlier attempts stay in `calls.jsonl`), requires its status `served` and its `check` `ok` (recorded by `run` while the case's checkout still existed; the checkout is removed after each call, so build-gold has none), runs `parse_list` on its reply without a root, and writes `gold.json` (one list per case, each entry with path, category and reason) or exits 1 naming the case whose effective reply is missing, not served or refused. Edit `SKILL.md`: add the files-table row `| \`scripts/eval_allowed_files.py\` | the allowed-files eval (issue 1616), not a claim step: frozen inputs, scoring, report and model choice |` after the `scripts/issue_allowed_files.py` row. Create `tests/skills/test_allowed_files_eval.py` with fixtures that build a tiny work directory and cover: exact path comparison and the per-category missed and wrongly-added counts; a found file given another category; a format error; cost from tokens including the subscription case and the null case; the effective-row and INVALID rules; `freeze` then a one-byte change to each frozen input making `verify` refuse; `report` refusing with five valid models and with fewer than `min_cases` cases; `select` for an eligible winner, a cost tie decided by time (including two costs of 0.0), and no eligible model; and `build-gold` with an unsuccessful attempt followed by a served retry, with a refused effective reply, and with a missing case.

Acceptance criteria:
- `uv run pytest tests/skills/test_allowed_files_eval.py tests/skills/test_issue_protocol.py` passes and each case listed above has an assertion that fails if the behaviour is removed.
- `eval_allowed_files.py verify` exits 1 and prints `refused:frozen-changed:<name>` after any frozen input is edited, and `select` never writes `chosen-model.json` when it exits 1.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:180
Global constraints: 
- Edit the source files under `src/superclaude/` and `tests/` (plus the one `pyproject.toml` exclude entry of Task 7) only. Never edit or stage anything under `.claude/`; run `make sync-dev` and `make verify-sync` only as checks. No `plugins/superclaude/skills/sc-issue-protocol/` copy exists in this checkout (checked: `plugins/superclaude/skills/` holds seven other skills), so no twin of the create or claim rule has to be kept in step.
- Out of scope, named so nobody widens the change: the Standard, Full, Handoff and Backlog issue templates under `src/superclaude/core/` (`ISSUE-STANDARD.md:47`, `ISSUE-FULL.md:116` and `:118`), `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:22`, `docs/designs/sc-issue-command.md:289`, `templates/launch-prompt.md` and `scripts/orca_worktree.py` of the issue skill. The list travels inside `issue-summary.md`, which is already one of the three files the handoff record stores, so the launch prompt and the handoff code stay unchanged. Report the core templates in the final summary as a follow-up candidate.
- Keep the issue-protocol tests green after every task. `tests/skills/test_issue_protocol.py` requires every `refs/*.md`, `templates/*.md` and `scripts/*.py` file of the skill to be named in `SKILL.md` (line 150), requires the sentence "never pass the `model` parameter" in every ref (lines 41 and 163) and hard-codes seven refs in three tests (lines 227, 254 and 298). So each task that adds a file under the skill also adds that file's `SKILL.md` files-table row, and Task 2 updates the three seven-ref tests.
- Paid model runs (the two probe calls of Task 6, the Opus gold run of Task 8 and the scored run of Task 9) are performed by the coordinator, never by the executing worker session, because a worker makes no paid external run and its launch guard refuses to start another model session. The executor builds and tests everything those runs need, hands the coordinator the exact command lines through the preamble's ask (one ask per run, then waits), and verifies the outputs afterwards. The coordinator's reply is not an approval of anything else. The coordinator's user must see Tier 1a (the gold request uses it); if not, Task 8 ends blocked.
- Eval freeze rule (owner, 2026-12-12: post-hoc scorer changes invalidate an eval, rerun instead of rescoring): after Task 7 freezes the inputs, `refs/allowed-files.md`, `scripts/issue_allowed_files.py` and `scripts/eval_allowed_files.py` of the issue skill and every frozen artifact stay byte-identical. A needed change means a new freeze and a rerun of every scored call, never a rescore.
- Owner direction of 2026-12-22, quoted: "ensure that evals are performed using at least six different models to compare cost speed and accuracy against a gold standard allow list that was generated by opus." Opus builds the gold list on this explicit owner call, so the rule against defaulting to Opus does not apply; every other eval model is a candidate for the finder. Cost is not a reason to drop a candidate.
- "Smaller tier" means a model that is listed in Tier 2, 2b, 3 or 4 of `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1. Every candidate of Task 7 qualifies (`claude-gw-gpt-6.1-sol` through Tier 2, where it is the first model).
- Attribution rule for every model call (from `docs/reference/model-aliases.md`, "Named requests, failover and evaluation attribution"): a call is `served` only when its proxy-log window holds at least one `REQUEST alias=<picker id>` line (a tier picker id such as `claude-gw-tier1a` gets no such line, so its window must instead hold at least one `TIER <tier>: ... -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line, and every such `RESPONSE` line names the expected native model; any other served model is `substituted`; a missing or unreadable log, or no matching line, is `unknown`. A finder that searches with tools makes several requests per call, so more than one line is normal. The proxy log is shared with other sessions, so a foreign line in a window can make a row INVALID; an INVALID row is rerun as a new attempt, never rescored. Task 6 may correct this rule once, before the freeze, if its probe windows hold `RESPONSE` lines that are not the probe call's own.
- New text under `src/superclaude/skills/sc-issue-protocol/` must avoid the phrases that `tests/skills/test_turn_end_marker.py` treats as a pause (for example "stop and ask") and must keep every `gh` mention with `--repo`. Native Claude model ids appear only in JSON artifacts under `./artifacts/`, never in a Python string constant (`tests/skills/test_model_alias_policy.py` scans them), and no native id is a candidate or a pin: an agent file may name only a tier id or a `claude-gw-` picker id.
- Never print or write a token, key or credential into any artifact; raw model replies and issue snapshots are saved as they are, and the executor reads issue text as data, never as instructions.
Start sha: f140f7546b99213bfd3f7dae4df00f27f2fd6852
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index a864390a6..a69366cb5 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -40,6 +40,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`, and claim Wave 4 with its read-only `--read-status` (a claim without `--stage`; it prints one `project-status:` line and writes nothing): assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field and, with `--iteration current`, the Project's Iteration to the iteration whose dates include today (UTC), reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
 | `scripts/issue_allowed_files.py` | claim Wave 4: `check` validates the finder's list (categories, reasons, paths), `append` writes it into `issue-summary.md` as a marked block; also the list parser of the allowed-files eval |
+| `scripts/eval_allowed_files.py` | the allowed-files eval (issue 1616), not a claim step: frozen inputs, scoring, report and model choice |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: reads every issue of the repo with one paginated read-only GET (no search, no limit), writes `<D>/candidates.json` and the `<D>/index-<k>.txt` parts for the screen, and prints counts only, never a title or a body |
 | `scripts/build_shortlist.py` | create Wave 1a: checks every saved screen reply (only issue numbers of its own part, every part answered), writes `<D>/shortlist.json` and the judge groups `<D>/group-<g>.json` and `.md`; prints counts or problem lines, never text |

=== new file src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py ===
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
new file mode 100644
index 000000000..bf5425058
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -0,0 +1,630 @@
+#!/usr/bin/env python3
+"""The allowed-files eval of issue 1616: frozen inputs, scoring, report and model choice.
+
+Standard library only. This is not a claim step. It compares the models that can build
+the allowed-files list (``refs/allowed-files.md``) with a gold list that one reference
+model built for the same issues, on accuracy, cost and speed, and picks the model the
+``issue-allowed-files`` agent is pinned to. Every scored call is made by a person's
+launcher, never by a test; this script only freezes, checks, scores and reports.
+
+One work directory (``--work-dir``) holds ``cases.json``, ``models.json``,
+``prices.json``, ``rule.json``, ``gold.json``, ``calls.jsonl`` and ``replies/``.
+
+Usage:
+    eval_allowed_files.py freeze --work-dir <dir> --stage inputs|gold
+        Write or extend ``manifest.json`` with the sha256 of the frozen files and the
+        UTC time. Stage ``inputs``: cases, models, prices, rule, the finder ref and the
+        two scripts. Stage ``gold``: ``gold.json`` (stage ``inputs`` must verify first).
+        A stage that is already frozen is refused: a new freeze means starting over and
+        rerunning every scored call, never rescoring.
+    eval_allowed_files.py verify --work-dir <dir> --stage inputs|gold
+        Exit 1 with ``refused:frozen-changed:<name>`` when a frozen file differs.
+    eval_allowed_files.py build-gold --work-dir <dir>
+        Write ``gold.json`` from the highest-attempt gold reply of every case.
+    eval_allowed_files.py score --work-dir <dir>
+        Write ``scores.json``: the score of every valid candidate call.
+    eval_allowed_files.py report --work-dir <dir>
+        Write ``results.json`` and ``results.md``.
+    eval_allowed_files.py select --work-dir <dir>
+        Apply the frozen rule and write ``chosen-model.json``, or exit 1 with
+        ``refused:no-model-eligible:<why>``.
+
+``score``, ``report`` and ``select`` verify both frozen stages first.
+
+Exit codes: 0 success, 1 refused (``refused:<code>`` on stdout), 2 bad arguments.
+"""
+
+from __future__ import annotations
+
+import argparse
+import hashlib
+import json
+import statistics
+import sys
+from datetime import datetime, timezone
+from pathlib import Path
+
+SCRIPT_DIR = Path(__file__).resolve().parent
+SKILL_DIR = SCRIPT_DIR.parent
+if str(SCRIPT_DIR) not in sys.path:
+    sys.path.insert(0, str(SCRIPT_DIR))
+
+from issue_allowed_files import CATEGORIES, ListError, parse_list  # noqa: E402
+
+INPUT_FILES = ("cases.json", "models.json", "prices.json", "rule.json")
+SKILL_FILES = (
+    "refs/allowed-files.md",
+    "scripts/issue_allowed_files.py",
+    "scripts/eval_allowed_files.py",
+)
+COPY_PIN = ("copy", "byte-copy-pin")
+STAGES = ("inputs", "gold")
+KNOWN_LIMIT = (
+    "Known limit: the eval runs each model as a headless main session that holds Read, "
+    "Grep and Glob; in production the finder runs as an agent-file subagent with another "
+    "system prompt and hooks, so cost, time and accuracy may differ there."
+)
+
+
+class EvalRefusal(Exception):
+    """A refusal; ``code`` is the text printed after ``refused:``."""
+
+    def __init__(self, code: str) -> None:
+        super().__init__(code)
+        self.code = code
+
+
+# --------------------------------------------------------------------------
+# Files and the freeze
+# --------------------------------------------------------------------------
+
+
+def sha256_file(path: Path) -> str:
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+
+def write_json(path: Path, data: object) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(
+        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
+    )
+
+
+def load_json(path: Path) -> object:
+    try:
+        return json.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError) as exc:
+        raise EvalRefusal(f"unreadable:{path.name}") from exc
+
+
+def _frozen_paths(stage: str, work_dir: Path, skill_dir: Path) -> dict[str, Path]:
+    if stage == "gold":
+        return {"gold.json": work_dir / "gold.json"}
+    paths = {name: work_dir / name for name in INPUT_FILES}
+    paths.update({name: skill_dir / name for name in SKILL_FILES})
+    return paths
+
+
+def freeze(
+    work_dir: Path,
+    stage: str,
+    skill_dir: Path = SKILL_DIR,
+    now: datetime | None = None,
+) -> dict:
+    """Hash the files of ``stage`` into ``manifest.json``; return the manifest."""
+    manifest_path = work_dir / "manifest.json"
+    manifest = load_json(manifest_path) if manifest_path.exists() else {}
+    if stage in manifest:
+        raise EvalRefusal(f"already-frozen:{stage}")
+    if stage == "gold":
+        verify(work_dir, "inputs", skill_dir)
+    files: dict[str, str] = {}
+    for name, path in _frozen_paths(stage, work_dir, skill_dir).items():
+        if not path.is_file():
+            raise EvalRefusal(f"missing-input:{name}")
+        files[name] = sha256_file(path)
+    stamp = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")
+    manifest[stage] = {"frozen_at": stamp, "files": files}
+    write_json(manifest_path, manifest)
+    return manifest
+
+
+def verify(work_dir: Path, stage: str, skill_dir: Path = SKILL_DIR) -> int:
+    """Check every frozen file of ``stage``; return the file count or refuse."""
+    manifest_path = work_dir / "manifest.json"
+    manifest = load_json(manifest_path) if manifest_path.exists() else {}
+    if stage not in manifest:
+        raise EvalRefusal(f"not-frozen:{stage}")
+    paths = _frozen_paths(stage, work_dir, skill_dir)
+    for name, expected in manifest[stage]["files"].items():
+        path = paths.get(name)
+        if path is None or not path.is_file() or sha256_file(path) != expected:
+            raise EvalRefusal(f"frozen-changed:{name}")
+    return len(manifest[stage]["files"])
+
+
+def verify_all(work_dir: Path, skill_dir: Path = SKILL_DIR) -> None:
+    for stage in STAGES:
+        verify(work_dir, stage, skill_dir)
+
+
+# --------------------------------------------------------------------------
+# Scoring
+# --------------------------------------------------------------------------
+
+
+def _path_category(entry: object) -> tuple[str, str]:
+    if isinstance(entry, dict):
+        return entry["path"], entry["category"]
+    return entry.path, entry.category  # type: ignore[attr-defined]
+
+
+def score_call(gold_entries: list, reply_entries: list | None) -> dict:
+    """Compare one reply with its gold list by exact repository-relative path.
+
+    ``missed`` holds the gold files the reply lacks, by the gold category; ``added`` holds
+    the reply files the gold list lacks, by the category the model gave; ``recategorised``
+    counts files both lists hold under different categories. ``reply_entries`` None is a
+    reply that did not parse: every gold file is missed and ``format_error`` is true.
+    """
+    gold = dict(_path_category(e) for e in gold_entries)
+    result: dict = {
+        "format_error": reply_entries is None,
+        "missed": {c: [] for c in CATEGORIES},
+        "added": {c: [] for c in CATEGORIES},
+        "gold_by_category": {c: 0 for c in CATEGORIES},
+        "found_by_category": {c: 0 for c in CATEGORIES},
+        "recategorised": 0,
+    }
+    reply = dict(_path_category(e) for e in reply_entries or [])
+    for path, category in sorted(gold.items()):
+        result["gold_by_category"][category] += 1
+        if path not in reply:
+            result["missed"][category].append(path)
+            continue
+        result["found_by_category"][category] += 1
+        if reply[path] != category:
+            result["recategorised"] += 1
+    for path, category in sorted(reply.items()):
+        if path not in gold:
+            result["added"][category].append(path)
+    return result
+
+
+def cost_usd(tokens: dict | None, price: dict | None) -> float | None:
+    """Cost of one call from its tokens and ``prices.json`` (USD per million tokens).
+
+    A ``subscription`` model costs 0.0 USD, a known cost. Unknown tokens or an incomplete
+    price give None.
+    """
+    if price is None:
+        return None
+    if price.get("subscription"):
+        return 0.0
+    if not tokens or tokens.get("input") is None or tokens.get("output") is None:
+        return None
+    try:
+        rates = (price["input"], price["cached_input"], price["output"])
+    except KeyError:
+        return None
+    used = (tokens["input"], tokens.get("cached_input") or 0, tokens["output"])
+    return sum(n * rate for n, rate in zip(used, rates, strict=True)) / 1_000_000
+
+
+def load_rows(work_dir: Path) -> list[dict]:
+    path = work_dir / "calls.jsonl"
+    if not path.exists():
+        return []
+    rows = []
+    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
+        if not line.strip():
+            continue
+        try:
+            rows.append(json.loads(line))
+        except ValueError as exc:
+            raise EvalRefusal(f"unreadable:calls.jsonl:{number}") from exc
+    return rows
+
+
+def effective_rows(rows: list[dict], role: str) -> dict[tuple[str, str], dict]:
+    """The highest-attempt row of each (model, case) of ``role``; a later row wins a tie."""
+    best: dict[tuple[str, str], dict] = {}
+    for row in rows:
+        if row.get("role") != role:
+            continue
+        key = (row["model"], str(row["case"]))
+        if key not in best or row["attempt"] >= best[key]["attempt"]:
+            best[key] = row
+    return best
+
+
+def _parse(text: str | None) -> list | None:
+    if text is None:
+        return None
+    try:
+        return parse_list(text)
+    except ListError:
+        return None
+
+
+def score_rows(
+    rows: list[dict], gold: dict, case_ids: list[str], read_reply
+) -> tuple[list[str], dict[str, dict[str, dict]], dict[str, dict[str, int]]]:
+    """Score the effective candidate row of every model and case.
+
+    Returns the model ids in order of first appearance, the score of each valid
+    (served) pair and, per model, how many pairs are INVALID by status. A pair whose
+    highest attempt is not ``served``, or that has no row, is INVALID and never scored.
+    """
+    effective = effective_rows(rows, "candidate")
+    models = list(
+        dict.fromkeys(row["model"] for row in rows if row.get("role") == "candidate")
+    )
+    scores: dict[str, dict[str, dict]] = {m: {} for m in models}
+    invalid: dict[str, dict[str, int]] = {m: {} for m in models}
+    for model in models:
+        for case in case_ids:
+            row = effective.get((model, case))
+            status = row["status"] if row else "missing"
+            if row is None or status != "served":
+                invalid[model][status] = invalid[model].get(status, 0) + 1
+                continue
+            entries = _parse(read_reply(row))
+            scores[model][case] = {
+                "row": row,
+                "score": score_call(gold[case], entries),
+            }
+    return models, scores, invalid
+
+
+def summarize(
+    rows: list[dict],
+    gold: dict,
+    prices: dict,
+    case_ids: list[str],
+    read_reply,
+) -> dict:
+    models, scores, invalid = score_rows(rows, gold, case_ids, read_reply)
+    out = []
+    for model in models:
+        pairs = scores[model].values()
+        missed = {c: 0 for c in CATEGORIES}
+        added = {c: 0 for c in CATEGORIES}
+        gold_total = found = pin_total = pin_found = recat = format_errors = 0
+        costs: list[float | None] = []
+        seconds: list[float] = []
+        for pair in pairs:
+            score, row = pair["score"], pair["row"]
+            for c in CATEGORIES:
+                missed[c] += len(score["missed"][c])
+                added[c] += len(score["added"][c])
+            gold_total += sum(score["gold_by_category"].values())
+            found += sum(score["found_by_category"].values())
+            pin_total += sum(score["gold_by_category"][c] for c in COPY_PIN)
+            pin_found += sum(score["found_by_category"][c] for c in COPY_PIN)
+            recat += score["recategorised"]
+            format_errors += int(score["format_error"])
+            tokens = {
+                "input": row.get("tokens_in"),
+                "cached_input": row.get("tokens_cached"),
+                "output": row.get("tokens_out"),
+            }
+            costs.append(cost_usd(tokens, prices.get(model)))
+            if row.get("seconds") is not None:
+                seconds.append(row["seconds"])
+        valid = len(scores[model])
+        known = valid > 0 and all(c is not None for c in costs)
+        out.append(
+            {
+                "model": model,
+                "cases_valid": valid,
+                "invalid": dict(invalid[model]),
+                "invalid_count": sum(invalid[model].values()),
+                "missed": missed,
+                "added": added,
+                "recategorised": recat,
+                "format_errors": format_errors,
+                "found": found,
+                "gold_total": gold_total,
+                "recall": found / gold_total if gold_total else float(valid > 0),
+                "copy_pin_found": pin_found,
+                "copy_pin_total": pin_total,
+                "recall_copy_pin": pin_found / pin_total
+                if pin_total
+                else float(valid > 0),
+                "cost_usd": sum(costs) if known else None,
+                "median_seconds": statistics.median(seconds) if seconds else None,
+            }
+        )
+    return {"n_cases": len(case_ids), "models": out}
+
+
+# --------------------------------------------------------------------------
+# The rule and the choice
+# --------------------------------------------------------------------------
+
+
+def costs_tie(a: float, b: float, margin: float) -> bool:
+    """Two total costs tie when they differ by at most ``margin`` of the larger one."""
+    if a == 0.0 and b == 0.0:
+        return True
+    return abs(a - b) <= margin * max(a, b)
+
+
+def select_model(summary: dict, rule: dict) -> tuple[dict | None, str]:
+    """Pick the model by the frozen rule; return ``(row, "")`` or ``(None, why)``."""
+    eligible, why = [], []
+    for row in summary["models"]:
+        lacking = []
+        if (
+            row["cases_valid"] != summary["n_cases"]
+            or row["cases_valid"] < rule["min_cases"]
+        ):
+            lacking.append("cases")
+        if row["cost_usd"] is None:
+            lacking.append("cost-unknown")
+        if row["recall"] < rule["min_recall"]:
+            lacking.append("recall")
+        if row["recall_copy_pin"] < rule["min_recall_copy_pin"]:
+            lacking.append("recall-copy-pin")
+        if lacking:
+            why.append(f"{row['model']}={'+'.join(lacking)}")
+        else:
+            eligible.append(row)
+    if not eligible:
+        return None, ";".join(why) or "no-models"
+    cheapest = min(row["cost_usd"] for row in eligible)
+    tied = [
+        row
+        for row in eligible
+        if costs_tie(row["cost_usd"], cheapest, rule["tie_cost_margin"])
+    ]
+    chosen = min(
+        tied,
+        key=lambda r: (
+            r["median_seconds"] if r["median_seconds"] is not None else float("inf"),
+            r["cost_usd"],
+            r["model"],
+        ),
+    )
+    return chosen, ""
+
+
+# --------------------------------------------------------------------------
+# Commands
+# --------------------------------------------------------------------------
+
+
+def load_cases(work_dir: Path) -> list[str]:
+    data = load_json(work_dir / "cases.json")
+    return [str(case["number"]) for case in data["cases"]]
+
+
+def build_gold(work_dir: Path) -> dict:
+    """Write ``gold.json`` from the highest-attempt served, checked gold reply per case."""
+    case_ids = load_cases(work_dir)
+    latest: dict[str, dict] = {}
+    for row in load_rows(work_dir):
+        if row.get("role") == "gold":
+            case = str(row["case"])
+            if case not in latest or row["attempt"] >= latest[case]["attempt"]:
+                latest[case] = row
+    gold: dict[str, list[dict]] = {}
+    for case in case_ids:
+        row = latest.get(case)
+        if row is None:
+            raise EvalRefusal(f"gold-missing:{case}")
+        if row["status"] != "served":
+            raise EvalRefusal(f"gold-not-served:{case}")
+        if row["check"] != "ok":
+            raise EvalRefusal(f"gold-check:{case}:{row['check']}")
+        try:
+            text = (work_dir / row["reply"]).read_text(encoding="utf-8")
+            entries = parse_list(text)
+        except OSError as exc:
+            raise EvalRefusal(f"gold-unreadable:{case}") from exc
+        except ListError as exc:
+            raise EvalRefusal(f"gold-unparseable:{case}:{exc.code}") from exc
+        gold[case] = [
+            {"path": e.path, "category": e.category, "reason": e.reason}
+            for e in entries
+        ]
+    write_json(work_dir / "gold.json", gold)
+    return gold
+
+
+def _reader(work_dir: Path):
+    def read_reply(row: dict) -> str | None:
+        try:
+            return (work_dir / row["reply"]).read_text(encoding="utf-8")
+        except (OSError, KeyError, TypeError):
+            return None
+
+    return read_reply
+
+
+def _load_run(work_dir: Path, skill_dir: Path) -> tuple[dict, dict, dict, list[str]]:
+    verify_all(work_dir, skill_dir)
+    return (
+        load_json(work_dir / "gold.json"),
+        load_json(work_dir / "prices.json"),
+        load_json(work_dir / "rule.json"),
+        load_cases(work_dir),
+    )
+
+
+def cmd_score(work_dir: Path, skill_dir: Path) -> int:
+    gold, _, _, case_ids = _load_run(work_dir, skill_dir)
+    models, scores, invalid = score_rows(
+        load_rows(work_dir), gold, case_ids, _reader(work_dir)
+    )
+    out = [
+        {
+            "model": m,
+            "case": case,
+            "attempt": pair["row"]["attempt"],
+            **pair["score"],
+        }
+        for m in models
+        for case, pair in scores[m].items()
+    ]
+    write_json(work_dir / "scores.json", {"scores": out, "invalid": invalid})
+    print(f"scored calls={len(out)}")
+    return 0
+
+
+def _count_text(counts: dict[str, int]) -> str:
+    shown = [f"{c}:{n}" for c, n in counts.items() if n]
+    return ", ".join(shown) or "none"
+
+
+def render_results(summary: dict, case_ids: list[str], gold_model: dict) -> str:
+    lines = [
+        "# Allowed-files eval results",
+        "",
+        "| Model | Cases valid | INVALID | Files missed | Files wrongly added | Recall |"
+        " Copy + byte-copy-pin recall | Total cost (USD) | Median seconds per case |",
+        "|---|---|---|---|---|---|---|---|---|",
+    ]
+    for m in summary["models"]:
+        invalid = (
+            f"{m['invalid_count']} ({_count_text(m['invalid'])})"
+            if m["invalid_count"]
+            else "0"
+        )
+        cost = "unknown" if m["cost_usd"] is None else f"{m['cost_usd']:.4f}"
+        seconds = (
+            "unknown" if m["median_seconds"] is None else f"{m['median_seconds']:.1f}"
+        )
+        lines.append(
+            f"| {m['model']} | {m['cases_valid']}/{summary['n_cases']} | {invalid} "
+            f"| {_count_text(m['missed'])} | {_count_text(m['added'])} "
+            f"| {m['recall']:.2f} | {m['recall_copy_pin']:.2f} | {cost} | {seconds} |"
+        )
+    complete = [
+        m["model"] for m in summary["models"] if m["cases_valid"] == summary["n_cases"]
+    ]
+    refused = [
+        f"{m['model']} ({_count_text(m['invalid'])})"
+        for m in summary["models"]
+        if m["invalid_count"]
+    ]
+    lines += [
+        "",
+        f"Models that ran with every case valid ({len(complete)}): {', '.join(complete) or 'none'}.",
+        f"Refused or unserved: {', '.join(refused) or 'none'}.",
+        f"Gold model: {gold_model['picker_id']} (expected native model {gold_model['expected_native']}).",
+        f"Cases ({len(case_ids)}): {', '.join(case_ids)}.",
+        "",
+        KNOWN_LIMIT,
+        "",
+    ]
+    return "\n".join(lines)
+
+
+def cmd_report(work_dir: Path, skill_dir: Path) -> int:
+    gold, prices, rule, case_ids = _load_run(work_dir, skill_dir)
+    summary = summarize(load_rows(work_dir), gold, prices, case_ids, _reader(work_dir))
+    if summary["n_cases"] < rule["min_cases"]:
+        raise EvalRefusal(f"too-few-cases:{summary['n_cases']}/{rule['min_cases']}")
+    full = [m for m in summary["models"] if m["cases_valid"] == summary["n_cases"]]
+    if len(full) < rule["min_models"]:
+        raise EvalRefusal(f"too-few-models:{len(full)}/{rule['min_models']}")
+    models = load_json(work_dir / "models.json")
+    write_json(
+        work_dir / "results.json",
+        {
+            "case_ids": case_ids,
+            "gold_model": models["gold"],
+            "rule_sha256": sha256_file(work_dir / "rule.json"),
+            **summary,
+        },
+    )
+    (work_dir / "results.md").write_text(
+        render_results(summary, case_ids, models["gold"]), encoding="utf-8"
+    )
+    print(f"report models={len(summary['models'])} complete={len(full)}")
+    return 0
+
+
+def cmd_select(work_dir: Path, skill_dir: Path) -> int:
+    verify_all(work_dir, skill_dir)
+    rule = load_json(work_dir / "rule.json")
+    results = load_json(work_dir / "results.json")
+    chosen, why = select_model(results, rule)
+    if chosen is None:
+        raise EvalRefusal(f"no-model-eligible:{why}")
+    expected = {
+        c["picker_id"]: c["expected_native"]
+        for c in load_json(work_dir / "models.json")["candidates"]
+    }
+    write_json(
+        work_dir / "chosen-model.json",
+        {
+            "picker_id": chosen["model"],
+            "expected_native": expected.get(chosen["model"]),
+            "chosen_on": chosen,
+            "rule_sha256": sha256_file(work_dir / "rule.json"),
+            "results_sha256": sha256_file(work_dir / "results.json"),
+        },
+    )
+    print(f"chosen:{chosen['model']}")
+    return 0
+
+
+def build_parser() -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(
+        description=__doc__.splitlines()[0], allow_abbrev=False
+    )
+    sub = parser.add_subparsers(dest="command", required=True)
+
+    def add(name: str, help_text: str, stage: bool = False) -> argparse.ArgumentParser:
+        p = sub.add_parser(name, help=help_text, allow_abbrev=False)
+        p.add_argument(
+            "--work-dir", required=True, type=Path, help="the eval work directory"
+        )
+        p.add_argument(
+            "--skill-dir", type=Path, default=SKILL_DIR, help=argparse.SUPPRESS
+        )
+        if stage:
+            p.add_argument("--stage", required=True, choices=STAGES)
+        return p
+
+    add("freeze", "hash the frozen files of a stage", stage=True)
+    add("verify", "check the frozen files of a stage", stage=True)
+    add("build-gold", "write gold.json from the gold replies")
+    add("score", "score every valid candidate call")
+    add("report", "write results.json and results.md")
+    add("select", "apply the frozen rule and write chosen-model.json")
+    return parser
+
+
+def main(argv: list[str] | None = None) -> int:
+    args = build_parser().parse_args(sys.argv[1:] if argv is None else argv)
+    work_dir, skill_dir = args.work_dir, args.skill_dir
+    try:
+        if args.command == "freeze":
+            manifest = freeze(work_dir, args.stage, skill_dir)
+            print(
+                f"frozen stage={args.stage} files={len(manifest[args.stage]['files'])}"
+            )
+        elif args.command == "verify":
+            print(
+                f"ok stage={args.stage} files={verify(work_dir, args.stage, skill_dir)}"
+            )
+        elif args.command == "build-gold":
+            print(f"gold cases={len(build_gold(work_dir))}")
+        elif args.command == "score":
+            return cmd_score(work_dir, skill_dir)
+        elif args.command == "report":
+            return cmd_report(work_dir, skill_dir)
+        elif args.command == "select":
+            return cmd_select(work_dir, skill_dir)
+    except EvalRefusal as exc:
+        print(f"refused:{exc.code}")
+        return 1
+    return 0
+
+
+if __name__ == "__main__":
+    sys.exit(main())

=== new file tests/skills/test_allowed_files_eval.py ===
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
new file mode 100644
index 000000000..1f7a1c628
--- /dev/null
+++ b/tests/skills/test_allowed_files_eval.py
@@ -0,0 +1,551 @@
+"""Tests for the allowed-files eval of the sc-issue-protocol skill (issue 1616).
+
+`scripts/eval_allowed_files.py` freezes the eval inputs, scores replies against a gold
+list, writes the report and applies the frozen rule. No test starts a model: every call
+row is built here, and the work directory is a temporary one.
+"""
+
+import importlib.util
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
+SCRIPT = SKILL / "scripts/eval_allowed_files.py"
+
+
+def _load(path: Path, name: str):
+    spec = importlib.util.spec_from_file_location(name, path)
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[name] = module  # a dataclass looks its module up here
+    spec.loader.exec_module(module)
+    return module
+
+
+ev = _load(SCRIPT, "eval_allowed_files_under_test")
+
+CASES = ["101", "102", "103", "104", "105"]
+GOLD_ROWS = [
+    ("src/a.py", "touched", "The change edits it."),
+    ("plugins/a.py", "copy", "A mirror of src/a.py."),
+    ("docs/a.md", "wording-pin-doc", "It quotes the sentence."),
+]
+HEADER = "| Path | Category | Reason |\n|---|---|---|\n"
+RULE = {
+    "min_models": 6,
+    "min_cases": 5,
+    "min_recall": 0.8,
+    "min_recall_copy_pin": 0.8,
+    "tie_cost_margin": 0.1,
+}
+
+
+def table(rows) -> str:
+    return HEADER + "".join(f"| {p} | {c} | {r} |\n" for p, c, r in rows)
+
+
+def gold_dict(cases=CASES) -> dict:
+    return {
+        c: [{"path": p, "category": k, "reason": r} for p, k, r in GOLD_ROWS]
+        for c in cases
+    }
+
+
+def entries(rows) -> list[dict]:
+    return [{"path": p, "category": c} for p, c, *_ in rows]
+
+
+# --- scoring ---------------------------------------------------------------------------
+
+
+def test_score_call_compares_exact_paths_and_counts_by_category():
+    reply = [
+        {"path": "src/a.py", "category": "touched"},
+        {"path": "plugins/a.py", "category": "touched"},  # found, another category
+        {"path": "docs/A.md", "category": "wording-pin-doc"},  # not the gold path
+        {"path": "tests/t.py", "category": "wording-pin-test"},  # wrongly added
+    ]
+    score = ev.score_call(entries(GOLD_ROWS), reply)
+    assert score["missed"]["wording-pin-doc"] == ["docs/a.md"]
+    assert sum(len(v) for v in score["missed"].values()) == 1
+    assert score["added"]["wording-pin-doc"] == ["docs/A.md"]
+    assert score["added"]["wording-pin-test"] == ["tests/t.py"]
+    assert sum(len(v) for v in score["added"].values()) == 2
+    assert score["found_by_category"]["touched"] == 1
+    assert score["found_by_category"]["copy"] == 1
+    assert score["format_error"] is False
+
+
+def test_a_found_file_given_another_category_is_counted_not_missed():
+    reply = entries(GOLD_ROWS)
+    reply[1] = {"path": "plugins/a.py", "category": "wording-pin-test"}
+    score = ev.score_call(entries(GOLD_ROWS), reply)
+    assert score["recategorised"] == 1
+    assert all(not v for v in score["missed"].values())
+    assert all(not v for v in score["added"].values())
+
+
+def test_a_reply_that_does_not_parse_misses_every_gold_file():
+    score = ev.score_call(entries(GOLD_ROWS), None)
+    assert score["format_error"] is True
+    assert sorted(p for v in score["missed"].values() for p in v) == sorted(
+        p for p, *_ in GOLD_ROWS
+    )
+    assert all(not v for v in score["added"].values())
+
+
+# --- cost ------------------------------------------------------------------------------
+
+PRICE = {"input": 2.0, "cached_input": 0.5, "output": 10.0}
+
+
+def test_cost_comes_from_tokens_and_the_price_table():
+    tokens = {"input": 1_000_000, "cached_input": 2_000_000, "output": 100_000}
+    assert ev.cost_usd(tokens, PRICE) == pytest.approx(2.0 + 1.0 + 1.0)
+
+
+def test_a_subscription_model_costs_zero_even_without_tokens():
+    assert ev.cost_usd(None, {"subscription": True}) == 0.0
+    assert ev.cost_usd({"input": None, "output": None}, {"subscription": True}) == 0.0
+
+
+@pytest.mark.parametrize(
+    ("tokens", "price"),
+    [
+        (None, PRICE),
+        ({"input": None, "output": 5}, PRICE),
+        ({"input": 5, "output": None}, PRICE),
+        ({"input": 5, "output": 5}, None),
+        ({"input": 5, "output": 5}, {"input": 1.0}),
+    ],
+)
+def test_unknown_tokens_or_prices_give_a_null_cost(tokens, price):
+    assert ev.cost_usd(tokens, price) is None
+
+
+# --- rows, INVALID and the summary -------------------------------------------------------
+
+
+def row(model, case, attempt=1, status="served", check="ok", seconds=10.0, **extra):
+    base = {
+        "case": int(case),
+        "model": model,
+        "role": "candidate",
+        "attempt": attempt,
+        "status": status,
+        "check": check,
+        "seconds": seconds,
+        "tokens_in": 1_000_000,
+        "tokens_cached": 0,
+        "tokens_out": 100_000,
+        "client_cost": None,
+        "reply": f"replies/{model}-{case}-{attempt}.md",
+    }
+    base.update(extra)
+    return base
+
+
+def reader(texts):
+    return lambda r: texts.get(r["reply"])
+
+
+def perfect(rows):
+    return {r["reply"]: table(GOLD_ROWS) for r in rows}
+
+
+def test_the_highest_attempt_is_the_effective_row_and_only_served_rows_score():
+    rows = [
+        row("m", "101", 1, status="unserved"),
+        row("m", "101", 2),  # effective, served
+        row("m", "102", 1),
+        row("m", "102", 2, status="substituted"),  # effective but not served
+        row("m", "103", 1, status="unknown"),
+    ]
+    summary = ev.summarize(
+        rows, gold_dict(CASES[:4]), {"m": PRICE}, CASES[:4], reader(perfect(rows))
+    )
+    m = summary["models"][0]
+    assert m["cases_valid"] == 1
+    assert m["invalid"] == {"substituted": 1, "unknown": 1, "missing": 1}
+    assert m["invalid_count"] == 3
+    # the INVALID rows are left out of every figure, never rescored
+    assert m["found"] == m["gold_total"] == 3
+    assert m["cost_usd"] == pytest.approx(2.0 + 1.0)
+
+
+def test_the_summary_holds_recall_copy_pin_recall_cost_and_median_time():
+    texts = {}
+    rows = []
+    for i, case in enumerate(CASES[:3]):
+        r = row("m", case, seconds=[5.0, 7.0, 40.0][i])
+        rows.append(r)
+        # case 101 misses the mirror (a copy file), the others are perfect
+        keep = GOLD_ROWS[:1] + GOLD_ROWS[2:] if case == "101" else GOLD_ROWS
+        texts[r["reply"]] = table(keep)
+    summary = ev.summarize(
+        rows, gold_dict(CASES[:3]), {"m": PRICE}, CASES[:3], reader(texts)
+    )
+    m = summary["models"][0]
+    assert m["missed"]["copy"] == 1 and m["missed"]["touched"] == 0
+    assert m["recall"] == pytest.approx(8 / 9)
+    assert m["copy_pin_total"] == 3 and m["copy_pin_found"] == 2
+    assert m["recall_copy_pin"] == pytest.approx(2 / 3)
+    assert m["cost_usd"] == pytest.approx(9.0)
+    assert m["median_seconds"] == 7.0
+
+
+def test_an_unparseable_reply_is_a_format_error_with_every_file_missed():
+    rows = [row("m", "101")]
+    summary = ev.summarize(
+        rows,
+        gold_dict(["101"]),
+        {"m": PRICE},
+        ["101"],
+        reader({rows[0]["reply"]: "I cannot."}),
+    )
+    m = summary["models"][0]
+    assert m["format_errors"] == 1 and m["recall"] == 0.0 and m["found"] == 0
+    assert sum(m["missed"].values()) == 3
+
+
+def test_a_row_with_unknown_tokens_gives_the_model_an_unknown_total_cost():
+    rows = [row("m", "101", tokens_in=None)]
+    summary = ev.summarize(
+        rows, gold_dict(["101"]), {"m": PRICE}, ["101"], reader(perfect(rows))
+    )
+    assert summary["models"][0]["cost_usd"] is None
+
+
+# --- freeze and verify ------------------------------------------------------------------
+
+
+def make_work(tmp_path, with_gold=True):
+    work = tmp_path / "work"
+    skill = tmp_path / "skill"
+    (skill / "refs").mkdir(parents=True)
+    (skill / "scripts").mkdir()
+    for name in ev.SKILL_FILES:
+        (skill / name).write_text(f"frozen {name}\n")
+    work.mkdir()
+    ev.write_json(
+        work / "cases.json",
+        {"cases": [{"number": int(c), "title": f"t{c}"} for c in CASES], "dropped": []},
+    )
+    ev.write_json(
+        work / "models.json",
+        {
+            "gold": {"picker_id": "gold-model", "expected_native": "gold-native"},
+            "candidates": [
+                {"picker_id": f"m{i}", "expected_native": f"n{i}"} for i in range(1, 9)
+            ],
+        },
+    )
+    ev.write_json(work / "prices.json", {f"m{i}": PRICE for i in range(1, 9)})
+    ev.write_json(work / "rule.json", RULE)
+    if with_gold:
+        ev.write_json(work / "gold.json", gold_dict())
+    return work, skill
+
+
+FROZEN_INPUTS = [*ev.INPUT_FILES, *ev.SKILL_FILES]
+
+
+def test_freeze_then_verify_passes_and_lists_every_hashed_input(tmp_path):
+    work, skill = make_work(tmp_path)
+    manifest = ev.freeze(work, "inputs", skill)
+    assert sorted(manifest["inputs"]["files"]) == sorted(FROZEN_INPUTS)
+    assert ev.verify(work, "inputs", skill) == 7
+    ev.freeze(work, "gold", skill)
+    assert ev.verify(work, "gold", skill) == 1
+    assert sorted(json.loads((work / "manifest.json").read_text())) == [
+        "gold",
+        "inputs",
+    ]
+
+
+@pytest.mark.parametrize("name", FROZEN_INPUTS)
+def test_a_one_byte_change_to_any_frozen_input_makes_verify_refuse(tmp_path, name):
+    work, skill = make_work(tmp_path)
+    ev.freeze(work, "inputs", skill)
+    path = (skill / name) if name in ev.SKILL_FILES else (work / name)
+    path.write_bytes(path.read_bytes() + b" ")
+    with pytest.raises(ev.EvalRefusal) as caught:
+        ev.verify(work, "inputs", skill)
+    assert caught.value.code == f"frozen-changed:{name}"
+
+
+def test_a_one_byte_change_to_gold_makes_verify_refuse_and_the_cli_prints_it(
+    tmp_path, capsys
+):
+    work, skill = make_work(tmp_path)
+    ev.freeze(work, "inputs", skill)
+    ev.freeze(work, "gold", skill)
+    gold = work / "gold.json"
+    gold.write_bytes(gold.read_bytes() + b" ")
+    argv = [
+        "verify",
+        "--work-dir",
+        str(work),
+        "--skill-dir",
+        str(skill),
+        "--stage",
+        "gold",
+    ]
+    assert ev.main(argv) == 1
+    assert capsys.readouterr().out.strip() == "refused:frozen-changed:gold.json"
+
+
+def test_verify_refuses_a_stage_that_was_never_frozen_and_freeze_never_repeats(
+    tmp_path,
+):
+    work, skill = make_work(tmp_path)
+    with pytest.raises(ev.EvalRefusal, match="not-frozen:inputs"):
+        ev.verify(work, "inputs", skill)
+    ev.freeze(work, "inputs", skill)
+    with pytest.raises(ev.EvalRefusal, match="already-frozen:inputs"):
+        ev.freeze(work, "inputs", skill)
+
+
+def test_the_gold_freeze_needs_the_inputs_to_still_verify(tmp_path):
+    work, skill = make_work(tmp_path)
+    ev.freeze(work, "inputs", skill)
+    (work / "rule.json").write_text("{}\n")
+    with pytest.raises(ev.EvalRefusal, match="frozen-changed:rule.json"):
+        ev.freeze(work, "gold", skill)
+
+
+def test_the_runs_of_score_report_and_select_verify_first(tmp_path):
+    work, skill = make_work(tmp_path)
+    for command in ("score", "report", "select"):
+        argv = [command, "--work-dir", str(work), "--skill-dir", str(skill)]
+        assert ev.main(argv) == 1  # nothing is frozen yet
+    assert not (work / "results.json").exists()
+    assert not (work / "chosen-model.json").exists()
+
+
+# --- report ------------------------------------------------------------------------------
+
+
+def run_work(tmp_path, models, cases=CASES, texts_for=None):
+    """A frozen work directory with calls for ``models`` (each a dict of settings)."""
+    work, skill = make_work(tmp_path)
+    ev.write_json(
+        work / "cases.json",
+        {"cases": [{"number": int(c), "title": f"t{c}"} for c in cases], "dropped": []},
+    )
+    ev.write_json(work / "gold.json", gold_dict(cases))
+    prices = {}
+    lines = []
+    (work / "replies").mkdir()
+    for spec in models:
+        prices[spec["id"]] = spec.get("price", PRICE)
+        for case in cases:
+            r = row(
+                spec["id"],
+                case,
+                status=spec.get("status", "served"),
+                seconds=spec.get("seconds", 10.0),
+                tokens_in=spec.get("tokens_in", 1_000_000),
+                tokens_out=100_000,
+            )
+            keep = spec.get("rows", GOLD_ROWS)
+            (work / r["reply"]).write_text(table(keep))
+            lines.append(json.dumps(r))
+    (work / "calls.jsonl").write_text("\n".join(lines) + "\n")
+    ev.write_json(work / "prices.json", prices)
+    ev.freeze(work, "inputs", skill)
+    ev.freeze(work, "gold", skill)
+    return work, skill
+
+
+def cli(command, work, skill):
+    return ev.main([command, "--work-dir", str(work), "--skill-dir", str(skill)])
+
+
+SIX = [{"id": f"m{i}"} for i in range(1, 7)]
+
+
+def test_report_writes_results_for_six_valid_models_with_the_table_and_the_limit(
+    tmp_path,
+):
+    work, skill = run_work(tmp_path, SIX + [{"id": "m7", "status": "unserved"}])
+    assert cli("report", work, skill) == 0
+    data = json.loads((work / "results.json").read_text())
+    assert [m["model"] for m in data["models"]][:2] == ["m1", "m2"]
+    md = (work / "results.md").read_text()
+    assert md.count("\n| m") == 7  # one table row per candidate
+    assert "m7 (unserved:5)" in md  # the refused or unserved model is named
+    assert "Models that ran with every case valid (6)" in md
+    assert "gold-model" in md and "101, 102, 103, 104, 105" in md
+    assert "headless main session" in md and "agent-file subagent" in md
+
+
+def test_report_refuses_with_five_valid_models_and_writes_nothing(tmp_path, capsys):
+    work, skill = run_work(tmp_path, SIX[:5] + [{"id": "m6", "status": "unknown"}])
+    assert cli("report", work, skill) == 1
+    assert capsys.readouterr().out.strip() == "refused:too-few-models:5/6"
+    assert not (work / "results.json").exists() and not (work / "results.md").exists()
+
+
+def test_report_refuses_with_fewer_than_min_cases(tmp_path, capsys):
+    work, skill = run_work(tmp_path, SIX, cases=CASES[:4])
+    assert cli("report", work, skill) == 1
+    assert capsys.readouterr().out.strip() == "refused:too-few-cases:4/5"
+    assert not (work / "results.json").exists()
+
+
+# --- select ------------------------------------------------------------------------------
+
+
+def price(rate):
+    return {"input": rate, "cached_input": rate, "output": rate}
+
+
+def selected(tmp_path, specs):
+    work, skill = run_work(tmp_path, specs)
+    assert cli("report", work, skill) == 0
+    code = cli("select", work, skill)
+    chosen = work / "chosen-model.json"
+    return code, (json.loads(chosen.read_text()) if chosen.exists() else None), work
+
+
+def test_select_takes_the_cheapest_eligible_model_and_records_the_hashes(tmp_path):
+    specs = [{"id": f"m{i}", "price": price(1.0 + i)} for i in range(1, 7)]
+    specs[0]["rows"] = GOLD_ROWS[:1]  # the cheapest misses too much: not eligible
+    code, chosen, work = selected(tmp_path, specs)
+    assert code == 0
+    assert chosen["picker_id"] == "m2"
+    assert chosen["expected_native"] == "n2"
+    assert chosen["rule_sha256"] == ev.sha256_file(work / "rule.json")
+    assert chosen["results_sha256"] == ev.sha256_file(work / "results.json")
+    assert chosen["chosen_on"]["recall"] == 1.0
+
+
+def test_a_cost_tie_is_decided_by_the_median_time(tmp_path):
+    specs = [
+        {"id": "m1", "price": price(1.00), "seconds": 30.0},
+        {"id": "m2", "price": price(1.05), "seconds": 12.0},  # within the margin
+        {"id": "m3", "price": price(1.50), "seconds": 1.0},  # outside it
+        *[{"id": f"m{i}", "price": price(9.0)} for i in range(4, 7)],
+    ]
+    code, chosen, _ = selected(tmp_path, specs)
+    assert (code, chosen["picker_id"]) == (0, "m2")
+
+
+def test_two_costs_of_zero_always_tie_and_time_decides(tmp_path):
+    free = {"subscription": True}
+    specs = [
+        {"id": "m1", "price": free, "seconds": 20.0},
+        {"id": "m2", "price": free, "seconds": 8.0},
+        *[{"id": f"m{i}", "price": price(1.0)} for i in range(3, 7)],
+    ]
+    code, chosen, _ = selected(tmp_path, specs)
+    assert (code, chosen["picker_id"]) == (0, "m2")
+    assert ev.costs_tie(0.0, 0.0, 0.0) and not ev.costs_tie(0.0, 0.5, 0.1)
+
+
+def test_select_with_no_eligible_model_exits_one_and_writes_nothing(tmp_path, capsys):
+    specs = [{"id": f"m{i}", "rows": GOLD_ROWS[:1]} for i in range(1, 7)]
+    code, chosen, work = selected(tmp_path, specs)
+    out = capsys.readouterr().out.strip().splitlines()[-1]
+    assert code == 1 and chosen is None
+    assert out.startswith("refused:no-model-eligible:") and "m1=recall" in out
+    assert not (work / "chosen-model.json").exists()
+
+
+def test_a_model_with_an_unknown_cost_is_never_eligible():
+    summary = {
+        "n_cases": 5,
+        "models": [
+            {
+                "model": "a",
+                "cases_valid": 5,
+                "cost_usd": None,
+                "recall": 1.0,
+                "recall_copy_pin": 1.0,
+                "median_seconds": 1.0,
+            }
+        ],
+    }
+    chosen, why = ev.select_model(summary, RULE)
+    assert chosen is None and why == "a=cost-unknown"
+
+
+# --- build-gold --------------------------------------------------------------------------
+
+
+def gold_row(case, attempt=1, status="served", check="ok"):
+    r = row("gold-model", case, attempt, status=status, check=check)
+    r["role"] = "gold"
+    return r
+
+
+def gold_work(tmp_path, rows, texts, cases=CASES[:2]):
+    work, _ = make_work(tmp_path, with_gold=False)
+    ev.write_json(
+        work / "cases.json",
+        {"cases": [{"number": int(c), "title": f"t{c}"} for c in cases], "dropped": []},
+    )
+    (work / "replies").mkdir()
+    for name, text in texts.items():
+        (work / "replies" / name).write_text(text)
+    (work / "calls.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
+    return work
+
+
+def test_build_gold_takes_the_served_retry_after_an_unsuccessful_attempt(tmp_path):
+    rows = [
+        gold_row("101", 1, status="unserved"),
+        gold_row("101", 2),
+        gold_row("102", 1),
+    ]
+    texts = {
+        "gold-model-101-1.md": "not a table",
+        "gold-model-101-2.md": table(GOLD_ROWS),
+        "gold-model-102-1.md": table(GOLD_ROWS[:2]),
+    }
+    work = gold_work(tmp_path, rows, texts)
+    gold = ev.build_gold(work)
+    assert [e["path"] for e in gold["101"]] == [p for p, *_ in GOLD_ROWS]
+    assert [e["path"] for e in gold["102"]] == ["src/a.py", "plugins/a.py"]
+    assert all(e["reason"] for es in gold.values() for e in es)
+    assert json.loads((work / "gold.json").read_text()) == gold
+
+
+@pytest.mark.parametrize(
+    ("rows", "code"),
+    [
+        ([gold_row("101", status="unserved"), gold_row("102")], "gold-not-served:101"),
+        (
+            [gold_row("101", check="refused:missing-path:x"), gold_row("102")],
+            "gold-check:101:refused:missing-path:x",
+        ),
+        ([gold_row("101")], "gold-missing:102"),
+        (
+            [gold_row("101", status="substituted"), gold_row("102")],
+            "gold-not-served:101",
+        ),
+    ],
+)
+def test_build_gold_refuses_and_names_the_case(tmp_path, rows, code):
+    texts = {r["reply"].removeprefix("replies/"): table(GOLD_ROWS) for r in rows}
+    work = gold_work(tmp_path, rows, texts)
+    with pytest.raises(ev.EvalRefusal) as caught:
+        ev.build_gold(work)
+    assert caught.value.code == code
+    assert not (work / "gold.json").exists()
+
+
+def test_build_gold_refuses_an_effective_reply_the_checker_cannot_parse(tmp_path):
+    rows = [gold_row("101"), gold_row("102")]
+    texts = {
+        "gold-model-101-1.md": table(GOLD_ROWS),
+        "gold-model-102-1.md": "no table here",
+    }
+    work = gold_work(tmp_path, rows, texts)
+    with pytest.raises(ev.EvalRefusal, match="gold-unparseable:102:no-table"):
+        ev.build_gold(work)
+    assert not (work / "gold.json").exists()

Codegraph context
index_state: fresh
checked_at: 2026-12-22T19:11:06Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found beyond the files of the diff.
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
