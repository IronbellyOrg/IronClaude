6a72d64d7a7d78110ac8ea1814a696a8704244da
Review one task for spec compliance.

Task brief: ## Task 11: Implement freeze, verify and frozen-copy execution

Depends on: Task 4, Task 7, Task 8, Task 9, Task 10

Write `src/superclaude/cli/review/decide/eval/freeze.py` and `tests/review/decide/eval/test_freeze.py`. `freeze --study <dir>` resolves every arm through `superclaude review panel resolve` (via `_proc.py`; template and `resolve_args` from `arms.json`, `--env gateway`, `--run-id <study_id>`) into `resolved/<arm_id>.json`, copies the scorer modules, prompts and the proxy copy into the private `frozen/` folder, and writes `freeze.json` (schema `decide-eval-freeze/2`: `study_id`, `frozen_at`, `items[]` of `{path_or_opaque_id, group, digest, digest_kind}`, `group_hashes {cases, scorers}`, `arm_hashes {}`, `environment {}`, `root`). Groups (FR-A-080): `cases` (public files, excerpt files, key files, prebuilt requests, case order, E and the exclusion counts, and `leak-audit.json`; `freeze` refuses with `E-NO-LEAK-AUDIT` when that file is missing); `scorers` (judge prompt builder and parser, `judge.py`, `stats.py`, `score.py`, `calls.py`, `cases.load_public`, the judge prompt, rubric, every calibration probe and label, judge ids and launch settings as data, and `analysis-plan.md` with the bootstrap seed and thresholds, including `wide_margin_bad_ratio` and `wide_margin_consistency` (OWNER-2)); one hash per arm (frozen v0 prompt bytes, the chair paragraph, resolved model ids, effort, route, template and resolution, repeats). Private files enter as HMAC-SHA256 values keyed by a random 32-byte study key in the private root, committed files as sha256, JSON through the canonical sorted compact form (reuse `sha256_json`, `panel.py` line 579). The environment record lists `uv.lock`, Claude Code version (read through `_proc.py` with `claude --version`, M15), `superclaude` version, git HEAD, the installed primitive copies a call loads, the proxy copy, `proxy_slots` and the launcher modules; it is reported and never gates comparability (FR-A-086). `verify` recomputes every item and exits 0 on a match, exits 1 with `E-FREEZE-MISMATCH` and the differing paths or opaque ids otherwise; with `--require-committed` it also checks that the commit time of the committed hash-only manifest is earlier than the earliest `started_at` of any scored call (calls under `preflight/` and the pilot study are not scored calls; when no scored call exists yet the check passes if the manifest is committed, M16), and without that flag it does not check commit time (FR-A-082, FR-A-083). `freeze` refuses to start when the package copy of `refs/v0-prompt.md` and the project `.claude/` copy of `refs/v0-prompt.md` (made by `make sync-dev` under the skill folder `sc-decide-protocol`) differ (RV-9; the `~/.claude/` copy is recorded in the environment record). Frozen-copy execution: an entry script in `frozen/` inserts the `frozen/` folder first on `sys.path` and runs the scorers; it is run with `uv run --no-project python`.

Acceptance criteria:
- Tests show a changed case file, scorer file or arm field changing the right group hash, a changed `wide_margin_bad_ratio` or a changed `wide_margin_consistency` in `analysis-plan.md` each changing the scorers group hash (OWNER-2), a changed environment fact being reported without failing `verify`, `E-FREEZE-MISMATCH` naming the differing item, `E-NO-LEAK-AUDIT`, the refusal on a v0 prompt difference, `verify` passing without `--require-committed` on an uncommitted manifest and `--require-committed` failing when the manifest is not committed or is committed after a scored call and passing when it is committed and no scored call exists yet (M16), and the committed `freeze.json` holding only HMAC values, counts and opaque ids `c01` to `c30` (no case text).
- A frozen-copy test edits the repository copy of a scorer after `freeze`, runs the entry script from `frozen/`, and shows the results are unchanged and that each loaded module's `__file__` lies under `frozen/`.
- `uv run pytest tests/review/decide/eval/test_freeze.py -v` passes; `freeze.py` imports no LIVE module and no `subprocess`.

AC ids (in the order of the Acceptance criteria list): T11.AC1, T11.AC2, T11.AC3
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
Start sha: 6a72d64d7a7d78110ac8ea1814a696a8704244da
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index d85b2a3e3..fbe4b98db 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -65,6 +65,10 @@ KEY_OPENERS: tuple[str, ...] = (
     f"{_PKG}.leak.guard_staged",
     f"{_PKG}.score.load_inputs",
     f"{_PKG}.score.score_study",
+    f"{_PKG}.freeze.freeze_study",
+    f"{_PKG}.freeze.verify_study",
+    f"{_PKG}.freeze.collect_case_items",
+    f"{_PKG}.freeze._hmac_file",
 )
 
 DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
