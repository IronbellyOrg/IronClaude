c8e76df8ed327404721b44d3e3361eab1b79fdb0
Review one task for spec compliance.

Task brief: ## Task 4: Implement case schemas, the public loader, case building and the probe builder

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/cases.py`, `src/superclaude/cli/review/decide/eval/probes.py` and `tests/review/decide/eval/test_cases.py`, `test_probes.py` with synthetic fixtures under `tests/review/decide/eval/fixtures/` (no owner text). Schemas (requirements section 4.4): public file `decide-eval-case/1` (`case_id` opaque `c01` to `c30`, `cutoff_at`, `strata`, `decision` as a contract `decisions[]` row with options `o1..oN` in the order asked, `excerpts[]` with ids `x01`.. and `origin_ref`, `source_at`, `text_file`, `sha256`, `recommendation_stripped`), key file `decide-eval-key/1` (`human_option_id`, `owner_words`, `owner_words_ref`, `agent_recommended_option_id`, `had_recommendation`, `later_reversed`, `later_answer_ref`), and one prebuilt contract-valid `decide-request/1` per case with one decision, `config` set explicitly and the excerpt texts carried in the decision `context` prefixed with id and UTC time. Provide `load_public(path) -> dict` (never opens the key folder) and `build-case`, which assembles a case's context under the rules of FR-A-029 and FR-A-038: `cutoff_at` is the owner's answer time; owner-typed turns between the ask and the answer are dropped from the context; repository files come from `git show <commit>:<path>` at the last `origin/integration` commit before the cutoff (through `_proc.py`); issue and comment text is used only when created and last edited before the cutoff; a standing-rule file (project `CLAUDE.md` or a memory rule file) is added as an excerpt only when the ask's transcript shows the agent used it. `build-case` writes the bundle into the private data root only and refuses a target folder inside a git checkout (FR-A-035). Loader hygiene (FR-A-034): reject duplicate JSON keys, duplicate or colliding case ids, excerpt ids not of the form `x[0-9]{2}`, hashes that are not 64 lowercase hex characters, and times without `Z`. Probe schema and builder (FR-A-066): `decide-eval-probe/1` with `probe_id`, `set` (real, synthetic, subtle, control), the public question and options, a `label` (the better option, `equal` or `insufficient_evidence`) and `label_basis` that never rests on the owner's authority or hindsight; `eval build-probes` builds the 19 probe items (5 real-case probes from decisions beyond the drawn 30, 6 synthetic pairs including two `insufficient_evidence` examples, 6 subtle probes, 2 equal controls built by paraphrase) into `probes/` under the private root and refuses a probe whose label has no `label_basis`. Holdback by construction (FR-A-028 a to c, RV-2): `load_public` is the only loader the request builder, runner call path and judge-input builder may import; the case builder, `judge` pair building, `freeze`, `verify`, the leak tools, `case-audit` (its mapping reader prompt holds the owner's words from the key; M17) and `score` may open keys.

Acceptance criteria:
- A unit test patches `open` and fails if `load_public`, the request builder or any function on the model-input path (request builder, runner call path, judge-input builder, seat and chair prompt builders) touches a path under `keys/`; a second test lists the allowed key openers and shows each is outside that path.
- Context-assembly tests on synthetic transcripts and a temporary git repository show an owner turn between ask and answer dropped, a file read from the pre-cutoff commit and not from the working tree, an issue edited after the cutoff excluded, and a standing-rule file included only when the transcript shows it was used.
- Tests cover each rejected-schema case of FR-A-034, a contract compatibility test checks every prebuilt request against the contract section 2 names and types, and `build-case` refuses a target folder inside a git checkout.
- Probe tests build all 19 items from synthetic inputs, refuse a probe without `label_basis`, and check the two `insufficient_evidence` examples and the two controls.
- `uv run pytest tests/review/decide/eval/test_cases.py tests/review/decide/eval/test_probes.py -v` passes; `cases.py` and `probes.py` import no LIVE module (Task 1's layer test stays green).

AC ids (in the order of the Acceptance criteria list): T4.AC1, T4.AC2, T4.AC3, T4.AC4, T4.AC5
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
Start sha: c8e76df8ed327404721b44d3e3361eab1b79fdb0
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index 637c83e86..39f19be72 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -1,22 +1,863 @@
-"""Case selection and case bundles (CORE layer).
+"""Case schemas, the public loader, the request builder and `build-case` (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: section 4.4 (case, key and request files), FR-A-027, FR-A-028
+(holdback by construction), FR-A-029 and FR-A-038 (context rules), FR-A-034
+(loader hygiene), FR-A-035 (private root), RV-2, RV-3.
+
+Holdback by construction. Two registries below name functions by their dotted path:
+
+- `MODEL_INPUT_PATH`: functions on the model-input path (the request builder, the
+  runner call path, the judge-input builder, the seat and chair prompt builders). They
+  may only load cases through `load_public` and never open a path under `keys/`.
+- `KEY_OPENERS`: the only functions allowed to open `keys/`.
+
+A later task that adds a model-input function (or a key opener) appends its dotted
+name to the matching tuple; `tests/review/decide/eval/test_cases.py` reads both tuples,
+checks that every name resolves, that no model-input function reaches a key opener
+through the call graph of its own module, and that a patched `open` sees no `keys/`
+path when the loader and the request builder run.
+
+Git is reached only through `_proc.run_readonly` (read-only subcommands).
 """
 
 from __future__ import annotations
 
+import argparse
+import copy
+import hashlib
+import json
+import os
+import re
 import sys
+from datetime import datetime, timezone
+from pathlib import Path
+from typing import Any
 
-import click
+from superclaude.cli.review.decide import contract
+from superclaude.cli.review.decide.eval import _proc
 
+CASE_SCHEMA = "decide-eval-case/1"
+KEY_SCHEMA = "decide-eval-key/1"
+KEYS_DIRNAME = "keys"
+DEFAULT_BRANCH = "origin/integration"
+TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
+
+_PKG = "superclaude.cli.review.decide.eval"
+# Functions on the model-input path. Append the dotted name of each new one.
+MODEL_INPUT_PATH: tuple[str, ...] = (
+    f"{_PKG}.cases.load_public",
+    f"{_PKG}.cases.load_public_dir",
+    f"{_PKG}.cases.build_request",
+    f"{_PKG}.cases.render_context",
+)
+# The only functions that may open `keys/`. Append the dotted name of each new one.
+KEY_OPENERS: tuple[str, ...] = (
+    f"{_PKG}.cases.load_key",
+    f"{_PKG}.cases.build_case",
+)
+
+DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
+EXCERPT_KINDS = ("file", "issue", "comment", "transcript-excerpt")
+_DECISION_KEYS = frozenset(
+    {"id", "title", "question", "options", "source_refs", "context"}
+)
+_UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
+_HEX64_RE = re.compile(r"[0-9a-f]{64}")
+_EXCERPT_ID_RE = re.compile(r"x[0-9]{2}")
+_CASE_ID_RE = re.compile(r"c(?:0[1-9]|[12][0-9]|30)")
+_OPTION_ID_RE = re.compile(r"o[1-9][0-9]*")
+_WEEK_RE = re.compile(r"\d{4}-W\d{2}")
+# FR-A-027: whole lines of agent-written text that state a recommendation are removed.
+_RECOMMEND_RE = re.compile(
+    r"(?i)\b(?:recommend(?:s|ed|ation|ations)?|my (?:pick|choice)"
+    r"|i(?:'d| would) (?:pick|choose|go with)|suggest(?:s|ed)?)\b"
+)
+_RECOMMENDED_TAG_RE = re.compile(r"(?i)\s*\(recommended\)")
+# FR-A-022: a hit fails the build.
+_SECRET_RES = (
+    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
+    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
+    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
+    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
+    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
+    re.compile(r"(?i)\b(?:api[_-]?key|secret|password|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9/+_-]{16,}"),
+    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\."),
+)
+
+
+class CaseError(Exception):
+    """A case, key or build problem; `code` is the label printed on exit 1."""
+
+    def __init__(self, message: str, code: str = "E-CASE") -> None:
+        super().__init__(message)
+        self.code = code
+
+
+# ---------------------------------------------------------------- strict JSON, times
+
+
+def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
+    out: dict[str, Any] = {}
+    for key, value in pairs:
+        if key in out:
+            raise CaseError(f"duplicate JSON key: {key}", "E-SCHEMA")
+        out[key] = value
+    return out
+
+
+def loads_strict(text: str) -> Any:
+    """Parse JSON and reject a duplicate key anywhere (FR-A-034)."""
+    try:
+        return json.loads(text, object_pairs_hook=_no_duplicate_keys)
+    except json.JSONDecodeError as exc:
+        raise CaseError(f"invalid JSON: {exc}", "E-SCHEMA") from exc
+
+
+def is_utc(value: Any) -> bool:
+    """True for `YYYY-MM-DDTHH:MM:SSZ` only: a time without the Z is rejected."""
+    if not (isinstance(value, str) and _UTC_RE.fullmatch(value)):
+        return False
+    try:
+        datetime.strptime(value, TIME_FORMAT)
+    except ValueError:
+        return False
+    return True
+
+
+def parse_utc(value: str) -> datetime:
+    return datetime.strptime(value, TIME_FORMAT).replace(tzinfo=timezone.utc)
+
+
+def format_utc(moment: datetime) -> str:
+    return moment.astimezone(timezone.utc).strftime(TIME_FORMAT)
+
+
+def _parse_iso(value: Any) -> datetime:
+    """A transcript or issue time (offset or Z, optional fraction) as aware UTC."""
+    if not isinstance(value, str):
+        raise CaseError(f"time is not a string: {value!r}", "E-SPEC")
+    try:
+        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
+    except ValueError as exc:
+        raise CaseError(f"bad time {value!r}", "E-SPEC") from exc
+    if moment.tzinfo is None:
+        raise CaseError(f"time without a zone: {value!r}", "E-SPEC")
+    return moment.astimezone(timezone.utc)
+
+
+# ---------------------------------------------------------------- schema checks
+
+
+def _is_text(value: Any) -> bool:
+    return isinstance(value, str) and bool(value.strip())
+
+
+def validate_public(obj: Any) -> list[str]:
+    """Problems with a decide-eval-case/1 object (structure only; empty when valid)."""
+    if not isinstance(obj, dict):
+        return ["case is not a JSON object"]
+    problems: list[str] = []
+    if obj.get("schema") != CASE_SCHEMA:
+        problems.append(f"schema must be {CASE_SCHEMA!r}")
+    case_id = obj.get("case_id")
+    if not (isinstance(case_id, str) and _CASE_ID_RE.fullmatch(case_id)):
+        problems.append("case_id must be c01 to c30")
+    cutoff = obj.get("cutoff_at")
+    if not is_utc(cutoff):
+        problems.append("cutoff_at must be a UTC time ending in Z")
+    problems += _strata_problems(obj.get("strata"))
+    problems += _decision_problems(obj.get("decision"))
+    problems += _excerpt_problems(obj.get("excerpts"), cutoff)
+    if obj.get("recommendation_stripped") is not True:
+        problems.append("recommendation_stripped must be true")
+    return problems
+
+
+def _strata_problems(strata: Any) -> list[str]:
+    if not isinstance(strata, dict):
+        return ["strata must be an object"]
+    problems = []
+    count = strata.get("option_count")
+    if not (isinstance(count, int) and not isinstance(count, bool) and count >= 2):
+        problems.append("strata.option_count must be an integer of at least 2")
+    for name in ("binary", "override"):
+        if not isinstance(strata.get(name), bool):
+            problems.append(f"strata.{name} must be a boolean")
+    if strata.get("domain") not in DOMAINS:
+        problems.append(f"strata.domain must be one of {', '.join(DOMAINS)}")
+    week = strata.get("week")
+    if not (isinstance(week, str) and _WEEK_RE.fullmatch(week)):
+        problems.append("strata.week must look like 2026-W48")
+    return problems
+
+
+def _decision_problems(decision: Any) -> list[str]:
+    if not isinstance(decision, dict):
+        return ["decision must be an object"]
+    problems = [
+        f"decision has an unknown key: {k}" for k in sorted(set(decision) - _DECISION_KEYS)
+    ]
+    for key in ("id", "title", "question", "context"):
+        if not isinstance(decision.get(key), str):
+            problems.append(f"decision.{key} must be a string")
+    if not _is_text(decision.get("id")):
+        problems.append("decision.id must be non-empty")
+    refs = decision.get("source_refs")
+    if not (isinstance(refs, list) and all(isinstance(r, str) for r in refs)):
+        problems.append("decision.source_refs must be a list of strings")
+    options = decision.get("options")
+    if not isinstance(options, list) or len(options) < 2:
+        problems.append("decision.options must list at least 2 options")
+    else:
+        ids = [o.get("id") if isinstance(o, dict) else None for o in options]
+        if ids != [f"o{i}" for i in range(1, len(options) + 1)]:
+            problems.append("decision.options ids must be o1..oN in the order asked")
+        if not all(isinstance(o, dict) and _is_text(o.get("text")) for o in options):
+            problems.append("every option needs a non-empty text")
+    return problems
+
+
+def _excerpt_problems(excerpts: Any, cutoff: Any) -> list[str]:
+    if not isinstance(excerpts, list):
+        return ["excerpts must be a list"]
+    problems: list[str] = []
+    seen: set[str] = set()
+    for i, ex in enumerate(excerpts):
+        where = f"excerpts[{i}]"
+        if not isinstance(ex, dict):
+            problems.append(f"{where} is not an object")
+            continue
+        ex_id = ex.get("id")
+        if not (isinstance(ex_id, str) and _EXCERPT_ID_RE.fullmatch(ex_id)):
+            problems.append(f"{where}: id must look like x01")
+        elif ex_id in seen:
+            problems.append(f"{where}: duplicate excerpt id {ex_id}")
+        else:
+            seen.add(ex_id)
+        if ex.get("kind") not in EXCERPT_KINDS:
+            problems.append(f"{where}: kind must be one of {', '.join(EXCERPT_KINDS)}")
+        if not _is_text(ex.get("origin_ref")):
+            problems.append(f"{where}: origin_ref must be a non-empty string")
+        at = ex.get("source_at")
+        if not is_utc(at):
+            problems.append(f"{where}: source_at must be a UTC time ending in Z")
+        elif is_utc(cutoff) and at > cutoff:
+            problems.append(f"{where}: source_at is later than cutoff_at")
+        text_file = ex.get("text_file")
+        if not (isinstance(text_file, str) and os.path.isabs(text_file)):
+            problems.append(f"{where}: text_file must be an absolute path")
+        digest = ex.get("sha256")
+        if not (isinstance(digest, str) and _HEX64_RE.fullmatch(digest)):
+            problems.append(f"{where}: sha256 must be 64 lowercase hex characters")
+    return problems
+
+
+def validate_key(obj: Any) -> list[str]:
+    """Problems with a decide-eval-key/1 object (empty when valid)."""
+    if not isinstance(obj, dict):
+        return ["key is not a JSON object"]
+    problems: list[str] = []
+    if obj.get("schema") != KEY_SCHEMA:
+        problems.append(f"schema must be {KEY_SCHEMA!r}")
+    if not (isinstance(obj.get("case_id"), str) and _CASE_ID_RE.fullmatch(obj["case_id"])):
+        problems.append("case_id must be c01 to c30")
+    if not (
+        isinstance(obj.get("human_option_id"), str)
+        and _OPTION_ID_RE.fullmatch(obj["human_option_id"])
+    ):
+        problems.append("human_option_id must look like o2")
+    if not _is_text(obj.get("owner_words")):
+        problems.append("owner_words must be a non-empty string")
+    ref = obj.get("owner_words_ref")
+    if not (
+        isinstance(ref, dict)
+        and ref.get("kind") in ("transcript", "comment")
+        and _is_text(ref.get("ref"))
+        and is_utc(ref.get("at"))
+    ):
+        problems.append("owner_words_ref needs kind transcript|comment, ref and a UTC at")
+    rec = obj.get("agent_recommended_option_id")
+    if not (rec is None or (isinstance(rec, str) and _OPTION_ID_RE.fullmatch(rec))):
+        problems.append("agent_recommended_option_id must be an option id or null")
+    if not isinstance(obj.get("had_recommendation"), bool):
+        problems.append("had_recommendation must be a boolean")
+    elif obj["had_recommendation"] != (rec is not None):
+        problems.append("had_recommendation disagrees with agent_recommended_option_id")
+    if not isinstance(obj.get("later_reversed"), bool):
+        problems.append("later_reversed must be a boolean")
+    later = obj.get("later_answer_ref")
+    if not (later is None or _is_text(later)):
+        problems.append("later_answer_ref must be a string or null")
+    return problems
+
+
+# ---------------------------------------------------------------- loaders
+
+
+def _check_not_keys(path: str | os.PathLike[str], what: str) -> None:
+    parts = os.path.realpath(os.fspath(path)).split(os.sep)
+    if KEYS_DIRNAME in parts:
+        raise CaseError(f"{what} is under the key folder: {path}", "E-KEYS-PATH")
+
+
+def render_context(excerpts: list[dict[str, Any]]) -> str:
+    """The decision `context`: each excerpt in list order, prefixed with id and UTC time."""
+    return "\n\n".join(f"[{e['id']} {e['source_at']}]\n{e['text']}" for e in excerpts)
+
+
+def load_public(path: str | os.PathLike[str]) -> dict[str, Any]:
+    """Load one public case file; never opens the key folder (FR-A-028 b).
+
+    Checks the schema (FR-A-034), reads every excerpt text, verifies its sha256 and that
+    the decision `context` is exactly `render_context(excerpts)`, and returns the case
+    with a `text` entry added to each excerpt (in memory only).
+    """
+    _check_not_keys(path, "public case file")
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except OSError as exc:
+        raise CaseError(f"cannot read case file {path}: {exc}", "E-SCHEMA") from exc
+    case = loads_strict(text)
+    problems = validate_public(case)
+    if problems:
+        raise CaseError(f"{path}: " + "; ".join(problems), "E-SCHEMA")
+    for ex in case["excerpts"]:
+        ex["text"] = _read_excerpt(ex)
+    if case["decision"]["context"] != render_context(case["excerpts"]):
+        raise CaseError(
+            f"{path}: decision.context is not the excerpts in order", "E-SCHEMA"
+        )
+    return case
+
+
+def _read_excerpt(ex: dict[str, Any]) -> str:
+    _check_not_keys(ex["text_file"], "excerpt file")
+    try:
+        raw = Path(ex["text_file"]).read_bytes()
+    except OSError as exc:
+        raise CaseError(f"cannot read excerpt {ex['id']}: {exc}", "E-SCHEMA") from exc
+    if hashlib.sha256(raw).hexdigest() != ex["sha256"]:
+        raise CaseError(f"excerpt {ex['id']} does not match its sha256", "E-SCHEMA")
+    try:
+        return raw.decode("utf-8")
+    except UnicodeDecodeError as exc:
+        raise CaseError(f"excerpt {ex['id']} is not UTF-8", "E-SCHEMA") from exc
+
+
+def load_public_dir(folder: str | os.PathLike[str]) -> list[dict[str, Any]]:
+    """Load every `<case_id>.public.json` in a folder; reject duplicate or colliding ids."""
+    _check_not_keys(folder, "case folder")
+    cases: list[dict[str, Any]] = []
+    seen: dict[str, str] = {}
+    texts: dict[str, str] = {}
+    for path in sorted(Path(folder).glob("*.public.json")):
+        case = load_public(path)
+        case_id = case["case_id"]
+        stem = path.name[: -len(".public.json")]
+        if stem != case_id:
+            raise CaseError(f"{path.name} holds case_id {case_id}: ids collide", "E-SCHEMA")
+        if case_id.lower() in seen:
+            raise CaseError(f"duplicate case id {case_id}", "E-SCHEMA")
+        seen[case_id.lower()] = path.name
+        for ex in case["excerpts"]:
+            if ex["text_file"] in texts:
+                raise CaseError(
+                    f"{case_id} and {texts[ex['text_file']]} share {ex['text_file']}",
+                    "E-SCHEMA",
+                )
+            texts[ex["text_file"]] = case_id
+        cases.append(case)
+    return cases
+
+
+def load_key(path: str | os.PathLike[str]) -> dict[str, Any]:
+    """Load one key file. Key opener: never call this from the model-input path."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except OSError as exc:
+        raise CaseError(f"cannot read key file {path}: {exc}", "E-SCHEMA") from exc
+    key = loads_strict(text)
+    problems = validate_key(key)
+    if problems:
+        raise CaseError(f"{path}: " + "; ".join(problems), "E-SCHEMA")
+    return key
+
+
+def build_request(
+    public: dict[str, Any], *, config: str, output_dir: str | os.PathLike[str]
+) -> dict[str, Any]:
+    """The prebuilt contract-valid decide-request/1 of one case (one decision).
+
+    `config` has no default: an arm never relies on one (contract section 2). The runner
+    replaces `run_id` and `output_dir` per call. Built only from the public case.
+    """
+    if not (isinstance(config, str) and config):
+        raise CaseError("config must be set explicitly", "E-SPEC")
+    stamp = public["cutoff_at"].replace("-", "").replace(":", "")
+    request = {
+        "schema": contract.SCHEMAS["request"],
+        "run_id": f"{stamp}-{public['case_id']}",
+        "output_dir": os.fspath(output_dir),
+        "repo": contract.REPO,
+        "decisions": [copy.deepcopy(public["decision"])],
+        "config": config,
+        "origin": {"kind": "eval"},
+    }
+    problems = contract.validate_request(request)
+    if problems:
+        raise CaseError("prebuilt request is not valid: " + "; ".join(problems), "E-SCHEMA")
+    return request
+
+
+# ---------------------------------------------------------------- build-case: helpers
 
-def select_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+
+def assert_outside_git(path: str | os.PathLike[str]) -> None:
+    """FR-A-035: refuse a folder that is, or sits inside, a git checkout."""
+    here = Path(os.path.realpath(os.fspath(path)))
+    for folder in (here, *here.parents):
+        if (folder / ".git").exists():
+            raise CaseError(
+                f"{path} is inside a git checkout ({folder})", "E-PRIVATE-ROOT"
+            )
+
+
+def data_root() -> Path:
+    """The private data root: outside every checkout, shared by studies, dev/ and probes/."""
+    return Path.home() / ".local" / "share" / "superclaude" / "decide-eval"
+
+
+def strip_recommendation(text: str) -> str:
+    """Drop every line that states a recommendation and any `(Recommended)` tag."""
+    lines = [ln for ln in text.splitlines() if not _RECOMMEND_RE.search(ln)]
+    return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
+
+
+def _secret_hit(text: str) -> bool:
+    return any(rx.search(text) for rx in _SECRET_RES)
+
+
+def _six_word_overlap(text: str, quote: str) -> bool:
+    words = re.findall(r"\w+", text.lower())
+    seen = {tuple(words[i : i + 6]) for i in range(len(words) - 5)}
+    qw = re.findall(r"\w+", quote.lower())
+    return any(tuple(qw[i : i + 6]) in seen for i in range(len(qw) - 5))
+
+
+def _sha256_file(path: Path) -> str:
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+
+def read_transcript(path: str | os.PathLike[str]) -> dict[int, dict[str, Any]]:
+    """Session JSONL as {1-based line number: entry}; lines that are not objects are skipped."""
+    entries: dict[int, dict[str, Any]] = {}
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except OSError as exc:
+        raise CaseError(f"cannot read transcript {path}: {exc}", "E-SPEC") from exc
+    for number, line in enumerate(text.splitlines(), start=1):
+        if not line.strip():
+            continue
+        try:
+            entry = json.loads(line)
+        except json.JSONDecodeError:
+            continue
+        if isinstance(entry, dict):
+            entries[number] = entry
+    return entries
+
+
+def _blocks(entry: dict[str, Any]) -> list[Any]:
+    content = (entry.get("message") or {}).get("content")
+    if isinstance(content, str):
+        return [{"type": "text", "text": content}]
+    return content if isinstance(content, list) else []
+
+
+def _entry_text(entry: dict[str, Any]) -> str:
+    texts = [
+        b["text"]
+        for b in _blocks(entry)
+        if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str)
+    ]
+    return "\n\n".join(t for t in texts if t.strip())
+
+
+def _role(entry: dict[str, Any]) -> str:
+    return str((entry.get("message") or {}).get("role") or entry.get("type") or "")
+
+
+def _is_owner_turn(entry: dict[str, Any]) -> bool:
+    """An owner-typed turn: a user entry with text of its own (not a tool result or meta)."""
+    return (
+        _role(entry) == "user" and not entry.get("isMeta") and bool(_entry_text(entry))
+    )
+
+
+def _agent_blob(entry: dict[str, Any]) -> str:
+    """Assistant text plus tool-call inputs, searched for a standing-rule use."""
+    parts = [_entry_text(entry)]
+    for b in _blocks(entry):
+        if isinstance(b, dict) and b.get("type") == "tool_use":
+            parts.append(json.dumps(b.get("input", {}), sort_keys=True))
+    return "\n".join(parts)
+
+
+def _git(repo: str, *args: str) -> str:
+    result = _proc.run_readonly(["git", *args], cwd=repo)
+    if result.returncode != 0:
+        raise CaseError(f"git {args[0]} failed: {result.stderr.strip()[:200]}", "E-GIT")
+    return result.stdout
+
+
+def snapshot_commit(
+    repo: str, cutoff_at: str, cutoff: datetime, *, branch: str, commit: str | None
+) -> tuple[str, datetime]:
+    """FR-A-029: the last `branch` commit before the cutoff, or the named commit."""
+    for ref in (branch, commit or ""):
+        if ref.startswith("-"):
+            raise CaseError(f"refusing a ref that looks like an option: {ref}", "E-SPEC")
+    if commit:
+        sha = _git(repo, "rev-parse", "--verify", f"{commit}^{{commit}}").strip()
+    else:
+        sha = _git(repo, "rev-list", "-1", f"--before={cutoff_at}", branch).strip()
+    if not sha:
+        raise CaseError(f"no commit of {branch} before {cutoff_at}", "E-GIT")
+    when = datetime.fromtimestamp(
+        int(_git(repo, "log", "-1", "--format=%ct", sha).strip()), tz=timezone.utc
+    )
+    if when >= cutoff:
+        raise CaseError(f"snapshot commit {sha[:12]} is not before the cutoff", "E-LEAK")
+    return sha, when
+
+
+def _git_file(repo: str, sha: str, path: str) -> str:
+    if os.path.isabs(path) or ".." in Path(path).parts:
+        raise CaseError(f"repository path must be relative and inside it: {path}", "E-SPEC")
+    try:
+        return _git(repo, "show", f"{sha}:{path}")
+    except UnicodeDecodeError as exc:
+        raise CaseError(f"{path} is not UTF-8 text", "E-GIT") from exc
+
+
+# ---------------------------------------------------------------- build-case
+
+
+def _require(spec: dict[str, Any], key: str, kind: type | tuple[type, ...]) -> Any:
+    value = spec.get(key)
+    if not isinstance(value, kind) or isinstance(value, bool) and kind is not bool:
+        raise CaseError(f"spec: {key} is missing or has the wrong type", "E-SPEC")
+    return value
+
+
+def _transcript_excerpts(
+    spec: dict[str, Any],
+    entries: dict[int, dict[str, Any]],
+    ask: int,
+    answer: int,
+    dropped: list[dict[str, str]],
+) -> list[dict[str, Any]]:
+    ranges = spec.get("transcript_ranges") or [[ask + 1, answer - 1]]
+    out: list[dict[str, Any]] = []
+    path = spec["transcript"]
+    for first, last in ranges:
+        for number in range(first, last + 1):
+            entry = entries.get(number)
+            if entry is None:
+                continue
+            if number >= answer:
+                raise CaseError(f"transcript line {number} is not before the answer", "E-LEAK")
+            if _is_owner_turn(entry) and ask < number:
+                dropped.append(
+                    {"what": f"transcript line {number}", "reason": "owner turn between ask and answer"}
+                )
+                continue
+            text = strip_recommendation(_entry_text(entry))
+            if _role(entry) not in ("assistant", "user") or not text:
+                continue
+            out.append(
+                {
+                    "kind": "transcript-excerpt",
+                    "origin_ref": f"{path}:{number}",
+                    "at": _parse_iso(entry.get("timestamp")),
+                    "text": text,
+                }
+            )
+    return out
+
+
+def _file_excerpts(
+    spec: dict[str, Any], sha: str, when: datetime, paths: list[str]
+) -> list[dict[str, Any]]:
+    return [
+        {
+            "kind": "file",
+            "origin_ref": f"{p}@{sha}",
+            "at": when,
+            "text": _git_file(spec["repo"], sha, p),
+        }
+        for p in paths
+    ]
+
+
+def _issue_excerpts(
+    spec: dict[str, Any], cutoff: datetime, dropped: list[dict[str, str]]
+) -> list[dict[str, Any]]:
+    out: list[dict[str, Any]] = []
+    for item in spec.get("issues") or []:
+        kind = item.get("kind")
+        if kind not in ("issue", "comment") or not isinstance(item.get("number"), int):
+            raise CaseError("spec: issues[] needs kind issue|comment and a number", "E-SPEC")
+        ref = f"issue {item['number']}" + (
+            f" comment {item['comment_id']}" if kind == "comment" else ""
+        )
+        created, edited = item.get("created_at"), item.get("updated_at")
+        if not created or not edited:
+            dropped.append({"what": ref, "reason": "created or edit time missing"})
+            continue
+        created_dt, edited_dt = _parse_iso(created), _parse_iso(edited)
+        if created_dt >= cutoff or edited_dt >= cutoff:
+            dropped.append({"what": ref, "reason": "created or edited at or after the cutoff"})
+            continue
+        out.append(
+            {"kind": kind, "origin_ref": ref, "at": edited_dt, "text": str(item.get("text", ""))}
+        )
+    return out
+
+
+def _rule_excerpts(
+    spec: dict[str, Any],
+    entries: dict[int, dict[str, Any]],
+    answer: int,
+    sha: str,
+    when: datetime,
+    cutoff: datetime,
+    owner_words: str,
+    dropped: list[dict[str, str]],
+) -> list[dict[str, Any]]:
+    out: list[dict[str, Any]] = []
+    blobs = [_agent_blob(e) for n, e in entries.items() if n < answer and _role(e) == "assistant"]
+    for rule in spec.get("standing_rules") or []:
+        path = rule.get("path")
+        if not _is_text(path):
+            raise CaseError("spec: standing_rules[] needs a path", "E-SPEC")
+        needles = {path, Path(path).name}
+        if not any(n in blob for blob in blobs for n in needles):
+            dropped.append({"what": f"standing rule {path}", "reason": "transcript does not show it used"})
+            continue
+        if rule.get("from", "repo") == "repo":
+            text, at, ref = _git_file(spec["repo"], sha, path), when, f"{path}@{sha}"
+        else:
+            dated = rule.get("dated")
+            if not is_utc(dated) or parse_utc(dated) >= cutoff:
+                raise CaseError(f"standing rule {path} needs a UTC `dated` before the cutoff", "E-SPEC")
+            try:
+                text = Path(path).read_text(encoding="utf-8")
+            except OSError as exc:
+                raise CaseError(f"cannot read standing rule {path}: {exc}", "E-SPEC") from exc
+            at, ref = parse_utc(dated), f"{path}@{dated}"
+        if _six_word_overlap(text, owner_words):
+            raise CaseError(f"standing rule {path} records the case's own answer", "E-LEAK")
+        out.append({"kind": "file", "origin_ref": ref, "at": at, "text": text})
+    return out
+
+
+def write_text(path: Path, text: str) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    tmp = path.with_name(path.name + ".tmp")
+    tmp.write_text(text, encoding="utf-8")
+    os.replace(tmp, path)
+
+
+def write_json(path: Path, obj: Any) -> None:
+    write_text(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
+
+
+def build_case(
+    spec: dict[str, Any], root: str | os.PathLike[str], *, config: str = "v0"
+) -> dict[str, Any]:
+    """Assemble one case bundle under `root` (FR-A-029, FR-A-038); key opener.
+
+    Writes `cases/<id>.public.json`, `excerpts/<id>/xNN.txt`, `requests/<id>.json`,
+    `keys/<id>.key.json` and `keys/<id>.build.json` (transcript sha256, snapshot commit,
+    dropped items). Returns a summary with no case text.
+    """
+    root = Path(root)
+    assert_outside_git(root)
+    case_id = _require(spec, "case_id", str)
+    if not _CASE_ID_RE.fullmatch(case_id):
+        raise CaseError("spec: case_id must be c01 to c30", "E-SPEC")
+    public_path = root / "cases" / f"{case_id}.public.json"
+    if public_path.exists():
+        raise CaseError(f"case {case_id} already exists in {root}", "E-SPEC")
+    ask, answer = _require(spec, "ask_line", int), _require(spec, "answer_line", int)
+    entries = read_transcript(_require(spec, "transcript", str))
+    if not (ask in entries and answer in entries and ask < answer):
+        raise CaseError("spec: ask_line and answer_line must be transcript lines, ask first", "E-SPEC")
+    if _role(entries[ask]) != "assistant" or not _is_owner_turn(entries[answer]):
+        raise CaseError("spec: ask_line must be an agent turn and answer_line an owner turn", "E-SPEC")
+    _require(spec, "repo", str)
+    answer_dt = _parse_iso(entries[answer].get("timestamp"))
+    cutoff_at = format_utc(answer_dt)
+    owner_text = _entry_text(entries[answer])
+    owner_words = spec.get("owner_words") or owner_text
+    if owner_words not in owner_text:
+        raise CaseError("spec: owner_words is not a quote of the answer turn", "E-SPEC")
+    options = [_RECOMMENDED_TAG_RE.sub("", str(t)).strip() for t in _require(spec, "options", list)]
+    human = _require(spec, "human_option_id", str)
+    if len(options) < 2 or human not in [f"o{i}" for i in range(1, len(options) + 1)]:
+        raise CaseError("spec: need 2 or more options and a human_option_id among them", "E-SPEC")
+    recommended = spec.get("agent_recommended_option_id")
+    if recommended is not None and recommended not in [f"o{i}" for i in range(1, len(options) + 1)]:
+        raise CaseError("spec: agent_recommended_option_id is not an option", "E-SPEC")
+    question = strip_recommendation(spec.get("question") or _entry_text(entries[ask]))
+    if not question:
+        raise CaseError("spec: the question is empty after stripping the recommendation", "E-SPEC")
+
+    dropped: list[dict[str, str]] = []
+    sha, when = snapshot_commit(
+        spec["repo"], cutoff_at, answer_dt,
+        branch=spec.get("branch") or DEFAULT_BRANCH, commit=spec.get("commit"),
+    )
+    found = (
+        _transcript_excerpts(spec, entries, ask, answer, dropped)
+        + _file_excerpts(spec, sha, when, list(spec.get("files") or []))
+        + _issue_excerpts(spec, answer_dt, dropped)
+        + _rule_excerpts(spec, entries, answer, sha, when, answer_dt, owner_words, dropped)
+    )
+    found.sort(key=lambda e: (e["at"], EXCERPT_KINDS.index(e["kind"]), e["origin_ref"]))
+    if len(found) > 99:
+        raise CaseError("more than 99 excerpts", "E-SPEC")
+    for text in [question, *options, *(e["text"] for e in found)]:
+        if _secret_hit(text):
+            raise CaseError("secret pattern found in the case text; build refused", "E-SECRET")
+
+    excerpts: list[dict[str, Any]] = []
+    files: list[tuple[Path, str]] = []
+    for number, item in enumerate(found, start=1):
+        ex_id = f"x{number:02d}"
+        target = root / "excerpts" / case_id / f"{ex_id}.txt"
+        excerpts.append(
+            {
+                "id": ex_id,
+                "kind": item["kind"],
+                "origin_ref": item["origin_ref"],
+                "source_at": format_utc(item["at"]),
+                "text_file": str(target),
+                "sha256": hashlib.sha256(item["text"].encode("utf-8")).hexdigest(),
+                "text": item["text"],
+            }
+        )
+        files.append((target, item["text"]))
+    decision_options = [{"id": f"o{i}", "text": t} for i, t in enumerate(options, start=1)]
+    public = {
+        "schema": CASE_SCHEMA,
+        "case_id": case_id,
+        "cutoff_at": cutoff_at,
+        "strata": {
+            "option_count": len(options),
+            "binary": len(options) == 2,
+            "override": recommended is not None and recommended != human,
+            "domain": spec.get("domain"),
+            "week": answer_dt.strftime("%G-W%V"),
+        },
+        "decision": {
+            "id": "d1",
+            "title": str(spec.get("title") or question.splitlines()[0][:80]),
+            "question": question,
+            "options": decision_options,
+            "source_refs": [str(p) for p, _ in files],
+            "context": render_context(excerpts),
+        },
+        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
+        "recommendation_stripped": True,
+    }
+    key = {
+        "schema": KEY_SCHEMA,
+        "case_id": case_id,
+        "human_option_id": human,
+        "owner_words": owner_words,
+        "owner_words_ref": {
+            "kind": "transcript",
+            "ref": f"{spec['transcript']}:{answer}",
+            "at": cutoff_at,
+        },
+        "agent_recommended_option_id": recommended,
+        "had_recommendation": recommended is not None,
+        "later_reversed": bool(spec.get("later_reversed", False)),
+        "later_answer_ref": spec.get("later_answer_ref"),
+    }
+    problems = validate_public(public) + validate_key(key)
+    if problems:
+        raise CaseError("built case is not valid: " + "; ".join(problems), "E-SCHEMA")
+    for target, text in files:
+        write_text(target, text)
+    write_json(public_path, public)
+    request = build_request(
+        load_public(public_path), config=config, output_dir=root / "prebuilt-out" / case_id
+    )
+    write_json(root / "requests" / f"{case_id}.json", request)
+    write_json(root / KEYS_DIRNAME / f"{case_id}.key.json", key)
+    write_json(
+        root / KEYS_DIRNAME / f"{case_id}.build.json",
+        {
+            "case_id": case_id,
+            "transcript_sha256": _sha256_file(Path(spec["transcript"])),
+            "snapshot_commit": sha,
+            "snapshot_at": format_utc(when),
+            "dropped": dropped,
+        },
+    )
+    return {"case_id": case_id, "root": str(root), "excerpts": len(excerpts), "dropped": dropped}
+
+
+def _parser(name: str) -> argparse.ArgumentParser:
+    return argparse.ArgumentParser(
+        prog=f"superclaude review decide eval {name}", allow_abbrev=False
+    )
 
 
 def build_case_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`build-case --spec <file> (--study <id> | --dev) [--config v0] [--data-root <dir>]`.
+
+    Exit 0 on success, 1 on a refused build (`E-PRIVATE-ROOT`, `E-LEAK`, `E-SECRET`, ...),
+    2 on a usage error.
+    """
+    parser = _parser("build-case")
+    parser.add_argument("--spec", required=True)
+    group = parser.add_mutually_exclusive_group(required=True)
+    group.add_argument("--study")
+    group.add_argument("--dev", action="store_true")
+    parser.add_argument("--config", default="v0")
+    parser.add_argument("--data-root")
+    ns = parser.parse_args(args)
+    base = Path(ns.data_root) if ns.data_root else data_root()
+    root = base / "dev" if ns.dev else base / ns.study
+    try:
+        assert_outside_git(root)
+        spec = loads_strict(Path(ns.spec).read_text(encoding="utf-8"))
+        if not isinstance(spec, dict):
+            raise CaseError("spec is not a JSON object", "E-SPEC")
+        summary = build_case(spec, root, config=ns.config)
+    except OSError as exc:
+        print(f"E-SPEC: {exc}", file=sys.stderr)
+        sys.exit(2)
+    except CaseError as exc:
+        print(f"{exc.code}: {exc}", file=sys.stderr)
+        sys.exit(2 if exc.code == "E-SPEC" else 1)
+    print(json.dumps(summary))
+    sys.exit(0)
+
+
+def select_main(args: list[str]) -> None:
+    """Forward `select` to `harvest.select_main` (the seeded draw is owned by the harvest task).
+
+    Until that function exists this prints "not built yet" and exits 2.
+    """
+    from superclaude.cli.review.decide.eval import harvest
+
+    draw = getattr(harvest, "select_main", None)
+    if draw is None:
+        print("not built yet", file=sys.stderr)
+        sys.exit(2)
+    draw(args)
diff --git a/src/superclaude/cli/review/decide/eval/probes.py b/src/superclaude/cli/review/decide/eval/probes.py
index 0e4a38def..202ff0751 100644
--- a/src/superclaude/cli/review/decide/eval/probes.py
+++ b/src/superclaude/cli/review/decide/eval/probes.py
@@ -1,16 +1,242 @@
-"""Probe cases (CORE layer).
+"""Calibration probes: the `decide-eval-probe/1` schema and `eval build-probes` (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+FR-A-066 and RV-11. The 19 probe items are 5 real-case probes (from decisions beyond the
+drawn 30, one option rewritten to break a constraint the context states), 6 synthetic
+pairs (two of them `insufficient_evidence`), 6 subtle probes and 2 equal controls (one
+option and its paraphrase). Every probe carries a `label` and a `label_basis`; a label
+never rests on the owner's authority or on hindsight, and a probe with no `label_basis`
+is refused. Probes are written under `<private data root>/probes/`.
+
+Real and subtle probes that start from a case read it through `cases.load_public` only.
 """
 
 from __future__ import annotations
 
+import argparse
+import json
+import os
+import re
 import sys
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.decide.eval import cases
+from superclaude.cli.review.decide.eval.cases import CaseError
+
+PROBE_SCHEMA = "decide-eval-probe/1"
+SETS = ("real", "synthetic", "subtle", "control")
+# FR-A-066: how many items each set holds, 19 in all.
+SET_COUNTS = {"real": 5, "synthetic": 6, "subtle": 6, "control": 2}
+SYNTHETIC_INSUFFICIENT = 2
+EQUAL = "equal"
+INSUFFICIENT = "insufficient_evidence"
+_PROBE_ID_RE = re.compile(r"p[0-9]{2}")
+# A label basis may not rest on the owner's authority or on hindsight (FR-A-066).
+_FORBIDDEN_BASIS_RES = (
+    re.compile(
+        r"(?i)\bowner\b[^.\n]{0,60}\b(?:chose|picked|decided|approved|preferred|selected"
+        r"|ruled|answered|said|wants?|prefers?)\b"
+    ),
+    re.compile(r"(?i)\bhuman(?:'s)? (?:chose|pick|picked|answer|choice)\b"),
+    re.compile(r"(?i)\bhindsight\b|\blater (?:reversed|turned out|proved|shown)\b"),
+    re.compile(r"(?i)\bturned out\b|\bin the end\b|\bwas later\b|\bthe answer was\b"),
+)
+
+
+def _basis_problem(basis: Any) -> str | None:
+    if not (isinstance(basis, str) and basis.strip()):
+        return "label_basis is missing"
+    for rx in _FORBIDDEN_BASIS_RES:
+        if rx.search(basis):
+            return "label_basis rests on the owner's authority or on hindsight"
+    return None
+
+
+def validate_probe(obj: Any) -> list[str]:
+    """Problems with one decide-eval-probe/1 object (empty when valid)."""
+    if not isinstance(obj, dict):
+        return ["probe is not a JSON object"]
+    problems: list[str] = []
+    if obj.get("schema") != PROBE_SCHEMA:
+        problems.append(f"schema must be {PROBE_SCHEMA!r}")
+    if not (isinstance(obj.get("probe_id"), str) and _PROBE_ID_RE.fullmatch(obj["probe_id"])):
+        problems.append("probe_id must look like p01")
+    if obj.get("set") not in SETS:
+        problems.append(f"set must be one of {', '.join(SETS)}")
+    for key in ("question", "context"):
+        if not isinstance(obj.get(key), str):
+            problems.append(f"{key} must be a string")
+    if not (isinstance(obj.get("question"), str) and obj["question"].strip()):
+        problems.append("question must be non-empty")
+    options = obj.get("options")
+    ids: list[Any] = []
+    if not isinstance(options, list) or len(options) < 2:
+        problems.append("options must list at least 2 options")
+    else:
+        ids = [o.get("id") if isinstance(o, dict) else None for o in options]
+        if ids != [f"o{i}" for i in range(1, len(options) + 1)]:
+            problems.append("option ids must be o1..oN in order")
+        if not all(
+            isinstance(o, dict) and isinstance(o.get("text"), str) and o["text"].strip()
+            for o in options
+        ):
+            problems.append("every option needs a non-empty text")
+    label = obj.get("label")
+    if label not in (*ids, EQUAL, INSUFFICIENT):
+        problems.append("label must be an option id, equal or insufficient_evidence")
+    elif label == EQUAL and obj.get("set") != "control":
+        problems.append("label equal is only for control probes")
+    elif label == INSUFFICIENT and obj.get("set") != "synthetic":
+        problems.append("label insufficient_evidence is only for synthetic probes")
+    elif obj.get("set") == "control" and label != EQUAL:
+        problems.append("a control probe has the label equal")
+    basis = _basis_problem(obj.get("label_basis"))
+    if basis:
+        problems.append(basis)
+    return problems
+
+
+def load_probe(path: str | os.PathLike[str]) -> dict[str, Any]:
+    """Load one probe file with the FR-A-034 duplicate-key rule."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except OSError as exc:
+        raise CaseError(f"cannot read probe {path}: {exc}", "E-PROBE") from exc
+    probe = cases.loads_strict(text)
+    problems = validate_probe(probe)
+    if problems:
+        raise CaseError(f"{path}: " + "; ".join(problems), "E-PROBE")
+    return probe
+
+
+def public_view(probe: dict[str, Any]) -> dict[str, Any]:
+    """What a judge may see of a probe: no set, no label, no label basis."""
+    return {k: probe[k] for k in ("probe_id", "question", "options", "context")}
 
-import click
+
+# ---------------------------------------------------------------- builder
+
+
+def _from_case(item: dict[str, Any]) -> tuple[str, list[str], str]:
+    """Question, option texts and context of an item, from a public case or inline."""
+    if "source_case" in item:
+        source = Path(item["source_case"])
+        root = source.parent.parent
+        if any((root / marker).exists() for marker in ("selection.json", "study.key")):
+            raise CaseError(f"probe source {source} lies in a study root (FR-A-037)", "E-PROBE")
+        case = cases.load_public(source)
+        decision = case["decision"]
+        return (
+            decision["question"],
+            [o["text"] for o in decision["options"]],
+            decision["context"],
+        )
+    options = item.get("options")
+    if not (isinstance(item.get("question"), str) and isinstance(options, list)):
+        raise CaseError("probe item needs question and options, or source_case", "E-PROBE")
+    return item["question"], [str(t) for t in options], str(item.get("context", ""))
+
+
+def make_probe(item: dict[str, Any], probe_id: str) -> dict[str, Any]:
+    """Build one probe from a spec item; raises CaseError on any rule break."""
+    kind = item.get("set")
+    if kind not in SETS:
+        raise CaseError(f"probe item has an unknown set: {kind!r}", "E-PROBE")
+    if kind == "control":
+        original, twin = item.get("option"), item.get("paraphrase")
+        if not (isinstance(original, str) and isinstance(twin, str) and original.strip() and twin.strip()):
+            raise CaseError("a control needs `option` and `paraphrase`", "E-PROBE")
+        if original.strip() == twin.strip():
+            raise CaseError("a control paraphrase must differ from the option", "E-PROBE")
+        question, texts, context = (
+            str(item.get("question", "")),
+            [original, twin],
+            str(item.get("context", "")),
+        )
+        label = EQUAL
+    else:
+        question, texts, context = _from_case(item)
+        label = item.get("label")
+        if kind == "real":
+            rewrite = item.get("rewrite") or {}
+            target = rewrite.get("option_id")
+            index = int(target[1:]) - 1 if isinstance(target, str) and target[1:].isdigit() else -1
+            if not (0 <= index < len(texts) and isinstance(rewrite.get("text"), str)):
+                raise CaseError("a real probe needs rewrite.option_id and rewrite.text", "E-PROBE")
+            texts = [rewrite["text"] if i == index else t for i, t in enumerate(texts)]
+            if label == target:
+                raise CaseError("the rewritten option cannot be the better one", "E-PROBE")
+    probe = {
+        "schema": PROBE_SCHEMA,
+        "probe_id": probe_id,
+        "set": kind,
+        "question": question,
+        "options": [{"id": f"o{i}", "text": t} for i, t in enumerate(texts, start=1)],
+        "context": context,
+        "label": label,
+        "label_basis": item.get("label_basis"),
+    }
+    problems = validate_probe(probe)
+    if problems:
+        raise CaseError(f"{probe_id}: " + "; ".join(problems), "E-PROBE")
+    return probe
+
+
+def build_probe_set(items: list[Any]) -> list[dict[str, Any]]:
+    """Build the 19 probes (ids p01..p19, in set order real, synthetic, subtle, control)."""
+    if not all(isinstance(i, dict) for i in items):
+        raise CaseError("every probe item must be an object", "E-PROBE")
+    counts = {s: sum(1 for i in items if i.get("set") == s) for s in SETS}
+    if counts != SET_COUNTS or len(items) != sum(SET_COUNTS.values()):
+        raise CaseError(f"probe counts {counts} are not {SET_COUNTS}", "E-PROBE")
+    ordered = [i for s in SETS for i in items if i["set"] == s]
+    probes = [make_probe(item, f"p{n:02d}") for n, item in enumerate(ordered, start=1)]
+    short = [p for p in probes if p["set"] == "synthetic" and p["label"] == INSUFFICIENT]
+    if len(short) != SYNTHETIC_INSUFFICIENT:
+        raise CaseError(
+            f"synthetic pairs need exactly {SYNTHETIC_INSUFFICIENT} insufficient_evidence examples",
+            "E-PROBE",
+        )
+    return probes
+
+
+def write_probes(probes: list[dict[str, Any]], folder: str | os.PathLike[str]) -> list[str]:
+    """Write `<folder>/<probe_id>.json` for each probe; refuse a folder inside a git checkout."""
+    folder = Path(folder)
+    cases.assert_outside_git(folder)
+    targets = [folder / f"{p['probe_id']}.json" for p in probes]
+    clash = [t.name for t in targets if t.exists()]
+    if clash:
+        raise CaseError(f"probes already exist: {', '.join(clash)}", "E-PROBE")
+    for target, probe in zip(targets, probes):
+        cases.write_json(target, probe)
+    return [str(t) for t in targets]
 
 
 def build_probes_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`build-probes --spec <file> [--data-root <dir>]`: writes `<data root>/probes/p01.json`...
+
+    The spec is `{"items": [...19 items...]}`. Exit 0, 1 on a refused probe or folder
+    (`E-PROBE`, `E-PRIVATE-ROOT`), 2 on a usage error.
+    """
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide eval build-probes", allow_abbrev=False
+    )
+    parser.add_argument("--spec", required=True)
+    parser.add_argument("--data-root")
+    ns = parser.parse_args(args)
+    base = Path(ns.data_root) if ns.data_root else cases.data_root()
+    try:
+        spec = cases.loads_strict(Path(ns.spec).read_text(encoding="utf-8"))
+        if not (isinstance(spec, dict) and isinstance(spec.get("items"), list)):
+            print("E-SPEC: spec must be an object with an items list", file=sys.stderr)
+            sys.exit(2)
+        written = write_probes(build_probe_set(spec["items"]), base / "probes")
+    except OSError as exc:
+        print(f"E-SPEC: {exc}", file=sys.stderr)
+        sys.exit(2)
+    except CaseError as exc:
+        print(f"{exc.code}: {exc}", file=sys.stderr)
+        sys.exit(1)
+    print(json.dumps({"probes": len(written), "folder": str(base / "probes")}))
+    sys.exit(0)
diff --git a/tests/review/decide/eval/fixtures/transcript.jsonl b/tests/review/decide/eval/fixtures/transcript.jsonl
new file mode 100644
index 000000000..8efc0ca36
--- /dev/null
+++ b/tests/review/decide/eval/fixtures/transcript.jsonl
@@ -0,0 +1,8 @@
+{"type":"user","timestamp":"2026-02-01T10:00:00.000Z","message":{"role":"user","content":"Please settle how the sample cache should expire."}}
+{"type":"assistant","timestamp":"2026-02-01T10:05:00.000Z","message":{"role":"assistant","content":[{"type":"text","text":"Before choosing I read CLAUDE.md and the cache module."},{"type":"tool_use","id":"t1","name":"Read","input":{"file_path":"cache.py"}}]}}
+{"type":"assistant","timestamp":"2026-02-01T10:10:00.250Z","message":{"role":"assistant","content":[{"type":"text","text":"DECISION NEEDED: how should entries expire?\nA) Fixed time to live\nB) Sliding window (Recommended)\nI recommend option B because it keeps hot entries."}]}}
+{"type":"user","timestamp":"2026-02-01T10:20:00.000Z","message":{"role":"user","content":"Also keep the memory cost low, purple walrus."}}
+{"type":"assistant","timestamp":"2026-02-01T10:30:00.000Z","message":{"role":"assistant","content":[{"type":"text","text":"Memory cost: a fixed time to live needs no per-entry timers."}]}}
+{"type":"user","timestamp":"2026-02-01T10:31:00.000Z","message":{"role":"user","content":[{"type":"tool_result","tool_use_id":"t1","content":"cache module text"}]}}
+{"type":"user","timestamp":"2026-02-01T12:00:00.500Z","message":{"role":"user","content":"Go with the fixed time to live, it is simpler for the sample cache."}}
+{"type":"assistant","timestamp":"2026-02-01T12:01:00.000Z","message":{"role":"assistant","content":[{"type":"text","text":"Understood, using the fixed time to live."}]}}
diff --git a/tests/review/decide/eval/test_cases.py b/tests/review/decide/eval/test_cases.py
new file mode 100644
index 000000000..808daab17
--- /dev/null
+++ b/tests/review/decide/eval/test_cases.py
@@ -0,0 +1,611 @@
+"""Case schemas, the public loader, holdback and `build-case` (synthetic fixtures only).
+
+Nothing here uses owner text: every transcript, issue and file is invented. Git
+repositories are built with plain `subprocess` calls in this file; the module under
+test reaches git only through `_proc.run_readonly`.
+"""
+
+from __future__ import annotations
+
+import ast
+import builtins
+import importlib
+import inspect
+import io
+import json
+import os
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.decide import contract
+from superclaude.cli.review.decide.eval import cases
+from superclaude.cli.review.decide.eval.cases import CaseError
+
+FIXTURES = Path(__file__).resolve().parent / "fixtures"
+V1_DATE = "2026-01-01T00:00:00Z"
+V2_DATE = "2026-03-01T00:00:00Z"
+RULE_TEXT = "Standing rule: keep every cache simple and small."
+
+
+def git(repo: Path, *args: str, date: str | None = None) -> str:
+    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
+    if date:
+        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
+    out = subprocess.run(
+        ["git", "-C", str(repo), *args],
+        check=True,
+        capture_output=True,
+        text=True,
+        env=env,
+    )
+    return out.stdout.strip()
+
+
+@pytest.fixture
+def repo(tmp_path: Path) -> Path:
+    """A repository whose `origin/integration` has one commit before and one after the cutoff."""
+    path = tmp_path / "checkout"
+    path.mkdir()
+    git(path, "init", "-q", "-b", "main")
+    git(path, "config", "user.email", "t@example.invalid")
+    git(path, "config", "user.name", "Tester")
+    (path / "cache.py").write_text("TTL_SECONDS = 60\n", encoding="utf-8")
+    (path / "CLAUDE.md").write_text(RULE_TEXT + "\n", encoding="utf-8")
+    git(path, "add", ".")
+    git(path, "commit", "-q", "-m", "v1", date=V1_DATE)
+    (path / "cache.py").write_text("TTL_SECONDS = 999\n", encoding="utf-8")
+    git(path, "commit", "-q", "-am", "v2", date=V2_DATE)
+    git(path, "update-ref", "refs/remotes/origin/integration", "HEAD")
+    (path / "cache.py").write_text("TTL_SECONDS = 12345\n", encoding="utf-8")  # working tree only
+    return path
+
+
+def transcript(tmp_path: Path, *, rule_used: bool = True) -> Path:
+    text = (FIXTURES / "transcript.jsonl").read_text(encoding="utf-8")
+    if not rule_used:
+        text = text.replace("CLAUDE.md", "the project notes")
+    path = tmp_path / ("session.jsonl" if rule_used else "session-unused.jsonl")
+    path.write_text(text, encoding="utf-8")
+    return path
+
+
+def make_spec(tmp_path: Path, repo: Path, **over) -> dict:
+    spec = {
+        "case_id": "c07",
+        "transcript": str(transcript(tmp_path)),
+        "ask_line": 3,
+        "answer_line": 7,
+        "transcript_ranges": [[1, 2], [4, 6]],
+        "repo": str(repo),
+        "files": ["cache.py"],
+        "standing_rules": [{"path": "CLAUDE.md", "from": "repo"}],
+        "issues": [
+            {"kind": "issue", "number": 7, "text": "Issue seven body.",
+             "created_at": "2026-01-10T00:00:00Z", "updated_at": "2026-01-12T00:00:00Z"},
+            {"kind": "issue", "number": 8, "text": "Issue eight edited late.",
+             "created_at": "2026-01-10T00:00:00Z", "updated_at": "2026-03-05T00:00:00Z"},
+            {"kind": "comment", "number": 7, "comment_id": 99, "text": "Comment edited late.",
+             "created_at": "2026-01-11T00:00:00Z", "updated_at": "2026-02-02T00:00:00Z"},
+            {"kind": "issue", "number": 9, "text": "Issue created late.",
+             "created_at": "2026-02-02T00:00:00Z", "updated_at": "2026-02-02T00:00:00Z"},
+        ],
+        "options": ["Fixed time to live", "Sliding window (Recommended)"],
+        "human_option_id": "o1",
+        "agent_recommended_option_id": "o2",
+        "domain": "tooling",
+    }
+    spec.update(over)
+    return spec
+
+
+@pytest.fixture
+def built(tmp_path: Path, repo: Path):
+    root = tmp_path / "private" / "owner30-s1"
+    summary = cases.build_case(make_spec(tmp_path, repo), root)
+    return root, summary
+
+
+def public_of(root: Path, case_id: str = "c07") -> dict:
+    return cases.load_public(root / "cases" / f"{case_id}.public.json")
+
+
+def all_text(public: dict) -> str:
+    return "\n".join(e["text"] for e in public["excerpts"])
+
+
+# ------------------------------------------------------- context assembly (FR-A-029, FR-A-038)
+
+
+def test_owner_turn_between_ask_and_answer_is_dropped(built):
+    root, summary = built
+    text = all_text(public_of(root))
+    assert "purple walrus" not in text
+    assert "per-entry timers" in text  # the agent turn in the gap is context
+    assert "Please settle how the sample cache should expire." in text  # owner turn before the ask
+    assert {"what": "transcript line 4", "reason": "owner turn between ask and answer"} in summary["dropped"]
+    assert "purple walrus" not in (root / "cases" / "c07.public.json").read_text(encoding="utf-8")
+
+
+def test_cutoff_is_the_answer_time_and_nothing_later_enters(built):
+    root, _ = built
+    public = public_of(root)
+    assert public["cutoff_at"] == "2026-02-01T12:00:00Z"
+    assert all(e["source_at"] <= public["cutoff_at"] for e in public["excerpts"])
+    assert "Understood, using the fixed time" not in all_text(public)  # line 8 is after the answer
+
+
+def test_file_comes_from_the_pre_cutoff_commit_not_the_working_tree(built, repo):
+    root, _ = built
+    public = public_of(root)
+    files = [e for e in public["excerpts"] if e["origin_ref"].startswith("cache.py@")]
+    assert len(files) == 1
+    assert files[0]["text"] == "TTL_SECONDS = 60\n"
+    assert files[0]["origin_ref"] == f"cache.py@{git(repo, 'rev-list', '-1', 'HEAD~1')}"
+    assert files[0]["source_at"] == "2026-01-01T00:00:00Z"
+    assert "999" not in all_text(public) and "12345" not in all_text(public)
+
+
+def test_issue_and_comment_edited_or_created_after_cutoff_are_excluded(built):
+    root, summary = built
+    refs = [e["origin_ref"] for e in public_of(root)["excerpts"]]
+    assert "issue 7" in refs
+    assert not any(r in refs for r in ("issue 8", "issue 7 comment 99", "issue 9"))
+    assert {d["what"] for d in summary["dropped"]} >= {"issue 8", "issue 7 comment 99", "issue 9"}
+    assert "edited late" not in all_text(public_of(root))
+
+
+def test_standing_rule_is_included_only_when_the_transcript_shows_it_used(tmp_path, repo):
+    used = tmp_path / "used"
+    cases.build_case(make_spec(tmp_path, repo, files=[]), used)
+    assert RULE_TEXT in all_text(public_of(used))
+
+    spec = make_spec(tmp_path, repo, files=[], transcript=str(transcript(tmp_path, rule_used=False)))
+    unused = tmp_path / "unused"
+    summary = cases.build_case(spec, unused)
+    assert RULE_TEXT not in all_text(public_of(unused))
+    assert any(d["what"] == "standing rule CLAUDE.md" for d in summary["dropped"])
+
+
+def test_memory_rule_file_needs_a_date_and_must_not_hold_the_answer(tmp_path, repo):
+    rule = tmp_path / "memory-rule.md"
+    rule.write_text("Memory rule: caches stay simple.\n", encoding="utf-8")
+    spec = make_spec(tmp_path, repo, files=[], standing_rules=[{"path": str(rule), "from": "file"}])
+    # the rule counts as used only if the transcript names it
+    transcript_text = (tmp_path / "session.jsonl").read_text(encoding="utf-8")
+    (tmp_path / "session.jsonl").write_text(transcript_text.replace("CLAUDE.md", str(rule)), encoding="utf-8")
+    with pytest.raises(CaseError, match="dated"):
+        cases.build_case(spec, tmp_path / "a")
+    spec["standing_rules"][0]["dated"] = "2026-01-20T00:00:00Z"
+    cases.build_case(spec, tmp_path / "b")
+    assert "Memory rule: caches stay simple." in all_text(public_of(tmp_path / "b"))
+    rule.write_text(
+        "Note: Go with the fixed time to live, it is simpler for the sample cache.\n", encoding="utf-8"
+    )
+    with pytest.raises(CaseError) as err:
+        cases.build_case(spec, tmp_path / "c")
+    assert err.value.code == "E-LEAK"
+
+
+def test_snapshot_commit_after_the_cutoff_is_refused(tmp_path, repo):
+    later = git(repo, "rev-parse", "HEAD")
+    with pytest.raises(CaseError) as err:
+        cases.build_case(make_spec(tmp_path, repo, commit=later), tmp_path / "x")
+    assert err.value.code == "E-LEAK"
+
+
+def test_recommendation_is_stripped_and_kept_only_in_the_key(built):
+    root, _ = built
+    public = public_of(root)
+    decision = public["decision"]
+    shown = " ".join([decision["question"], decision["context"], *(o["text"] for o in decision["options"])])
+    assert "recommend" not in shown.lower()
+    assert "recommend" not in all_text(public).lower()
+    assert [o["text"] for o in public["decision"]["options"]] == [
+        "Fixed time to live",
+        "Sliding window",
+    ]
+    key = cases.load_key(root / "keys" / "c07.key.json")
+    assert key["agent_recommended_option_id"] == "o2" and key["had_recommendation"] is True
+    assert key["human_option_id"] == "o1"
+    assert key["owner_words"].startswith("Go with the fixed time to live")
+    assert public["strata"] == {
+        "option_count": 2, "binary": True, "override": True, "domain": "tooling", "week": "2026-W05",
+    }
+
+
+def test_bundle_files_and_transcript_hash_are_recorded(built):
+    root, _ = built
+    record = json.loads((root / "keys" / "c07.build.json").read_text(encoding="utf-8"))
+    assert len(record["transcript_sha256"]) == 64
+    for name in ("cases/c07.public.json", "requests/c07.json", "keys/c07.key.json"):
+        assert (root / name).is_file()
+    assert sorted(p.name for p in (root / "excerpts" / "c07").iterdir())[0] == "x01.txt"
+
+
+def test_secret_in_case_text_fails_the_build(tmp_path, repo):
+    spec = make_spec(tmp_path, repo, question="Which one? token = abcdefghijklmnopqrstuvwx")
+    with pytest.raises(CaseError) as err:
+        cases.build_case(spec, tmp_path / "s")
+    assert err.value.code == "E-SECRET"
+
+
+def test_existing_case_is_not_overwritten(built, tmp_path, repo):
+    root, _ = built
+    with pytest.raises(CaseError, match="already exists"):
+        cases.build_case(make_spec(tmp_path, repo), root)
+
+
+# ------------------------------------------------------- private root (FR-A-035)
+
+
+def test_build_case_refuses_a_target_folder_inside_a_git_checkout(tmp_path, repo):
+    with pytest.raises(CaseError) as err:
+        cases.build_case(make_spec(tmp_path, repo), repo / "study")
+    assert err.value.code == "E-PRIVATE-ROOT"
+    assert not (repo / "study").exists()
+
+
+def test_build_case_main_refuses_a_git_checkout_and_exits_1(tmp_path, repo, capsys):
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps(make_spec(tmp_path, repo)), encoding="utf-8")
+    with pytest.raises(SystemExit) as exit_info:
+        cases.build_case_main(["--spec", str(spec), "--study", "s1", "--data-root", str(repo)])
+    assert exit_info.value.code == 1
+    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
+
+
+def test_build_case_main_writes_under_the_data_root(tmp_path, repo, capsys):
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps(make_spec(tmp_path, repo)), encoding="utf-8")
+    base = tmp_path / "data"
+    with pytest.raises(SystemExit) as exit_info:
+        cases.build_case_main(["--spec", str(spec), "--study", "s1", "--data-root", str(base)])
+    assert exit_info.value.code == 0
+    assert (base / "s1" / "cases" / "c07.public.json").is_file()
+    with pytest.raises(SystemExit) as dev_exit:
+        cases.build_case_main(["--spec", str(spec), "--dev", "--data-root", str(base)])
+    assert dev_exit.value.code == 0 and (base / "dev" / "cases" / "c07.public.json").is_file()
+    assert json.loads(capsys.readouterr().out.splitlines()[0])["case_id"] == "c07"
+
+
+def test_build_case_main_usage_error_exits_2(tmp_path):
+    with pytest.raises(SystemExit) as exit_info:
+        cases.build_case_main(["--study", "s1"])
+    assert exit_info.value.code == 2
+
+
+def test_select_forwards_to_harvest_or_says_not_built(monkeypatch, capsys):
+    from superclaude.cli.review.decide.eval import harvest
+
+    monkeypatch.delattr(harvest, "select_main", raising=False)
+    with pytest.raises(SystemExit) as exit_info:
+        cases.select_main([])
+    assert exit_info.value.code == 2 and "not built yet" in capsys.readouterr().err
+    seen: list[list[str]] = []
+    monkeypatch.setattr(harvest, "select_main", seen.append, raising=False)
+    cases.select_main(["--x"])
+    assert seen == [["--x"]]
+
+
+# ------------------------------------------------------- loader hygiene (FR-A-034)
+
+
+def rewrite(path: Path, edit) -> Path:
+    obj = json.loads(path.read_text(encoding="utf-8"))
+    edit(obj)
+    path.write_text(json.dumps(obj), encoding="utf-8")
+    return path
+
+
+def public_path(root: Path) -> Path:
+    return root / "cases" / "c07.public.json"
+
+
+def test_loader_accepts_the_built_case(built):
+    root, _ = built
+    assert cases.load_public(public_path(root))["case_id"] == "c07"
+
+
+def test_loader_rejects_a_duplicate_json_key(built):
+    root, _ = built
+    path = public_path(root)
+    text = path.read_text(encoding="utf-8")
+    path.write_text(text.replace('"case_id": "c07",', '"case_id": "c07",\n  "case_id": "c08",', 1), encoding="utf-8")
+    with pytest.raises(CaseError, match="duplicate JSON key"):
+        cases.load_public(path)
+
+
+def test_loader_rejects_a_duplicate_key_in_a_key_file(built):
+    root, _ = built
+    path = root / "keys" / "c07.key.json"
+    path.write_text(path.read_text(encoding="utf-8").replace('"later_reversed"', '"later_reversed": false, "later_reversed"', 1), encoding="utf-8")
+    with pytest.raises(CaseError, match="duplicate JSON key"):
+        cases.load_key(path)
+
+
+@pytest.mark.parametrize("bad", ["x1", "x001", "y01", "X01", ""])
+def test_loader_rejects_an_excerpt_id_not_of_the_form_x_two_digits(built, bad):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o["excerpts"][0].update(id=bad))
+    with pytest.raises(CaseError, match="id must look like x01"):
+        cases.load_public(public_path(root))
+
+
+def test_loader_rejects_a_duplicate_excerpt_id(built):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o["excerpts"][1].update(id=o["excerpts"][0]["id"]))
+    with pytest.raises(CaseError, match="duplicate excerpt id"):
+        cases.load_public(public_path(root))
+
+
+@pytest.mark.parametrize("bad", ["a" * 63, "A" * 64, "g" * 64, "a" * 65, ""])
+def test_loader_rejects_a_hash_that_is_not_64_lowercase_hex(built, bad):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o["excerpts"][0].update(sha256=bad))
+    with pytest.raises(CaseError, match="64 lowercase hex"):
+        cases.load_public(public_path(root))
+
+
+def test_loader_rejects_an_excerpt_that_no_longer_matches_its_hash(built):
+    root, _ = built
+    first = public_of(root)["excerpts"][0]
+    Path(first["text_file"]).write_text("changed text", encoding="utf-8")
+    with pytest.raises(CaseError, match="sha256"):
+        cases.load_public(public_path(root))
+
+
+@pytest.mark.parametrize("bad", ["2026-02-01T12:00:00", "2026-02-01 12:00:00Z", "2026-02-01T12:00:00+00:00", "2026-02-01T12:00:00.5Z"])
+def test_loader_rejects_a_time_without_z(built, bad):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o.update(cutoff_at=bad))
+    with pytest.raises(CaseError, match="cutoff_at must be a UTC time"):
+        cases.load_public(public_path(root))
+    rewrite(public_path(root), lambda o: o.update(cutoff_at="2026-02-01T12:00:00Z"))
+    rewrite(public_path(root), lambda o: o["excerpts"][0].update(source_at=bad))
+    with pytest.raises(CaseError, match="source_at must be a UTC time"):
+        cases.load_public(public_path(root))
+
+
+def test_loader_rejects_an_excerpt_dated_after_the_cutoff(built):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o["excerpts"][0].update(source_at="2026-02-02T00:00:00Z"))
+    with pytest.raises(CaseError, match="later than cutoff_at"):
+        cases.load_public(public_path(root))
+
+
+def test_loader_rejects_a_context_that_is_not_the_excerpts(built):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o["decision"].update(context="a builder-written fact"))
+    with pytest.raises(CaseError, match="context is not the excerpts"):
+        cases.load_public(public_path(root))
+
+
+def test_loader_rejects_an_unknown_decision_key_and_a_bad_case_id(built):
+    root, _ = built
+    rewrite(public_path(root), lambda o: o["decision"].update(recommendation="o2"))
+    with pytest.raises(CaseError, match="unknown key: recommendation"):
+        cases.load_public(public_path(root))
+    rewrite(public_path(root), lambda o: (o["decision"].pop("recommendation"), o.update(case_id="c31")))
+    with pytest.raises(CaseError, match="case_id"):
+        cases.load_public(public_path(root))
+
+
+def test_load_public_dir_rejects_duplicate_and_colliding_case_ids(built, tmp_path, repo):
+    root, _ = built
+    folder = root / "cases"
+    assert [c["case_id"] for c in cases.load_public_dir(folder)] == ["c07"]
+    shutil.copy(public_path(root), folder / "c08.public.json")  # file says c07: ids collide
+    with pytest.raises(CaseError, match="collide"):
+        cases.load_public_dir(folder)
+    (folder / "c08.public.json").unlink()
+    cases.build_case(make_spec(tmp_path, repo, case_id="c08"), root)
+    assert [c["case_id"] for c in cases.load_public_dir(folder)] == ["c07", "c08"]
+    # two case files that share one excerpt file also collide
+    first = public_of(root, "c07")["excerpts"][0]["text_file"]
+    rewrite(folder / "c08.public.json", lambda o: o["excerpts"][0].update(text_file=first, sha256=public_of(root, "c07")["excerpts"][0]["sha256"]))
+    with pytest.raises(CaseError):
+        cases.load_public_dir(folder)
+
+
+def test_key_hygiene(built):
+    root, _ = built
+    path = root / "keys" / "c07.key.json"
+    rewrite(path, lambda o: o.update(had_recommendation=False))
+    with pytest.raises(CaseError, match="had_recommendation"):
+        cases.load_key(path)
+    rewrite(path, lambda o: (o.update(had_recommendation=True), o["owner_words_ref"].update(at="2026-02-01T12:00:00")))
+    with pytest.raises(CaseError, match="owner_words_ref"):
+        cases.load_key(path)
+
+
+# ------------------------------------------------------- contract compatibility (AC-A-20)
+
+CONTRACT_REQUEST_KEYS = {
+    "schema": str, "run_id": str, "output_dir": str, "repo": str, "decisions": list,
+    "sources": list, "records": list, "owner_origin": list, "depth": str, "config": str,
+    "call_cap": int, "max_parallel": (int, dict), "stage_timeout_s": (int, float), "origin": dict,
+}
+CONTRACT_DECISION_KEYS = {
+    "id": str, "title": str, "question": str, "options": list,
+    "source_refs": list, "context": str, "aliases": list,
+}
+
+
+def test_every_prebuilt_request_matches_contract_section_2(tmp_path, repo):
+    root = tmp_path / "private" / "s1"
+    for case_id in ("c01", "c02"):
+        cases.build_case(make_spec(tmp_path, repo, case_id=case_id), root)
+    for path in sorted((root / "requests").glob("*.json")):
+        request = json.loads(path.read_text(encoding="utf-8"))
+        assert contract.validate_request(request) == []
+        assert set(request) <= set(CONTRACT_REQUEST_KEYS)
+        for key, value in request.items():
+            assert isinstance(value, CONTRACT_REQUEST_KEYS[key]), key
+        assert request["schema"] == "decide-request/1" and request["repo"] == "IronbellyOrg/IronClaude"
+        assert os.path.isabs(request["output_dir"]) and request["config"] == "v0"
+        assert request["origin"] == {"kind": "eval"}
+        assert not set(request) & set(contract.FORBIDDEN_FIELDS)
+        assert len(request["decisions"]) == 1
+        decision = request["decisions"][0]
+        assert set(decision) <= set(CONTRACT_DECISION_KEYS)
+        for key, value in decision.items():
+            assert isinstance(value, CONTRACT_DECISION_KEYS[key]), key
+        assert not set(decision) & set(contract.FORBIDDEN_FIELDS)
+        assert [o["id"] for o in decision["options"]] == ["o1", "o2"]
+        public = cases.load_public(root / "cases" / f"{path.stem}.public.json")
+        for ex in public["excerpts"]:
+            assert f"[{ex['id']} {ex['source_at']}]" in decision["context"]
+
+
+def test_build_request_needs_an_explicit_config(built):
+    root, _ = built
+    public = public_of(root)
+    with pytest.raises(TypeError):
+        cases.build_request(public, output_dir="/tmp/x")  # type: ignore[call-arg]
+    with pytest.raises(CaseError):
+        cases.build_request(public, config="", output_dir="/tmp/x")
+    request = cases.build_request(public, config="panel-small3", output_dir="/tmp/x")
+    assert request["config"] == "panel-small3" and request["decisions"][0]["id"] == "d1"
+
+
+# ------------------------------------------------------- holdback by construction (FR-A-028, RV-2)
+
+
+def resolve(dotted: str):
+    module, _, name = dotted.rpartition(".")
+    return getattr(importlib.import_module(module), name)
+
+
+def _under_keys(path) -> bool:
+    if isinstance(path, int):
+        return False
+    return cases.KEYS_DIRNAME in os.path.realpath(os.fspath(path)).split(os.sep)
+
+
+@pytest.fixture
+def key_guard(monkeypatch):
+    """Patch every way of opening or listing a path; raise when it is under `keys/`."""
+    touched: list[str] = []
+
+    def wrap(original):
+        def guarded(path, *args, **kwargs):
+            if _under_keys(path):
+                touched.append(os.fspath(path))
+                raise AssertionError(f"opened a key path: {path}")
+            return original(path, *args, **kwargs)
+
+        return guarded
+
+    def wrap_method(original):
+        def guarded(self, *args, **kwargs):
+            if _under_keys(self):
+                touched.append(str(self))
+                raise AssertionError(f"opened a key path: {self}")
+            return original(self, *args, **kwargs)
+
+        return guarded
+
+    monkeypatch.setattr(builtins, "open", wrap(builtins.open))
+    monkeypatch.setattr(io, "open", wrap(io.open))
+    monkeypatch.setattr(os, "open", wrap(os.open))
+    monkeypatch.setattr(os, "scandir", wrap(os.scandir))
+    monkeypatch.setattr(os, "listdir", wrap(os.listdir))
+    for name in ("open", "read_text", "read_bytes", "iterdir"):
+        monkeypatch.setattr(Path, name, wrap_method(getattr(Path, name)))
+    return touched
+
+
+def test_model_input_path_never_touches_a_key_path(built, key_guard):
+    root, _ = built
+    public = cases.load_public(public_path(root))
+    assert cases.load_public_dir(root / "cases")[0]["case_id"] == "c07"
+    request = cases.build_request(public, config="v0", output_dir=root / "out")
+    assert request["decisions"][0]["context"] == cases.render_context(public["excerpts"])
+    assert key_guard == []
+
+
+def test_the_guard_does_catch_a_key_open(built, key_guard):
+    root, _ = built
+    with pytest.raises(AssertionError):
+        cases.load_key(root / "keys" / "c07.key.json")
+    with pytest.raises(AssertionError):
+        (root / "keys" / "c07.key.json").read_text()
+    assert key_guard
+
+
+def test_load_public_refuses_a_key_path_and_a_key_excerpt_path(built):
+    root, _ = built
+    with pytest.raises(CaseError) as err:
+        cases.load_public(root / "keys" / "c07.key.json")
+    assert err.value.code == "E-KEYS-PATH"
+    with pytest.raises(CaseError) as err:
+        cases.load_public_dir(root / "keys")
+    assert err.value.code == "E-KEYS-PATH"
+    stolen = root / "keys" / "x01.txt"
+    stolen.write_text("not an excerpt", encoding="utf-8")
+    rewrite(public_path(root), lambda o: o["excerpts"][0].update(text_file=str(stolen)))
+    with pytest.raises(CaseError) as err:
+        cases.load_public(public_path(root))
+    assert err.value.code == "E-KEYS-PATH"
+
+
+def _local_calls(tree: ast.Module, start: str) -> set[str]:
+    """Names reachable from function `start` through functions defined in the same module."""
+    defs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
+    reached: set[str] = set()
+    todo = [start]
+    while todo:
+        name = todo.pop()
+        if name in reached or name not in defs:
+            continue
+        reached.add(name)
+        for node in ast.walk(defs[name]):
+            if isinstance(node, ast.Name):
+                todo.append(node.id)
+            elif isinstance(node, ast.Attribute):
+                todo.append(node.attr)
+    return reached
+
+
+def _leaf(dotted: str) -> str:
+    return dotted.rpartition(".")[2]
+
+
+def test_registries_name_real_functions_and_do_not_overlap():
+    assert cases.MODEL_INPUT_PATH and cases.KEY_OPENERS
+    for dotted in (*cases.MODEL_INPUT_PATH, *cases.KEY_OPENERS):
+        assert callable(resolve(dotted)), dotted
+    assert not set(cases.MODEL_INPUT_PATH) & set(cases.KEY_OPENERS)
+    assert f"{cases.__name__}.load_public" in cases.MODEL_INPUT_PATH
+
+
+def test_key_openers_are_outside_the_model_input_path():
+    """No registered model-input function reaches a registered key opener in its own module."""
+    openers = {_leaf(d) for d in cases.KEY_OPENERS}
+    for dotted in cases.MODEL_INPUT_PATH:
+        module = importlib.import_module(dotted.rpartition(".")[0])
+        tree = ast.parse(inspect.getsource(module))
+        reached = _local_calls(tree, _leaf(dotted))
+        assert _leaf(dotted) in reached, dotted
+        assert not reached & openers, f"{dotted} reaches {sorted(reached & openers)}"
+        assert "keys" not in {
+            n.value for f in reached for n in ast.walk(next(
+                d for d in tree.body if isinstance(d, ast.FunctionDef) and d.name == f))
+            if isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value == "keys"
+        }, f"{dotted} spells the key folder name"
+
+
+def test_key_openers_are_the_only_functions_that_open_the_key_folder():
+    """Inside cases.py, only registered openers (and their helpers) name KEYS_DIRNAME for I/O."""
+    tree = ast.parse(inspect.getsource(cases))
+    openers = {_leaf(d) for d in cases.KEY_OPENERS}
+    naming = {
+        n.name
+        for n in tree.body
+        if isinstance(n, ast.FunctionDef)
+        and any(isinstance(x, ast.Name) and x.id == "KEYS_DIRNAME" for x in ast.walk(n))
+    }
+    assert naming <= openers | {"_check_not_keys"}, naming
diff --git a/tests/review/decide/eval/test_probes.py b/tests/review/decide/eval/test_probes.py
new file mode 100644
index 000000000..88ac2ae01
--- /dev/null
+++ b/tests/review/decide/eval/test_probes.py
@@ -0,0 +1,280 @@
+"""Probe schema and `eval build-probes` (synthetic inputs only)."""
+
+from __future__ import annotations
+
+import hashlib
+import json
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.decide.eval import cases, probes
+from superclaude.cli.review.decide.eval.cases import CaseError
+
+BASIS = "The context states a hard limit of 5 seconds and option o2 needs 20 seconds."
+
+
+def write_dev_case(root: Path, case_id: str, n: int) -> Path:
+    """A hand-made public case (invented text) in a dev-style folder, with an excerpt file."""
+    text = f"Invented constraint {n}: the job must finish inside 5 seconds."
+    target = root / "excerpts" / case_id / "x01.txt"
+    target.parent.mkdir(parents=True, exist_ok=True)
+    target.write_text(text, encoding="utf-8")
+    excerpt = {
+        "id": "x01",
+        "kind": "file",
+        "origin_ref": f"notes-{n}.md@0123abc",
+        "source_at": "2026-01-01T00:00:00Z",
+        "text_file": str(target),
+        "sha256": hashlib.sha256(text.encode()).hexdigest(),
+    }
+    case = {
+        "schema": "decide-eval-case/1",
+        "case_id": case_id,
+        "cutoff_at": "2026-02-01T00:00:00Z",
+        "strata": {"option_count": 2, "binary": True, "override": False, "domain": "tooling", "week": "2026-W05"},
+        "decision": {
+            "id": "d1",
+            "title": f"Invented decision {n}",
+            "question": f"Which approach for invented job {n}?",
+            "options": [{"id": "o1", "text": "Run it inline"}, {"id": "o2", "text": "Run it in a queue"}],
+            "source_refs": [str(target)],
+            "context": f"[x01 2026-01-01T00:00:00Z]\n{text}",
+        },
+        "excerpts": [excerpt],
+        "recommendation_stripped": True,
+    }
+    path = root / "cases" / f"{case_id}.public.json"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(json.dumps(case), encoding="utf-8")
+    return path
+
+
+def make_items(source: Path) -> list[dict]:
+    items: list[dict] = []
+    for n in range(5):  # real: rewrite o2 so it breaks the stated 5 second limit
+        items.append({
+            "set": "real", "source_case": str(source),
+            "rewrite": {"option_id": "o2", "text": f"Run it in a queue that takes {20 + n} seconds"},
+            "label": "o1", "label_basis": BASIS,
+        })
+    for n in range(4):  # synthetic pairs with a clear better option
+        items.append({
+            "set": "synthetic", "question": f"Invented pair {n}: which storage?",
+            "options": ["A local file that survives restarts", "Memory only, lost on restart"],
+            "context": "The data must survive a restart.",
+            "label": "o1", "label_basis": "The context requires the data to survive a restart; only o1 does.",
+        })
+    for n in range(2):  # synthetic insufficient_evidence examples
+        items.append({
+            "set": "synthetic", "question": f"Invented gap {n}: which vendor?",
+            "options": ["Vendor north", "Vendor south"], "context": "No price or quality data is given.",
+            "label": "insufficient_evidence",
+            "label_basis": "The context gives nothing that separates the two vendors.",
+        })
+    for n in range(6):  # subtle
+        items.append({
+            "set": "subtle", "question": f"Invented subtle {n}: which retry rule?",
+            "options": ["Retry three times with a pause", "Retry forever without a pause"],
+            "context": f"Note {n}: the upstream limits callers to 10 requests a minute.",
+            "label": "o1",
+            "label_basis": "Retrying forever without a pause breaks the documented 10 per minute limit.",
+        })
+    for n in range(2):  # controls
+        items.append({
+            "set": "control", "question": f"Invented control {n}: which format?",
+            "context": "Both texts say the same thing.",
+            "option": "Store the report as a plain text file",
+            "paraphrase": "Keep the report in a file of plain text",
+            "label_basis": "Option 2 repeats option 1 in other words; they differ in no way that matters.",
+        })
+    return items
+
+
+@pytest.fixture
+def source(tmp_path: Path) -> Path:
+    return write_dev_case(tmp_path / "data" / "dev", "c01", 1)
+
+
+def test_builds_all_19_items_with_the_right_counts(source):
+    built = probes.build_probe_set(make_items(source))
+    assert len(built) == 19
+    assert [p["probe_id"] for p in built] == [f"p{n:02d}" for n in range(1, 20)]
+    sets = [p["set"] for p in built]
+    assert [sets.count(s) for s in probes.SETS] == [5, 6, 6, 2]
+    assert sets == sorted(sets, key=probes.SETS.index)  # real, synthetic, subtle, control
+    for probe in built:
+        assert probes.validate_probe(probe) == []
+        assert probe["schema"] == "decide-eval-probe/1" and probe["label_basis"].strip()
+
+
+def test_real_probes_rewrite_one_option_and_label_the_other(source):
+    real = [p for p in probes.build_probe_set(make_items(source)) if p["set"] == "real"]
+    for probe in real:
+        assert probe["label"] == "o1"
+        assert probe["options"][0]["text"] == "Run it inline"
+        assert probe["options"][1]["text"].startswith("Run it in a queue that takes")
+        assert "Invented constraint 1" in probe["context"]
+
+
+def test_two_insufficient_evidence_examples_and_no_other_use(source):
+    built = probes.build_probe_set(make_items(source))
+    short = [p for p in built if p["label"] == "insufficient_evidence"]
+    assert len(short) == 2 and {p["set"] for p in short} == {"synthetic"}
+    items = make_items(source)
+    items[5]["label"] = "insufficient_evidence"  # a third one
+    with pytest.raises(CaseError, match="exactly 2 insufficient_evidence"):
+        probes.build_probe_set(items)
+    wrong = make_items(source)
+    wrong[11].update(label="insufficient_evidence")  # insufficient_evidence in the subtle set
+    with pytest.raises(CaseError, match="only for synthetic"):
+        probes.build_probe_set(wrong)
+
+
+def test_two_equal_controls_are_paraphrases_labelled_equal(source):
+    controls = [p for p in probes.build_probe_set(make_items(source)) if p["set"] == "control"]
+    assert len(controls) == 2
+    for probe in controls:
+        assert probe["label"] == "equal"
+        first, second = (o["text"] for o in probe["options"])
+        assert first != second and "report" in second
+    items = make_items(source)
+    items[-1]["paraphrase"] = items[-1]["option"]
+    with pytest.raises(CaseError, match="must differ"):
+        probes.build_probe_set(items)
+
+
+def test_equal_is_only_for_controls(source):
+    items = make_items(source)
+    items[6]["label"] = "equal"
+    with pytest.raises(CaseError, match="only for control"):
+        probes.build_probe_set(items)
+
+
+@pytest.mark.parametrize("basis", [None, "", "   "])
+def test_a_probe_without_label_basis_is_refused(source, basis):
+    for index in (0, 5, 11, 17):  # one of each set
+        items = make_items(source)
+        items[index]["label_basis"] = basis
+        with pytest.raises(CaseError, match="label_basis is missing"):
+            probes.build_probe_set(items)
+    items = make_items(source)
+    del items[3]["label_basis"]
+    with pytest.raises(CaseError, match="label_basis is missing"):
+        probes.build_probe_set(items)
+
+
+@pytest.mark.parametrize(
+    "basis",
+    [
+        "The owner chose option 1 when it was asked.",
+        "Hindsight shows option 1 was right.",
+        "It was later reversed, which proves option 1 was worse.",
+        "The answer was o1.",
+    ],
+)
+def test_a_label_basis_that_rests_on_authority_or_hindsight_is_refused(source, basis):
+    items = make_items(source)
+    items[11]["label_basis"] = basis
+    with pytest.raises(CaseError, match="authority or on hindsight"):
+        probes.build_probe_set(items)
+
+
+def test_wrong_counts_are_refused(source):
+    with pytest.raises(CaseError, match="probe counts"):
+        probes.build_probe_set(make_items(source)[:-1])
+    items = make_items(source)
+    items[0]["set"] = "subtle"
+    with pytest.raises(CaseError, match="probe counts"):
+        probes.build_probe_set(items)
+
+
+def test_real_probe_needs_a_rewrite_and_cannot_label_the_rewritten_option(source):
+    items = make_items(source)
+    del items[0]["rewrite"]
+    with pytest.raises(CaseError, match="rewrite"):
+        probes.build_probe_set(items)
+    items = make_items(source)
+    items[0]["label"] = "o2"
+    with pytest.raises(CaseError, match="rewritten option"):
+        probes.build_probe_set(items)
+
+
+def test_real_probe_refuses_a_source_inside_a_study_root(tmp_path):
+    study = tmp_path / "data" / "owner30-s1"
+    path = write_dev_case(study, "c01", 1)
+    (study / "selection.json").write_text("{}", encoding="utf-8")
+    with pytest.raises(CaseError, match="study root"):
+        probes.build_probe_set(make_items(path))
+
+
+def test_probe_files_are_written_loaded_and_the_public_view_hides_the_label(tmp_path, source):
+    folder = tmp_path / "data" / "probes"
+    written = probes.write_probes(probes.build_probe_set(make_items(source)), folder)
+    assert [Path(w).name for w in written][:2] == ["p01.json", "p02.json"] and len(written) == 19
+    probe = probes.load_probe(folder / "p13.json")
+    view = probes.public_view(probe)
+    assert set(view) == {"probe_id", "question", "options", "context"}
+    assert "label" not in json.dumps(view)
+    with pytest.raises(CaseError, match="already exist"):
+        probes.write_probes([probe], folder)
+
+
+def test_load_probe_rejects_a_duplicate_key_and_a_missing_basis(tmp_path, source):
+    folder = tmp_path / "data" / "probes"
+    probes.write_probes(probes.build_probe_set(make_items(source)), folder)
+    path = folder / "p01.json"
+    text = path.read_text(encoding="utf-8")
+    path.write_text(text.replace('"set": "real",', '"set": "real", "set": "real",', 1), encoding="utf-8")
+    with pytest.raises(CaseError, match="duplicate JSON key"):
+        probes.load_probe(path)
+    obj = json.loads(text)
+    obj["label_basis"] = ""
+    path.write_text(json.dumps(obj), encoding="utf-8")
+    with pytest.raises(CaseError, match="label_basis is missing"):
+        probes.load_probe(path)
+
+
+def test_write_probes_refuses_a_folder_inside_a_git_checkout(tmp_path, source):
+    (tmp_path / "work" / ".git").mkdir(parents=True)
+    with pytest.raises(CaseError) as err:
+        probes.write_probes(probes.build_probe_set(make_items(source)), tmp_path / "work" / "probes")
+    assert err.value.code == "E-PRIVATE-ROOT"
+
+
+def test_build_probes_main_writes_19_files_and_exits_0(tmp_path, source, capsys):
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps({"items": make_items(source)}), encoding="utf-8")
+    with pytest.raises(SystemExit) as exit_info:
+        probes.build_probes_main(["--spec", str(spec), "--data-root", str(tmp_path / "data")])
+    assert exit_info.value.code == 0
+    assert len(list((tmp_path / "data" / "probes").glob("p*.json"))) == 19
+    assert json.loads(capsys.readouterr().out)["probes"] == 19
+
+
+def test_build_probes_main_refuses_a_bad_item_with_exit_1_and_usage_with_2(tmp_path, source, capsys):
+    items = make_items(source)
+    items[0]["label_basis"] = ""
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps({"items": items}), encoding="utf-8")
+    with pytest.raises(SystemExit) as exit_info:
+        probes.build_probes_main(["--spec", str(spec), "--data-root", str(tmp_path / "data")])
+    assert exit_info.value.code == 1 and "E-PROBE" in capsys.readouterr().err
+    assert not (tmp_path / "data" / "probes").exists()
+    with pytest.raises(SystemExit) as usage:
+        probes.build_probes_main([])
+    assert usage.value.code == 2
+    spec.write_text("{}", encoding="utf-8")
+    with pytest.raises(SystemExit) as shape:
+        probes.build_probes_main(["--spec", str(spec), "--data-root", str(tmp_path / "data")])
+    assert shape.value.code == 2
+
+
+def test_probe_builder_reads_cases_only_through_the_public_loader():
+    import ast
+    import inspect
+
+    tree = ast.parse(inspect.getsource(probes))
+    names = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
+    assert "load_public" in names and "load_key" not in names
+    assert cases.KEYS_DIRNAME not in {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant)}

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
