12dfacbb0339fc15952382550a4e23dc658eebd1
Review one task for spec compliance.

Task brief: ## Task 13: Implement the supervisor, runner, calibration and judge commands

Depends on: Task 2, Task 4, Task 6, Task 11, Task 12

Write `src/superclaude/cli/review/decide/eval/runner.py` and `tests/review/decide/eval/test_runner.py` (LIVE layer; may import CORE and `src/superclaude/cli/pipeline/process.py`, which is reused and never edited). Per-call mechanics (FR-A-050 to FR-A-059): each call gets the v0 prompt or the chair prompt built by `build_chair_prompt` (read from the study's frozen copy) and one prebuilt `decide-request/1` with `config` set explicitly, `origin: {"kind":"eval","requested_by":"decide-eval"}` and `output_dir` inside the private root; launch with `ClaudeProcess(model=<launch id>, reviewer_profile=True, cwd=<new empty folder>, max_turns=1, output_format="stream-json", timeout_seconds=600, extra_args=["--tools", "", "--effort", <effort>], env_vars=<call env>)` where the call env is built explicitly: `ANTHROPIC_BASE_URL` set to the call's own proxy, `ANTHROPIC_MODEL` and the three `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL` variables set to the requested id, HOME and the XDG folders pointing to a private HOME (a small helper that tries `--bare` first and otherwise builds a minimal HOME with only the gateway settings; `HomeIsolation` in `src/superclaude/cli/eval/isolation.py` needs an `EvalConfig` and is reused only if the smoke run shows it is needed) and `CLAUDE_CONFIG_DIR` set to a folder inside that private HOME (`ClaudeProcess` copies the whole parent environment and `env_vars` can only add or replace, `process.py` lines 178 and 182, so a variable cannot be removed, which is why the plan departs from the source, where `CLAUDE_CONFIG_DIR` is unset; M05, L7). `reviewer_profile=True` drops the permission bypass and `--tools default` but does not turn tools off (`process.py` lines 145 to 154), so `--tools ""` is mandatory. Arm dispatch: the runner reads the arm `kind` from `arms.json` and dispatches on it (`v0`, `v0-panel`); an arm of kind `decide` is refused with exit 1 and the reason "Track B has not registered this configuration" until a configuration is registered, so Tracks B and C extend by adding an entry and one runner function. Supervisor (FR-A-100 to FR-A-105): one supervisor per study holding an advisory `flock` on a lock file that the operating system releases at process death (a second supervisor exits 1; a killed supervisor leaves no stale lock); each call folder is created exclusively; completed files are written under a temporary name and renamed; raw evidence is never modified; logs redact credentials; at most `proxy_slots` (3) calls at once, each with its own proxy; run order is for repeat r, for case in the order seeded by `sha256(freeze_root | r)`, for arm in a seeded order; panel seats of one case may run in parallel and the chair waits for its seats, a seat INVALID makes the repeat INVALID and a seat whose row failed makes the repeat failed so the chair never runs on fewer drafts (FR-A-046); retry only an infrastructure-fault INVALID call twice after 60 s and 300 s with identical inputs, keep every attempt, never retry a failed row, never silently re-run a call whose reply arrived without a completion record (it is listed and blocks scoring); the supervisor writes the `run-state.json` of Task 9; every output file (run, judgment) records `freeze_root`; `resume` skips only cells whose completion record exists and whose output hashes and `freeze_root` match; `verify` runs before the first call, before each repeat, and the runner re-hashes each call's loaded inputs before launching it; R is 3 repeats fixed in `study.json`; an arm whose INVALID cases exceed 10 percent of n after retries is stopped and reported INVALID. A study whose `study.json` has `pilot: true` is exempt from the calibration requirement and from nothing else (RV-1). Commands: `run`, `judge` (a supervisor-only function builds the pair list from results and keys, including direct arm-against-baseline pairs, then launches the four judge calls per pair and writes `judgments/<case>/<pair_key>/<judge>-<order>/`), and `calibrate` (LR-2 mechanics of FR-A-066: probes frozen in the scorers group; each judge in both orders must pass all four probe sets or the command exits 1 with `E-CALIBRATION-FAILED`; `run` refuses to start a scored study until calibration passed). The `judge` and `score` command entries live here as well, in `runner.py`: each runs `verify` first and then the entry script from `frozen/`, as `run` does (M04); `score` refusals live in Task 9.

Acceptance criteria:
- Tests with a fake `ClaudeProcess` and a fake proxy cover: exactly the argument and environment set above (including `CLAUDE_CONFIG_DIR` set to a folder inside the private HOME even when the parent environment sets another value, M05, L3), per-call scope and one served line, retries after 60 s and 300 s with an injected clock, INVALID rules reaching the repeat, the lock refusing a second supervisor and a killed supervisor leaving no lock behind, atomic rename and a crash between reply and completion record (listed, never re-run), duplicate dispatch, resume skipping only matching cells, the seed order being reproducible, seat and chair handling, `freeze_root` recorded in every output, the `decide`-kind refusal, a `pilot: true` study running without calibration while a scored study is refused, `E-CALIBRATION-FAILED` blocking a scored `run`, and a changed-byte test: after `freeze`, one changed byte in a frozen scorer, case or prompt file makes `run`, `judge` and `score` each refuse with exit 1 `E-FREEZE-MISMATCH` (M04).
- A test asserts no key bytes reach any child argument, environment value or prompt, that nothing on the model-input path opens `keys/` (the Task 4 guard), and that the supervisor-only pair-building function is the only runner-module function that does.
- `uv run pytest tests/review/decide/eval/test_runner.py -v` passes and `src/superclaude/cli/pipeline/process.py` is unchanged (`git diff --stat` shows no change to it).

AC ids (in the order of the Acceptance criteria list): T13.AC1, T13.AC2, T13.AC3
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
Start sha: 12dfacbb0339fc15952382550a4e23dc658eebd1
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
deleted file mode 100644
index fbe4b98db..000000000
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ /dev/null
@@ -1,878 +0,0 @@
-"""Case schemas, the public loader, the request builder and `build-case` (CORE layer).
-
-Requirements: section 4.4 (case, key and request files), FR-A-027, FR-A-028
-(holdback by construction), FR-A-029 and FR-A-038 (context rules), FR-A-034
-(loader hygiene), FR-A-035 (private root), RV-2, RV-3.
-
-Holdback by construction. Two registries below name functions by their dotted path:
-
-- `MODEL_INPUT_PATH`: functions on the model-input path (the request builder, the
-  runner call path, the judge-input builder, the seat and chair prompt builders). They
-  may only load cases through `load_public` and never open a path under `keys/`.
-- `KEY_OPENERS`: the only functions allowed to open `keys/`.
-
-A later task that adds a model-input function (or a key opener) appends its dotted
-name to the matching tuple; `tests/review/decide/eval/test_cases.py` reads both tuples,
-checks that every name resolves, that no model-input function reaches a key opener
-through the call graph of its own module, and that a patched `open` sees no `keys/`
-path when the loader and the request builder run.
-
-Git is reached only through `_proc.run_readonly` (read-only subcommands).
-"""
-
-from __future__ import annotations
-
-import argparse
-import copy
-import hashlib
-import json
-import os
-import re
-import sys
-from datetime import datetime, timezone
-from pathlib import Path
-from typing import Any
-
-from superclaude.cli.review.decide import contract
-from superclaude.cli.review.decide.eval import _proc
-
-CASE_SCHEMA = "decide-eval-case/1"
-KEY_SCHEMA = "decide-eval-key/1"
-KEYS_DIRNAME = "keys"
-DEFAULT_BRANCH = "origin/integration"
-TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
-
-_PKG = "superclaude.cli.review.decide.eval"
-# Functions on the model-input path. Append the dotted name of each new one.
-MODEL_INPUT_PATH: tuple[str, ...] = (
-    f"{_PKG}.cases.load_public",
-    f"{_PKG}.cases.load_public_dir",
-    f"{_PKG}.cases.build_request",
-    f"{_PKG}.cases.render_context",
-    f"{_PKG}.judge.build_judge_prompt",
-    f"{_PKG}.judge.build_pair_prompts",
-    f"{_PKG}.judge.build_chair_prompt",
-)
-# The only functions that may open `keys/`. Append the dotted name of each new one.
-KEY_OPENERS: tuple[str, ...] = (
-    f"{_PKG}.cases.load_key",
-    f"{_PKG}.cases.build_case",
-    f"{_PKG}.leak.load_study_keys",
-    f"{_PKG}.leak.read_build",
-    f"{_PKG}.leak.read_later_text",
-    f"{_PKG}.leak.check_case",
-    f"{_PKG}.leak.audit_study",
-    f"{_PKG}.leak.guard_staged",
-    f"{_PKG}.score.load_inputs",
-    f"{_PKG}.score.score_study",
-    f"{_PKG}.freeze.freeze_study",
-    f"{_PKG}.freeze.verify_study",
-    f"{_PKG}.freeze.collect_case_items",
-    f"{_PKG}.freeze._hmac_file",
-)
-
-DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
-EXCERPT_KINDS = ("file", "issue", "comment", "transcript-excerpt")
-_DECISION_KEYS = frozenset(
-    {"id", "title", "question", "options", "source_refs", "context"}
-)
-_UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
-_HEX64_RE = re.compile(r"[0-9a-f]{64}")
-_EXCERPT_ID_RE = re.compile(r"x[0-9]{2}")
-_CASE_ID_RE = re.compile(r"c(?:0[1-9]|[12][0-9]|30)")
-_OPTION_ID_RE = re.compile(r"o[1-9][0-9]*")
-_WEEK_RE = re.compile(r"\d{4}-W\d{2}")
-# FR-A-027: whole lines of agent-written text that state a recommendation are removed.
-_RECOMMEND_RE = re.compile(
-    r"(?i)\b(?:recommend(?:s|ed|ation|ations)?|my (?:pick|choice)"
-    r"|i(?:'d| would) (?:pick|choose|go with)|suggest(?:s|ed)?)\b"
-)
-_RECOMMENDED_TAG_RE = re.compile(r"(?i)\s*\(recommended\)")
-# FR-A-022: a hit fails the build.
-_SECRET_RES = (
-    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
-    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
-    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
-    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
-    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
-    re.compile(r"(?i)\b(?:api[_-]?key|secret|password|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9/+_-]{16,}"),
-    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\."),
-)
-
-
-class CaseError(Exception):
-    """A case, key or build problem; `code` is the label printed on exit 1."""
-
-    def __init__(self, message: str, code: str = "E-CASE") -> None:
-        super().__init__(message)
-        self.code = code
-
-
-# ---------------------------------------------------------------- strict JSON, times
-
-
-def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
-    out: dict[str, Any] = {}
-    for key, value in pairs:
-        if key in out:
-            raise CaseError(f"duplicate JSON key: {key}", "E-SCHEMA")
-        out[key] = value
-    return out
-
-
-def loads_strict(text: str) -> Any:
-    """Parse JSON and reject a duplicate key anywhere (FR-A-034)."""
-    try:
-        return json.loads(text, object_pairs_hook=_no_duplicate_keys)
-    except json.JSONDecodeError as exc:
-        raise CaseError(f"invalid JSON: {exc}", "E-SCHEMA") from exc
-
-
-def is_utc(value: Any) -> bool:
-    """True for `YYYY-MM-DDTHH:MM:SSZ` only: a time without the Z is rejected."""
-    if not (isinstance(value, str) and _UTC_RE.fullmatch(value)):
-        return False
-    try:
-        datetime.strptime(value, TIME_FORMAT)
-    except ValueError:
-        return False
-    return True
-
-
-def parse_utc(value: str) -> datetime:
-    return datetime.strptime(value, TIME_FORMAT).replace(tzinfo=timezone.utc)
-
-
-def format_utc(moment: datetime) -> str:
-    return moment.astimezone(timezone.utc).strftime(TIME_FORMAT)
-
-
-def _parse_iso(value: Any) -> datetime:
-    """A transcript or issue time (offset or Z, optional fraction) as aware UTC."""
-    if not isinstance(value, str):
-        raise CaseError(f"time is not a string: {value!r}", "E-SPEC")
-    try:
-        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
-    except ValueError as exc:
-        raise CaseError(f"bad time {value!r}", "E-SPEC") from exc
-    if moment.tzinfo is None:
-        raise CaseError(f"time without a zone: {value!r}", "E-SPEC")
-    return moment.astimezone(timezone.utc)
-
-
-# ---------------------------------------------------------------- schema checks
-
-
-def _is_text(value: Any) -> bool:
-    return isinstance(value, str) and bool(value.strip())
-
-
-def validate_public(obj: Any) -> list[str]:
-    """Problems with a decide-eval-case/1 object (structure only; empty when valid)."""
-    if not isinstance(obj, dict):
-        return ["case is not a JSON object"]
-    problems: list[str] = []
-    if obj.get("schema") != CASE_SCHEMA:
-        problems.append(f"schema must be {CASE_SCHEMA!r}")
-    case_id = obj.get("case_id")
-    if not (isinstance(case_id, str) and _CASE_ID_RE.fullmatch(case_id)):
-        problems.append("case_id must be c01 to c30")
-    cutoff = obj.get("cutoff_at")
-    if not is_utc(cutoff):
-        problems.append("cutoff_at must be a UTC time ending in Z")
-    problems += _strata_problems(obj.get("strata"))
-    problems += _decision_problems(obj.get("decision"))
-    problems += _excerpt_problems(obj.get("excerpts"), cutoff)
-    if obj.get("recommendation_stripped") is not True:
-        problems.append("recommendation_stripped must be true")
-    return problems
-
-
-def _strata_problems(strata: Any) -> list[str]:
-    if not isinstance(strata, dict):
-        return ["strata must be an object"]
-    problems = []
-    count = strata.get("option_count")
-    if not (isinstance(count, int) and not isinstance(count, bool) and count >= 2):
-        problems.append("strata.option_count must be an integer of at least 2")
-    for name in ("binary", "override"):
-        if not isinstance(strata.get(name), bool):
-            problems.append(f"strata.{name} must be a boolean")
-    if strata.get("domain") not in DOMAINS:
-        problems.append(f"strata.domain must be one of {', '.join(DOMAINS)}")
-    week = strata.get("week")
-    if not (isinstance(week, str) and _WEEK_RE.fullmatch(week)):
-        problems.append("strata.week must look like 2026-W48")
-    return problems
-
-
-def _decision_problems(decision: Any) -> list[str]:
-    if not isinstance(decision, dict):
-        return ["decision must be an object"]
-    problems = [
-        f"decision has an unknown key: {k}" for k in sorted(set(decision) - _DECISION_KEYS)
-    ]
-    for key in ("id", "title", "question", "context"):
-        if not isinstance(decision.get(key), str):
-            problems.append(f"decision.{key} must be a string")
-    if not _is_text(decision.get("id")):
-        problems.append("decision.id must be non-empty")
-    refs = decision.get("source_refs")
-    if not (isinstance(refs, list) and all(isinstance(r, str) for r in refs)):
-        problems.append("decision.source_refs must be a list of strings")
-    options = decision.get("options")
-    if not isinstance(options, list) or len(options) < 2:
-        problems.append("decision.options must list at least 2 options")
-    else:
-        ids = [o.get("id") if isinstance(o, dict) else None for o in options]
-        if ids != [f"o{i}" for i in range(1, len(options) + 1)]:
-            problems.append("decision.options ids must be o1..oN in the order asked")
-        if not all(isinstance(o, dict) and _is_text(o.get("text")) for o in options):
-            problems.append("every option needs a non-empty text")
-    return problems
-
-
-def _excerpt_problems(excerpts: Any, cutoff: Any) -> list[str]:
-    if not isinstance(excerpts, list):
-        return ["excerpts must be a list"]
-    problems: list[str] = []
-    seen: set[str] = set()
-    for i, ex in enumerate(excerpts):
-        where = f"excerpts[{i}]"
-        if not isinstance(ex, dict):
-            problems.append(f"{where} is not an object")
-            continue
-        ex_id = ex.get("id")
-        if not (isinstance(ex_id, str) and _EXCERPT_ID_RE.fullmatch(ex_id)):
-            problems.append(f"{where}: id must look like x01")
-        elif ex_id in seen:
-            problems.append(f"{where}: duplicate excerpt id {ex_id}")
-        else:
-            seen.add(ex_id)
-        if ex.get("kind") not in EXCERPT_KINDS:
-            problems.append(f"{where}: kind must be one of {', '.join(EXCERPT_KINDS)}")
-        if not _is_text(ex.get("origin_ref")):
-            problems.append(f"{where}: origin_ref must be a non-empty string")
-        at = ex.get("source_at")
-        if not is_utc(at):
-            problems.append(f"{where}: source_at must be a UTC time ending in Z")
-        elif is_utc(cutoff) and at > cutoff:
-            problems.append(f"{where}: source_at is later than cutoff_at")
-        text_file = ex.get("text_file")
-        if not (isinstance(text_file, str) and os.path.isabs(text_file)):
-            problems.append(f"{where}: text_file must be an absolute path")
-        digest = ex.get("sha256")
-        if not (isinstance(digest, str) and _HEX64_RE.fullmatch(digest)):
-            problems.append(f"{where}: sha256 must be 64 lowercase hex characters")
-    return problems
-
-
-def validate_key(obj: Any) -> list[str]:
-    """Problems with a decide-eval-key/1 object (empty when valid)."""
-    if not isinstance(obj, dict):
-        return ["key is not a JSON object"]
-    problems: list[str] = []
-    if obj.get("schema") != KEY_SCHEMA:
-        problems.append(f"schema must be {KEY_SCHEMA!r}")
-    if not (isinstance(obj.get("case_id"), str) and _CASE_ID_RE.fullmatch(obj["case_id"])):
-        problems.append("case_id must be c01 to c30")
-    if not (
-        isinstance(obj.get("human_option_id"), str)
-        and _OPTION_ID_RE.fullmatch(obj["human_option_id"])
-    ):
-        problems.append("human_option_id must look like o2")
-    if not _is_text(obj.get("owner_words")):
-        problems.append("owner_words must be a non-empty string")
-    ref = obj.get("owner_words_ref")
-    if not (
-        isinstance(ref, dict)
-        and ref.get("kind") in ("transcript", "comment")
-        and _is_text(ref.get("ref"))
-        and is_utc(ref.get("at"))
-    ):
-        problems.append("owner_words_ref needs kind transcript|comment, ref and a UTC at")
-    rec = obj.get("agent_recommended_option_id")
-    if not (rec is None or (isinstance(rec, str) and _OPTION_ID_RE.fullmatch(rec))):
-        problems.append("agent_recommended_option_id must be an option id or null")
-    if not isinstance(obj.get("had_recommendation"), bool):
-        problems.append("had_recommendation must be a boolean")
-    elif obj["had_recommendation"] != (rec is not None):
-        problems.append("had_recommendation disagrees with agent_recommended_option_id")
-    if not isinstance(obj.get("later_reversed"), bool):
-        problems.append("later_reversed must be a boolean")
-    later = obj.get("later_answer_ref")
-    if not (later is None or _is_text(later)):
-        problems.append("later_answer_ref must be a string or null")
-    return problems
-
-
-# ---------------------------------------------------------------- loaders
-
-
-def _check_not_keys(path: str | os.PathLike[str], what: str) -> None:
-    parts = os.path.realpath(os.fspath(path)).split(os.sep)
-    if KEYS_DIRNAME in parts:
-        raise CaseError(f"{what} is under the key folder: {path}", "E-KEYS-PATH")
-
-
-def render_context(excerpts: list[dict[str, Any]]) -> str:
-    """The decision `context`: each excerpt in list order, prefixed with id and UTC time."""
-    return "\n\n".join(f"[{e['id']} {e['source_at']}]\n{e['text']}" for e in excerpts)
-
-
-def load_public(path: str | os.PathLike[str]) -> dict[str, Any]:
-    """Load one public case file; never opens the key folder (FR-A-028 b).
-
-    Checks the schema (FR-A-034), reads every excerpt text, verifies its sha256 and that
-    the decision `context` is exactly `render_context(excerpts)`, and returns the case
-    with a `text` entry added to each excerpt (in memory only).
-    """
-    _check_not_keys(path, "public case file")
-    try:
-        text = Path(path).read_text(encoding="utf-8")
-    except OSError as exc:
-        raise CaseError(f"cannot read case file {path}: {exc}", "E-SCHEMA") from exc
-    case = loads_strict(text)
-    problems = validate_public(case)
-    if problems:
-        raise CaseError(f"{path}: " + "; ".join(problems), "E-SCHEMA")
-    for ex in case["excerpts"]:
-        ex["text"] = _read_excerpt(ex)
-    if case["decision"]["context"] != render_context(case["excerpts"]):
-        raise CaseError(
-            f"{path}: decision.context is not the excerpts in order", "E-SCHEMA"
-        )
-    return case
-
-
-def _read_excerpt(ex: dict[str, Any]) -> str:
-    _check_not_keys(ex["text_file"], "excerpt file")
-    try:
-        raw = Path(ex["text_file"]).read_bytes()
-    except OSError as exc:
-        raise CaseError(f"cannot read excerpt {ex['id']}: {exc}", "E-SCHEMA") from exc
-    if hashlib.sha256(raw).hexdigest() != ex["sha256"]:
-        raise CaseError(f"excerpt {ex['id']} does not match its sha256", "E-SCHEMA")
-    try:
-        return raw.decode("utf-8")
-    except UnicodeDecodeError as exc:
-        raise CaseError(f"excerpt {ex['id']} is not UTF-8", "E-SCHEMA") from exc
-
-
-def load_public_dir(folder: str | os.PathLike[str]) -> list[dict[str, Any]]:
-    """Load every `<case_id>.public.json` in a folder; reject duplicate or colliding ids."""
-    _check_not_keys(folder, "case folder")
-    cases: list[dict[str, Any]] = []
-    seen: dict[str, str] = {}
-    texts: dict[str, str] = {}
-    for path in sorted(Path(folder).glob("*.public.json")):
-        case = load_public(path)
-        case_id = case["case_id"]
-        stem = path.name[: -len(".public.json")]
-        if stem != case_id:
-            raise CaseError(f"{path.name} holds case_id {case_id}: ids collide", "E-SCHEMA")
-        if case_id.lower() in seen:
-            raise CaseError(f"duplicate case id {case_id}", "E-SCHEMA")
-        seen[case_id.lower()] = path.name
-        for ex in case["excerpts"]:
-            if ex["text_file"] in texts:
-                raise CaseError(
-                    f"{case_id} and {texts[ex['text_file']]} share {ex['text_file']}",
-                    "E-SCHEMA",
-                )
-            texts[ex["text_file"]] = case_id
-        cases.append(case)
-    return cases
-
-
-def load_key(path: str | os.PathLike[str]) -> dict[str, Any]:
-    """Load one key file. Key opener: never call this from the model-input path."""
-    try:
-        text = Path(path).read_text(encoding="utf-8")
-    except OSError as exc:
-        raise CaseError(f"cannot read key file {path}: {exc}", "E-SCHEMA") from exc
-    key = loads_strict(text)
-    problems = validate_key(key)
-    if problems:
-        raise CaseError(f"{path}: " + "; ".join(problems), "E-SCHEMA")
-    return key
-
-
-def build_request(
-    public: dict[str, Any], *, config: str, output_dir: str | os.PathLike[str]
-) -> dict[str, Any]:
-    """The prebuilt contract-valid decide-request/1 of one case (one decision).
-
-    `config` has no default: an arm never relies on one (contract section 2). The runner
-    replaces `run_id` and `output_dir` per call. Built only from the public case.
-    """
-    if not (isinstance(config, str) and config):
-        raise CaseError("config must be set explicitly", "E-SPEC")
-    stamp = public["cutoff_at"].replace("-", "").replace(":", "")
-    request = {
-        "schema": contract.SCHEMAS["request"],
-        "run_id": f"{stamp}-{public['case_id']}",
-        "output_dir": os.fspath(output_dir),
-        "repo": contract.REPO,
-        "decisions": [copy.deepcopy(public["decision"])],
-        "config": config,
-        "origin": {"kind": "eval"},
-    }
-    problems = contract.validate_request(request)
-    if problems:
-        raise CaseError("prebuilt request is not valid: " + "; ".join(problems), "E-SCHEMA")
-    return request
-
-
-# ---------------------------------------------------------------- build-case: helpers
-
-
-def assert_outside_git(path: str | os.PathLike[str]) -> None:
-    """FR-A-035: refuse a folder that is, or sits inside, a git checkout."""
-    here = Path(os.path.realpath(os.fspath(path)))
-    for folder in (here, *here.parents):
-        if (folder / ".git").exists():
-            raise CaseError(
-                f"{path} is inside a git checkout ({folder})", "E-PRIVATE-ROOT"
-            )
-
-
-def data_root() -> Path:
-    """The private data root: outside every checkout, shared by studies, dev/ and probes/."""
-    return Path.home() / ".local" / "share" / "superclaude" / "decide-eval"
-
-
-def strip_recommendation(text: str) -> str:
-    """Drop every line that states a recommendation and any `(Recommended)` tag."""
-    lines = [ln for ln in text.splitlines() if not _RECOMMEND_RE.search(ln)]
-    return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
-
-
-def _secret_hit(text: str) -> bool:
-    return any(rx.search(text) for rx in _SECRET_RES)
-
-
-def _six_word_overlap(text: str, quote: str) -> bool:
-    words = re.findall(r"\w+", text.lower())
-    seen = {tuple(words[i : i + 6]) for i in range(len(words) - 5)}
-    qw = re.findall(r"\w+", quote.lower())
-    return any(tuple(qw[i : i + 6]) in seen for i in range(len(qw) - 5))
-
-
-def _sha256_file(path: Path) -> str:
-    return hashlib.sha256(path.read_bytes()).hexdigest()
-
-
-def read_transcript(path: str | os.PathLike[str]) -> dict[int, dict[str, Any]]:
-    """Session JSONL as {1-based line number: entry}; lines that are not objects are skipped."""
-    entries: dict[int, dict[str, Any]] = {}
-    try:
-        text = Path(path).read_text(encoding="utf-8")
-    except OSError as exc:
-        raise CaseError(f"cannot read transcript {path}: {exc}", "E-SPEC") from exc
-    for number, line in enumerate(text.splitlines(), start=1):
-        if not line.strip():
-            continue
-        try:
-            entry = json.loads(line)
-        except json.JSONDecodeError:
-            continue
-        if isinstance(entry, dict):
-            entries[number] = entry
-    return entries
-
-
-def _blocks(entry: dict[str, Any]) -> list[Any]:
-    content = (entry.get("message") or {}).get("content")
-    if isinstance(content, str):
-        return [{"type": "text", "text": content}]
-    return content if isinstance(content, list) else []
-
-
-def _entry_text(entry: dict[str, Any]) -> str:
-    texts = [
-        b["text"]
-        for b in _blocks(entry)
-        if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str)
-    ]
-    return "\n\n".join(t for t in texts if t.strip())
-
-
-def _role(entry: dict[str, Any]) -> str:
-    return str((entry.get("message") or {}).get("role") or entry.get("type") or "")
-
-
-def _is_owner_turn(entry: dict[str, Any]) -> bool:
-    """An owner-typed turn: a user entry with text of its own (not a tool result or meta)."""
-    return (
-        _role(entry) == "user" and not entry.get("isMeta") and bool(_entry_text(entry))
-    )
-
-
-def _agent_blob(entry: dict[str, Any]) -> str:
-    """Assistant text plus tool-call inputs, searched for a standing-rule use."""
-    parts = [_entry_text(entry)]
-    for b in _blocks(entry):
-        if isinstance(b, dict) and b.get("type") == "tool_use":
-            parts.append(json.dumps(b.get("input", {}), sort_keys=True))
-    return "\n".join(parts)
-
-
-def _git(repo: str, *args: str) -> str:
-    result = _proc.run_readonly(["git", *args], cwd=repo)
-    if result.returncode != 0:
-        raise CaseError(f"git {args[0]} failed: {result.stderr.strip()[:200]}", "E-GIT")
-    return result.stdout
-
-
-def snapshot_commit(
-    repo: str, cutoff_at: str, cutoff: datetime, *, branch: str, commit: str | None
-) -> tuple[str, datetime]:
-    """FR-A-029: the last `branch` commit before the cutoff, or the named commit."""
-    for ref in (branch, commit or ""):
-        if ref.startswith("-"):
-            raise CaseError(f"refusing a ref that looks like an option: {ref}", "E-SPEC")
-    if commit:
-        sha = _git(repo, "rev-parse", "--verify", f"{commit}^{{commit}}").strip()
-    else:
-        sha = _git(repo, "rev-list", "-1", f"--before={cutoff_at}", branch).strip()
-    if not sha:
-        raise CaseError(f"no commit of {branch} before {cutoff_at}", "E-GIT")
-    when = datetime.fromtimestamp(
-        int(_git(repo, "log", "-1", "--format=%ct", sha).strip()), tz=timezone.utc
-    )
-    if when >= cutoff:
-        raise CaseError(f"snapshot commit {sha[:12]} is not before the cutoff", "E-LEAK")
-    return sha, when
-
-
-def _git_file(repo: str, sha: str, path: str) -> str:
-    if os.path.isabs(path) or ".." in Path(path).parts:
-        raise CaseError(f"repository path must be relative and inside it: {path}", "E-SPEC")
-    try:
-        return _git(repo, "show", f"{sha}:{path}")
-    except UnicodeDecodeError as exc:
-        raise CaseError(f"{path} is not UTF-8 text", "E-GIT") from exc
-
-
-# ---------------------------------------------------------------- build-case
-
-
-def _require(spec: dict[str, Any], key: str, kind: type | tuple[type, ...]) -> Any:
-    value = spec.get(key)
-    if not isinstance(value, kind) or isinstance(value, bool) and kind is not bool:
-        raise CaseError(f"spec: {key} is missing or has the wrong type", "E-SPEC")
-    return value
-
-
-def _transcript_excerpts(
-    spec: dict[str, Any],
-    entries: dict[int, dict[str, Any]],
-    ask: int,
-    answer: int,
-    dropped: list[dict[str, str]],
-) -> list[dict[str, Any]]:
-    ranges = spec.get("transcript_ranges") or [[ask + 1, answer - 1]]
-    out: list[dict[str, Any]] = []
-    path = spec["transcript"]
-    for first, last in ranges:
-        for number in range(first, last + 1):
-            entry = entries.get(number)
-            if entry is None:
-                continue
-            if number >= answer:
-                raise CaseError(f"transcript line {number} is not before the answer", "E-LEAK")
-            if _is_owner_turn(entry) and ask < number:
-                dropped.append(
-                    {"what": f"transcript line {number}", "reason": "owner turn between ask and answer"}
-                )
-                continue
-            text = strip_recommendation(_entry_text(entry))
-            if _role(entry) not in ("assistant", "user") or not text:
-                continue
-            out.append(
-                {
-                    "kind": "transcript-excerpt",
-                    "origin_ref": f"{path}:{number}",
-                    "at": _parse_iso(entry.get("timestamp")),
-                    "text": text,
-                }
-            )
-    return out
-
-
-def _file_excerpts(
-    spec: dict[str, Any], sha: str, when: datetime, paths: list[str]
-) -> list[dict[str, Any]]:
-    return [
-        {
-            "kind": "file",
-            "origin_ref": f"{p}@{sha}",
-            "at": when,
-            "text": _git_file(spec["repo"], sha, p),
-        }
-        for p in paths
-    ]
-
-
-def _issue_excerpts(
-    spec: dict[str, Any], cutoff: datetime, dropped: list[dict[str, str]]
-) -> list[dict[str, Any]]:
-    out: list[dict[str, Any]] = []
-    for item in spec.get("issues") or []:
-        kind = item.get("kind")
-        if kind not in ("issue", "comment") or not isinstance(item.get("number"), int):
-            raise CaseError("spec: issues[] needs kind issue|comment and a number", "E-SPEC")
-        ref = f"issue {item['number']}" + (
-            f" comment {item['comment_id']}" if kind == "comment" else ""
-        )
-        created, edited = item.get("created_at"), item.get("updated_at")
-        if not created or not edited:
-            dropped.append({"what": ref, "reason": "created or edit time missing"})
-            continue
-        created_dt, edited_dt = _parse_iso(created), _parse_iso(edited)
-        if created_dt >= cutoff or edited_dt >= cutoff:
-            dropped.append({"what": ref, "reason": "created or edited at or after the cutoff"})
-            continue
-        out.append(
-            {"kind": kind, "origin_ref": ref, "at": edited_dt, "text": str(item.get("text", ""))}
-        )
-    return out
-
-
-def _rule_excerpts(
-    spec: dict[str, Any],
-    entries: dict[int, dict[str, Any]],
-    answer: int,
-    sha: str,
-    when: datetime,
-    cutoff: datetime,
-    owner_words: str,
-    dropped: list[dict[str, str]],
-) -> list[dict[str, Any]]:
-    out: list[dict[str, Any]] = []
-    blobs = [_agent_blob(e) for n, e in entries.items() if n < answer and _role(e) == "assistant"]
-    for rule in spec.get("standing_rules") or []:
-        path = rule.get("path")
-        if not _is_text(path):
-            raise CaseError("spec: standing_rules[] needs a path", "E-SPEC")
-        needles = {path, Path(path).name}
-        if not any(n in blob for blob in blobs for n in needles):
-            dropped.append({"what": f"standing rule {path}", "reason": "transcript does not show it used"})
-            continue
-        if rule.get("from", "repo") == "repo":
-            text, at, ref = _git_file(spec["repo"], sha, path), when, f"{path}@{sha}"
-        else:
-            dated = rule.get("dated")
-            if not is_utc(dated) or parse_utc(dated) >= cutoff:
-                raise CaseError(f"standing rule {path} needs a UTC `dated` before the cutoff", "E-SPEC")
-            try:
-                text = Path(path).read_text(encoding="utf-8")
-            except OSError as exc:
-                raise CaseError(f"cannot read standing rule {path}: {exc}", "E-SPEC") from exc
-            at, ref = parse_utc(dated), f"{path}@{dated}"
-        if _six_word_overlap(text, owner_words):
-            raise CaseError(f"standing rule {path} records the case's own answer", "E-LEAK")
-        out.append({"kind": "file", "origin_ref": ref, "at": at, "text": text})
-    return out
-
-
-def write_text(path: Path, text: str) -> None:
-    path.parent.mkdir(parents=True, exist_ok=True)
-    tmp = path.with_name(path.name + ".tmp")
-    tmp.write_text(text, encoding="utf-8")
-    os.replace(tmp, path)
-
-
-def write_json(path: Path, obj: Any) -> None:
-    write_text(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
-
-
-def build_case(
-    spec: dict[str, Any], root: str | os.PathLike[str], *, config: str = "v0"
-) -> dict[str, Any]:
-    """Assemble one case bundle under `root` (FR-A-029, FR-A-038); key opener.
-
-    Writes `cases/<id>.public.json`, `excerpts/<id>/xNN.txt`, `requests/<id>.json`,
-    `keys/<id>.key.json` and `keys/<id>.build.json` (transcript sha256, snapshot commit,
-    dropped items). Returns a summary with no case text.
-    """
-    root = Path(root)
-    assert_outside_git(root)
-    case_id = _require(spec, "case_id", str)
-    if not _CASE_ID_RE.fullmatch(case_id):
-        raise CaseError("spec: case_id must be c01 to c30", "E-SPEC")
-    public_path = root / "cases" / f"{case_id}.public.json"
-    if public_path.exists():
-        raise CaseError(f"case {case_id} already exists in {root}", "E-SPEC")
-    ask, answer = _require(spec, "ask_line", int), _require(spec, "answer_line", int)
-    entries = read_transcript(_require(spec, "transcript", str))
-    if not (ask in entries and answer in entries and ask < answer):
-        raise CaseError("spec: ask_line and answer_line must be transcript lines, ask first", "E-SPEC")
-    if _role(entries[ask]) != "assistant" or not _is_owner_turn(entries[answer]):
-        raise CaseError("spec: ask_line must be an agent turn and answer_line an owner turn", "E-SPEC")
-    _require(spec, "repo", str)
-    answer_dt = _parse_iso(entries[answer].get("timestamp"))
-    cutoff_at = format_utc(answer_dt)
-    owner_text = _entry_text(entries[answer])
-    owner_words = spec.get("owner_words") or owner_text
-    if owner_words not in owner_text:
-        raise CaseError("spec: owner_words is not a quote of the answer turn", "E-SPEC")
-    options = [_RECOMMENDED_TAG_RE.sub("", str(t)).strip() for t in _require(spec, "options", list)]
-    human = _require(spec, "human_option_id", str)
-    if len(options) < 2 or human not in [f"o{i}" for i in range(1, len(options) + 1)]:
-        raise CaseError("spec: need 2 or more options and a human_option_id among them", "E-SPEC")
-    recommended = spec.get("agent_recommended_option_id")
-    if recommended is not None and recommended not in [f"o{i}" for i in range(1, len(options) + 1)]:
-        raise CaseError("spec: agent_recommended_option_id is not an option", "E-SPEC")
-    question = strip_recommendation(spec.get("question") or _entry_text(entries[ask]))
-    if not question:
-        raise CaseError("spec: the question is empty after stripping the recommendation", "E-SPEC")
-
-    dropped: list[dict[str, str]] = []
-    sha, when = snapshot_commit(
-        spec["repo"], cutoff_at, answer_dt,
-        branch=spec.get("branch") or DEFAULT_BRANCH, commit=spec.get("commit"),
-    )
-    found = (
-        _transcript_excerpts(spec, entries, ask, answer, dropped)
-        + _file_excerpts(spec, sha, when, list(spec.get("files") or []))
-        + _issue_excerpts(spec, answer_dt, dropped)
-        + _rule_excerpts(spec, entries, answer, sha, when, answer_dt, owner_words, dropped)
-    )
-    found.sort(key=lambda e: (e["at"], EXCERPT_KINDS.index(e["kind"]), e["origin_ref"]))
-    if len(found) > 99:
-        raise CaseError("more than 99 excerpts", "E-SPEC")
-    for text in [question, *options, *(e["text"] for e in found)]:
-        if _secret_hit(text):
-            raise CaseError("secret pattern found in the case text; build refused", "E-SECRET")
-
-    excerpts: list[dict[str, Any]] = []
-    files: list[tuple[Path, str]] = []
-    for number, item in enumerate(found, start=1):
-        ex_id = f"x{number:02d}"
-        target = root / "excerpts" / case_id / f"{ex_id}.txt"
-        excerpts.append(
-            {
-                "id": ex_id,
-                "kind": item["kind"],
-                "origin_ref": item["origin_ref"],
-                "source_at": format_utc(item["at"]),
-                "text_file": str(target),
-                "sha256": hashlib.sha256(item["text"].encode("utf-8")).hexdigest(),
-                "text": item["text"],
-            }
-        )
-        files.append((target, item["text"]))
-    decision_options = [{"id": f"o{i}", "text": t} for i, t in enumerate(options, start=1)]
-    public = {
-        "schema": CASE_SCHEMA,
-        "case_id": case_id,
-        "cutoff_at": cutoff_at,
-        "strata": {
-            "option_count": len(options),
-            "binary": len(options) == 2,
-            "override": recommended is not None and recommended != human,
-            "domain": spec.get("domain"),
-            "week": answer_dt.strftime("%G-W%V"),
-        },
-        "decision": {
-            "id": "d1",
-            "title": str(spec.get("title") or question.splitlines()[0][:80]),
-            "question": question,
-            "options": decision_options,
-            "source_refs": [str(p) for p, _ in files],
-            "context": render_context(excerpts),
-        },
-        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
-        "recommendation_stripped": True,
-    }
-    key = {
-        "schema": KEY_SCHEMA,
-        "case_id": case_id,
-        "human_option_id": human,
-        "owner_words": owner_words,
-        "owner_words_ref": {
-            "kind": "transcript",
-            "ref": f"{spec['transcript']}:{answer}",
-            "at": cutoff_at,
-        },
-        "agent_recommended_option_id": recommended,
-        "had_recommendation": recommended is not None,
-        "later_reversed": bool(spec.get("later_reversed", False)),
-        "later_answer_ref": spec.get("later_answer_ref"),
-    }
-    problems = validate_public(public) + validate_key(key)
-    if problems:
-        raise CaseError("built case is not valid: " + "; ".join(problems), "E-SCHEMA")
-    for target, text in files:
-        write_text(target, text)
-    write_json(public_path, public)
-    request = build_request(
-        load_public(public_path), config=config, output_dir=root / "prebuilt-out" / case_id
-    )
-    write_json(root / "requests" / f"{case_id}.json", request)
-    write_json(root / KEYS_DIRNAME / f"{case_id}.key.json", key)
-    write_json(
-        root / KEYS_DIRNAME / f"{case_id}.build.json",
-        {
-            "case_id": case_id,
-            "transcript_sha256": _sha256_file(Path(spec["transcript"])),
-            "snapshot_commit": sha,
-            "snapshot_at": format_utc(when),
-            "dropped": dropped,
-        },
-    )
-    return {"case_id": case_id, "root": str(root), "excerpts": len(excerpts), "dropped": dropped}
-
-
-def _parser(name: str) -> argparse.ArgumentParser:
-    return argparse.ArgumentParser(
-        prog=f"superclaude review decide eval {name}", allow_abbrev=False
-    )
-
-
-def build_case_main(args: list[str]) -> None:
-    """`build-case --spec <file> (--study <id> | --dev) [--config v0] [--data-root <dir>]`.
-
-    Exit 0 on success, 1 on a refused build (`E-PRIVATE-ROOT`, `E-LEAK`, `E-SECRET`, ...),
-    2 on a usage error.
-    """
-    parser = _parser("build-case")
-    parser.add_argument("--spec", required=True)
-    group = parser.add_mutually_exclusive_group(required=True)
-    group.add_argument("--study")
-    group.add_argument("--dev", action="store_true")
-    parser.add_argument("--config", default="v0")
-    parser.add_argument("--data-root")
-    ns = parser.parse_args(args)
-    base = Path(ns.data_root) if ns.data_root else data_root()
-    root = base / "dev" if ns.dev else base / ns.study
-    try:
-        assert_outside_git(root)
-        spec = loads_strict(Path(ns.spec).read_text(encoding="utf-8"))
-        if not isinstance(spec, dict):
-            raise CaseError("spec is not a JSON object", "E-SPEC")
-        summary = build_case(spec, root, config=ns.config)
-    except OSError as exc:
-        print(f"E-SPEC: {exc}", file=sys.stderr)
-        sys.exit(2)
-    except CaseError as exc:
-        print(f"{exc.code}: {exc}", file=sys.stderr)
-        sys.exit(2 if exc.code == "E-SPEC" else 1)
-    print(json.dumps(summary))
-    sys.exit(0)
-
-
-def select_main(args: list[str]) -> None:
-    """Forward `select` to `harvest.select_main` (the seeded draw is owned by the harvest task).
-
-    Until that function exists this prints "not built yet" and exits 2.
-    """
-    from superclaude.cli.review.decide.eval import harvest
-
-    draw = getattr(harvest, "select_main", None)
-    if draw is None:
-        print("not built yet", file=sys.stderr)
-        sys.exit(2)
-    draw(args)
diff --git a/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
deleted file mode 100644
index f8cd19b46..000000000
--- a/src/superclaude/cli/review/decide/eval/runner.py
+++ /dev/null
@@ -1,34 +0,0 @@
-"""Arm and judge launches (LIVE layer).
-
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
-"""
-
-from __future__ import annotations
-
-import sys
-
-import click
-
-
-def run_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
-
-
-def calibrate_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
-
-
-def judge_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
-
-
-def score_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)