diff --git a/src/superclaude/cli/review/decide/eval/freeze.py b/src/superclaude/cli/review/decide/eval/freeze.py
index 17d74bc2d..56d46177f 100644
--- a/src/superclaude/cli/review/decide/eval/freeze.py
+++ b/src/superclaude/cli/review/decide/eval/freeze.py
@@ -1,22 +1,1086 @@
-"""Hash freeze of cases, arms and scorers (CORE layer).
+"""Hash freeze of cases, arms and scorers, `freeze` and `verify` (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-080 to FR-A-086, FR-A-089, RV-1, RV-9, M15, M16, OWNER-2.
+
+Two folders are involved. The STUDY folder (`--study`) is the committed one,
+`.dev/decide-eval/studies/<study_id>/`: it holds `study.json`, `arms.json` and
+`analysis-plan.md` and receives `resolved/` and `freeze.json`. The PRIVATE root
+(`--private`, default `<data root>/<study_id>`) holds the cases, keys, excerpts,
+requests, `leak-audit.json`, the study key `study.key` and the `frozen/` copies.
+With no `--private` the API uses the study folder itself (one-folder layout).
+
+`freeze.json` (schema `decide-eval-freeze/2`) is hash-only by construction: private
+files enter as HMAC-SHA256 values keyed by the random 32-byte `study.key` (never written
+into it), committed files as sha256, JSON through the canonical sorted compact form
+(`panel.sha256_json`). Items carry opaque ids only (`c01` to `c30`, `x01`, `p01`).
+`root` is the canonical hash of every other field; it is the `freeze_root` that every
+output file records and that the CLI passes to `score.score_study` as
+`manifest_freeze_root`.
+
+Groups: `cases`, `scorers`, and one `arm:<arm_id>` group per arm (its hash is
+`arm_hashes[<arm_id>]`). The scorers group hashes the FROZEN copies, the files that
+actually run, so a later edit of the package cannot change a running study. The
+environment record is reported by `verify` and never gates it (FR-A-086).
+
+Frozen-copy execution: `frozen/frozen_entry.py` (generated from `ENTRY_SOURCE`, no data
+file) puts `frozen/` first on `sys.path`; the closure of the scorer modules is copied to
+`frozen/superclaude/cli/review/decide/...` under the same package names, with empty
+`__init__.py` stubs for the packages, so `import superclaude...` there never reaches the
+installed package. Run it with `uv run --no-project python frozen/frozen_entry.py`.
+
+Git and `panel resolve` and `claude --version` are reached only through `_proc`.
 """
 
 from __future__ import annotations
 
+import argparse
+import ast
+import hashlib
+import hmac
+import json
+import os
+import re
+import shutil
+import sys
+from collections import Counter
+from datetime import datetime, timezone
+from pathlib import Path
+from typing import Any, NoReturn
+
+from superclaude.cli.review.decide.eval import _proc, cases, leak
+from superclaude.cli.review.panel import sha256_json
+
+SCHEMA = "decide-eval-freeze/2"
+MANIFEST = "freeze.json"
+KEY_FILE = "study.key"
+FROZEN = "frozen"
+ENTRY_FILE = "frozen_entry.py"
+LEAK_AUDIT = "leak-audit.json"
+ARM_KINDS = ("v0", "v0-panel", "decide")
+PACKAGE_ROOT = Path(__file__).resolve().parents[4]  # the `superclaude` folder
+_PKG_PREFIX = "superclaude.cli.review.decide"
+_EVAL = f"{_PKG_PREFIX}.eval"
+SCORER_ROOTS = tuple(
+    f"{_EVAL}.{m}" for m in ("score", "judge", "cases", "calls", "stats", "leak")
+)
+V0_REL = Path("skills") / "sc-decide-protocol" / "refs" / "v0-prompt.md"
+PROXY_REL = Path("skills") / "ccsession-tag" / "local-gateway-alias-proxy.py"
+CHAIR_NAME = "chair-prompt.md"
+LAUNCHERS = (
+    ("runner.py", Path("cli/review/decide/eval/runner.py")),
+    ("evidence.py", Path("cli/review/decide/eval/evidence.py")),
+    ("process.py", Path("cli/pipeline/process.py")),
+)
+_ARM_ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,40}")
+_HEX64_RE = re.compile(r"[0-9a-f]{64}")
+_RULE_RE = re.compile(r"[A-Za-z0-9_-]{1,24}")
+_STUDY_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
+# An environment string is a digest, a git commit or a version such as `2.1.351 (Claude Code)`.
+_ENV_STR_RE = re.compile(
+    r"[0-9a-f]{40}|[0-9a-f]{64}|unparsed-[0-9a-f]{16}"
+    r"|[0-9][\w.+-]{0,30}(?: \([\w .-]{1,30}\))?"
+)
+# A private file may be named in the manifest only by one of these opaque shapes.
+_OPAQUE_RE = re.compile(
+    r"(?:(?:cases|keys|requests)/c[0-9]{2}\.[a-z]+(?:\.[a-z]+)?"
+    r"|excerpts/c[0-9]{2}/x[0-9]{2}\.txt|probes/p[0-9]{2}\.json"
+    r"|leak-audit\.json|case_order)"
+)
+_PUBLIC_ID_RE = re.compile(r"[A-Za-z0-9_./#:@+-]{1,200}")
+_GROUP_RE = re.compile(r"cases|scorers|arm:[a-z0-9][a-z0-9-]{0,40}")
+_KINDS = ("hmac-sha256", "hmac-sha256-json", "sha256", "sha256-json")
+_SCORED_GLOB = "runs/**/eval/timing.json"
+
+# The generated entry script of the frozen copy.
+ENTRY_SOURCE = '''"""Frozen-copy entry of one decide-eval study (generated by `eval freeze`; do not edit).
+
+    uv run --no-project python frozen_entry.py modules
+    uv run --no-project python frozen_entry.py score --study DIR --freeze-root ROOT
+        [--calibration-passed] [--isolation-ok] [--public-dir DIR] [--now TIME]
+
+It puts its own folder first on sys.path, so every `superclaude.*` module it loads
+comes from the frozen copy beside it. Output is one JSON object on stdout.
+"""
+
+import argparse
+import json
+import os
 import sys
 
-import click
+sys.dont_write_bytecode = True
+HERE = os.path.dirname(os.path.abspath(__file__))
+sys.path.insert(0, HERE)
+
+from superclaude.cli.review.decide.eval import score  # noqa: E402
+
+
+def loaded_modules():
+    return sorted(
+        {
+            mod.__file__
+            for name, mod in list(sys.modules.items())
+            if (name == "superclaude" or name.startswith("superclaude."))
+            and getattr(mod, "__file__", None)
+        }
+    )
+
+
+def main(argv):
+    parser = argparse.ArgumentParser(prog="frozen_entry.py", allow_abbrev=False)
+    sub = parser.add_subparsers(dest="command", required=True)
+    sub.add_parser("modules")
+    one = sub.add_parser("score")
+    one.add_argument("--study", required=True)
+    one.add_argument("--freeze-root", required=True)
+    one.add_argument("--calibration-passed", action="store_true")
+    one.add_argument("--isolation-ok", action="store_true")
+    one.add_argument("--public-dir")
+    one.add_argument("--now")
+    ns = parser.parse_args(argv)
+    out = {"frozen_dir": HERE}
+    if ns.command == "score":
+        out["scores"] = score.score_study(
+            ns.study,
+            ns.freeze_root,
+            calibration_passed=ns.calibration_passed,
+            isolation_ok=ns.isolation_ok,
+            public_dir=ns.public_dir,
+            now=ns.now,
+        )
+    out["modules"] = loaded_modules()
+    print(json.dumps(out, sort_keys=True))
+
+
+if __name__ == "__main__":
+    main(sys.argv[1:])
+'''
+
+
+class FreezeError(Exception):
+    """A refused freeze or verify; `code` is the label printed on exit 1.
+
+    `line` is the ready-made, content-free `verify` problem line for the one item the error is
+    about, when the item's own name must not be printed (a private file with a non-opaque name).
+    """
+
+    def __init__(self, message: str, code: str = "E-FREEZE", *, line: str | None = None) -> None:
+        super().__init__(message)
+        self.code = code
+        self.line = line
+
+
+def _die(exc: FreezeError) -> NoReturn:
+    print(f"{exc.code}: {exc}", file=sys.stderr)
+    sys.exit(1)
+
+
+# `verify` turns a FreezeError about one item into an E-FREEZE-MISMATCH line; these two are not
+# about an item and stay as they are.
+_VERIFY_KEEP = ("E-STUDY-KEY", "E-PRIVATE-ROOT")
+# What `verify` could not rebuild: ((group, item id), problem line).
+Lost = list[tuple[tuple[str, str], str]]
+
+
+def _lose(lost: Lost | None, group: str, item_id: str, exc: FreezeError) -> None:
+    """Strict (`lost` is None, the `freeze` path): the error escapes with its own code.
+    Lenient (`verify`): the item is recorded as one problem line, never its content."""
+    if lost is None or exc.code in _VERIFY_KEEP:
+        raise exc
+    cause = exc.__cause__
+    if cause is None or isinstance(cause, FileNotFoundError):
+        state = "missing"
+    elif isinstance(cause, (ValueError, cases.CaseError)):
+        state = "changed"  # present but not valid JSON
+    else:
+        state = "unreadable"
+    lost.append(((group, item_id), exc.line or f"{state} {item_id} [{group}]"))
+
+
+def _build(
+    lost: Lost | None, group: str, item_id: str, make: Any, *args: Any
+) -> list[dict[str, str]]:
+    """`[make(*args)]`, or `[]` when `verify` could not build the item (recorded in `lost`)."""
+    try:
+        return [make(*args)]
+    except FreezeError as exc:
+        _lose(lost, group, item_id, exc)
+        return []
+
+
+# ---------------------------------------------------------------- hashing
+
+
+def canon(obj: Any) -> bytes:
+    """The canonical sorted compact JSON bytes `panel.sha256_json` hashes."""
+    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
+
+
+def _item(item_id: str, group: str, digest: str, kind: str) -> dict[str, str]:
+    return {
+        "path_or_opaque_id": item_id,
+        "group": group,
+        "digest": digest,
+        "digest_kind": kind,
+    }
+
+
+def _read_json(path: Path, what: str) -> Any:
+    try:
+        return cases.loads_strict(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError, cases.CaseError) as exc:
+        raise FreezeError(f"{what} is missing or not valid JSON", "E-FREEZE-INPUT") from exc
+
+
+def _plain_file(path: Path, item_id: str, group: str) -> dict[str, str]:
+    """A committed file: sha256 of its bytes."""
+    try:
+        data = path.read_bytes()
+    except OSError as exc:
+        raise FreezeError(f"cannot read {item_id}", "E-FREEZE-INPUT") from exc
+    return _item(item_id, group, hashlib.sha256(data).hexdigest(), "sha256")
+
+
+def _value_item(item_id: str, group: str, value: Any) -> dict[str, str]:
+    """A committed JSON value: sha256 of its canonical form."""
+    return _item(item_id, group, sha256_json(value), "sha256-json")
+
+
+def _json_item(path: Path, item_id: str, group: str) -> dict[str, str]:
+    """A committed JSON file: sha256 of its canonical form."""
+    return _value_item(item_id, group, _read_json(path, item_id))
+
+
+def _hmac_file(
+    key: bytes, path: Path, item_id: str, group: str
+) -> dict[str, str]:
+    """A private file: HMAC-SHA256 under the study key (JSON through the canonical form).
+
+    Key opener: it reads whatever file it is given, including files under `keys/`.
+    """
+    if not _OPAQUE_RE.fullmatch(item_id):
+        tag = hashlib.sha256(item_id.encode("utf-8")).hexdigest()[:8]
+        raise FreezeError(
+            f"a private file name is not an opaque id (name sha256 {tag}...)",
+            "E-FREEZE-INPUT",
+            line=f"unlisted file with name sha256 {tag}... [{group}]",
+        )
+    try:
+        data = path.read_bytes()
+    except OSError as exc:
+        raise FreezeError(f"cannot read {item_id}", "E-FREEZE-INPUT") from exc
+    kind = "hmac-sha256"
+    if path.suffix == ".json":
+        try:
+            data = canon(cases.loads_strict(data.decode("utf-8")))
+        except (ValueError, cases.CaseError) as exc:
+            raise FreezeError(f"{item_id} is not valid JSON", "E-FREEZE-INPUT") from exc
+        kind = "hmac-sha256-json"
+    return _item(item_id, group, hmac.new(key, data, hashlib.sha256).hexdigest(), kind)
+
+
+def _load_key(private: Path, *, create: bool) -> bytes:
+    """The study key: 32 random bytes in `<private>/study.key`, created with mode 0600."""
+    path = private / KEY_FILE
+    if path.exists():
+        data = path.read_bytes()
+        if len(data) != 32:
+            raise FreezeError(f"{KEY_FILE} is not 32 bytes", "E-STUDY-KEY")
+        return data
+    if not create:
+        raise FreezeError(f"{KEY_FILE} is missing in the private root", "E-STUDY-KEY")
+    private.mkdir(parents=True, exist_ok=True)
+    data = os.urandom(32)
+    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
+    with os.fdopen(fd, "wb") as handle:
+        handle.write(data)
+    return data
+
+
+def group_hash(items: list[dict[str, str]]) -> str:
+    rows = sorted(
+        [i["path_or_opaque_id"], i["digest"], i["digest_kind"]] for i in items
+    )
+    return sha256_json(rows)
+
+
+def root_of(manifest: dict[str, Any]) -> str:
+    """`root`: the canonical hash of every field except `root` itself (FR-A-081)."""
+    return sha256_json({k: v for k, v in manifest.items() if k != "root"})
+
+
+# ---------------------------------------------------------------- study files
+
+
+def _study_cfg(study: Path) -> dict[str, Any]:
+    cfg = _read_json(study / "study.json", "study.json")
+    sid = cfg.get("study_id") if isinstance(cfg, dict) else None
+    if not (isinstance(sid, str) and _STUDY_ID_RE.fullmatch(sid)):
+        raise FreezeError("study.json needs a study_id", "E-FREEZE-INPUT")
+    return cfg
+
+
+def load_arms(study: Path) -> list[dict[str, Any]]:
+    obj = _read_json(study / "arms.json", "arms.json")
+    rows = obj.get("arms") if isinstance(obj, dict) else obj
+    if not (isinstance(rows, list) and rows):
+        raise FreezeError("arms.json holds no arms", "E-FREEZE-INPUT")
+    seen: set[str] = set()
+    for arm in rows:
+        aid = arm.get("arm_id") if isinstance(arm, dict) else None
+        if not (isinstance(aid, str) and _ARM_ID_RE.fullmatch(aid)) or aid in seen:
+            raise FreezeError("arms.json: a missing, bad or duplicate arm_id", "E-FREEZE-INPUT")
+        seen.add(aid)
+        if arm.get("kind") not in ARM_KINDS:
+            raise FreezeError(f"arm {aid}: kind must be one of {', '.join(ARM_KINDS)}", "E-FREEZE-INPUT")
+        tpl = arm.get("panel_template")
+        if not (isinstance(tpl, str) and tpl) and arm["kind"] != "decide":
+            raise FreezeError(f"arm {aid}: panel_template is required", "E-FREEZE-INPUT")
+    return rows
+
+
+def _case_root(private: Path, cfg: dict[str, Any]) -> Path:
+    """The folder holding `cases/`, `keys/`, ...: the private root, or `<data root>/<case_dir>`
+    when study.json names a case folder (the pilot's `dev`)."""
+    name = cfg.get("case_dir")
+    if name is None:
+        return private
+    if not (isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_-]+", name)):
+        raise FreezeError("study.json: case_dir must be a plain folder name", "E-FREEZE-INPUT")
+    return private.parent / name
+
+
+def _template_file(pkg: Path, study: Path, ref: str) -> Path:
+    if ref.startswith("@"):
+        return pkg / "cli" / "review" / "data" / f"review-panel.{ref[1:]}.json"
+    path = Path(ref)
+    for cand in (path, study / ref, pkg / "cli" / "review" / "data" / ref):
+        if cand.is_file():
+            return cand.resolve()
+    raise FreezeError(f"panel template not found: {ref}", "E-FREEZE-INPUT")
+
+
+# ---------------------------------------------------------------- external facts
+
+
+def _out(argv: list[str], cwd: Path | None = None) -> str | None:
+    """Stdout of an allowed read-only command, or None when it cannot run or fails."""
+    try:
+        done = _proc.run_readonly(argv, cwd=str(cwd) if cwd else None)
+    except _proc.ProcRefused:
+        raise
+    except Exception:  # missing tool, timeout: the fact is then unknown, never fatal
+        return None
+    text = (done.stdout or "").strip()
+    return text if done.returncode == 0 and text else None
+
+
+def _resolve_arm(arm: dict[str, Any], template: Path, study_id: str) -> dict[str, Any]:
+    args = arm.get("resolve_args") or {}
+    argv = [
+        "superclaude", "review", "panel", "resolve",
+        "--template", str(template) if not str(arm["panel_template"]).startswith("@") else arm["panel_template"],
+        "--env", str(args.get("env") or "gateway"),
+        "--run-id", study_id,
+    ]  # fmt: skip
+    if args.get("strict_distinct"):
+        argv.append("--strict-distinct")
+    for cls in args.get("hard_exclude_class") or []:
+        argv += ["--hard-exclude-class", str(cls)]
+    done = _proc.run_readonly(argv)
+    if done.returncode != 0:
+        first = (done.stderr or "").strip().splitlines()[:1]
+        raise FreezeError(
+            f"panel resolve failed for arm {arm['arm_id']}: {first[0] if first else 'exit ' + str(done.returncode)}",
+            "E-RESOLVE",
+        )
+    try:
+        resolved = json.loads(done.stdout)
+    except ValueError as exc:
+        raise FreezeError(f"panel resolve gave no JSON for arm {arm['arm_id']}", "E-RESOLVE") from exc
+    reviewers = resolved.get("reviewers") if isinstance(resolved, dict) else None
+    if not (isinstance(reviewers, list) and reviewers):
+        raise FreezeError(f"panel resolve gave no reviewers for arm {arm['arm_id']}", "E-RESOLVE")
+    return resolved
+
+
+def _fact(text: str | None) -> str | None:
+    """A version or commit string as it is; any other output as `unparsed-<sha256 prefix>`,
+    so the committed manifest never carries free text."""
+    if text is None or (
+        _ENV_STR_RE.fullmatch(text) and not text.startswith("unparsed-")
+    ):
+        return text
+    return "unparsed-" + hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
+
+
+def _count(value: Any) -> int | None:
+    return value if isinstance(value, int) and not isinstance(value, bool) else None
+
+
+def _file_sha(path: Path) -> str | None:
+    try:
+        return hashlib.sha256(path.read_bytes()).hexdigest()
+    except OSError:
+        return None
+
+
+def environment_record(
+    private: Path, cfg: dict[str, Any], pkg: Path, repo: Path, home: Path
+) -> dict[str, Any]:
+    """The environment record (FR-A-086): reported by `verify`, never a gate."""
+    version = None
+    try:
+        text = (pkg / "__init__.py").read_text(encoding="utf-8")
+        found = re.search(r'(?m)^__version__\s*=\s*"([^"]+)"', text)
+        version = found[1] if found else None
+    except OSError:
+        pass
+    home_root = home / ".claude"
+    return {
+        "uv_lock": _file_sha(repo / "uv.lock"),
+        "claude_code_version": _fact(_out(["claude", "--version"])),
+        "superclaude_version": _fact(version),
+        "git_head": _fact(_out(["git", "rev-parse", "HEAD"], cwd=repo)),
+        "primitives": {
+            "v0_prompt_package": _file_sha(pkg / V0_REL),
+            "v0_prompt_project": _file_sha(repo / ".claude" / V0_REL),
+            "v0_prompt_home": _file_sha(home_root / V0_REL),
+            "skill_home": _file_sha(
+                home_root / "skills" / "sc-decide-protocol" / "SKILL.md"
+            ),
+            "command_home": _file_sha(home_root / "commands" / "sc" / "decide.md"),
+        },
+        "proxy_copy": _file_sha(private / FROZEN / "proxy" / PROXY_REL.name),
+        "proxy_slots": _count(cfg.get("proxy_slots", 3)),
+        "launchers": {name: _file_sha(pkg / rel) for name, rel in LAUNCHERS},
+    }
+
+
+def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
+    if isinstance(obj, dict):
+        out: dict[str, Any] = {}
+        for k, v in obj.items():
+            out.update(_flatten(v, f"{prefix}{k}."))
+        return out
+    return {prefix.rstrip("."): obj}
+
+
+def environment_changes(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
+    a, b = _flatten(old), _flatten(new)
+    return [
+        f"{k}: {a.get(k)} -> {b.get(k)}" for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)
+    ]
+
+
+# ---------------------------------------------------------------- frozen copy
+
+
+def scorer_closure(pkg: Path, roots: tuple[str, ...] = SCORER_ROOTS) -> dict[str, Path]:
+    """Every module of the decide package the scorers import, by dotted name (FR-A-089).
+
+    A scorer that imports anything else from `superclaude` cannot be frozen and is refused.
+    """
+    found: dict[str, Path] = {}
+    todo = list(roots)
+    while todo:
+        name = todo.pop()
+        if name in found:
+            continue
+        path = pkg.joinpath(*name.split(".")[1:]).with_suffix(".py")
+        if not path.is_file():
+            raise FreezeError(f"scorer module {name} not found", "E-FREEZE-INPUT")
+        found[name] = path
+        package = name.rpartition(".")[0]
+        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
+            if isinstance(node, ast.Import):
+                names = [a.name for a in node.names]
+            elif isinstance(node, ast.ImportFrom):
+                base = node.module or ""
+                if node.level:
+                    parts = package.split(".")
+                    parent = ".".join(parts[: len(parts) - node.level + 1])
+                    base = f"{parent}.{base}" if base else parent
+                names = [base, *(f"{base}.{a.name}" for a in node.names)]
+            else:
+                continue
+            for dotted in names:
+                if dotted.startswith(_PKG_PREFIX + "."):
+                    cand = pkg.joinpath(*dotted.split(".")[1:]).with_suffix(".py")
+                    if cand.is_file():
+                        todo.append(dotted)
+                elif (dotted == "superclaude" or dotted.startswith("superclaude.")) and not _PKG_PREFIX.startswith(dotted):
+                    raise FreezeError(f"{name} imports {dotted}, which a frozen copy cannot hold", "E-FREEZE-INPUT")
+    return found
+
+
+def _copy(src: Path, dest: Path) -> None:
+    dest.parent.mkdir(parents=True, exist_ok=True)
+    dest.write_bytes(src.read_bytes())
+
+
+def write_frozen(private: Path, pkg: Path, templates: dict[str, Path]) -> None:
+    """Copy the scorer closure, the prompts, the v0 prompt, the templates, the proxy and the
+    entry script into `<private>/frozen/`, and the empty package stubs."""
+    frozen = private / FROZEN
+    root = frozen / "superclaude"
+    for path in scorer_closure(pkg).values():
+        _copy(path, frozen / "superclaude" / path.relative_to(pkg))
+    data = pkg / "cli/review/decide/eval/data"
+    for src in sorted(data.glob("*.md")):
+        _copy(src, root / "cli/review/decide/eval/data" / src.name)
+    for sub in ("", "cli", "cli/review", "cli/review/decide", "cli/review/decide/eval"):
+        stub = root / sub / "__init__.py"
+        stub.parent.mkdir(parents=True, exist_ok=True)
+        stub.write_text('"""Frozen copy stub."""\n', encoding="utf-8")
+    _copy(pkg / V0_REL, frozen / "v0-prompt.md")
+    _copy(pkg / PROXY_REL, frozen / "proxy" / PROXY_REL.name)
+    for aid, path in templates.items():
+        _copy(path, frozen / "templates" / f"{aid}.json")
+    (frozen / ENTRY_FILE).write_text(ENTRY_SOURCE, encoding="utf-8")
+
+
+def _check_v0_copies(pkg: Path, repo: Path) -> None:
+    """RV-9: the package copy and the project `.claude/` copy of the v0 prompt must be equal."""
+    one, two = pkg / V0_REL, repo / ".claude" / V0_REL
+    try:
+        same = one.read_bytes() == two.read_bytes()
+    except OSError as exc:
+        raise FreezeError(
+            f"cannot compare the v0 prompt copies ({exc.filename}); run make sync-dev",
+            "E-V0-PROMPT",
+        ) from exc
+    if not same:
+        raise FreezeError(
+            f"refresh the project copy: {one} and {two} differ; run make sync-dev",
+            "E-V0-PROMPT",
+        )
+
+
+# ---------------------------------------------------------------- items
+
+
+def collect_case_items(
+    key: bytes,
+    case_root: Path,
+    private: Path,
+    cfg: dict[str, Any],
+    lost: Lost | None = None,
+) -> tuple[list[dict[str, str]], dict[str, Any]]:
+    """The `cases` group and its counts. Key opener: it reads `keys/` to hash it.
+
+    Public files, excerpt files, key files, prebuilt requests, the case order, `E` and the
+    exclusion counts, and `leak-audit.json` (`E-NO-LEAK-AUDIT` when it is missing). With a
+    `lost` list (the `verify` path) an item that cannot be built goes into it instead.
+    """
+    g = "cases"
+    audit = private / LEAK_AUDIT
+    has_audit = audit.is_file()
+    if not has_audit:
+        _lose(
+            lost, g, LEAK_AUDIT,
+            FreezeError(
+                f"{LEAK_AUDIT} is missing in the private root; run eval case-audit",
+                "E-NO-LEAK-AUDIT",
+            ),
+        )  # fmt: skip
+    publics = sorted((case_root / "cases").glob("*.public.json"))
+    ids = [p.name[: -len(".public.json")] for p in publics]
+    if not ids:
+        _lose(lost, g, "cases/*.public.json", FreezeError("the study has no case files", "E-NO-CASES"))
+    items: list[dict[str, str]] = []
+    for sub, pattern in (
+        ("cases", "*.public.json"),
+        ("requests", "*.json"),
+        ("excerpts", "**/*"),
+        ("keys", "**/*"),
+    ):
+        for path in sorted((case_root / sub).glob(pattern)):
+            if path.is_file():
+                rel = path.relative_to(case_root).as_posix()
+                items += _build(lost, g, rel, _hmac_file, key, path, rel, g)
+    if has_audit:
+        items += _build(lost, g, LEAK_AUDIT, _hmac_file, key, audit, LEAK_AUDIT, g)
+    order = cfg.get("case_order")
+    order = [str(c) for c in order] if isinstance(order, list) else ids
+    items.append(
+        _item(
+            "case_order", g, hmac.new(key, canon(order), hashlib.sha256).hexdigest(), "hmac-sha256-json"
+        )
+    )
+    try:
+        counts = _counts(private, cfg, len(ids))
+    except FreezeError as exc:
+        _lose(lost, g, "counts", exc)
+        return items, {}
+    items.append(_value_item("counts", g, counts))
+    return items, counts
+
+
+def _counts(private: Path, cfg: dict[str, Any], n: int) -> dict[str, Any]:
+    e = cfg.get("E")
+    sel = private / "selection.json"
+    if not isinstance(e, int) and sel.is_file():
+        e = _read_json(sel, "selection.json").get("eligible")
+    if not isinstance(e, int) or isinstance(e, bool):
+        if not cfg.get("pilot"):
+            raise FreezeError("E is unknown: put an integer E in study.json", "E-FREEZE-INPUT")
+        e = None
+    rules: Counter[str] = Counter()
+    excluded = private / "excluded.jsonl"
+    if excluded.is_file():
+        for line in excluded.read_text(encoding="utf-8").splitlines():
+            if line.strip():
+                try:
+                    rule = json.loads(line).get("rule")
+                    if not (isinstance(rule, str) and _RULE_RE.fullmatch(rule)):
+                        raise ValueError("no usable rule id")
+                except (ValueError, AttributeError) as exc:
+                    raise FreezeError("excluded.jsonl: a row has no usable rule id", "E-FREEZE-INPUT") from exc
+                rules[rule] += 1
+    return {"E": e, "n": n, "exclusions": dict(sorted(rules.items()))}
+
+
+def collect_scorer_items(
+    key: bytes,
+    study: Path,
+    private: Path,
+    probes: Path,
+    cfg: dict[str, Any],
+    lost: Lost | None = None,
+) -> list[dict[str, str]]:
+    """The `scorers` group: the frozen modules, prompts and entry script, every calibration
+    probe, the judge ids and settings, and `analysis-plan.md` (bootstrap seed and every
+    threshold, `wide_margin_bad_ratio` and `wide_margin_consistency` included). With a
+    `lost` list (the `verify` path) an item that cannot be built goes into it instead."""
+    g = "scorers"
+    frozen = private / FROZEN
+    items: list[dict[str, str]] = []
+    for path in sorted((frozen / "superclaude").rglob("*")):
+        if path.suffix in (".py", ".md") and "__pycache__" not in path.parts:
+            if path.name == CHAIR_NAME:
+                continue  # hashed with each panel arm instead
+            rel = path.relative_to(private).as_posix()
+            items += _build(lost, g, rel, _plain_file, path, rel, g)
+    entry = f"{FROZEN}/{ENTRY_FILE}"
+    items += _build(lost, g, entry, _plain_file, frozen / ENTRY_FILE, entry, g)
+    if probes.is_dir():
+        for path in sorted(probes.glob("*.json")):
+            pid = f"probes/{path.name}"
+            items += _build(lost, g, pid, _hmac_file, key, path, pid, g)
+    elif not cfg.get("pilot"):
+        _lose(lost, g, "probes/", FreezeError("no calibration probes folder", "E-NO-PROBES"))
+    plan = study / "analysis-plan.md"
+    if plan.is_file():
+        items += _build(lost, g, "study/analysis-plan.md", _plain_file, plan, "study/analysis-plan.md", g)
+    else:
+        _lose(lost, g, "study/analysis-plan.md", FreezeError("analysis-plan.md is missing", "E-NO-PLAN"))
+    judges = cfg.get("judges")
+    if judges is None and not cfg.get("pilot"):
+        _lose(
+            lost, g, "study.json#judges",
+            FreezeError("study.json holds no judges (ids and launch settings)", "E-FREEZE-INPUT"),
+        )  # fmt: skip
+    else:
+        items.append(_value_item("study.json#judges", g, judges))
+    return items
+
+
+def collect_arm_items(
+    study: Path,
+    private: Path,
+    cfg: dict[str, Any],
+    arms: list[dict[str, Any]],
+    lost: Lost | None = None,
+) -> list[dict[str, str]]:
+    """One group per arm: the arm entry, its resolution and template, the frozen v0 prompt,
+    the chair paragraph (panel arms) and `repeats`. With a `lost` list (the `verify` path) an
+    item that cannot be built goes into it instead."""
+    frozen = private / FROZEN
+    items: list[dict[str, str]] = []
+    for arm in arms:
+        aid, g = arm["arm_id"], f"arm:{arm['arm_id']}"
+        items.append(_value_item(f"arms.json#{aid}", g, arm))
+        items.append(_value_item("study.json#repeats", g, cfg.get("repeats", 3)))
+        if arm.get("panel_template"):
+            rid, tid = f"resolved/{aid}.json", f"{FROZEN}/templates/{aid}.json"
+            items += _build(lost, g, rid, _json_item, study / "resolved" / f"{aid}.json", rid, g)
+            items += _build(lost, g, tid, _plain_file, frozen / "templates" / f"{aid}.json", tid, g)
+        if arm["kind"] in ("v0", "v0-panel"):
+            vid = f"{FROZEN}/v0-prompt.md"
+            items += _build(lost, g, vid, _plain_file, frozen / "v0-prompt.md", vid, g)
+        if arm["kind"] == "v0-panel":
+            chair = frozen / "superclaude/cli/review/decide/eval/data" / CHAIR_NAME
+            cid = chair.relative_to(private).as_posix()
+            items += _build(lost, g, cid, _plain_file, chair, cid, g)
+    return items
+
+
+def collect_items(
+    key: bytes,
+    study: Path,
+    private: Path,
+    probes: Path,
+    cfg: dict[str, Any],
+    arms: list[dict[str, Any]],
+    lost: Lost | None = None,
+) -> tuple[list[dict[str, str]], dict[str, Any]]:
+    """Every item and the counts. `freeze` calls it without `lost`: the first refusal escapes
+    with its own code. `verify` passes a list and gets each item it cannot build in it."""
+    case_items, counts = collect_case_items(key, _case_root(private, cfg), private, cfg, lost)
+    items = [
+        *case_items,
+        *collect_scorer_items(key, study, private, probes, cfg, lost),
+        *collect_arm_items(study, private, cfg, arms, lost),
+    ]
+    items.sort(key=lambda i: (i["group"], i["path_or_opaque_id"]))
+    return items, counts
+
+
+def _hashes(
+    items: list[dict[str, str]], arm_ids: list[str]
+) -> tuple[dict[str, str], dict[str, str]]:
+    """`group_hashes` and `arm_hashes` from a list of items."""
+    by: dict[str, list[dict[str, str]]] = {}
+    for item in items:
+        by.setdefault(item["group"], []).append(item)
+    groups = {g: group_hash(by.get(g, [])) for g in ("cases", "scorers")}
+    return groups, {a: group_hash(by.get(f"arm:{a}", [])) for a in arm_ids}
+
+
+# ---------------------------------------------------------------- the committed view
+
+
+def committed_view(manifest: dict[str, Any]) -> dict[str, Any]:
+    """The hash-only view of a manifest: a whitelist copy that holds only digests, counts,
+    opaque ids and short fact strings. Raises `E-COMMITTED-VIEW` on anything else."""
+
+    def bad(why: str) -> NoReturn:
+        raise FreezeError(f"manifest is not hash-only: {why}", "E-COMMITTED-VIEW")
+
+    try:
+        view = {
+            "schema": manifest["schema"],
+            "study_id": manifest["study_id"],
+            "frozen_at": manifest["frozen_at"],
+            "items": [
+                {k: i[k] for k in ("path_or_opaque_id", "group", "digest", "digest_kind")}
+                for i in manifest["items"]
+            ],
+            "group_hashes": dict(manifest["group_hashes"]),
+            "arm_hashes": dict(manifest["arm_hashes"]),
+            "counts": dict(manifest["counts"]),
+            "environment": manifest["environment"],
+            "root": manifest["root"],
+        }
+    except (KeyError, TypeError) as exc:
+        raise FreezeError("manifest lacks a required field", "E-COMMITTED-VIEW") from exc
+    if view["schema"] != SCHEMA or not _STUDY_ID_RE.fullmatch(str(view["study_id"])):
+        bad("schema or study_id")
+    for item in view["items"]:
+        private = item["digest_kind"].startswith("hmac")
+        ident = item["path_or_opaque_id"]
+        if item["digest_kind"] not in _KINDS or not _HEX64_RE.fullmatch(item["digest"]):
+            bad("a digest")
+        if not _GROUP_RE.fullmatch(item["group"]):
+            bad("a group name")
+        if not (_OPAQUE_RE if private else _PUBLIC_ID_RE).fullmatch(ident):
+            bad("an item id")
+    for name, digest in {**view["group_hashes"], **view["arm_hashes"], "root": view["root"]}.items():
+        if not (isinstance(name, str) and _PUBLIC_ID_RE.fullmatch(name) and _HEX64_RE.fullmatch(str(digest))):
+            bad("a group, arm or root hash")
+    counts = view["counts"]
+    if not (
+        set(counts) == {"E", "n", "exclusions"}
+        and all(isinstance(counts[k], int) or counts[k] is None for k in ("E", "n"))
+        and isinstance(counts["exclusions"], dict)
+        and all(
+            _RULE_RE.fullmatch(r) and isinstance(c, int) for r, c in counts["exclusions"].items()
+        )
+    ):
+        bad("counts")
+    for leaf in _flatten(view["environment"]).values():
+        if not (leaf is None or isinstance(leaf, (int, str))) or (
+            isinstance(leaf, str) and not _ENV_STR_RE.fullmatch(leaf)
+        ):
+            bad("an environment value")
+    return view
+
+
+def write_committed_manifest(
+    study_dir: str | os.PathLike[str], dest_dir: str | os.PathLike[str]
+) -> Path:
+    """Write the hash-only view of `<study_dir>/freeze.json` to `<dest_dir>/freeze.json`."""
+    manifest = _read_json(Path(study_dir) / MANIFEST, MANIFEST)
+    view = committed_view(manifest)
+    target = Path(dest_dir) / MANIFEST
+    cases.write_json(target, view)
+    return target
+
+
+# ---------------------------------------------------------------- freeze
+
+
+def _now(now: str | None) -> str:
+    return now or datetime.now(timezone.utc).strftime(cases.TIME_FORMAT)
+
+
+def freeze_study(
+    study_dir: str | os.PathLike[str],
+    private_dir: str | os.PathLike[str] | None = None,
+    *,
+    probes_dir: str | os.PathLike[str] | None = None,
+    package_root: str | os.PathLike[str] | None = None,
+    repo_root: str | os.PathLike[str] | None = None,
+    home: str | os.PathLike[str] | None = None,
+    now: str | None = None,
+) -> dict[str, Any]:
+    """Resolve every arm, copy the frozen files and write `freeze.json`; returns the manifest.
+
+    Refuses (`FreezeError`, exit 1 from the CLI): a v0 prompt copy difference (`E-V0-PROMPT`),
+    a missing `leak-audit.json` (`E-NO-LEAK-AUDIT`), a study already frozen
+    (`E-ALREADY-FROZEN`), and missing inputs. Key opener: it hashes key files.
+    """
+    study = Path(study_dir)
+    private = Path(private_dir) if private_dir else study
+    leak.assert_private_root(private)
+    pkg = Path(package_root) if package_root else PACKAGE_ROOT
+    repo = Path(repo_root) if repo_root else pkg.parents[1]
+    homedir = Path(home) if home else Path.home()
+    probes = Path(probes_dir) if probes_dir else private.parent / "probes"
+    if (study / MANIFEST).exists() or (private / FROZEN).exists():
+        raise FreezeError("the study is already frozen; a change needs a new study id", "E-ALREADY-FROZEN")
+    cfg = _study_cfg(study)
+    arms = load_arms(study)
+    leak.assert_private_root(_case_root(private, cfg))
+    _check_v0_copies(pkg, repo)
+    if not (private / LEAK_AUDIT).is_file():
+        raise FreezeError(f"{LEAK_AUDIT} is missing in the private root; run eval case-audit", "E-NO-LEAK-AUDIT")
+    templates = {
+        a["arm_id"]: _template_file(pkg, study, a["panel_template"]) for a in arms if a.get("panel_template")
+    }
+    resolutions = {
+        a["arm_id"]: _resolve_arm(a, templates[a["arm_id"]], cfg["study_id"]) for a in arms if a["arm_id"] in templates
+    }
+    key = _load_key(private, create=True)
+    written = [study / "resolved" / f"{aid}.json" for aid in resolutions]
+    try:
+        write_frozen(private, pkg, templates)
+        for path, resolved in zip(written, resolutions.values()):
+            cases.write_json(path, resolved)
+        items, counts = collect_items(key, study, private, probes, cfg, arms)
+    except BaseException:
+        # A refused freeze leaves nothing behind, so it can be run again after the fix.
+        shutil.rmtree(private / FROZEN, ignore_errors=True)
+        for path in written:
+            path.unlink(missing_ok=True)
+        raise
+    groups, arm_hashes = _hashes(items, [a["arm_id"] for a in arms])
+    manifest: dict[str, Any] = {
+        "schema": SCHEMA,
+        "study_id": cfg["study_id"],
+        "frozen_at": _now(now),
+        "items": items,
+        "group_hashes": groups,
+        "arm_hashes": arm_hashes,
+        "counts": counts,
+        "environment": environment_record(private, cfg, pkg, repo, homedir),
+    }
+    manifest["root"] = root_of(manifest)
+    view = committed_view(manifest)
+    cases.write_json(study / MANIFEST, view)
+    return view
+
+
+# ---------------------------------------------------------------- verify
+
+
+def _scored_starts(private: Path, cfg: dict[str, Any]) -> list[datetime]:
+    """`started_at` of every scored call: `runs/**/eval/timing.json`. Calls under `preflight/`
+    and the whole of a pilot study are not scored calls."""
+    if cfg.get("pilot"):
+        return []
+    starts = []
+    for path in sorted(private.glob(_SCORED_GLOB)):
+        try:
+            value = json.loads(path.read_text(encoding="utf-8")).get("started_at")
+            starts.append(cases.parse_utc(value) if cases.is_utc(value) else None)
+        except (OSError, ValueError, AttributeError):
+            starts.append(None)
+        if starts[-1] is None:
+            raise FreezeError(
+                f"{path.relative_to(private).as_posix()} has no usable started_at", "E-FREEZE-ORDER"
+            )
+    return starts
+
+
+def check_committed(study: Path, private: Path, cfg: dict[str, Any]) -> None:
+    """FR-A-082, M16: the manifest is committed (tracked, unmodified) and its commit time is
+    earlier than the earliest `started_at` of any scored call; with no scored call yet it
+    passes when the manifest is committed."""
+    where = f"{study / MANIFEST}"
+    if _out(["git", "status", "--porcelain", "--", MANIFEST], cwd=study) is not None:
+        raise FreezeError(f"{where} is modified or not tracked; commit it first", "E-NOT-COMMITTED")
+    stamp = _out(["git", "log", "-1", "--format=%ct", "--", MANIFEST], cwd=study)
+    if stamp is None or not stamp.isdigit():
+        raise FreezeError(f"{where} is not committed", "E-NOT-COMMITTED")
+    starts = _scored_starts(private, cfg)
+    if starts and int(stamp) >= int(min(starts).timestamp()):
+        raise FreezeError(
+            f"the manifest was committed at {datetime.fromtimestamp(int(stamp), timezone.utc).strftime(cases.TIME_FORMAT)}"
+            f", not before the first scored call at {cases.format_utc(min(starts))}",
+            "E-FREEZE-ORDER",
+        )
+
+
+def _differs(exc: FreezeError) -> FreezeError:
+    """A verify-time input problem as the mismatch it is (the message names no content)."""
+    return FreezeError(f"1 item(s) differ from {MANIFEST}:\n  {exc}", "E-FREEZE-MISMATCH")
+
+
+def verify_study(
+    study_dir: str | os.PathLike[str],
+    private_dir: str | os.PathLike[str] | None = None,
+    *,
+    probes_dir: str | os.PathLike[str] | None = None,
+    package_root: str | os.PathLike[str] | None = None,
+    repo_root: str | os.PathLike[str] | None = None,
+    home: str | os.PathLike[str] | None = None,
+    require_committed: bool = False,
+) -> dict[str, Any]:
+    """Recompute every item (private ones by HMAC) and compare with `freeze.json`.
+
+    Returns `{"root", "study_id", "environment_changes"}` on a match; raises `FreezeError`
+    `E-FREEZE-MISMATCH` naming the differing ids otherwise, every one in one run. An item
+    that was deleted, made unreadable or made invalid JSON after the freeze is a `missing`,
+    `unreadable` or `changed` line, never one of the freeze-time codes (`E-NO-LEAK-AUDIT`,
+    `E-FREEZE-INPUT`, ...). Only `E-STUDY-KEY` and `E-PRIVATE-ROOT` keep their own codes.
+    An environment fact that changed is returned in `environment_changes` and never fails.
+    With `require_committed` it also runs `check_committed`; without it commit time is not
+    looked at. Key opener: it hashes key files.
+    """
+    study = Path(study_dir)
+    private = Path(private_dir) if private_dir else study
+    leak.assert_private_root(private)
+    pkg = Path(package_root) if package_root else PACKAGE_ROOT
+    repo = Path(repo_root) if repo_root else pkg.parents[1]
+    homedir = Path(home) if home else Path.home()
+    probes = Path(probes_dir) if probes_dir else private.parent / "probes"
+    stored = _read_json(study / MANIFEST, MANIFEST)
+    if not (isinstance(stored, dict) and stored.get("schema") == SCHEMA):
+        raise FreezeError(f"{MANIFEST} is not a {SCHEMA} manifest", "E-FREEZE-MISMATCH")
+    try:
+        cfg = _study_cfg(study)
+        arms = load_arms(study)
+    except FreezeError as exc:
+        raise _differs(exc) from exc
+    key = _load_key(private, create=False)
+    lost: Lost = []
+    try:
+        items, _ = collect_items(key, study, private, probes, cfg, arms, lost)
+    except FreezeError as exc:  # not about one item (a bad case_dir): still a mismatch
+        if exc.code in _VERIFY_KEEP:
+            raise
+        raise _differs(exc) from exc
+    problems = [line for _, line in lost]
+    gone = {k for k, _ in lost}
+    old = {(i["group"], i["path_or_opaque_id"]): (i["digest"], i["digest_kind"]) for i in stored["items"]}
+    new = {(i["group"], i["path_or_opaque_id"]): (i["digest"], i["digest_kind"]) for i in items}
+    for k in sorted(set(old) | set(new)):
+        if k in gone:
+            continue
+        if k not in new:
+            problems.append(f"missing {k[1]} [{k[0]}]")
+        elif k not in old:
+            problems.append(f"unlisted {k[1]} [{k[0]}]")
+        elif old[k] != new[k]:
+            problems.append(f"changed {k[1]} [{k[0]}]")
+    groups, arm_hashes = _hashes(stored["items"], list(stored["arm_hashes"]))
+    if groups != stored["group_hashes"] or arm_hashes != stored["arm_hashes"]:
+        problems.append("altered group_hashes or arm_hashes of the manifest")
+    if root_of(stored) != stored.get("root"):
+        problems.append("altered root of the manifest")
+    if problems:
+        raise FreezeError(
+            f"{len(problems)} item(s) differ from {MANIFEST}:\n" + "\n".join(f"  {p}" for p in problems[:50]),
+            "E-FREEZE-MISMATCH",
+        )
+    changes = environment_changes(
+        stored["environment"], environment_record(private, cfg, pkg, repo, homedir)
+    )
+    if require_committed:
+        check_committed(study, private, cfg)
+    return {"root": stored["root"], "study_id": stored["study_id"], "environment_changes": changes}
+
+
+# ---------------------------------------------------------------- CLI entries
+
+
+def _parser(name: str) -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(
+        prog=f"superclaude review decide eval {name}", allow_abbrev=False
+    )
+    parser.add_argument("--study", required=True, help="the committed study folder")
+    parser.add_argument("--private", help="the private root (default <data root>/<study_id>)")
+    parser.add_argument("--probes-dir", help="default <data root>/probes")
+    return parser
+
+
+def _private_of(ns: argparse.Namespace) -> Path:
+    if ns.private:
+        return Path(ns.private)
+    return cases.data_root() / _study_cfg(Path(ns.study))["study_id"]
 
 
 def freeze_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`freeze --study <dir> [--private <dir>] [--probes-dir <dir>] [--committed-out <dir>]`.
+
+    Exit 0 on success (prints the root and the group hashes, never a key), 1 on a named
+    refusal (`E-NO-LEAK-AUDIT`, `E-V0-PROMPT`, `E-ALREADY-FROZEN`, `E-PRIVATE-ROOT`, ...),
+    2 on usage. `--committed-out` also writes the hash-only view to that folder.
+    """
+    parser = _parser("freeze")
+    parser.add_argument("--committed-out", help="also write the hash-only freeze.json here")
+    ns = parser.parse_args(args)
+    try:
+        private = _private_of(ns)
+        manifest = freeze_study(ns.study, private, probes_dir=ns.probes_dir)
+        if ns.committed_out:
+            write_committed_manifest(ns.study, ns.committed_out)
+    except FreezeError as exc:
+        _die(exc)
+    print(
+        json.dumps(
+            {
+                "study_id": manifest["study_id"],
+                "root": manifest["root"],
+                "group_hashes": manifest["group_hashes"],
+                "arm_hashes": manifest["arm_hashes"],
+                "items": len(manifest["items"]),
+            }
+        )
+    )
+    sys.exit(0)
 
 
 def verify_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`verify --study <dir> [--private <dir>] [--probes-dir <dir>] [--require-committed]`.
+
+    Exit 0 on a match (prints the root and any environment change), 1 with
+    `E-FREEZE-MISMATCH` (also for a deleted or invalid input; or `E-STUDY-KEY`,
+    `E-PRIVATE-ROOT`, `E-NOT-COMMITTED`, `E-FREEZE-ORDER`), 2 on usage.
+    """
+    parser = _parser("verify")
+    parser.add_argument("--require-committed", action="store_true")
+    ns = parser.parse_args(args)
+    try:
+        result = verify_study(
+            ns.study, _private_of(ns), probes_dir=ns.probes_dir, require_committed=ns.require_committed
+        )
+    except FreezeError as exc:
+        _die(exc)
+    print(f"verify ok root={result['root']}")
+    if result["environment_changes"]:
+        print("environment changed (reported, never a gate):")
+        for line in result["environment_changes"]:
+            print(f"  {line}")
+    sys.exit(0)
diff --git a/tests/review/decide/eval/test_freeze.py b/tests/review/decide/eval/test_freeze.py
new file mode 100644
index 000000000..5dbb9092f
--- /dev/null
+++ b/tests/review/decide/eval/test_freeze.py
@@ -0,0 +1,1063 @@
+"""Tests for freeze, verify, the committed manifest and frozen-copy execution (Task 11).
+
+Synthetic studies only: invented case text, invented keys, a throwaway study key, fake
+`panel resolve` and `claude --version` output. No live model call. The git tests build a
+temporary repository with plain `subprocess` (allowed in this test file only).
+"""
+
+from __future__ import annotations
+
+import ast
+import hashlib
+import hmac
+import json
+import os
+import shutil
+import subprocess
+import sys
+from dataclasses import dataclass
+from pathlib import Path
+from types import SimpleNamespace
+
+import pytest
+
+FIX = Path(__file__).resolve().parent / "fixtures"
+sys.path.insert(0, str(FIX))
+
+import synthetic_study as syn  # noqa: E402
+from click.testing import CliRunner  # noqa: E402
+
+from superclaude.cli.main import main  # noqa: E402
+from superclaude.cli.review.decide.eval import _proc, cases, freeze  # noqa: E402
+from superclaude.cli.review.panel import sha256_json  # noqa: E402
+
+REAL = freeze.PACKAGE_ROOT
+REAL_RUN = _proc.run_readonly
+V0_TEXT = (FIX / "v0-prompt-synthetic.md").read_text(encoding="utf-8")
+KEY = bytes(range(32))  # a throwaway study key, never a real one
+NOW = "2026-03-01T00:00:00Z"
+EVAL = "cli/review/decide/eval"
+STATS_FROZEN = f"frozen/superclaude/{EVAL}/stats.py"
+ARMS = {
+    "schema": "decide-eval-arms/1",
+    "arms": [
+        {
+            "arm_id": "v0-t1b",
+            "kind": "v0",
+            "panel_template": "@decide-eval-solo-t1b",
+            "resolve_args": {"env": "gateway", "run_id": "synthetic-s1"},
+            "config": "v0",
+            "effort": "high",
+        },
+        {
+            "arm_id": "panel-small3",
+            "kind": "v0-panel",
+            "panel_template": "@decide-eval-small3",
+            "resolve_args": {
+                "env": "gateway",
+                "run_id": "synthetic-s1",
+                "strict_distinct": True,
+                "hard_exclude_class": ["gpt", "muse"],
+            },
+            "config": "v0",
+            "effort": "high",
+            "chair": "first",
+        },
+    ],
+}
+PLAN = (
+    "# Plan\n\n- bootstrap_seed: 917\n- bootstrap_n: 200\n- comparable_fraction: 0.9\n"
+    '- wide_margin_bad_ratio: 0.75\n- wide_margin_consistency: "no lower"\n'
+)
+STUDY = {
+    "study_id": "synthetic-s1",
+    "repeats": 3,
+    "proxy_slots": 3,
+    "pilot": False,
+    "E": 3,
+    "supersedes": None,
+    "judges": [
+        {"id": "J1", "model": "synthetic-judge-1", "effort": "high"},
+        {"id": "J2", "model": "synthetic-judge-2", "effort": "high"},
+    ],
+}
+
+
+def put(path: Path, text: str) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+
+
+def edit_json(path: Path, fn) -> None:
+    obj = json.loads(path.read_text(encoding="utf-8"))
+    fn(obj)
+    path.write_text(json.dumps(obj), encoding="utf-8")
+
+
+@dataclass
+class Env:
+    study: Path
+    private: Path
+    probes: Path
+    pkg: Path
+    repo: Path
+    home: Path
+
+
+def make_env(root: Path, *, study: Path | None = None, pilot: bool = False) -> Env:
+    """A package tree, a study folder, a private root and a home, all synthetic."""
+    repo = root / "repo"
+    pkg = repo / "src" / "superclaude"
+    shutil.copytree(
+        REAL / "cli/review/decide",
+        pkg / "cli/review/decide",
+        ignore=shutil.ignore_patterns("__pycache__"),
+    )
+    for tpl in (REAL / "cli/review/data").glob("review-panel.decide-eval-*.json"):
+        put(pkg / "cli/review/data" / tpl.name, tpl.read_text(encoding="utf-8"))
+    put(pkg / "__init__.py", '__version__ = "9.9.9"\n')
+    put(pkg / "cli/pipeline/process.py", "# synthetic launcher\n")
+    put(pkg / freeze.V0_REL, V0_TEXT)
+    put(repo / ".claude" / freeze.V0_REL, V0_TEXT)
+    put(pkg / freeze.PROXY_REL, "# synthetic proxy\n")
+    put(repo / "uv.lock", "# synthetic lock\n")
+    home = root / "home"
+    put(home / ".claude" / freeze.V0_REL, V0_TEXT)
+
+    study = study or root / "study"
+    private = root / "data" / "s1"
+    probes = root / "data" / "probes"
+    cfg = dict(STUDY, pilot=pilot)
+    if pilot:
+        cfg.pop("E"), cfg.pop("judges")
+    put(study / "study.json", json.dumps(cfg))
+    put(study / "arms.json", json.dumps(ARMS))
+    put(study / "analysis-plan.md", PLAN)
+    private.mkdir(parents=True)
+    (private / "study.key").write_bytes(KEY)
+    for n in (1, 2, 3):
+        cid = f"c{n:02d}"
+        syn.write_case(private, cid)
+        public = cases.load_public(private / "cases" / f"{cid}.public.json")
+        request = cases.build_request(public, config="v0", output_dir=private / "out" / cid)
+        cases.write_json(private / "requests" / f"{cid}.json", request)
+    put(private / "leak-audit.json", json.dumps({"synthetic": "audit", "c01": "NONE"}))
+    put(private / "excluded.jsonl", '{"rule": "E1"}\n{"rule": "E1"}\n{"rule": "E7"}\n')
+    if not pilot:
+        for pid in ("p01", "p02"):
+            put(probes / f"{pid}.json", json.dumps({"probe_id": pid, "label": "o1"}))
+    return Env(study, private, probes, pkg, repo, home)
+
+
+class Proc:
+    """A stand-in for `_proc.run_readonly`: panel resolve, `claude --version`, git HEAD."""
+
+    def __init__(self) -> None:
+        self.version = "2.1.351 (Claude Code)"
+        self.head = "a" * 40
+        self.models = {
+            "solo-t1b": ["claude-sonnet-5-5"],
+            "small3": ["claude-haiku-5-5", "glm-5.4", "qwen4-max"],
+        }
+        self.calls: list[list[str]] = []
+
+    def __call__(self, argv, *, cwd=None, timeout=60):
+        self.calls.append(list(argv))
+        done = subprocess.CompletedProcess
+        if argv[:4] == ["superclaude", "review", "panel", "resolve"]:
+            name = argv[argv.index("--template") + 1].rsplit("decide-eval-", 1)[1]
+            reviewers = [{"model": m, "slot_id": f"s{i}"} for i, m in enumerate(self.models[name.removesuffix(".json")])]
+            body = {"environment": argv[argv.index("--env") + 1], "reviewers": reviewers}
+            return done(argv, 0, json.dumps(body), "")
+        if argv == ["claude", "--version"]:
+            if self.version is None:
+                raise FileNotFoundError("claude")
+            return done(argv, 0, self.version + "\n", "")
+        if argv[:3] == ["git", "rev-parse", "HEAD"]:
+            return done(argv, 0, self.head + "\n", "")
+        return REAL_RUN(argv, cwd=cwd, timeout=timeout)
+
+
+@pytest.fixture
+def proc(monkeypatch):
+    fake = Proc()
+    monkeypatch.setattr(_proc, "run_readonly", fake)
+    return fake
+
+
+def do_freeze(env: Env, **kw):
+    return freeze.freeze_study(
+        env.study, env.private, probes_dir=env.probes, package_root=env.pkg,
+        repo_root=env.repo, home=env.home, now=NOW, **kw,
+    )  # fmt: skip
+
+
+def do_verify(env: Env, **kw):
+    return freeze.verify_study(
+        env.study, env.private, probes_dir=env.probes, package_root=env.pkg,
+        repo_root=env.repo, home=env.home, **kw,
+    )  # fmt: skip
+
+
+@pytest.fixture
+def frozen(tmp_path, proc):
+    env = make_env(tmp_path)
+    return env, do_freeze(env)
+
+
+def code_of(exc: pytest.ExceptionInfo) -> str:
+    return exc.value.code
+
+
+# ---------------------------------------------------------------- the manifest
+
+
+def test_freeze_writes_the_manifest_resolved_files_and_frozen_copies(frozen):
+    env, manifest = frozen
+    assert manifest["schema"] == "decide-eval-freeze/2"
+    assert manifest["study_id"] == "synthetic-s1" and manifest["frozen_at"] == NOW
+    assert set(manifest["group_hashes"]) == {"cases", "scorers"}
+    assert set(manifest["arm_hashes"]) == {"v0-t1b", "panel-small3"}
+    assert json.loads((env.study / "freeze.json").read_text()) == manifest
+    # root is the canonical hash of every other field; it is the freeze_root.
+    assert manifest["root"] == sha256_json({k: v for k, v in manifest.items() if k != "root"})
+    for aid, models in (("v0-t1b", ["claude-sonnet-5-5"]), ("panel-small3", ["claude-haiku-5-5", "glm-5.4", "qwen4-max"])):
+        resolved = json.loads((env.study / "resolved" / f"{aid}.json").read_text())
+        assert [r["model"] for r in resolved["reviewers"]] == models
+    f = env.private / "frozen"
+    assert (f / "frozen_entry.py").is_file() and (f / "v0-prompt.md").read_text() == V0_TEXT
+    assert (f / "proxy" / "local-gateway-alias-proxy.py").is_file()
+    assert (f / f"superclaude/{EVAL}/score.py").read_bytes() == (env.pkg / EVAL / "score.py").read_bytes()
+    assert (f / "superclaude/__init__.py").read_text() != (REAL / "__init__.py").read_text()
+    assert manifest["counts"] == {"E": 3, "n": 3, "exclusions": {"E1": 2, "E7": 1}}
+    assert do_verify(env)["root"] == manifest["root"]
+
+
+def test_groups_hold_what_fr_a_080_lists(frozen):
+    _, manifest = frozen
+    ids = {g: {i["path_or_opaque_id"] for i in manifest["items"] if i["group"] == g} for g in ("cases", "scorers", "arm:panel-small3", "arm:v0-t1b")}
+    assert {"cases/c01.public.json", "excerpts/c01/x01.txt", "keys/c01.key.json", "requests/c01.json", "leak-audit.json", "case_order", "counts"} <= ids["cases"]
+    assert {"probes/p01.json", "study/analysis-plan.md", "study.json#judges", f"frozen/superclaude/{EVAL}/judge.py", f"frozen/superclaude/{EVAL}/stats.py", f"frozen/superclaude/{EVAL}/score.py", f"frozen/superclaude/{EVAL}/calls.py", f"frozen/superclaude/{EVAL}/cases.py", f"frozen/superclaude/{EVAL}/data/judge-prompt.md", "frozen/frozen_entry.py"} <= ids["scorers"]
+    assert not any(i.endswith("chair-prompt.md") for i in ids["scorers"])
+    assert {"arms.json#panel-small3", "resolved/panel-small3.json", "frozen/templates/panel-small3.json", "frozen/v0-prompt.md", f"frozen/superclaude/{EVAL}/data/chair-prompt.md", "study.json#repeats"} <= ids["arm:panel-small3"]
+    assert not any(i.endswith("chair-prompt.md") for i in ids["arm:v0-t1b"])
+
+
+def test_digest_kinds_and_hmac_value(frozen):
+    env, manifest = frozen
+    by = {i["path_or_opaque_id"]: i for i in manifest["items"] if i["group"] == "cases"}
+    path = env.private / "cases" / "c02.public.json"
+    want = hmac.new(KEY, freeze.canon(json.loads(path.read_text())), hashlib.sha256).hexdigest()
+    assert by["cases/c02.public.json"]["digest"] == want
+    assert by["cases/c02.public.json"]["digest_kind"] == "hmac-sha256-json"
+    assert by["excerpts/c02/x01.txt"]["digest_kind"] == "hmac-sha256"
+    assert freeze.canon({"b": 1, "a": [2]}) == b'{"a":[2],"b":1}'
+    assert hashlib.sha256(freeze.canon({"b": 1})).hexdigest() == sha256_json({"b": 1})
+    kinds = {i["digest_kind"] for i in manifest["items"] if i["group"].startswith("arm:")}
+    assert kinds <= {"sha256", "sha256-json"}
+
+
+def test_committed_manifest_holds_only_hashes_counts_and_opaque_ids(frozen, tmp_path):
+    env, manifest = frozen
+    text = (env.study / "freeze.json").read_text(encoding="utf-8")
+    for secret in ("How large should the queue be?", "Synthetic fact for c01", "Synthetic invented owner words", KEY.hex(), str(env.private)):
+        assert secret not in text
+    for item in manifest["items"]:
+        assert len(item["digest"]) == 64 and set(item["digest"]) <= set("0123456789abcdef")
+        if item["digest_kind"].startswith("hmac"):
+            assert freeze._OPAQUE_RE.fullmatch(item["path_or_opaque_id"])
+    assert freeze.committed_view(manifest) == manifest
+    out = freeze.write_committed_manifest(env.study, tmp_path / "public")
+    assert json.loads(out.read_text()) == manifest and out.name == "freeze.json"
+
+
+def test_committed_view_refuses_text_in_the_manifest(frozen):
+    _, manifest = frozen
+    for tamper in (
+        lambda m: m["items"][0].update(path_or_opaque_id="cases/the owner chose o2.json", digest_kind="hmac-sha256"),
+        lambda m: m["items"][0].update(digest="the owner chose o2"),
+        lambda m: m["counts"]["exclusions"].update({"the owner chose o2": 1}),
+        lambda m: m["environment"].update(claude_code_version="the owner chose o2 on the queue question again"),
+        lambda m: m.pop("counts"),
+    ):
+        bad = json.loads(json.dumps(manifest))
+        tamper(bad)
+        with pytest.raises(freeze.FreezeError) as exc:
+            freeze.committed_view(bad)
+        assert code_of(exc) == "E-COMMITTED-VIEW"
+
+
+def test_the_study_key_is_created_0600_and_never_written_out(tmp_path, proc):
+    env = make_env(tmp_path)
+    (env.private / "study.key").unlink()
+    manifest = do_freeze(env)
+    key_path = env.private / "study.key"
+    key = key_path.read_bytes()
+    assert len(key) == 32 and (key_path.stat().st_mode & 0o777) == 0o600
+    for path in (env.study / "freeze.json", *(env.study / "resolved").glob("*.json")):
+        assert key.hex() not in path.read_text() and key.decode("latin-1") not in path.read_text()
+    assert manifest["items"] and do_verify(env)["root"] == manifest["root"]
+
+
+# ---------------------------------------------------------------- hashes change in the right group
+
+
+def variant(tmp_path, proc, mutate=None):
+    """Freeze a fresh study at the same paths, with `mutate(env, proc)` applied first."""
+    env = make_env(tmp_path / "w")
+    if mutate:
+        mutate(env, proc)
+    manifest = do_freeze(env)
+    shutil.rmtree(tmp_path / "w")
+    return {**{f"group:{k}": v for k, v in manifest["group_hashes"].items()}, **{f"arm:{k}": v for k, v in manifest["arm_hashes"].items()}}
+
+
+def m_case_file(e, p):
+    put(e.private / "excerpts/c02/x01.txt", "edited excerpt text")
+
+
+def m_key_file(e, p):
+    edit_json(e.private / "keys/c01.key.json", lambda k: k.update(human_option_id="o2"))
+
+
+def m_request(e, p):
+    edit_json(e.private / "requests/c03.json", lambda r: r.update(config="v1"))
+
+
+def m_leak_audit(e, p):
+    put(e.private / "leak-audit.json", json.dumps({"changed": True}))
+
+
+def m_exclusions(e, p):
+    put(e.private / "excluded.jsonl", '{"rule": "E1"}\n')
+
+
+def m_scorer(e, p):
+    f = e.pkg / EVAL / "stats.py"
+    f.write_text(f.read_text() + "\n# edited scorer\n")
+
+
+def m_probe(e, p):
+    edit_json(e.probes / "p01.json", lambda o: o.update(label="o2"))
+
+
+def m_judges(e, p):
+    edit_json(e.study / "study.json", lambda c: c["judges"][0].update(model="other-judge"))
+
+
+def m_ratio(e, p):
+    put(e.study / "analysis-plan.md", PLAN.replace("wide_margin_bad_ratio: 0.75", "wide_margin_bad_ratio: 0.70"))
+
+
+def m_consistency(e, p):
+    put(e.study / "analysis-plan.md", PLAN.replace('"no lower"', '"strictly higher"'))
+
+
+def m_arm_field(e, p):
+    edit_json(e.study / "arms.json", lambda a: a["arms"][1].update(effort="medium"))
+
+
+def m_v0_prompt(e, p):
+    for base in (e.pkg, e.repo / ".claude"):
+        f = base / freeze.V0_REL
+        f.write_text(f.read_text() + "One more line.\n")
+
+
+def m_chair(e, p):
+    f = e.pkg / EVAL / "data/chair-prompt.md"
+    f.write_text(f.read_text() + "\nedited chair paragraph\n")
+
+
+def m_repeats(e, p):
+    edit_json(e.study / "study.json", lambda c: c.update(repeats=5))
+
+
+def m_resolution(e, p):
+    p.models["small3"] = ["claude-haiku-5-5", "glm-5.4", "other-model"]
+
+
+def m_template(e, p):
+    f = e.pkg / "cli/review/data/review-panel.decide-eval-solo-t1b.json"
+    f.write_text(f.read_text().replace("Decide eval", "Changed eval"))
+
+
+ONLY_CASES = {"group:cases"}
+ONLY_SCORERS = {"group:scorers"}
+BOTH_ARMS = {"arm:v0-t1b", "arm:panel-small3"}
+
+
+@pytest.mark.parametrize(
+    ("mutate", "changed"),
+    [
+        (m_case_file, ONLY_CASES),
+        (m_key_file, ONLY_CASES),
+        (m_request, ONLY_CASES),
+        (m_leak_audit, ONLY_CASES),
+        (m_exclusions, ONLY_CASES),
+        (m_scorer, ONLY_SCORERS),
+        (m_probe, ONLY_SCORERS),
+        (m_judges, ONLY_SCORERS),
+        (m_ratio, ONLY_SCORERS),  # OWNER-2: wide_margin_bad_ratio
+        (m_consistency, ONLY_SCORERS),  # OWNER-2: wide_margin_consistency
+        (m_arm_field, {"arm:panel-small3"}),
+        (m_v0_prompt, BOTH_ARMS),
+        (m_chair, {"arm:panel-small3"}),
+        (m_repeats, BOTH_ARMS),
+        (m_resolution, {"arm:panel-small3"}),
+        (m_template, {"arm:v0-t1b"}),
+    ],
+    ids=lambda v: v.__name__ if callable(v) else "-".join(sorted(v)),
+)
+def test_a_change_moves_exactly_the_right_hash(tmp_path, proc, mutate, changed):
+    base = variant(tmp_path, proc)
+    after = variant(tmp_path, proc, mutate)
+    assert {k for k in base if base[k] != after[k]} == changed
+
+
+def test_an_unchanged_rerun_gives_the_same_hashes(tmp_path, proc):
+    assert variant(tmp_path, proc) == variant(tmp_path, proc)
+
+
+# ---------------------------------------------------------------- verify
+
+
+def mismatch(env: Env, **kw) -> str:
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env, **kw)
+    assert code_of(exc) == "E-FREEZE-MISMATCH"
+    return str(exc.value)
+
+
+def test_verify_names_a_changed_frozen_scorer(frozen):
+    env, _ = frozen
+    f = env.private / STATS_FROZEN
+    f.write_text(f.read_text() + "# edited after freeze\n")
+    assert f"changed {STATS_FROZEN} [scorers]" in mismatch(env)
+
+
+def test_verify_names_a_changed_case_a_missing_file_and_an_unlisted_file(frozen):
+    env, _ = frozen
+    edit_json(env.private / "cases/c02.public.json", lambda c: c.update(cutoff_at="2026-02-02T00:00:00Z"))
+    (env.private / "excerpts/c03/x01.txt").unlink()
+    put(env.private / "keys/c01.later.txt", "extra synthetic file")
+    text = mismatch(env)
+    assert "changed cases/c02.public.json [cases]" in text
+    assert "missing excerpts/c03/x01.txt [cases]" in text
+    assert "unlisted keys/c01.later.txt [cases]" in text
+    assert "edited" not in text and "2026-02-02" not in text  # names only, no content
+
+
+def test_verify_names_a_changed_arm_item_and_a_resolution(frozen):
+    env, _ = frozen
+    edit_json(env.study / "arms.json", lambda a: a["arms"][0].update(effort="low"))
+    edit_json(env.study / "resolved/panel-small3.json", lambda r: r.update(review_kind="re-review"))
+    text = mismatch(env)
+    assert "changed arms.json#v0-t1b [arm:v0-t1b]" in text
+    assert "changed resolved/panel-small3.json [arm:panel-small3]" in text
+
+
+def test_verify_detects_an_altered_manifest(frozen):
+    env, manifest = frozen
+    forged = dict(manifest, root="0" * 64)
+    (env.study / "freeze.json").write_text(json.dumps(forged))
+    assert "altered root" in mismatch(env)
+    forged = dict(manifest, group_hashes={"cases": "1" * 64, "scorers": manifest["group_hashes"]["scorers"]})
+    (env.study / "freeze.json").write_text(json.dumps(forged))
+    assert "altered group_hashes" in mismatch(env)
+
+
+def test_verify_needs_the_study_key(frozen):
+    env, _ = frozen
+    (env.private / "study.key").unlink()
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env)
+    assert code_of(exc) == "E-STUDY-KEY"
+    (env.private / "study.key").write_bytes(b"short")  # a key that is not 32 bytes keeps its code too
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env)
+    assert code_of(exc) == "E-STUDY-KEY"
+
+
+# A deleted, unreadable or invalid input after the freeze is an E-FREEZE-MISMATCH line that
+# names the item, never one of the freeze-time codes (E-NO-LEAK-AUDIT, E-FREEZE-INPUT, ...).
+INVALID = "{not json, SECRETWORD"
+
+
+def t_audit_deleted(e):
+    (e.private / "leak-audit.json").unlink()
+
+
+def t_audit_invalid(e):
+    put(e.private / "leak-audit.json", INVALID)
+
+
+def t_key_invalid(e):
+    put(e.private / "keys/c01.key.json", INVALID)
+
+
+def t_scorer_deleted(e):
+    (e.private / STATS_FROZEN).unlink()
+
+
+def t_entry_deleted(e):
+    (e.private / "frozen/frozen_entry.py").unlink()
+
+
+def t_template_deleted(e):
+    (e.private / "frozen/templates/panel-small3.json").unlink()
+
+
+def t_resolved_deleted(e):
+    (e.study / "resolved/panel-small3.json").unlink()
+
+
+def t_resolved_invalid(e):
+    put(e.study / "resolved/panel-small3.json", INVALID)
+
+
+def t_plan_deleted(e):
+    (e.study / "analysis-plan.md").unlink()
+
+
+def t_probes_gone(e):
+    shutil.rmtree(e.probes)
+
+
+def t_cases_gone(e):
+    shutil.rmtree(e.private / "cases")
+
+
+def t_judges_gone(e):
+    edit_json(e.study / "study.json", lambda c: c.pop("judges"))
+
+
+def t_exclusions_invalid(e):
+    put(e.private / "excluded.jsonl", INVALID + "\n")
+
+
+def t_study_deleted(e):
+    (e.study / "study.json").unlink()
+
+
+def t_arms_deleted(e):
+    (e.study / "arms.json").unlink()
+
+
+@pytest.mark.parametrize(
+    ("tamper", "line"),
+    [
+        (t_audit_deleted, "missing leak-audit.json [cases]"),
+        (t_audit_invalid, "changed leak-audit.json [cases]"),
+        (t_key_invalid, "changed keys/c01.key.json [cases]"),
+        (t_scorer_deleted, f"missing {STATS_FROZEN} [scorers]"),
+        (t_entry_deleted, "missing frozen/frozen_entry.py [scorers]"),
+        (t_template_deleted, "missing frozen/templates/panel-small3.json [arm:panel-small3]"),
+        (t_resolved_deleted, "missing resolved/panel-small3.json [arm:panel-small3]"),
+        (t_resolved_invalid, "changed resolved/panel-small3.json [arm:panel-small3]"),
+        (t_plan_deleted, "missing study/analysis-plan.md [scorers]"),
+        (t_probes_gone, "missing probes/p01.json [scorers]"),
+        (t_cases_gone, "missing cases/c01.public.json [cases]"),
+        (t_judges_gone, "missing study.json#judges [scorers]"),
+        (t_exclusions_invalid, "changed counts [cases]"),
+        (t_study_deleted, "study.json is missing or not valid JSON"),
+        (t_arms_deleted, "arms.json is missing or not valid JSON"),
+    ],
+    ids=lambda v: v.__name__ if callable(v) else None,
+)
+def test_verify_gives_a_mismatch_naming_the_item_for_a_deleted_or_invalid_input(frozen, tamper, line):
+    env, _ = frozen
+    tamper(env)
+    text = mismatch(env)
+    assert line in text
+    assert "secretword" not in text.lower() and KEY.hex() not in text  # names only, no content
+
+
+def test_verify_lists_every_unbuildable_item_in_one_run(frozen):
+    env, _ = frozen
+    for tamper in (t_audit_deleted, t_key_invalid, t_resolved_deleted, t_plan_deleted, t_entry_deleted):
+        tamper(env)
+    edit_json(env.private / "cases/c02.public.json", lambda c: c.update(cutoff_at="2026-02-02T00:00:00Z"))
+    text = mismatch(env)
+    for line in (
+        "missing leak-audit.json [cases]",
+        "changed keys/c01.key.json [cases]",
+        "missing resolved/panel-small3.json [arm:panel-small3]",
+        "missing study/analysis-plan.md [scorers]",
+        "missing frozen/frozen_entry.py [scorers]",
+        "changed cases/c02.public.json [cases]",
+    ):
+        assert text.count(line) == 1, line  # each item once, a lost item is not also reported by the diff
+    assert text.startswith("6 item(s) differ from freeze.json")
+
+
+def test_verify_names_a_private_file_with_a_non_opaque_name_only_by_a_hash(frozen):
+    env, _ = frozen
+    put(env.private / "keys/the-owner-said-yes.txt", "x")
+    text = mismatch(env)
+    assert "unlisted file with name sha256 " in text and "[cases]" in text
+    assert "owner" not in text and "yes" not in text
+
+
+def test_freeze_keeps_the_specific_codes_where_verify_says_mismatch(tmp_path, proc):
+    env = make_env(tmp_path)
+    (env.private / "leak-audit.json").unlink()
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-NO-LEAK-AUDIT"
+    # The collectors alone (no `lost` list, the freeze path) refuse with their own codes too.
+    args = (KEY, env.study, env.private, env.probes, json.loads((env.study / "study.json").read_text()))
+    arms = freeze.load_arms(env.study)
+    with pytest.raises(freeze.FreezeError) as exc:
+        freeze.collect_items(*args, arms)
+    assert code_of(exc) == "E-NO-LEAK-AUDIT"
+    lost: freeze.Lost = []
+    freeze.collect_items(*args, arms, lost)  # the verify path records it instead
+    assert "missing leak-audit.json [cases]" in [line for _, line in lost]
+
+
+def test_an_environment_change_is_reported_and_never_fails_verify(frozen, proc):
+    env, manifest = frozen
+    proc.version, proc.head = "9.9.9 (Claude Code)", "b" * 40
+    (env.repo / "uv.lock").write_text("# changed lock\n")
+    f = env.pkg / EVAL / "runner.py"
+    f.write_text(f.read_text() + "\n# changed launcher\n")
+    (env.home / ".claude" / freeze.V0_REL).write_text("another installed copy\n")
+    put(env.home / ".claude/skills/sc-decide-protocol/SKILL.md", "installed skill\n")
+    edit_json(env.study / "study.json", lambda c: c.update(proxy_slots=4))
+    result = do_verify(env)
+    assert result["root"] == manifest["root"]
+    changed = {line.split(":")[0] for line in result["environment_changes"]}
+    assert {"claude_code_version", "git_head", "uv_lock", "launchers.runner.py", "primitives.v0_prompt_home", "primitives.skill_home", "proxy_slots"} <= changed
+    assert not any("cases" in c or "scorers" in c for c in changed)
+
+
+def test_the_environment_record_lists_what_fr_a_086_names(frozen):
+    _, manifest = frozen
+    env = manifest["environment"]
+    assert env["claude_code_version"] == "2.1.351 (Claude Code)" and env["git_head"] == "a" * 40
+    assert env["superclaude_version"] == "9.9.9" and env["proxy_slots"] == 3
+    assert env["uv_lock"] and env["proxy_copy"]
+    assert env["primitives"]["v0_prompt_home"] == env["primitives"]["v0_prompt_package"]
+    assert set(env["launchers"]) == {"runner.py", "evidence.py", "process.py"}
+
+
+def test_a_fact_that_is_not_a_version_is_kept_only_as_a_hash(tmp_path, proc):
+    assert freeze._fact("2.1.351 (Claude Code)") == "2.1.351 (Claude Code)"
+    assert freeze._fact(None) is None and freeze._fact("a" * 40) == "a" * 40
+    odd = freeze._fact("some free text the owner wrote")
+    assert odd.startswith("unparsed-") and "owner" not in odd
+    proc.version = "Claude Code build of the queue decision"
+    manifest = do_freeze(make_env(tmp_path))
+    assert manifest["environment"]["claude_code_version"].startswith("unparsed-")
+
+
+def test_a_missing_claude_binary_is_an_unknown_fact_not_an_error(tmp_path, proc):
+    proc.version = None
+    env = make_env(tmp_path)
+    assert do_freeze(env)["environment"]["claude_code_version"] is None
+    assert do_verify(env)["environment_changes"] == []
+
+
+# ---------------------------------------------------------------- refusals
+
+
+def test_freeze_refuses_without_a_leak_audit(tmp_path, proc):
+    env = make_env(tmp_path)
+    (env.private / "leak-audit.json").unlink()
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-NO-LEAK-AUDIT"
+    assert not (env.study / "freeze.json").exists() and not (env.private / "frozen").exists()
+    assert not (env.study / "resolved").exists()
+
+
+def test_freeze_refuses_when_the_v0_prompt_copies_differ(tmp_path, proc):
+    env = make_env(tmp_path)
+    copy = env.repo / ".claude" / freeze.V0_REL
+    copy.write_text(V0_TEXT + "drift\n")
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-V0-PROMPT" and "make sync-dev" in str(exc.value)
+    assert not (env.study / "freeze.json").exists() and not (env.private / "frozen").exists()
+    copy.unlink()
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-V0-PROMPT"
+
+
+def test_the_home_copy_is_recorded_and_never_gates(tmp_path, proc):
+    env = make_env(tmp_path)
+    (env.home / ".claude" / freeze.V0_REL).write_text("a different installed copy\n")
+    manifest = do_freeze(env)
+    assert manifest["environment"]["primitives"]["v0_prompt_home"] != manifest["environment"]["primitives"]["v0_prompt_package"]
+    shutil.rmtree(env.home / ".claude")
+    assert do_verify(env)["environment_changes"]  # reported, not failed
+
+
+def test_a_second_freeze_is_refused(frozen):
+    env, _ = frozen
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-ALREADY-FROZEN"
+
+
+def m_no_e(e, p):
+    edit_json(e.study / "study.json", lambda c: c.pop("E"))
+
+
+def m_no_judges(e, p):
+    edit_json(e.study / "study.json", lambda c: c.pop("judges"))
+
+
+def m_no_probes(e, p):
+    shutil.rmtree(e.probes)
+
+
+def m_no_plan(e, p):
+    (e.study / "analysis-plan.md").unlink()
+
+
+def m_no_cases(e, p):
+    shutil.rmtree(e.private / "cases")
+
+
+def m_odd_name(e, p):
+    put(e.private / "keys/the-owner-said-yes.txt", "x")
+
+
+def m_outside_import(e, p):
+    f = e.pkg / EVAL / "score.py"
+    f.write_text(f.read_text() + "\nimport superclaude.cli.pipeline.process\n")
+
+
+def m_bad_arm_kind(e, p):
+    edit_json(e.study / "arms.json", lambda a: a["arms"][0].update(kind="other"))
+
+
+@pytest.mark.parametrize(
+    ("mutate", "code"),
+    [
+        (m_no_e, "E-FREEZE-INPUT"),
+        (m_no_judges, "E-FREEZE-INPUT"),
+        (m_no_probes, "E-NO-PROBES"),
+        (m_no_plan, "E-NO-PLAN"),
+        (m_no_cases, "E-NO-CASES"),
+        (m_odd_name, "E-FREEZE-INPUT"),
+        (m_outside_import, "E-FREEZE-INPUT"),
+        (m_bad_arm_kind, "E-FREEZE-INPUT"),
+    ],
+    ids=lambda v: v.__name__ if callable(v) else v,
+)
+def test_freeze_refuses_incomplete_or_unfreezable_inputs(tmp_path, proc, mutate, code):
+    env = make_env(tmp_path)
+    mutate(env, proc)
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == code
+    # A refused freeze leaves nothing behind, so it can be run again after the fix.
+    assert not (env.study / "freeze.json").exists() and not (env.private / "frozen").exists()
+    assert not (env.study / "resolved").exists() or not list((env.study / "resolved").glob("*.json"))
+
+
+def test_a_pilot_study_needs_no_probes_judges_or_e(tmp_path, proc):
+    env = make_env(tmp_path, pilot=True)
+    manifest = do_freeze(env)
+    assert manifest["counts"]["E"] is None
+    assert do_verify(env)["root"] == manifest["root"]
+
+
+def test_the_private_root_inside_a_checkout_is_refused_first(tmp_path, proc, capsys):
+    env = make_env(tmp_path)
+    (tmp_path / "data" / ".git").mkdir()
+    with pytest.raises(SystemExit) as exc:
+        do_freeze(env)
+    assert exc.value.code == 1 and "E-PRIVATE-ROOT" in capsys.readouterr().err
+    assert not (env.study / "freeze.json").exists()
+    with pytest.raises(SystemExit):
+        do_verify(env)
+
+
+# ---------------------------------------------------------------- the order proof (M16)
+
+
+def git(cwd: Path, *args: str, date: str | None = None) -> None:
+    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
+    if date:
+        env.update(GIT_COMMITTER_DATE=date, GIT_AUTHOR_DATE=date)
+    subprocess.run(
+        ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args],
+        cwd=cwd, env=env, check=True, capture_output=True,
+    )  # fmt: skip
+
+
+def git_study(tmp_path: Path, *, pilot: bool = False) -> Env:
+    repo = tmp_path / "gitrepo"
+    repo.mkdir()
+    git(repo, "init", "-q")
+    return make_env(tmp_path / "w", study=repo / "studies" / "s1", pilot=pilot)
+
+
+def commit(env: Env, date: str) -> None:
+    git(env.study.parents[1], "add", "-A")
+    git(env.study.parents[1], "commit", "-q", "-m", "freeze", date=date)
+
+
+def scored_call(env: Env, started: str, where: str = "runs/v0-t1b/c01/run-1/eval") -> None:
+    put(env.private / where / "timing.json", json.dumps({"started_at": started}))
+
+
+def test_verify_passes_on_an_uncommitted_manifest_without_the_flag(tmp_path, proc):
+    env = git_study(tmp_path)
+    do_freeze(env)
+    assert do_verify(env)["root"]
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env, require_committed=True)
+    assert code_of(exc) == "E-NOT-COMMITTED"
+
+
+def test_require_committed_passes_when_committed_before_every_scored_call(tmp_path, proc):
+    env = git_study(tmp_path)
+    do_freeze(env)
+    commit(env, "2026-01-01T00:00:00Z")
+    scored_call(env, "2026-01-02T00:00:00Z")
+    scored_call(env, "2026-01-03T00:00:00Z", "runs/v0-t1b/c02/run-1/eval")
+    assert do_verify(env, require_committed=True)["root"]
+
+
+def test_require_committed_fails_when_committed_after_a_scored_call(tmp_path, proc):
+    env = git_study(tmp_path)
+    do_freeze(env)
+    commit(env, "2026-01-05T00:00:00Z")
+    scored_call(env, "2026-01-02T00:00:00Z")
+    scored_call(env, "2026-01-09T00:00:00Z", "runs/v0-t1b/c02/run-1/eval")
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env, require_committed=True)
+    assert code_of(exc) == "E-FREEZE-ORDER"
+    assert "2026-01-02T00:00:00Z" in str(exc.value) and "2026-01-05T00:00:00Z" in str(exc.value)
+    assert do_verify(env)["root"]  # without the flag the commit time is not looked at
+
+
+def test_require_committed_passes_with_no_scored_call_yet(tmp_path, proc):
+    env = git_study(tmp_path)
+    do_freeze(env)
+    commit(env, "2026-01-05T00:00:00Z")
+    assert do_verify(env, require_committed=True)["root"]
+    # a smoke call under preflight/ is not a scored call
+    scored_call(env, "2025-12-01T00:00:00Z", "preflight/smoke-1/eval")
+    assert do_verify(env, require_committed=True)["root"]
+
+
+def test_require_committed_fails_when_the_manifest_changed_after_the_commit(tmp_path, proc):
+    env = git_study(tmp_path)
+    do_freeze(env)
+    commit(env, "2026-01-01T00:00:00Z")
+    path = env.study / "freeze.json"
+    path.write_text(path.read_text() + "\n")
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env, require_committed=True)
+    assert code_of(exc) == "E-NOT-COMMITTED"
+
+
+def test_a_pilot_study_has_no_scored_call(tmp_path, proc):
+    env = git_study(tmp_path, pilot=True)
+    do_freeze(env)
+    commit(env, "2026-01-05T00:00:00Z")
+    scored_call(env, "2026-01-02T00:00:00Z")
+    assert do_verify(env, require_committed=True)["root"]
+
+
+def test_an_unreadable_started_at_fails_closed(tmp_path, proc):
+    env = git_study(tmp_path)
+    do_freeze(env)
+    commit(env, "2026-01-01T00:00:00Z")
+    scored_call(env, "yesterday")
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env, require_committed=True)
+    assert code_of(exc) == "E-FREEZE-ORDER"
+
+
+# ---------------------------------------------------------------- _proc and the CLI
+
+
+def test_commands_go_through_the_real_allow_list(tmp_path, monkeypatch):
+    seen: list[list[str]] = []
+
+    def fake_run(argv, **kw):
+        seen.append(list(argv))
+        if argv[:4] == ["superclaude", "review", "panel", "resolve"]:
+            return subprocess.CompletedProcess(argv, 0, json.dumps({"reviewers": [{"model": "m1"}]}), "")
+        return subprocess.CompletedProcess(argv, 0, "x1\n", "")
+
+    monkeypatch.setattr(_proc, "subprocess", SimpleNamespace(run=fake_run))  # the real run_readonly stays
+    env = make_env(tmp_path)
+    do_freeze(env)
+    do_verify(env)
+    resolves = [a for a in seen if a[:4] == ["superclaude", "review", "panel", "resolve"]]
+    assert len(resolves) == 2
+    small3 = next(a for a in resolves if "@decide-eval-small3" in a)
+    assert small3[small3.index("--env") + 1] == "gateway"
+    assert small3[small3.index("--run-id") + 1] == "synthetic-s1"
+    assert "--strict-distinct" in small3
+    assert [small3[i + 1] for i, a in enumerate(small3) if a == "--hard-exclude-class"] == ["gpt", "muse"]
+    assert ["claude", "--version"] in seen and ["git", "rev-parse", "HEAD"] in seen
+    for argv in seen:
+        _proc.check_allowed(argv)
+    assert {a[0] for a in seen} == {"superclaude", "claude", "git"}
+
+
+def test_a_failing_panel_resolve_stops_the_freeze(tmp_path, monkeypatch):
+    def fake_run(argv, **kw):
+        return subprocess.CompletedProcess(argv, 1, "", "no such template\n")
+
+    monkeypatch.setattr(_proc, "subprocess", SimpleNamespace(run=fake_run))
+    env = make_env(tmp_path)
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-RESOLVE" and not (env.study / "freeze.json").exists()
+
+
+def test_the_cli_routes_freeze_and_verify(tmp_path, proc, monkeypatch):
+    env = make_env(tmp_path)
+    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
+    args = ["--study", str(env.study), "--private", str(env.private), "--probes-dir", str(env.probes)]
+    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
+    out = run("freeze", *args, "--committed-out", str(tmp_path / "pub"))
+    assert out.exit_code == 0, out.output
+    summary = json.loads(out.output.strip().splitlines()[-1])
+    assert (tmp_path / "pub" / "freeze.json").is_file() and KEY.hex() not in out.output
+    ok = run("verify", *args)
+    assert ok.exit_code == 0 and f"verify ok root={summary['root']}" in ok.output
+    f = env.private / STATS_FROZEN
+    f.write_text(f.read_text() + "# edited\n")
+    bad = run("verify", *args)
+    assert bad.exit_code == 1 and "E-FREEZE-MISMATCH" in bad.output and STATS_FROZEN in bad.output
+    again = run("freeze", *args)
+    assert again.exit_code == 1 and "E-ALREADY-FROZEN" in again.output
+
+
+def test_the_cli_prints_environment_changes_and_exits_0(tmp_path, proc, monkeypatch):
+    env = make_env(tmp_path)
+    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
+    monkeypatch.setattr(Path, "home", classmethod(lambda cls: env.home))
+    args = ["--study", str(env.study), "--private", str(env.private), "--probes-dir", str(env.probes)]
+    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
+    assert run("freeze", *args).exit_code == 0
+    proc.version = "3.0.0 (Claude Code)"
+    out = run("verify", *args)
+    assert out.exit_code == 0 and "claude_code_version: 2.1.351 (Claude Code) -> 3.0.0 (Claude Code)" in out.output
+
+
+def test_the_cli_verify_exits_1_with_a_mismatch_for_a_deleted_leak_audit(tmp_path, proc, monkeypatch):
+    env = make_env(tmp_path)
+    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
+    args = ["--study", str(env.study), "--private", str(env.private), "--probes-dir", str(env.probes)]
+    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
+    assert run("freeze", *args).exit_code == 0
+    (env.private / "leak-audit.json").unlink()
+    bad = run("verify", *args)
+    assert bad.exit_code == 1 and "E-FREEZE-MISMATCH" in bad.output
+    assert "missing leak-audit.json [cases]" in bad.output and "E-NO-LEAK-AUDIT" not in bad.output
+
+
+# ---------------------------------------------------------------- layer and registry
+
+
+def test_the_real_scorer_closure_holds_no_live_module():
+    closure = freeze.scorer_closure(REAL)
+    leaf = {name.rpartition(".")[2] for name in closure}
+    assert {"score", "judge", "cases", "calls", "stats", "leak", "contract", "_proc"} <= leaf
+    assert not leaf & {"runner", "evidence", "proxy", "case_audit"}
+    assert all(n.startswith("superclaude.cli.review.decide") for n in closure)
+
+
+def test_freeze_imports_no_live_module_and_no_subprocess():
+    names = set()
+    for node in ast.walk(ast.parse(Path(freeze.__file__).read_text(encoding="utf-8"))):
+        if isinstance(node, ast.Import):
+            names.update(a.name for a in node.names)
+        elif isinstance(node, ast.ImportFrom):
+            names.add(node.module or "")
+            names.update(f"{node.module}.{a.name}" for a in node.names)
+            assert node.level == 0
+    pkg = "superclaude.cli.review.decide.eval"
+    live = {f"{pkg}.{m}" for m in ("runner", "evidence", "proxy", "case_audit")}
+    assert not names & (live | {"subprocess", "superclaude.cli.pipeline.process"})
+    assert "run_readonly" in Path(freeze.__file__).read_text(encoding="utf-8")
+    compile(freeze.ENTRY_SOURCE, "frozen_entry.py", "exec")
+
+
+def test_the_key_openers_are_registered_and_not_on_the_model_input_path():
+    for name in ("freeze_study", "verify_study", "collect_case_items", "_hmac_file"):
+        dotted = f"{freeze.__name__}.{name}"
+        assert dotted in cases.KEY_OPENERS and callable(getattr(freeze, name))
+        assert dotted not in cases.MODEL_INPUT_PATH
+
+
+# ---------------------------------------------------------------- frozen-copy execution
+
+
+def run_entry(entry: Path, *args: str, cwd: Path) -> dict:
+    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "VIRTUAL_ENV", "PYTHONHOME")}
+    done = subprocess.run(
+        ["uv", "run", "--no-project", "python", str(entry), *args],
+        cwd=cwd, env=env, capture_output=True, text=True, timeout=300,
+    )  # fmt: skip
+    assert done.returncode == 0, done.stderr
+    return json.loads(done.stdout.strip().splitlines()[-1])
+
+
+def score_args(study: Path, public: Path) -> list[str]:
+    return [
+        "score", "--study", str(study), "--freeze-root", syn.FREEZE_ROOT,
+        "--calibration-passed", "--isolation-ok", "--public-dir", str(public),
+        "--now", "2026-02-02T00:00:00Z",
+    ]  # fmt: skip
+
+
+def score_study(root: Path) -> Path:
+    return syn.make_study(
+        root, n_cases=2, arms=("v0-t1b",), picks={}, plan_file=True,
+        verdicts={(1, "o1-vs-o3"): syn.agree("o1")},
+    )  # fmt: skip
+
+
+@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not on PATH")
+def test_the_frozen_copy_runs_unchanged_after_the_repository_copy_is_edited(tmp_path, proc):
+    env = make_env(tmp_path / "w")
+    do_freeze(env)
+    entry = env.private / "frozen" / "frozen_entry.py"
+    frozen_dir = (env.private / "frozen").resolve()
+
+    first = run_entry(entry, *score_args(score_study(tmp_path / "a"), tmp_path / "a-pub"), cwd=tmp_path)
+    # Break the repository copy of a scorer and of the entry's own sibling after the freeze.
+    stats = env.pkg / EVAL / "stats.py"
+    stats.write_text('raise RuntimeError("the repository copy was edited after freeze")\n' + stats.read_text())
+    second = run_entry(entry, *score_args(score_study(tmp_path / "b"), tmp_path / "b-pub"), cwd=tmp_path)
+
+    assert second["scores"] == first["scores"] and first["scores"]["schema"] == "decide-eval-scores/2"
+    assert first["scores"]["freeze_root"] == syn.FREEZE_ROOT
+    for out in (first, second):
+        files = [Path(m).resolve() for m in out["modules"]]
+        assert len(files) >= 8 and all(f.is_relative_to(frozen_dir) for f in files), files
+        assert Path(out["frozen_dir"]).resolve() == frozen_dir
+    # The frozen copy is the hashed file: it is still the pre-edit text, and verify passes.
+    assert "raise RuntimeError" not in (env.private / STATS_FROZEN).read_text()
+    assert do_verify(env)["root"]  # verify hashes the frozen copy, so the source edit is no mismatch
+    assert not list(frozen_dir.rglob("__pycache__"))
+    # The same scores come out of the repository code at freeze time.
+    from superclaude.cli.review.decide.eval import score
+
+    direct = score.score_study(
+        score_study(tmp_path / "c"), syn.FREEZE_ROOT, calibration_passed=True,
+        isolation_ok=True, public_dir=tmp_path / "c-pub", now="2026-02-02T00:00:00Z",
+    )  # fmt: skip
+    assert json.loads(json.dumps(direct)) == first["scores"]
+
+
+@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not on PATH")
+def test_the_entry_lists_its_modules_from_the_frozen_folder(tmp_path, proc):
+    env = make_env(tmp_path / "w")
+    do_freeze(env)
+    out = run_entry(env.private / "frozen" / "frozen_entry.py", "modules", cwd=tmp_path)
+    frozen_dir = (env.private / "frozen").resolve()
+    assert out["modules"] and all(Path(m).resolve().is_relative_to(frozen_dir) for m in out["modules"])

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/eval/freeze.py b/src/superclaude/cli/review/decide/eval/freeze.py
index bcd6b9695..56d46177f 100644
--- a/src/superclaude/cli/review/decide/eval/freeze.py
+++ b/src/superclaude/cli/review/decide/eval/freeze.py
@@ -157,11 +157,16 @@ if __name__ == "__main__":
 
 
 class FreezeError(Exception):