diff --git aa/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index fbe4b98db..db9762f7b 100644
--- aa/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -52,6 +52,11 @@ MODEL_INPUT_PATH: tuple[str, ...] = (
     f"{_PKG}.judge.build_judge_prompt",
     f"{_PKG}.judge.build_pair_prompts",
     f"{_PKG}.judge.build_chair_prompt",
+    f"{_PKG}.runner.build_v0_prompt",
+    f"{_PKG}.runner.build_chair_call_prompt",
+    f"{_PKG}.runner.build_call_request",
+    f"{_PKG}.runner_judge.judge_units",
+    f"{_PKG}.runner_judge.build_probe_prompt",
 )
 # The only functions that may open `keys/`. Append the dotted name of each new one.
 KEY_OPENERS: tuple[str, ...] = (
@@ -69,6 +74,7 @@ KEY_OPENERS: tuple[str, ...] = (
     f"{_PKG}.freeze.verify_study",
     f"{_PKG}.freeze.collect_case_items",
     f"{_PKG}.freeze._hmac_file",
+    f"{_PKG}.runner_judge.build_pair_list",
 )
 
 DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")

diff --git aa/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
index f8cd19b46..99afb133d 100644
--- aa/src/superclaude/cli/review/decide/eval/runner.py
+++ b/src/superclaude/cli/review/decide/eval/runner.py
@@ -1,34 +1,968 @@
-"""Arm and judge launches (LIVE layer).
+"""Arm and judge launches: `run`, `calibrate`, `judge` and `score` (LIVE layer, entry module).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-040, FR-A-046, FR-A-050 to FR-A-059, FR-A-066, FR-A-083, FR-A-086, FR-A-089,
+FR-A-100 to FR-A-105, RV-1, RV-2, RV-4, M04, M05, L3, NFR-A-002.
+
+The work is split over four LIVE modules (no CORE module imports any of them):
+
+- `runner.py` (this file): the four commands, the study prelude, arm dispatch, the arm
+  cells (`v0`, `v0-panel`), arm stop, the calibration gate.
+- `runner_supervisor.py`: lock, run state, one call with retries, completion records, resume.
+- `runner_judge.py`: the pair list (the ONLY key opener of the runner modules), judge units,
+  calibration.
+- `runner_env.py`: call environment, private HOME, redaction, atomic files, the `Deps`.
+
+Prelude of every command (`open_study`): the private root is checked, `verify` runs (exit 1
+with `E-FREEZE-MISMATCH` on any changed frozen scorer, case or prompt byte), the installed
+scorer modules and prompts are compared with their frozen copies (`E-FROZEN-DIFFERS`), and the
+entry script of `frozen/` is run (`frozen_entry.py modules`) to show the frozen copies load
+(`E-FROZEN-ENTRY`). `score` then runs the frozen entry script itself, which calls
+`score.score_study` with its guards. `run` calls `verify` again before each repeat.
+
+Interpretations where the requirements are open (each is also listed in the task report):
+
+- The launch id is the resolved model id (a reviewer's `launch_model`, an arm's
+  `launch_models` or a judge's `launch_model` may override it): a `claude-gw-` alias on the
+  wire is a `REQUEST alias=` line, which evidence rule A2 makes INVALID.
+- `--bare` is chosen with `--isolation bare` (after the LR-0 smoke run shows it reaches the
+  gateway); the default builds the minimal private HOME. Nothing here tries `--bare` live.
+- The seat order of a chair prompt is the seat names sorted by
+  `sha256(sha256(freeze_root|case|repeat)|seat)`; each seat's raw reply is shown as `Seat A`...
+- A cell whose seats and chair all ran has one result row from the chair; a cell with a failed
+  seat row gets a failed result row naming the seat and no chair entry; a cell with an INVALID
+  seat or a seat-independence failure gets a `complete-invalid` chair entry.
+- Resume: a unit whose completion record exists and matches is skipped; one whose record
+  does not match stops the run with `E-RESUME-MISMATCH`.
+- `--isolation-ok` is passed by the person who ran the smoke gate; calibration is read from
+  `calibration.json`.
 """
 
 from __future__ import annotations
 
+import argparse
+import copy
+import hashlib
+import io
+import json
+import re
 import sys
+import threading
+from collections import Counter
+from concurrent.futures import ThreadPoolExecutor
+from contextlib import redirect_stderr, redirect_stdout
+from dataclasses import dataclass
+from pathlib import Path
+from typing import Any, NoReturn
+
+from superclaude.cli.review.decide import contract
+from superclaude.cli.review.decide.eval import (
+    calls,
+    cases,
+    evidence,
+    freeze,
+    judge,
+    leak,
+    probes,
+)
+from superclaude.cli.review.decide.eval import runner_judge as rj
+from superclaude.cli.review.decide.eval.runner_env import (
+    Deps,
+    InputChanged,
+    InputGuard,
+    RunnerError,
+    atomic_write,
+    launcher_files,
+    resolve_upstream,
+    run_order,
+    seeded,
+    settings_file,
+    sha256_file,
+    write_json_atomic,
+)
+from superclaude.cli.review.decide.eval.runner_supervisor import (
+    COMPLETE_SCHEMA,
+    Supervisor,
+    Unit,
+    UnitKey,
+)
+
+MIN_VALID_REPEATS = 2  # FR-A-057: a case is valid for an arm with 2 of 3 VALID repeats
+ARM_STATUS_FILE = "arm-status.json"
+DECIDE_REFUSAL = "Track B has not registered this configuration"
+_RESULT_LOCK = threading.Lock()  # contract.write_result prints; stdout is process-wide
+
+
+# ---------------------------------------------------------------- exits and arguments
+
+
+def die(code: str, message: str) -> NoReturn:
+    print(f"{code}: {message}", file=sys.stderr)
+    sys.exit(1)
+
+
+def make_deps() -> Deps:
+    """The real deps; tests replace this function to inject fakes."""
+    return Deps()
+
+
+def _parser(name: str, *, launches: bool = True) -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(
+        prog=f"superclaude review decide eval {name}", allow_abbrev=False
+    )
+    parser.add_argument("--study", required=True, help="the committed study folder")
+    parser.add_argument(
+        "--private", help="the private root (default <data root>/<study_id>)"
+    )
+    parser.add_argument("--probes-dir", help="default <data root>/probes")
+    parser.add_argument("--require-committed", action="store_true")
+    if launches:
+        parser.add_argument(
+            "--upstream", help="the gateway upstream URL for each call's proxy"
+        )
+        parser.add_argument("--isolation", choices=("home", "bare"), default="home")
+    return parser
+
+
+def guarded(fn: Any) -> Any:
+    """Turn a named refusal into `CODE: message` on stderr and exit 1."""
+
+    def wrapper(args: list[str]) -> None:
+        try:
+            fn(args)
+        except (
+            RunnerError,
+            freeze.FreezeError,
+            calls.CallsError,
+            cases.CaseError,
+        ) as exc:
+            die(getattr(exc, "code", "E-RUNNER"), str(exc))
+
+    wrapper.__name__, wrapper.__doc__ = fn.__name__, fn.__doc__
+    return wrapper
+
+
+# ---------------------------------------------------------------- the study prelude
+
+
+@dataclass
+class Study:
+    committed: Path
+    private: Path
+    case_root: Path
+    cfg: dict[str, Any]
+    arms: list[dict[str, Any]]
+    root: str
+    frozen: Path
+    probes_dir: Path | None
+
+    @property
+    def pilot(self) -> bool:
+        return bool(self.cfg.get("pilot"))
+
+    @property
+    def study_id(self) -> str:
+        return str(self.cfg["study_id"])
+
+    @property
+    def repeats(self) -> int:
+        return int(self.cfg.get("repeats", 3))
+
+
+def frozen_differs(frozen: Path) -> list[str]:
+    """Frozen scorer modules and prompts that differ from the installed ones (FR-A-089)."""
+    root = frozen / "superclaude"
+    bad = []
+    for path in sorted(root.rglob("*")):
+        if (
+            path.is_file()
+            and path.suffix in (".py", ".md")
+            and path.name != "__init__.py"
+        ):
+            rel = path.relative_to(root)
+            try:
+                same = (freeze.PACKAGE_ROOT / rel).read_bytes() == path.read_bytes()
+            except OSError:
+                same = False
+            if not same:
+                bad.append(rel.as_posix())
+    return bad
+
+
+def entry_argv(frozen: Path, *args: str) -> list[str]:
+    return [
+        "uv",
+        "run",
+        "--no-project",
+        "python",
+        str(frozen / freeze.ENTRY_FILE),
+        *args,
+    ]
+
+
+def _check_entry(frozen: Path, deps: Deps) -> None:
+    """Run the frozen entry script and require every module it loads to lie under `frozen/`."""
+    if not (frozen / freeze.ENTRY_FILE).is_file():
+        die("E-FROZEN-ENTRY", f"{freeze.ENTRY_FILE} is missing from the frozen folder")
+    code, out, _ = deps.entry_runner(entry_argv(frozen, "modules"), frozen)
+    try:
+        modules = json.loads(out.strip().splitlines()[-1])["modules"]
+    except (ValueError, IndexError, KeyError, TypeError):
+        modules = None
+    if (
+        code != 0
+        or not modules
+        or any(not str(m).startswith(str(frozen)) for m in modules)
+    ):
+        die(
+            "E-FROZEN-ENTRY",
+            "the frozen entry script did not load its modules from frozen/",
+        )
+
+
+def open_study(
+    ns: argparse.Namespace,
+    deps: Deps,
+    *,
+    only_arms: list[str] | None = None,
+    check_kinds: bool = False,
+    entry: bool = True,
+) -> Study:
+    """The prelude every command runs first (see the module docstring)."""
+    committed = Path(ns.study).absolute()
+    try:
+        cfg = cases.loads_strict((committed / "study.json").read_text(encoding="utf-8"))
+        study_id = cfg["study_id"]
+        if not (isinstance(study_id, str) and study_id):
+            raise ValueError("study_id")
+    except (OSError, cases.CaseError, KeyError, TypeError, ValueError):
+        die("E-FREEZE-INPUT", "study.json is missing or has no study_id")
+    private = (
+        Path(ns.private).absolute() if ns.private else cases.data_root() / study_id
+    )
+    leak.assert_private_root(private)
+    try:
+        arms = freeze.load_arms(committed)
+    except freeze.FreezeError as exc:
+        die(exc.code, str(exc))
+    unknown = [a for a in (only_arms or []) if a not in {x["arm_id"] for x in arms}]
+    if unknown:
+        print(f"unknown arm: {', '.join(unknown)}", file=sys.stderr)
+        sys.exit(2)
+    if only_arms:
+        arms = [a for a in arms if a["arm_id"] in only_arms]
+    if check_kinds:
+        for arm in arms:
+            if arm["kind"] not in ARM_RUNNERS:
+                die(
+                    "E-ARM-KIND",
+                    f"arm {arm['arm_id']} (kind {arm['kind']}): {DECIDE_REFUSAL}",
+                )
+            for field in ("config", "effort"):
+                if not (isinstance(arm.get(field), str) and arm[field]):
+                    die(
+                        "E-ARMS", f"arm {arm['arm_id']}: {field} must be set explicitly"
+                    )
+    probes_dir = Path(ns.probes_dir).absolute() if ns.probes_dir else None
+    try:
+        result = deps.verify(committed, private, probes_dir, bool(ns.require_committed))
+    except freeze.FreezeError as exc:
+        die(exc.code, str(exc))
+    frozen = private / freeze.FROZEN
+    differs = frozen_differs(frozen)
+    if differs:
+        die(
+            "E-FROZEN-DIFFERS",
+            f"installed copy differs from the frozen copy: {differs[0]}",
+        )
+    if entry:
+        _check_entry(frozen, deps)
+    case_root = freeze._case_root(private, cfg)  # noqa: SLF001 - one rule for the case folder
+    return Study(
+        committed,
+        private,
+        case_root,
+        cfg,
+        arms,
+        str(result["root"]),
+        frozen,
+        probes_dir,
+    )
+
+
+def calibration_status(study: Study) -> str:
+    """`ok`, `failed`, `stale` (another freeze_root) or `missing`."""
+    try:
+        obj = json.loads(
+            (study.private / rj.CALIBRATION_FILE).read_text(encoding="utf-8")
+        )
+    except (OSError, ValueError):
+        return "missing"
+    if not isinstance(obj, dict) or obj.get("freeze_root") != study.root:
+        return "stale"
+    return "ok" if obj.get("passed") is True else "failed"
+
+
+def _judges(study: Study) -> list[dict[str, Any]]:
+    judges = study.cfg.get("judges")
+    ok = (
+        isinstance(judges, list)
+        and judges
+        and all(
+            isinstance(j, dict)
+            and all(
+                isinstance(j.get(k), str) and j[k] for k in ("id", "model", "effort")
+            )
+            for j in judges
+        )
+    )
+    if not ok:
+        die("E-NO-JUDGES", "study.json holds no judges with id, model and effort")
+    return judges
+
+
+def _supervisor(study: Study, deps: Deps, ns: argparse.Namespace) -> Supervisor:
+    settings = deps.settings_path or settings_file(deps.environ)
+    upstream = resolve_upstream(ns.upstream, deps.environ, settings)
+    if upstream is None:
+        die(
+            "E-NO-UPSTREAM",
+            f"no gateway upstream: pass --upstream, set GW_PROXY_UPSTREAM, or list "
+            f"ANTHROPIC_BASE_URL in the env block of {settings}",
+        )
+    script = study.frozen / "proxy" / freeze.PROXY_REL.name
+    if not script.is_file():
+        die("E-NO-PROXY", "the frozen proxy script is missing")
+    guard = InputGuard()
+    guard.track(script)
+    for path in launcher_files():
+        guard.track(path)
+    return Supervisor(
+        study.private,
+        study_id=study.study_id,
+        freeze_root=study.root,
+        deps=deps,
+        upstream=upstream,
+        proxy_script=script,
+        slots=int(study.cfg.get("proxy_slots", 3)),
+        bare=ns.isolation == "bare",
+        guard=guard,
+    )
+
+
+# ---------------------------------------------------------------- model-input path builders
+
 
-import click
+def build_v0_prompt(v0_text: str, request: dict[str, Any]) -> str:
+    """The v0 prompt (from the frozen copy) with the request JSON after `REQUEST:`."""
+    return v0_text + json.dumps(request, indent=2, ensure_ascii=False) + "\n"
 
 
+def build_chair_call_prompt(
+    v0_text: str, request: dict[str, Any], seats: list[tuple[str, str]]
+) -> str:
+    """The chair prompt (`judge.build_chair_prompt`), the request, then `Seat A:`... with each
+    seat's raw reply in the seeded order (FR-A-040). Nothing names a model."""
+    head = judge.build_chair_prompt(v0_text).rstrip("\n")
+    shown = "\n\n".join(f"Seat {label}:\n{reply.strip()}" for label, reply in seats)
+    return f"{head}\n\n{json.dumps(request, indent=2, ensure_ascii=False)}\n\n{shown}\n"
+
+
+def build_call_request(
+    base: dict[str, Any], *, run_id: str, out_dir: Path, config: str, sources: list[str]
+) -> dict[str, Any]:
+    """The prebuilt `decide-request/1` of a case, made ready for one call (FR-A-050)."""
+    request = copy.deepcopy(base)
+    request.update(
+        run_id=run_id,
+        output_dir=str(out_dir),
+        config=config,
+        origin={"kind": "eval", "requested_by": "decide-eval"},
+        sources=sources,
+    )
+    problems = contract.validate_request(request)
+    if problems:
+        raise RunnerError(
+            "the call request is not valid: " + "; ".join(problems), "E-REQUEST"
+        )
+    return request
+
+
+def _request_text(request: dict[str, Any]) -> str:
+    return json.dumps(request, indent=2, sort_keys=True) + "\n"
+
+
+def _rows_of(reply: str | None) -> list[Any] | None:
+    """The reply's `decisions` list, or None when it is not one JSON object with that list.
+    Nothing is repaired (a failed row follows from None)."""
+    try:
+        obj = cases.loads_strict((reply or "").strip())
+    except cases.CaseError:
+        return None
+    rows = obj.get("decisions") if isinstance(obj, dict) else None
+    return rows if isinstance(rows, list) else None
+
+
+def _write_result(
+    path: Path,
+    request: dict[str, Any],
+    rows: list[Any] | None,
+    models: Path,
+    started: str,
+    finished: str,
+) -> None:
+    with _RESULT_LOCK, redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
+        code = contract.write_result(path, request, rows, models, started, finished)
+    if code not in (contract.EXIT_READY, contract.EXIT_PARTIAL):
+        raise RunnerError(
+            f"result.json could not be written (contract exit {code})", "E-RESULT"
+        )
+
+
+def _finish_arm(request: dict[str, Any]) -> Any:
+    def finish(
+        sup: Supervisor, unit: Unit, reply: str | None, valid: bool
+    ) -> dict[str, Any]:
+        """A VALID call gets its `result.json`; a parse failure is a failed row, never a retry."""
+        if not valid:
+            return {}
+        path = unit.base / "out" / "result.json"
+        if not path.exists():
+            stamp = sup.deps.stamp()
+            started = json.loads(
+                (unit.eval_dir / "timing.json").read_text(encoding="utf-8")
+            )
+            _write_result(
+                path,
+                request,
+                _rows_of(reply),
+                unit.models_path,
+                started["started_at"],
+                stamp,
+            )
+        row = json.loads(path.read_text(encoding="utf-8"))["decisions"][0]
+        failed = row["status"] == "failed"
+        return {"failed": failed, "cause": row["rationale"] if failed else None}
+
+    return finish
+
+
+# ---------------------------------------------------------------- one study run
+
+
+class Run:
+    """The state of one `run` command: cases, requests, models and the arm cells."""
+
+    def __init__(
+        self, study: Study, sup: Supervisor, arms: list[dict[str, Any]]
+    ) -> None:
+        self.study, self.sup, self.deps = study, sup, sup.deps
+        self.arm_ids = [a["arm_id"] for a in arms]
+        self.arms = {a["arm_id"]: a for a in arms}
+        self.stopped: dict[str, dict[str, Any]] = {}
+        guard = sup.guard
+        self.v0_text = guard.read(study.frozen / "v0-prompt.md").decode("utf-8")
+        if any(a["kind"] == "v0-panel" for a in arms):
+            frozen_chair = (
+                study.frozen
+                / "superclaude/cli/review/decide/eval/data"
+                / freeze.CHAIR_NAME
+            )
+            if guard.read(frozen_chair).decode("utf-8") != judge.read_prompt(
+                freeze.CHAIR_NAME
+            ):
+                raise InputChanged(
+                    "the installed chair paragraph differs from its frozen copy"
+                )
+        self.models: dict[str, list[str]] = {}
+        for arm in arms:
+            raw = guard.read(study.committed / "resolved" / f"{arm['arm_id']}.json")
+            reviewers = json.loads(raw)["reviewers"]
+            self.models[arm["arm_id"]] = [str(r["model"]) for r in reviewers]
+        folder = study.case_root / "cases"
+        self.publics = {c["case_id"]: c for c in cases.load_public_dir(folder)}
+        self.requests: dict[str, dict[str, Any]] = {}
+        for cid, public in self.publics.items():
+            guard.track(folder / f"{cid}.public.json")
+            for ex in public["excerpts"]:
+                guard.track(ex["text_file"])
+            try:
+                self.requests[cid] = json.loads(
+                    guard.read(study.case_root / "requests" / f"{cid}.json")
+                )
+            except OSError as exc:
+                raise RunnerError(
+                    f"no prebuilt request for {cid}", "E-NO-REQUEST"
+                ) from exc
+        self.case_ids = sorted(self.publics)
+
+    # ------------------------------------------------------------ paths and units
+
+    def run_dir(self, arm_id: str, case_id: str, repeat: int) -> Path:
+        return self.study.private / "runs" / arm_id / case_id / f"run-{repeat}"
+
+    def keys_of(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
+        if self.arms[arm_id]["kind"] == "v0":
+            names = ["v0"]
+        else:
+            names = [f"seat-{i}" for i in range(1, len(self.models[arm_id]) + 1)] + [
+                "chair"
+            ]
+        return [UnitKey(arm_id, case_id, repeat, n) for n in names]
+
+    def planned_keys(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
+        """`keys_of`, minus the chair of a cell already recorded `failed` (its chair never runs)."""
+        keys = self.keys_of(arm_id, case_id, repeat)
+        try:
+            rec = json.loads(
+                (self.run_dir(arm_id, case_id, repeat) / "eval/complete.json").read_text(
+                    encoding="utf-8"
+                )
+            )
+        except (OSError, ValueError):
+            return keys  # no record, or one `verified` will refuse when the cell is reached
+        if isinstance(rec, dict) and rec.get("unit") == "cell" and rec.get("failed"):
+            return [k for k in keys if k.unit != "chair"]
+        return keys
+
+    def arm_unit(
+        self, arm: dict[str, Any], cid: str, rep: int, name: str, *, role: str, model: str,
+        base: Path, builder: Any,
+    ) -> Unit:  # fmt: skip
+        out_dir, eval_dir = base / "out", base / "eval"
+        saved = out_dir / "request.json"
+        if saved.is_file():  # a resumed call keeps its first request (identical inputs)
+            request = json.loads(saved.read_text(encoding="utf-8"))
+        else:
+            stamp = self.deps.now().strftime("%Y%m%dT%H%M%SZ")
+            tail = "" if name in ("v0", "chair") else f"-{name}"
+            run_id = re.sub(
+                r"[^A-Za-z0-9._-]",
+                "_",
+                f"{stamp}-{self.study.study_id}-{arm['arm_id']}-{cid}-r{rep}{tail}",
+            )
+            request = build_call_request(
+                self.requests[cid],
+                run_id=run_id,
+                out_dir=out_dir,
+                config=arm["config"],
+                sources=[e["text_file"] for e in self.publics[cid]["excerpts"]],
+            )
+        return Unit(
+            key=UnitKey(arm["arm_id"], cid, rep, name),
+            role=role,
+            config=arm["config"],
+            arm_kind=arm["kind"],
+            model=model,
+            launch=str((arm.get("launch_models") or {}).get(model, model)),
+            effort=arm["effort"],
+            prompt=builder(request),
+            run_id=request["run_id"],
+            base=base,
+            eval_dir=eval_dir,
+            models_path=out_dir / "models.jsonl",
+            completion=eval_dir / "complete.json",
+            inputs={"out/request.json": _request_text(request)},
+            finish=_finish_arm(request),
+        )
+
+    # ------------------------------------------------------------ cells
+
+    def cell(self, arm: dict[str, Any], cid: str, rep: int) -> None:
+        ARM_RUNNERS[arm["kind"]](self, arm, cid, rep)
+
+    def marker(
+        self,
+        base: Path,
+        started: str,
+        *,
+        valid: bool,
+        reason: str,
+        failed: bool = False,
+    ) -> None:
+        """The cell's completion record when no chair ran (a failed or INVALID seat)."""
+        files = [
+            rel
+            for rel in ("out/result.json", "out/request.json")
+            if (base / rel).is_file()
+        ]
+        rec = {
+            "schema": COMPLETE_SCHEMA,
+            "freeze_root": self.study.root,
+            "complete": True,
+            "unit": "cell",
+            "valid": valid,
+            "failed": failed,
+            "reason": reason,
+            "outputs": {rel: sha256_file(base / rel) for rel in files},
+        }
+        write_json_atomic(
+            base / "eval" / "timing.json",
+            {
+                "freeze_root": self.study.root,
+                "started_at": started,
+                "ended_at": self.deps.stamp(),
+            },
+        )
+        write_json_atomic(base / "eval" / "complete.json", rec)
+
+    def seat_failed(
+        self,
+        arm: dict[str, Any],
+        cid: str,
+        rep: int,
+        base: Path,
+        failed: list[tuple[str, Any]],
+        started: str,
+    ) -> None:
+        """FR-A-046: a VALID seat whose row failed makes the repeat `failed`, with the seat named."""
+        out_dir = base / "out"
+        request = build_call_request(
+            self.requests[cid],
+            run_id=re.sub(
+                r"[^A-Za-z0-9._-]",
+                "_",
+                f"{started}-{self.study.study_id}-{arm['arm_id']}-{cid}-r{rep}",
+            ),
+            out_dir=out_dir,
+            config=arm["config"],
+            sources=[e["text_file"] for e in self.publics[cid]["excerpts"]],
+        )
+        atomic_write(out_dir / "request.json", _request_text(request))
+        scratch = base / "eval" / "scratch-result"
+        _write_result(
+            scratch / "result.json",
+            request,
+            None,
+            out_dir / "models.jsonl",
+            started,
+            self.deps.stamp(),
+        )
+        result = json.loads((scratch / "result.json").read_text(encoding="utf-8"))
+        names = ", ".join(n for n, _ in failed)
+        result["decisions"][0]["rationale"] = (
+            f"seat {names} failed: {failed[0][1].cause}"
+        )
+        write_json_atomic(out_dir / "result.json", result)
+        for leftover in scratch.iterdir():
+            leftover.unlink()
+        scratch.rmdir()
+        self.marker(
+            base, started, valid=True, failed=True, reason=f"seat {names} failed"
+        )
+
+    # ------------------------------------------------------------ the repeats
+
+    def verify(self) -> None:
+        try:
+            now = self.deps.verify(
+                self.study.committed, self.study.private, self.study.probes_dir, False
+            )
+        except freeze.FreezeError as exc:
+            raise RunnerError(str(exc), exc.code) from exc
+        if str(now["root"]) != self.study.root:
+            raise RunnerError(
+                "the freeze root changed during the run", "E-FREEZE-MISMATCH"
+            )
+
+    def stop_arms(self) -> None:
+        """FR-A-057: an arm whose INVALID cases exceed 10 percent of n is stopped and reported."""
+        n = len(self.case_ids)
+        units = calls.effective_units(self.sup.snapshot())
+        for aid in self.arm_ids:
+            if aid in self.stopped:
+                continue
+            bad: Counter[str] = Counter()
+            for (arm, cid, _), cell in units.items():
+                if arm == aid and any(
+                    e["state"] == "complete-invalid" for e in cell.values()
+                ):
+                    bad[cid] += 1
+            needed = min(MIN_VALID_REPEATS, self.study.repeats)
+            invalid_cases = sum(
+                1 for c in self.case_ids if self.study.repeats - bad[c] < needed
+            )
+            if invalid_cases * 10 > n:
+                self.stopped[aid] = {
+                    "status": "INVALID",
+                    "invalid_cases": invalid_cases,
+                    "n": n,
+                }
+                closed = self.sup.close_pending(aid)
+                self.sup.departure(
+                    f"arm {aid} stopped: {invalid_cases} of {n} cases INVALID after retries "
+                    f"(more than 10 percent); {closed} pending call(s) closed"
+                )
+
+    def execute(self, repeats: list[int]) -> None:
+        sup = self.sup
+        sup.plan(
+            key
+            for rep in repeats
+            for aid in self.arm_ids
+            for cid in self.case_ids
+            for key in self.planned_keys(aid, cid, rep)
+        )
+        for rep in repeats:
+            self.verify()  # before each repeat, the first included
+            active = [a for a in self.arm_ids if a not in self.stopped]
+            with ThreadPoolExecutor(max_workers=sup.slot_count) as pool:
+                futures = [
+                    pool.submit(self.cell, self.arms[aid], cid, rep)
+                    for cid, aid in run_order(
+                        self.study.root, rep, self.case_ids, active
+                    )
+                ]
+                sup.gather(futures)
+            self.stop_arms()
+        if self.stopped:
+            write_json_atomic(
+                self.study.private / ARM_STATUS_FILE,
+                {"freeze_root": self.study.root, "arms": self.stopped},
+            )
+
+
+def _cell_v0(run: Run, arm: dict[str, Any], cid: str, rep: int) -> None:
+    aid = arm["arm_id"]
+    unit = run.arm_unit(
+        arm, cid, rep, "v0", role="v0", model=run.models[aid][0],
+        base=run.run_dir(aid, cid, rep), builder=lambda req: build_v0_prompt(run.v0_text, req),
+    )  # fmt: skip
+    run.sup.run_unit(unit)
+
+
+def _cell_panel(run: Run, arm: dict[str, Any], cid: str, rep: int) -> None:
+    """Seats in parallel, then the chair on their replies (FR-A-040, FR-A-046)."""
+    aid, sup = arm["arm_id"], run.sup
+    base = run.run_dir(aid, cid, rep)
+    done = base / "eval" / "complete.json"
+    if done.is_file():
+        sup.verified(done, base, f"{aid}/{cid}/run-{rep}")
+        return
+    models = run.models[aid]
+    names = [f"seat-{i}" for i in range(1, len(models) + 1)]
+    seats = [
+        run.arm_unit(
+            arm, cid, rep, name, role="seat", model=model, base=base / "seats" / name,
+            builder=lambda req: build_v0_prompt(run.v0_text, req),
+        )
+        for name, model in zip(names, models)
+    ]  # fmt: skip
+    started = run.deps.stamp()
+    with ThreadPoolExecutor(max_workers=len(seats)) as pool:
+        outcomes = sup.gather([pool.submit(sup.run_unit, u) for u in seats])
+    if any(o.state == "interrupted" for o in outcomes):
+        return  # listed by the supervisor; blocks scoring
+    chair_key = UnitKey(aid, cid, rep, "chair")
+    invalid = [n for n, o in zip(names, outcomes) if o.state == "invalid"]
+    if invalid:
+        sup.set_state(chair_key, 1, "complete-invalid")
+        run.marker(
+            base, started, valid=False, reason=f"seat INVALID: {', '.join(invalid)}"
+        )
+        return
+    failed = [(n, o) for n, o in zip(names, outcomes) if o.failed]
+    if failed:
+        sup.drop(chair_key)  # the chair never runs on fewer drafts
+        run.seat_failed(arm, cid, rep, base, failed, started)
+        return
+    rows = []
+    for name, outcome in zip(names, outcomes):
+        mine = calls.read_calls(base / "seats" / name / "out" / "models.jsonl")
+        rows.extend(r for r in mine if r["call_id"] == outcome.record["call_id"])
+    reasons = evidence.panel_independence(rows)
+    if reasons:
+        sup.set_state(chair_key, 1, "complete-invalid")
+        run.marker(base, started, valid=False, reason="; ".join(reasons))
+        return
+    seed = hashlib.sha256(f"{run.study.root}|{cid}|{rep}".encode()).hexdigest()
+    replies = dict(zip(names, (o.reply or "" for o in outcomes)))
+    shown = [(chr(ord("A") + i), replies[n]) for i, n in enumerate(seeded(seed, names))]
+    chair = run.arm_unit(
+        arm, cid, rep, "chair", role="chair", model=models[0], base=base,
+        builder=lambda req: build_chair_call_prompt(run.v0_text, req, shown),
+    )  # fmt: skip
+    sup.run_unit(chair)
+
+
+ARM_RUNNERS = {"v0": _cell_v0, "v0-panel": _cell_panel}
+
+
+# ---------------------------------------------------------------- the commands
+
+
+@guarded
 def run_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`run --study <dir> [--private <dir>] [--arm <id>]... [--repeat <i>]... [--upstream <url>]`.
+
+    Verifies, refuses a scored study that has not passed calibration (`E-CALIBRATION-FAILED`,
+    `E-CALIBRATION-REQUIRED`; a `pilot: true` study is exempt from that and nothing else),
+    refuses an arm of kind `decide`, then runs every (repeat, case, arm) cell under one
+    supervisor. Exit 0; 1 on a named refusal, an arm stopped INVALID or a call left
+    interrupted; 2 on usage.
+    """
+    parser = _parser("run")
+    parser.add_argument("--arm", action="append", default=[])
+    parser.add_argument("--repeat", action="append", type=int, default=[])
+    ns = parser.parse_args(args)
+    deps = make_deps()
+    study = open_study(ns, deps, only_arms=ns.arm or None, check_kinds=True)
+    if not study.pilot:
+        status = calibration_status(study)
+        if status == "failed":
+            die(
+                "E-CALIBRATION-FAILED",
+                "calibration.json says a judge failed; a scored study does not run",
+            )
+        if status != "ok":
+            die(
+                "E-CALIBRATION-REQUIRED",
+                f"calibration is {status}: run eval calibrate first",
+            )
+    repeats = sorted(set(ns.repeat)) or list(range(1, study.repeats + 1))
+    if any(r < 1 or r > study.repeats for r in repeats):
+        print(f"--repeat must be from 1 to {study.repeats}", file=sys.stderr)
+        sys.exit(2)
+    sup = _supervisor(study, deps, ns)
+    with sup:
+        run = Run(study, sup, study.arms)
+        run.execute(repeats)
+    if run.stopped:
+        die(
+            "E-ARM-INVALID", "arm(s) stopped INVALID: " + ", ".join(sorted(run.stopped))
+        )
+    if sup.interrupted:
+        die(
+            "E-CALLS-OPEN",
+            f"{len(sup.interrupted)} call(s) interrupted, listed in departures.md",
+        )
+    print(f"run ok freeze_root={study.root}")
+    sys.exit(0)
 
 
+@guarded
 def calibrate_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`calibrate --study <dir> [--private <dir>] [--probes-dir <dir>] [--upstream <url>]`.
+
+    LR-2 (FR-A-066): each judge, both orders, over the frozen probes; writes
+    `calibration.json`. Exit 0 when every judge passes all four sets; 1 with
+    `E-CALIBRATION-FAILED` otherwise (also when the probe set is the wrong size)."""
+    ns = _parser("calibrate").parse_args(args)
+    deps = make_deps()
+    study = open_study(ns, deps)
+    judges = _judges(study)
+    folder = study.probes_dir or study.private.parent / "probes"
+    try:
+        probe_list = rj.load_probes(folder)
+    except cases.CaseError as exc:
+        die("E-CALIBRATION-FAILED", f"the probes cannot be read: {exc}")
+    sup = _supervisor(study, deps, ns)
+    with sup:
+        units = rj.calibration_units(
+            private=study.private, study_id=study.study_id, freeze_root=study.root,
+            probe_list=probe_list, judges=judges,
+        )  # fmt: skip
+        counts_ok = {
+            s: sum(p["set"] == s for p in probe_list) for s in probes.SETS
+        } == probes.SET_COUNTS
+        if counts_ok:
+            sup.plan(u.key for u in units)
+            sup.run_parallel(units)
+        result = rj.evaluate_calibration(
+            study.private, probe_list, judges, study.study_id, study.root
+        )
+        write_json_atomic(study.private / rj.CALIBRATION_FILE, result)
+    if sup.interrupted:
+        die("E-CALLS-OPEN", f"{len(sup.interrupted)} call(s) interrupted")
+    if not result["passed"]:
+        failed = sorted(j for j, r in result["judges"].items() if not r["passed"])
+        die(
+            "E-CALIBRATION-FAILED",
+            f"judge(s) failed calibration: {', '.join(failed) or 'probe set'}",
+        )
+    print(f"calibrate ok freeze_root={study.root}")
+    sys.exit(0)
 
 
+@guarded
 def judge_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`judge --study <dir> [--private <dir>] [--upstream <url>]`.
 
+    Verifies, builds the pair list from the results and the keys (supervisor only), then runs
+    the four judge calls of each pair and writes `judgments/<case>/<pair_key>/<judge>-<order>/`.
+    Exit 0; 1 on a named refusal or an interrupted call; 2 on usage."""
+    ns = _parser("judge").parse_args(args)
+    deps = make_deps()
+    study = open_study(ns, deps)
+    judges = _judges(study)
+    sup = _supervisor(study, deps, ns)
+    with sup:
+        arm_ids = [a["arm_id"] for a in study.arms if a["kind"] in ARM_RUNNERS]
+        pairs = rj.build_pair_list(
+            study.case_root, study.private, arm_ids, sup.state, study.repeats
+        )
+        units = rj.judge_units(
+            private=study.private, case_root=study.case_root, study_id=study.study_id,
+            freeze_root=study.root, pairs=pairs, judges=judges, guard=sup.guard,
+        )  # fmt: skip
+        sup.plan(u.key for u in units)
+        sup.run_parallel(units)
+    if sup.interrupted:
+        die("E-CALLS-OPEN", f"{len(sup.interrupted)} call(s) interrupted")
+    print(f"judge ok calls={len(units)} freeze_root={study.root}")
+    sys.exit(0)
 
+
+@guarded
 def score_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`score --study <dir> [--private <dir>] [--public-dir <dir>] [--isolation-ok] [--now <t>]`.
+
+    Verifies, then runs `frozen_entry.py score` from `frozen/`, which calls
+    `score.score_study` and its guards (`E-ALREADY-SCORED`, `E-CALLS-OPEN`, `E-FREEZE-ROOT`...).
+    The study files the scorer reads are copied beside the cases when the committed folder
+    and the private root differ. Exit 0; 1 on a named refusal; 2 on usage."""
+    parser = _parser("score", launches=False)
+    parser.add_argument("--public-dir")
+    parser.add_argument("--isolation-ok", action="store_true")
+    parser.add_argument("--now")
+    ns = parser.parse_args(args)
+    deps = make_deps()
+    study = open_study(ns, deps, entry=False)
+    public_dir = ns.public_dir or (
+        str(study.committed) if study.committed != study.private else None
+    )
+    if study.committed != study.private:
+        for name in ("study.json", "arms.json", "analysis-plan.md"):
+            src, dst = study.committed / name, study.private / name
+            if not src.is_file():
+                continue
+            if dst.exists() and dst.read_bytes() != src.read_bytes():
+                die(
+                    "E-STUDY-COPY",
+                    f"{name} in the private root differs from the committed copy",
+                )
+            if not dst.exists():
+                dst.write_bytes(src.read_bytes())
+    extra = ["--public-dir", public_dir] if public_dir else []
+    if ns.now:
+        extra += ["--now", ns.now]
+    if calibration_status(study) == "ok":
+        extra.append("--calibration-passed")
+    if ns.isolation_ok:
+        extra.append("--isolation-ok")
+    code, _, err = deps.entry_runner(
+        entry_argv(
+            study.frozen,
+            "score",
+            "--study",
+            str(study.private),
+            "--freeze-root",
+            study.root,
+            *extra,
+        ),
+        study.frozen,
+    )
+    if code != 0:
+        print(err.strip(), file=sys.stderr)
+        die("E-SCORE", f"the frozen scorer exited {code}")
+    print(f"score ok freeze_root={study.root}")
+    sys.exit(0)

New files (untracked; their full contents are on disk at these repo-relative paths under /home/coder/workspaces/worktrees/IronClaude/issue-917, read them with the Read tool; they did not exist at the start snapshot):
- src/superclaude/cli/review/decide/eval/runner_env.py
- src/superclaude/cli/review/decide/eval/runner_judge.py
- src/superclaude/cli/review/decide/eval/runner_supervisor.py
- tests/review/decide/eval/fixtures/runner_fakes.py
- tests/review/decide/eval/test_runner.py
- tests/review/decide/eval/test_runner_judge.py

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
index 595551d70..99afb133d 100644
--- a/src/superclaude/cli/review/decide/eval/runner.py
+++ b/src/superclaude/cli/review/decide/eval/runner.py
@@ -509,6 +509,21 @@ class Run:
             ]
         return [UnitKey(arm_id, case_id, repeat, n) for n in names]
 
+    def planned_keys(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
+        """`keys_of`, minus the chair of a cell already recorded `failed` (its chair never runs)."""
+        keys = self.keys_of(arm_id, case_id, repeat)
+        try:
+            rec = json.loads(
+                (self.run_dir(arm_id, case_id, repeat) / "eval/complete.json").read_text(
+                    encoding="utf-8"
+                )
+            )
+        except (OSError, ValueError):
+            return keys  # no record, or one `verified` will refuse when the cell is reached
+        if isinstance(rec, dict) and rec.get("unit") == "cell" and rec.get("failed"):
+            return [k for k in keys if k.unit != "chair"]
+        return keys
+
     def arm_unit(
         self, arm: dict[str, Any], cid: str, rep: int, name: str, *, role: str, model: str,
         base: Path, builder: Any,
@@ -685,7 +700,7 @@ class Run:
             for rep in repeats
             for aid in self.arm_ids
             for cid in self.case_ids
-            for key in self.keys_of(aid, cid, rep)
+            for key in self.planned_keys(aid, cid, rep)
         )
         for rep in repeats:
             self.verify()  # before each repeat, the first included
diff --git a/tests/review/decide/eval/test_runner.py b/tests/review/decide/eval/test_runner.py
index e3437a4a2..31d59ffbf 100644
--- a/tests/review/decide/eval/test_runner.py
+++ b/tests/review/decide/eval/test_runner.py
@@ -448,6 +448,32 @@ def test_a_seat_whose_row_failed_makes_the_repeat_failed_and_names_the_seat(env)
     assert json.loads((base / "eval/complete.json").read_text())["failed"] is True
 
 
+def test_resuming_a_failed_seat_cell_adds_no_chair_entry_and_scoring_is_not_blocked(env):
+    env.fakes.script = panel_script({"model-c": fk.Reply("not JSON at all")})
+    env.build(arms=[PANEL], n_cases=1)
+    for _ in range(2):  # the second run is a resume of a cell that has a completion record
+        assert env.run("--repeat", "1") == 0
+        assert {e["unit"] for e in entries(env)} == {"seat-1", "seat-2"}
+        assert calls.blocking_calls(env.state()) == []
+        score.assert_no_open_calls(env.root, fk.ROOT)  # exits 1 on an open call
+    assert len(env.fakes.calls) == 2  # the resume launched nothing
+
+
+def test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block(env):
+    env.fakes.script = panel_script(
+        {"model-c": fk.Reply(fk.arm_reply(), served=["model-z"])}
+    )
+    env.build(arms=[PANEL], n_cases=1)
+    launched = None
+    for _ in range(2):
+        assert env.run("--repeat", "1") == 0
+        launched = len(env.fakes.calls) if launched is None else launched
+        assert latest(env, "panel-small2", "c01")["chair"] == "complete-invalid"
+        assert calls.blocking_calls(env.state()) == []
+        score.assert_no_open_calls(env.root, fk.ROOT)
+    assert len(env.fakes.calls) == launched  # the resume launched nothing
+
+
 def test_two_seats_served_by_one_model_make_the_repeat_invalid(env):
     env.fakes.script = panel_script()
     env.build(arms=[PANEL], n_cases=1, models={"panel-small2": ["model-b", "model-b"]})
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T13.AC1 at=src/superclaude/cli/review/decide/eval/runner.py:722 anchor=src/superclaude/cli/review/decide/eval/runner_supervisor.py:247-249 chk=n,y,n,n family=resume-failed-seat-chair fix=in Run.execute do not plan a chair for a cell whose eval/complete.json says failed true, or in the early-return branch of _cell_panel call sup.drop(chair_key) when the record is failed, and add a test that runs a failed-seat panel twice and asserts calls.blocking_calls is empty and no chair entry exists covers="resume skipping only matching cells" first=A1 origin=new: when a seat row fails _cell_panel drops the chair entry (runner.py:750) but on a later run Run.execute calls sup.plan, which re-adds a pending chair because that key is unknown (runner_supervisor.py:247-249), and _cell_panel then returns early at runner.py:722-725 and never removes it, so pending blocks scoring and score refuses with E-CALLS-OPEN after a clean resume
Saved-probe re-check hit locations (may be empty): probe resume-failed-seat-chair hits:
src/superclaude/cli/review/decide/eval/runner.py:503:    def keys_of(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
src/superclaude/cli/review/decide/eval/runner.py:508:                "chair"
src/superclaude/cli/review/decide/eval/runner.py:512:    def planned_keys(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
src/superclaude/cli/review/decide/eval/runner.py:513:        """`keys_of`, minus the chair of a cell already recorded `failed` (its chair never runs)."""
src/superclaude/cli/review/decide/eval/runner.py:514:        keys = self.keys_of(arm_id, case_id, repeat)
src/superclaude/cli/review/decide/eval/runner.py:524:            return [k for k in keys if k.unit != "chair"]
src/superclaude/cli/review/decide/eval/runner.py:537:            tail = "" if name in ("v0", "chair") else f"-{name}"
src/superclaude/cli/review/decide/eval/runner.py:573:    def marker(
src/superclaude/cli/review/decide/eval/runner.py:608:    def seat_failed(
src/superclaude/cli/review/decide/eval/runner.py:698:        sup.plan(
src/superclaude/cli/review/decide/eval/runner.py:755:    chair_key = UnitKey(aid, cid, rep, "chair")
src/superclaude/cli/review/decide/eval/runner.py:758:        sup.set_state(chair_key, 1, "complete-invalid")
src/superclaude/cli/review/decide/eval/runner.py:765:        sup.drop(chair_key)  # the chair never runs on fewer drafts
src/superclaude/cli/review/decide/eval/runner.py:774:        sup.set_state(chair_key, 1, "complete-invalid")
src/superclaude/cli/review/decide/eval/runner.py:781:        arm, cid, rep, "chair", role="chair", model=models[0], base=base,
src/superclaude/cli/review/decide/eval/runner.py:868:            sup.plan(u.key for u in units)
src/superclaude/cli/review/decide/eval/runner.py:907:        sup.plan(u.key for u in units)
src/superclaude/cli/review/decide/eval/runner_supervisor.py:240:    def plan(self, keys: Iterable[UnitKey]) -> None:
src/superclaude/cli/review/decide/eval/runner_supervisor.py:318:    def drop(self, key: UnitKey) -> None:
src/superclaude/cli/review/decide/eval/calls.py:56:ROLES = ("v0", "seat", "chair", "judge", "reader")
src/superclaude/cli/review/decide/eval/calls.py:308:def blocking_calls(state: dict[str, Any]) -> list[dict[str, Any]]:
tests/review/decide/eval/test_runner.py:412:        ("seat-1", "seat-2", "chair"), "complete-valid"
tests/review/decide/eval/test_runner.py:414:    assert [r["role"] for r in calls.read_calls(base / "out/models.jsonl")] == ["chair"]
tests/review/decide/eval/test_runner.py:428:        "chair": "complete-invalid",
tests/review/decide/eval/test_runner.py:457:        assert calls.blocking_calls(env.state()) == []
tests/review/decide/eval/test_runner.py:471:        assert latest(env, "panel-small2", "c01")["chair"] == "complete-invalid"
tests/review/decide/eval/test_runner.py:472:        assert calls.blocking_calls(env.state()) == []
tests/review/decide/eval/test_runner.py:484:    assert latest(env, "panel-small2", "c01")["chair"] == "complete-invalid"
tests/review/decide/eval/test_runner.py:578:    assert calls.blocking_calls(env.state())
tests/review/decide/eval/test_runner.py:591:        e for e in calls.blocking_calls(env.state()) if e["case_id"] == crashed.case
tests/review/decide/eval/test_runner.py:612:        sup.plan([unit.key])
tests/review/decide/eval/test_runner.py:673:        calls.blocking_calls(env.state()) == []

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