-    """A refused freeze or verify; `code` is the label printed on exit 1."""
+    """A refused freeze or verify; `code` is the label printed on exit 1.
 
-    def __init__(self, message: str, code: str = "E-FREEZE") -> None:
+    `line` is the ready-made, content-free `verify` problem line for the one item the error is
+    about, when the item's own name must not be printed (a private file with a non-opaque name).
+    """
+
+    def __init__(self, message: str, code: str = "E-FREEZE", *, line: str | None = None) -> None:
         super().__init__(message)
         self.code = code
+        self.line = line
 
 
 def _die(exc: FreezeError) -> NoReturn:
@@ -169,6 +174,39 @@ def _die(exc: FreezeError) -> NoReturn:
     sys.exit(1)
 
 
+# `verify` turns a FreezeError about one item into an E-FREEZE-MISMATCH line; these two are not
+# about an item and stay as they are.
+_VERIFY_KEEP = ("E-STUDY-KEY", "E-PRIVATE-ROOT")
+# What `verify` could not rebuild: ((group, item id), problem line).
+Lost = list[tuple[tuple[str, str], str]]
+
+
+def _lose(lost: Lost | None, group: str, item_id: str, exc: FreezeError) -> None:
+    """Strict (`lost` is None, the `freeze` path): the error escapes with its own code.
+    Lenient (`verify`): the item is recorded as one problem line, never its content."""
+    if lost is None or exc.code in _VERIFY_KEEP:
+        raise exc
+    cause = exc.__cause__
+    if cause is None or isinstance(cause, FileNotFoundError):
+        state = "missing"
+    elif isinstance(cause, (ValueError, cases.CaseError)):
+        state = "changed"  # present but not valid JSON
+    else:
+        state = "unreadable"
+    lost.append(((group, item_id), exc.line or f"{state} {item_id} [{group}]"))
+
+
+def _build(
+    lost: Lost | None, group: str, item_id: str, make: Any, *args: Any
+) -> list[dict[str, str]]:
+    """`[make(*args)]`, or `[]` when `verify` could not build the item (recorded in `lost`)."""
+    try:
+        return [make(*args)]
+    except FreezeError as exc:
+        _lose(lost, group, item_id, exc)
+        return []
+
+
 # ---------------------------------------------------------------- hashing
 
 
@@ -207,6 +245,11 @@ def _value_item(item_id: str, group: str, value: Any) -> dict[str, str]:
     return _item(item_id, group, sha256_json(value), "sha256-json")
 
 
+def _json_item(path: Path, item_id: str, group: str) -> dict[str, str]:
+    """A committed JSON file: sha256 of its canonical form."""
+    return _value_item(item_id, group, _read_json(path, item_id))
+
+
 def _hmac_file(
     key: bytes, path: Path, item_id: str, group: str
 ) -> dict[str, str]:
@@ -219,6 +262,7 @@ def _hmac_file(
         raise FreezeError(
             f"a private file name is not an opaque id (name sha256 {tag}...)",
             "E-FREEZE-INPUT",
+            line=f"unlisted file with name sha256 {tag}... [{group}]",
         )
     try:
         data = path.read_bytes()
@@ -516,24 +560,33 @@ def _check_v0_copies(pkg: Path, repo: Path) -> None:
 
 
 def collect_case_items(
-    key: bytes, case_root: Path, private: Path, cfg: dict[str, Any]
+    key: bytes,
+    case_root: Path,
+    private: Path,
+    cfg: dict[str, Any],
+    lost: Lost | None = None,
 ) -> tuple[list[dict[str, str]], dict[str, Any]]:
     """The `cases` group and its counts. Key opener: it reads `keys/` to hash it.
 
     Public files, excerpt files, key files, prebuilt requests, the case order, `E` and the
-    exclusion counts, and `leak-audit.json` (`E-NO-LEAK-AUDIT` when it is missing).
+    exclusion counts, and `leak-audit.json` (`E-NO-LEAK-AUDIT` when it is missing). With a
+    `lost` list (the `verify` path) an item that cannot be built goes into it instead.
     """
     g = "cases"
     audit = private / LEAK_AUDIT
-    if not audit.is_file():
-        raise FreezeError(
-            f"{LEAK_AUDIT} is missing in the private root; run eval case-audit",
-            "E-NO-LEAK-AUDIT",
-        )
+    has_audit = audit.is_file()
+    if not has_audit:
+        _lose(
+            lost, g, LEAK_AUDIT,
+            FreezeError(
+                f"{LEAK_AUDIT} is missing in the private root; run eval case-audit",
+                "E-NO-LEAK-AUDIT",
+            ),
+        )  # fmt: skip
     publics = sorted((case_root / "cases").glob("*.public.json"))
     ids = [p.name[: -len(".public.json")] for p in publics]
     if not ids:
-        raise FreezeError("the study has no case files", "E-NO-CASES")
+        _lose(lost, g, "cases/*.public.json", FreezeError("the study has no case files", "E-NO-CASES"))
     items: list[dict[str, str]] = []
     for sub, pattern in (
         ("cases", "*.public.json"),
@@ -544,8 +597,9 @@ def collect_case_items(
         for path in sorted((case_root / sub).glob(pattern)):
             if path.is_file():
                 rel = path.relative_to(case_root).as_posix()
-                items.append(_hmac_file(key, path, rel, g))
-    items.append(_hmac_file(key, audit, LEAK_AUDIT, g))
+                items += _build(lost, g, rel, _hmac_file, key, path, rel, g)
+    if has_audit:
+        items += _build(lost, g, LEAK_AUDIT, _hmac_file, key, audit, LEAK_AUDIT, g)
     order = cfg.get("case_order")
     order = [str(c) for c in order] if isinstance(order, list) else ids
     items.append(
@@ -553,7 +607,11 @@ def collect_case_items(
             "case_order", g, hmac.new(key, canon(order), hashlib.sha256).hexdigest(), "hmac-sha256-json"
         )
     )
-    counts = _counts(private, cfg, len(ids))
+    try:
+        counts = _counts(private, cfg, len(ids))
+    except FreezeError as exc:
+        _lose(lost, g, "counts", exc)
+        return items, {}
     items.append(_value_item("counts", g, counts))
     return items, counts
 
@@ -572,19 +630,28 @@ def _counts(private: Path, cfg: dict[str, Any], n: int) -> dict[str, Any]:
     if excluded.is_file():
         for line in excluded.read_text(encoding="utf-8").splitlines():
             if line.strip():
-                rule = json.loads(line).get("rule")
-                if not (isinstance(rule, str) and _RULE_RE.fullmatch(rule)):
-                    raise FreezeError("excluded.jsonl: a row has no usable rule id", "E-FREEZE-INPUT")
+                try:
+                    rule = json.loads(line).get("rule")
+                    if not (isinstance(rule, str) and _RULE_RE.fullmatch(rule)):
+                        raise ValueError("no usable rule id")
+                except (ValueError, AttributeError) as exc:
+                    raise FreezeError("excluded.jsonl: a row has no usable rule id", "E-FREEZE-INPUT") from exc
                 rules[rule] += 1
     return {"E": e, "n": n, "exclusions": dict(sorted(rules.items()))}
 
 
 def collect_scorer_items(
-    key: bytes, study: Path, private: Path, probes: Path, cfg: dict[str, Any]
+    key: bytes,
+    study: Path,
+    private: Path,
+    probes: Path,
+    cfg: dict[str, Any],
+    lost: Lost | None = None,
 ) -> list[dict[str, str]]:
     """The `scorers` group: the frozen modules, prompts and entry script, every calibration
     probe, the judge ids and settings, and `analysis-plan.md` (bootstrap seed and every
-    threshold, `wide_margin_bad_ratio` and `wide_margin_consistency` included)."""
+    threshold, `wide_margin_bad_ratio` and `wide_margin_consistency` included). With a
+    `lost` list (the `verify` path) an item that cannot be built goes into it instead."""
     g = "scorers"
     frozen = private / FROZEN
     items: list[dict[str, str]] = []
@@ -592,29 +659,42 @@ def collect_scorer_items(
         if path.suffix in (".py", ".md") and "__pycache__" not in path.parts:
             if path.name == CHAIR_NAME:
                 continue  # hashed with each panel arm instead
-            items.append(_plain_file(path, path.relative_to(private).as_posix(), g))
-    items.append(_plain_file(frozen / ENTRY_FILE, f"{FROZEN}/{ENTRY_FILE}", g))
+            rel = path.relative_to(private).as_posix()
+            items += _build(lost, g, rel, _plain_file, path, rel, g)
+    entry = f"{FROZEN}/{ENTRY_FILE}"
+    items += _build(lost, g, entry, _plain_file, frozen / ENTRY_FILE, entry, g)
     if probes.is_dir():
         for path in sorted(probes.glob("*.json")):
-            items.append(_hmac_file(key, path, f"probes/{path.name}", g))
+            pid = f"probes/{path.name}"
+            items += _build(lost, g, pid, _hmac_file, key, path, pid, g)
     elif not cfg.get("pilot"):
-        raise FreezeError("no calibration probes folder", "E-NO-PROBES")
+        _lose(lost, g, "probes/", FreezeError("no calibration probes folder", "E-NO-PROBES"))
     plan = study / "analysis-plan.md"
-    if not plan.is_file():
-        raise FreezeError("analysis-plan.md is missing", "E-NO-PLAN")
-    items.append(_plain_file(plan, "study/analysis-plan.md", g))
+    if plan.is_file():
+        items += _build(lost, g, "study/analysis-plan.md", _plain_file, plan, "study/analysis-plan.md", g)
+    else:
+        _lose(lost, g, "study/analysis-plan.md", FreezeError("analysis-plan.md is missing", "E-NO-PLAN"))
     judges = cfg.get("judges")
     if judges is None and not cfg.get("pilot"):
-        raise FreezeError("study.json holds no judges (ids and launch settings)", "E-FREEZE-INPUT")
-    items.append(_value_item("study.json#judges", g, judges))
+        _lose(
+            lost, g, "study.json#judges",
+            FreezeError("study.json holds no judges (ids and launch settings)", "E-FREEZE-INPUT"),
+        )  # fmt: skip
+    else:
+        items.append(_value_item("study.json#judges", g, judges))
     return items
 
 
 def collect_arm_items(
-    study: Path, private: Path, cfg: dict[str, Any], arms: list[dict[str, Any]]
+    study: Path,
+    private: Path,
+    cfg: dict[str, Any],
+    arms: list[dict[str, Any]],
+    lost: Lost | None = None,
 ) -> list[dict[str, str]]:
     """One group per arm: the arm entry, its resolution and template, the frozen v0 prompt,
-    the chair paragraph (panel arms) and `repeats`."""
+    the chair paragraph (panel arms) and `repeats`. With a `lost` list (the `verify` path) an
+    item that cannot be built goes into it instead."""
     frozen = private / FROZEN
     items: list[dict[str, str]] = []
     for arm in arms:
@@ -622,25 +702,35 @@ def collect_arm_items(
         items.append(_value_item(f"arms.json#{aid}", g, arm))
         items.append(_value_item("study.json#repeats", g, cfg.get("repeats", 3)))
         if arm.get("panel_template"):
-            resolved = _read_json(study / "resolved" / f"{aid}.json", f"resolved/{aid}.json")
-            items.append(_value_item(f"resolved/{aid}.json", g, resolved))
-            items.append(_plain_file(frozen / "templates" / f"{aid}.json", f"{FROZEN}/templates/{aid}.json", g))
+            rid, tid = f"resolved/{aid}.json", f"{FROZEN}/templates/{aid}.json"
+            items += _build(lost, g, rid, _json_item, study / "resolved" / f"{aid}.json", rid, g)
+            items += _build(lost, g, tid, _plain_file, frozen / "templates" / f"{aid}.json", tid, g)
         if arm["kind"] in ("v0", "v0-panel"):
-            items.append(_plain_file(frozen / "v0-prompt.md", f"{FROZEN}/v0-prompt.md", g))
+            vid = f"{FROZEN}/v0-prompt.md"
+            items += _build(lost, g, vid, _plain_file, frozen / "v0-prompt.md", vid, g)
         if arm["kind"] == "v0-panel":
             chair = frozen / "superclaude/cli/review/decide/eval/data" / CHAIR_NAME
-            items.append(_plain_file(chair, chair.relative_to(private).as_posix(), g))
+            cid = chair.relative_to(private).as_posix()
+            items += _build(lost, g, cid, _plain_file, chair, cid, g)
     return items
 
 
 def collect_items(
-    key: bytes, study: Path, private: Path, probes: Path, cfg: dict[str, Any], arms: list[dict[str, Any]]
+    key: bytes,
+    study: Path,
+    private: Path,
+    probes: Path,
+    cfg: dict[str, Any],
+    arms: list[dict[str, Any]],
+    lost: Lost | None = None,
 ) -> tuple[list[dict[str, str]], dict[str, Any]]:
-    case_items, counts = collect_case_items(key, _case_root(private, cfg), private, cfg)
+    """Every item and the counts. `freeze` calls it without `lost`: the first refusal escapes
+    with its own code. `verify` passes a list and gets each item it cannot build in it."""
+    case_items, counts = collect_case_items(key, _case_root(private, cfg), private, cfg, lost)
     items = [
         *case_items,
-        *collect_scorer_items(key, study, private, probes, cfg),
-        *collect_arm_items(study, private, cfg, arms),
+        *collect_scorer_items(key, study, private, probes, cfg, lost),
+        *collect_arm_items(study, private, cfg, arms, lost),
     ]
     items.sort(key=lambda i: (i["group"], i["path_or_opaque_id"]))
     return items, counts
@@ -842,6 +932,11 @@ def check_committed(study: Path, private: Path, cfg: dict[str, Any]) -> None:
         )
 
 
+def _differs(exc: FreezeError) -> FreezeError:
+    """A verify-time input problem as the mismatch it is (the message names no content)."""
+    return FreezeError(f"1 item(s) differ from {MANIFEST}:\n  {exc}", "E-FREEZE-MISMATCH")
+
+
 def verify_study(
     study_dir: str | os.PathLike[str],
     private_dir: str | os.PathLike[str] | None = None,
@@ -855,10 +950,13 @@ def verify_study(
     """Recompute every item (private ones by HMAC) and compare with `freeze.json`.
 
     Returns `{"root", "study_id", "environment_changes"}` on a match; raises `FreezeError`
-    `E-FREEZE-MISMATCH` naming the differing ids otherwise. An environment fact that
-    changed is returned in `environment_changes` and never fails. With `require_committed`
-    it also runs `check_committed`; without it commit time is not looked at.
-    Key opener: it hashes key files.
+    `E-FREEZE-MISMATCH` naming the differing ids otherwise, every one in one run. An item
+    that was deleted, made unreadable or made invalid JSON after the freeze is a `missing`,
+    `unreadable` or `changed` line, never one of the freeze-time codes (`E-NO-LEAK-AUDIT`,
+    `E-FREEZE-INPUT`, ...). Only `E-STUDY-KEY` and `E-PRIVATE-ROOT` keep their own codes.
+    An environment fact that changed is returned in `environment_changes` and never fails.
+    With `require_committed` it also runs `check_committed`; without it commit time is not
+    looked at. Key opener: it hashes key files.
     """
     study = Path(study_dir)
     private = Path(private_dir) if private_dir else study
@@ -870,14 +968,26 @@ def verify_study(
     stored = _read_json(study / MANIFEST, MANIFEST)
     if not (isinstance(stored, dict) and stored.get("schema") == SCHEMA):
         raise FreezeError(f"{MANIFEST} is not a {SCHEMA} manifest", "E-FREEZE-MISMATCH")
-    cfg = _study_cfg(study)
-    arms = load_arms(study)
+    try:
+        cfg = _study_cfg(study)
+        arms = load_arms(study)
+    except FreezeError as exc:
+        raise _differs(exc) from exc
     key = _load_key(private, create=False)
-    items, counts = collect_items(key, study, private, probes, cfg, arms)
-    problems = []
+    lost: Lost = []
+    try:
+        items, _ = collect_items(key, study, private, probes, cfg, arms, lost)
+    except FreezeError as exc:  # not about one item (a bad case_dir): still a mismatch
+        if exc.code in _VERIFY_KEEP:
+            raise
+        raise _differs(exc) from exc
+    problems = [line for _, line in lost]
+    gone = {k for k, _ in lost}
     old = {(i["group"], i["path_or_opaque_id"]): (i["digest"], i["digest_kind"]) for i in stored["items"]}
     new = {(i["group"], i["path_or_opaque_id"]): (i["digest"], i["digest_kind"]) for i in items}
     for k in sorted(set(old) | set(new)):
+        if k in gone:
+            continue
         if k not in new:
             problems.append(f"missing {k[1]} [{k[0]}]")
         elif k not in old:
@@ -956,7 +1066,8 @@ def verify_main(args: list[str]) -> None:
     """`verify --study <dir> [--private <dir>] [--probes-dir <dir>] [--require-committed]`.
 
     Exit 0 on a match (prints the root and any environment change), 1 with
-    `E-FREEZE-MISMATCH` (or `E-PRIVATE-ROOT`, `E-NOT-COMMITTED`, `E-FREEZE-ORDER`), 2 on usage.
+    `E-FREEZE-MISMATCH` (also for a deleted or invalid input; or `E-STUDY-KEY`,
+    `E-PRIVATE-ROOT`, `E-NOT-COMMITTED`, `E-FREEZE-ORDER`), 2 on usage.
     """
     parser = _parser("verify")
     parser.add_argument("--require-committed", action="store_true")
diff --git a/tests/review/decide/eval/test_freeze.py b/tests/review/decide/eval/test_freeze.py
index fa11a7736..5dbb9092f 100644
--- a/tests/review/decide/eval/test_freeze.py
+++ b/tests/review/decide/eval/test_freeze.py
@@ -472,6 +472,147 @@ def test_verify_needs_the_study_key(frozen):
     with pytest.raises(freeze.FreezeError) as exc:
         do_verify(env)
     assert code_of(exc) == "E-STUDY-KEY"
+    (env.private / "study.key").write_bytes(b"short")  # a key that is not 32 bytes keeps its code too
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_verify(env)
+    assert code_of(exc) == "E-STUDY-KEY"
+
+
+# A deleted, unreadable or invalid input after the freeze is an E-FREEZE-MISMATCH line that
+# names the item, never one of the freeze-time codes (E-NO-LEAK-AUDIT, E-FREEZE-INPUT, ...).
+INVALID = "{not json, SECRETWORD"
+
+
+def t_audit_deleted(e):
+    (e.private / "leak-audit.json").unlink()
+
+
+def t_audit_invalid(e):
+    put(e.private / "leak-audit.json", INVALID)
+
+
+def t_key_invalid(e):
+    put(e.private / "keys/c01.key.json", INVALID)
+
+
+def t_scorer_deleted(e):
+    (e.private / STATS_FROZEN).unlink()
+
+
+def t_entry_deleted(e):
+    (e.private / "frozen/frozen_entry.py").unlink()
+
+
+def t_template_deleted(e):
+    (e.private / "frozen/templates/panel-small3.json").unlink()
+
+
+def t_resolved_deleted(e):
+    (e.study / "resolved/panel-small3.json").unlink()
+
+
+def t_resolved_invalid(e):
+    put(e.study / "resolved/panel-small3.json", INVALID)
+
+
+def t_plan_deleted(e):
+    (e.study / "analysis-plan.md").unlink()
+
+
+def t_probes_gone(e):
+    shutil.rmtree(e.probes)
+
+
+def t_cases_gone(e):
+    shutil.rmtree(e.private / "cases")
+
+
+def t_judges_gone(e):
+    edit_json(e.study / "study.json", lambda c: c.pop("judges"))
+
+
+def t_exclusions_invalid(e):
+    put(e.private / "excluded.jsonl", INVALID + "\n")
+
+
+def t_study_deleted(e):
+    (e.study / "study.json").unlink()
+
+
+def t_arms_deleted(e):
+    (e.study / "arms.json").unlink()
+
+
+@pytest.mark.parametrize(
+    ("tamper", "line"),
+    [
+        (t_audit_deleted, "missing leak-audit.json [cases]"),
+        (t_audit_invalid, "changed leak-audit.json [cases]"),
+        (t_key_invalid, "changed keys/c01.key.json [cases]"),
+        (t_scorer_deleted, f"missing {STATS_FROZEN} [scorers]"),
+        (t_entry_deleted, "missing frozen/frozen_entry.py [scorers]"),
+        (t_template_deleted, "missing frozen/templates/panel-small3.json [arm:panel-small3]"),
+        (t_resolved_deleted, "missing resolved/panel-small3.json [arm:panel-small3]"),
+        (t_resolved_invalid, "changed resolved/panel-small3.json [arm:panel-small3]"),
+        (t_plan_deleted, "missing study/analysis-plan.md [scorers]"),
+        (t_probes_gone, "missing probes/p01.json [scorers]"),
+        (t_cases_gone, "missing cases/c01.public.json [cases]"),
+        (t_judges_gone, "missing study.json#judges [scorers]"),
+        (t_exclusions_invalid, "changed counts [cases]"),
+        (t_study_deleted, "study.json is missing or not valid JSON"),
+        (t_arms_deleted, "arms.json is missing or not valid JSON"),
+    ],
+    ids=lambda v: v.__name__ if callable(v) else None,
+)
+def test_verify_gives_a_mismatch_naming_the_item_for_a_deleted_or_invalid_input(frozen, tamper, line):
+    env, _ = frozen
+    tamper(env)
+    text = mismatch(env)
+    assert line in text
+    assert "secretword" not in text.lower() and KEY.hex() not in text  # names only, no content
+
+
+def test_verify_lists_every_unbuildable_item_in_one_run(frozen):
+    env, _ = frozen
+    for tamper in (t_audit_deleted, t_key_invalid, t_resolved_deleted, t_plan_deleted, t_entry_deleted):
+        tamper(env)
+    edit_json(env.private / "cases/c02.public.json", lambda c: c.update(cutoff_at="2026-02-02T00:00:00Z"))
+    text = mismatch(env)
+    for line in (
+        "missing leak-audit.json [cases]",
+        "changed keys/c01.key.json [cases]",
+        "missing resolved/panel-small3.json [arm:panel-small3]",
+        "missing study/analysis-plan.md [scorers]",
+        "missing frozen/frozen_entry.py [scorers]",
+        "changed cases/c02.public.json [cases]",
+    ):
+        assert text.count(line) == 1, line  # each item once, a lost item is not also reported by the diff
+    assert text.startswith("6 item(s) differ from freeze.json")
+
+
+def test_verify_names_a_private_file_with_a_non_opaque_name_only_by_a_hash(frozen):
+    env, _ = frozen
+    put(env.private / "keys/the-owner-said-yes.txt", "x")
+    text = mismatch(env)
+    assert "unlisted file with name sha256 " in text and "[cases]" in text
+    assert "owner" not in text and "yes" not in text
+
+
+def test_freeze_keeps_the_specific_codes_where_verify_says_mismatch(tmp_path, proc):
+    env = make_env(tmp_path)
+    (env.private / "leak-audit.json").unlink()
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-NO-LEAK-AUDIT"
+    # The collectors alone (no `lost` list, the freeze path) refuse with their own codes too.
+    args = (KEY, env.study, env.private, env.probes, json.loads((env.study / "study.json").read_text()))
+    arms = freeze.load_arms(env.study)
+    with pytest.raises(freeze.FreezeError) as exc:
+        freeze.collect_items(*args, arms)
+    assert code_of(exc) == "E-NO-LEAK-AUDIT"
+    lost: freeze.Lost = []
+    freeze.collect_items(*args, arms, lost)  # the verify path records it instead
+    assert "missing leak-audit.json [cases]" in [line for _, line in lost]
 
 
 def test_an_environment_change_is_reported_and_never_fails_verify(frozen, proc):
@@ -806,6 +947,18 @@ def test_the_cli_prints_environment_changes_and_exits_0(tmp_path, proc, monkeypa
     assert out.exit_code == 0 and "claude_code_version: 2.1.351 (Claude Code) -> 3.0.0 (Claude Code)" in out.output
 
 
+def test_the_cli_verify_exits_1_with_a_mismatch_for_a_deleted_leak_audit(tmp_path, proc, monkeypatch):
+    env = make_env(tmp_path)
+    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
+    args = ["--study", str(env.study), "--private", str(env.private), "--probes-dir", str(env.probes)]
+    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
+    assert run("freeze", *args).exit_code == 0
+    (env.private / "leak-audit.json").unlink()
+    bad = run("verify", *args)
+    assert bad.exit_code == 1 and "E-FREEZE-MISMATCH" in bad.output
+    assert "missing leak-audit.json [cases]" in bad.output and "E-NO-LEAK-AUDIT" not in bad.output
+
+
 # ---------------------------------------------------------------- layer and registry
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T11.AC1 at=src/superclaude/cli/review/decide/eval/freeze.py:528 anchor="exits 1 with `E-FREEZE-MISMATCH` and the differing paths or opaque ids otherwise" chk=n,n,n,y family=verify-error-code fix=in verify_study turn any FreezeError raised while recomputing items (except E-STUDY-KEY and E-PRIVATE-ROOT) into an E-FREEZE-MISMATCH line naming the missing, unreadable or invalid item, and add tests that delete leak-audit.json and make a key file invalid JSON after freeze first=A1 origin=new: verify recomputes through collect_items, which raises E-NO-LEAK-AUDIT, E-NO-CASES, E-NO-PROBES, E-NO-PLAN or E-FREEZE-INPUT for a removed or invalid input, so a deleted or corrupted input does not give E-FREEZE-MISMATCH naming the item
Saved-probe re-check hit locations (may be empty): probe verify-error-code hits:
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:231:        raise FreezeError(f"{what} is missing or not valid JSON", "E-FREEZE-INPUT") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:239:        raise FreezeError(f"cannot read {item_id}", "E-FREEZE-INPUT") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:262:        raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:264:            "E-FREEZE-INPUT",
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:270:        raise FreezeError(f"cannot read {item_id}", "E-FREEZE-INPUT") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:276:            raise FreezeError(f"{item_id} is not valid JSON", "E-FREEZE-INPUT") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:287:            raise FreezeError(f"{KEY_FILE} is not 32 bytes", "E-STUDY-KEY")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:290:        raise FreezeError(f"{KEY_FILE} is missing in the private root", "E-STUDY-KEY")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:318:        raise FreezeError("study.json needs a study_id", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:326:        raise FreezeError("arms.json holds no arms", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:331:            raise FreezeError("arms.json: a missing, bad or duplicate arm_id", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:334:            raise FreezeError(f"arm {aid}: kind must be one of {', '.join(ARM_KINDS)}", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:337:            raise FreezeError(f"arm {aid}: panel_template is required", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:348:        raise FreezeError("study.json: case_dir must be a plain folder name", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:359:    raise FreezeError(f"panel template not found: {ref}", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:392:        raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:399:        raise FreezeError(f"panel resolve gave no JSON for arm {arm['arm_id']}", "E-RESOLVE") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:402:        raise FreezeError(f"panel resolve gave no reviewers for arm {arm['arm_id']}", "E-RESOLVE")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:491:            raise FreezeError(f"scorer module {name} not found", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:512:                    raise FreezeError(f"{name} imports {dotted}, which a frozen copy cannot hold", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:548:        raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:553:        raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:572:    exclusion counts, and `leak-audit.json` (`E-NO-LEAK-AUDIT` when it is missing). With a
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:583:                "E-NO-LEAK-AUDIT",
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:589:        _lose(lost, g, "cases/*.public.json", FreezeError("the study has no case files", "E-NO-CASES"))
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:626:            raise FreezeError("E is unknown: put an integer E in study.json", "E-FREEZE-INPUT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:638:                    raise FreezeError("excluded.jsonl: a row has no usable rule id", "E-FREEZE-INPUT") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:671:        _lose(lost, g, "probes/", FreezeError("no calibration probes folder", "E-NO-PROBES"))
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:676:        _lose(lost, g, "study/analysis-plan.md", FreezeError("analysis-plan.md is missing", "E-NO-PLAN"))
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:681:            FreezeError("study.json holds no judges (ids and launch settings)", "E-FREEZE-INPUT"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:758:        raise FreezeError(f"manifest is not hash-only: {why}", "E-COMMITTED-VIEW")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:776:        raise FreezeError("manifest lacks a required field", "E-COMMITTED-VIEW") from exc
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:840:    a missing `leak-audit.json` (`E-NO-LEAK-AUDIT`), a study already frozen
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:851:        raise FreezeError("the study is already frozen; a change needs a new study id", "E-ALREADY-FROZEN")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:857:        raise FreezeError(f"{LEAK_AUDIT} is missing in the private root; run eval case-audit", "E-NO-LEAK-AUDIT")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:910:            raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:922:        raise FreezeError(f"{where} is modified or not tracked; commit it first", "E-NOT-COMMITTED")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:925:        raise FreezeError(f"{where} is not committed", "E-NOT-COMMITTED")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:928:        raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:955:    `unreadable` or `changed` line, never one of the freeze-time codes (`E-NO-LEAK-AUDIT`,
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:956:    `E-FREEZE-INPUT`, ...). Only `E-STUDY-KEY` and `E-PRIVATE-ROOT` keep their own codes.
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:970:        raise FreezeError(f"{MANIFEST} is not a {SCHEMA} manifest", "E-FREEZE-MISMATCH")
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:1003:        raise FreezeError(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py:1038:    refusal (`E-NO-LEAK-AUDIT`, `E-V0-PROMPT`, `E-ALREADY-FROZEN`, `E-PRIVATE-ROOT`, ...),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:482:# names the item, never one of the freeze-time codes (E-NO-LEAK-AUDIT, E-FREEZE-INPUT, ...).
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:606:    assert code_of(exc) == "E-NO-LEAK-AUDIT"
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:612:    assert code_of(exc) == "E-NO-LEAK-AUDIT"
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:669:    assert code_of(exc) == "E-NO-LEAK-AUDIT"
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:740:        (m_no_e, "E-FREEZE-INPUT"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:741:        (m_no_judges, "E-FREEZE-INPUT"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:742:        (m_no_probes, "E-NO-PROBES"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:743:        (m_no_plan, "E-NO-PLAN"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:744:        (m_no_cases, "E-NO-CASES"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:745:        (m_odd_name, "E-FREEZE-INPUT"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:746:        (m_outside_import, "E-FREEZE-INPUT"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:747:        (m_bad_arm_kind, "E-FREEZE-INPUT"),
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py:959:    assert "missing leak-audit.json [cases]" in bad.output and "E-NO-LEAK-AUDIT" not in bad.output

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
