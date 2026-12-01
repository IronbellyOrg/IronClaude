15985c4327b658668ccc6c2dfc15154564467d3a
Review one task for spec compliance.

Task brief: ## Task 9: Add the `classify` subcommand to `estimate_lookup.py`

Depends on: Task 8

Add `classify --in <run output> --repo <owner/repo> --root <repo root>` to `scripts/estimate_lookup.py`: load and validate the registry at the constants block's `registry_path` (entries with non-empty name, capability, boundary and prefix list, an `ignore` list, `restates` links; FR-29), classify the predicted paths of the validated pieces with the same rules as `src/superclaude/cli/estimate/classify_paths.py` (ignore list first, longest prefix, `unmapped:<top folder>`, a `restates` path counts 0 only when a listed source is also touched), and return `{entries, count, complex, word, basis_hint}`; zero predicted paths gives `not-complex` and `no predicted paths` while a failed discovery never does (FR-31); no registry gives `no subsystem registry for <repo>` and no structural result (FR-30); the word is `complex` when two or more entries are touched or a security or data-migration flag is set, else `not-complex`. The script is standalone, so the classification code is a small copy of the package rules, and a test in `tests/skills/test_issue_estimate_lookup.py` runs both on the 50 records of `.dev/estimation/dataset/4ee616f7a807/dataset.jsonl` that have a linked pull request (a `subsystems.paths` list; skipped when absent) and requires identical entries and word.

Acceptance criteria:
- T9.AC1: Tests pass for one folder under one entry (count 1), a source with its test, sync copy and plugin mirror (count 1), two entries in one folder (count 2), an unmapped path, a `restates` path with and without a listed source, a missing registry, an invalid registry (an empty name fails validation), zero predicted paths, and a security-flagged input.
- T9.AC2: The cross-check against the package classifier gives zero differences over the 50 records of `.dev/estimation/dataset/4ee616f7a807/dataset.jsonl` that have a linked pull request (a `subsystems.paths` list). A separate test covers the 5 records whose `subsystems.basis` is `no-linked-pr`: the script gives `not-complex` with `no predicted paths` while the package classifier gives no structural word.
- T9.AC3: The script still passes the write-verb and source-path checks of Task 8, and `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 15985c4327b658668ccc6c2dfc15154564467d3a
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index fa69b166f..8116e8802 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -4,12 +4,19 @@
 Standard library only, Python 3.10, no network, no git. Wave 4 of the claim
 runs this script on the estimate agent's ``output.md``, so the piece grammar and
 the exact total of the design (sections 3.5 and 4) are tested code, not prose.
-Later subcommands (``classify``, ``apply``) are added to the same ``main()``.
+The later subcommand ``apply`` is added to the same ``main()``.
 
 Usage:
     estimate_lookup.py validate-breakdown --in <run output>
         Read the estimate agent's file and print one JSON line:
         ``{"valid": bool, "pieces": [...], "total": "<decimal>", "cause": ...}``
+    estimate_lookup.py classify --in <run output> --repo <owner/repo>
+            --root <repo root> [--labels <comma list>] [--constants <path>]
+            [--registry <path>]
+        Map the predicted paths of the breakdown to subsystem registry entries
+        and print one JSON line:
+        ``{"entries": [...], "count": n, "complex": bool, "word": ...,
+        "basis_hint": ...}``
 
 Input grammar (every other line, such as a heading or prose, is ignored):
     - <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>
@@ -46,11 +53,47 @@ Rules:
       ``not-complex`` with the basis ``no predicted paths``); whitespace around
       each path is stripped and empty entries from stray commas are dropped
 
+``classify`` decisions:
+    * The run output is read with ``parse_breakdown``. An invalid breakdown (or
+      an unreadable file) is a failed scope discovery and never gives
+      ``not-complex``: the result is ``entries`` empty, ``count`` 0, ``complex``
+      false, ``word`` null and ``basis_hint`` ``invalid breakdown: <cause>``.
+    * The registry path is the ``registry_path`` of the one fenced block that
+      holds ``estimate_constants`` in ``--constants`` (default: ``refs/estimate.md``
+      next to this script), joined to ``--root``. ``--registry`` replaces that
+      whole lookup (for tests). The registry is validated with the rules of the
+      package classifier: every entry has a non-empty ``name``, ``capability``
+      and ``boundary`` and a non-empty ``prefixes`` list; entry names and
+      prefixes are unique; ``ignore`` is a non-empty list that holds ``.dev/``
+      and ``.claude/`` and no prefix lies under it; every ``restates`` link has
+      a ``prefix``, an ``entry`` that exists and a non-empty ``sources`` list
+      that holds no ignored path. The package's ``draft_notice`` header is not
+      required: it marks a draft for review, not a data rule. The registry's
+      ``repository`` must equal ``--repo`` (case-insensitive).
+    * A missing or unreadable constants block, registry file or JSON, an invalid
+      registry or a registry of another repository gives ``entries`` empty,
+      ``count`` 0, ``complex`` false, ``word`` null and ``basis_hint``
+      ``no subsystem registry for <repo>``: no structural result (FR-30).
+    * The predicted paths of ALL pieces form one change. The ignore list is
+      applied first, the longest matching prefix wins (a plain string prefix),
+      and a path that matches nothing is ``unmapped:<top folder>``
+      (``unmapped:.`` at the repository root), which adds no entry and is not
+      listed in the output. A path of a ``restates`` link adds its entry only
+      when no path of the whole change starts with a listed source.
+    * ``word`` is ``complex`` when two or more entries are touched or a flag
+      label (``security`` or ``data-migration``, from ``--labels``,
+      case-insensitive) is present, else ``not-complex``. Zero predicted paths
+      gives ``basis_hint`` ``no predicted paths`` and the same word rule, so it
+      is ``not-complex`` unless a flag label is present (the package classifier
+      also gives ``complex`` for a flag with no pull request). Otherwise
+      ``basis_hint`` is null.
+
 Exit codes:
     0  every result, valid or not: an unreadable file, an empty file or a bad
-       line is a data problem, so it is a result with ``valid: false``
+       line is a data problem, so it is a result with ``valid: false``; the
+       same holds for every ``classify`` data problem
     2  bad command-line arguments (argparse): an unknown subcommand or a
-       missing ``--in``
+       missing ``--in``, ``--repo`` or ``--root``
 """
 
 from __future__ import annotations
@@ -73,6 +116,16 @@ _HOURS_RULE = "a finite positive decimal followed by the word hours"
 # A context wide enough that adding a few hundred bounded values never rounds.
 _EXACT = decimal.Context(prec=2000)
 
+# The structural complexity word (a small copy of the package classifier's rules).
+COMPLEX = "complex"
+NOT_COMPLEX = "not-complex"
+MIN_ENTRIES_FOR_COMPLEX = 2
+FLAG_LABELS = ("security", "data-migration")
+REQUIRED_IGNORE = (".dev/", ".claude/")
+ENTRY_FIELDS = ("name", "capability", "boundary")
+_FENCED_BLOCK = re.compile(r"^```[A-Za-z]*\n(.*?)^```[ \t]*$", re.DOTALL | re.MULTILINE)
+_DEFAULT_CONSTANTS = Path(__file__).resolve().parent.parent / "refs" / "estimate.md"
+
 
 def format_decimal(value: decimal.Decimal) -> str:
     """Return ``value`` as plain digits without trailing zeros (16, 4.4)."""
@@ -202,11 +255,232 @@ def validate_breakdown_file(path: str) -> dict:
     return parse_breakdown(text)
 
 
+class RegistryError(Exception):
+    """The registry does not meet the rules; the message is the cause."""
+
+
+def _text(value: object) -> bool:
+    return isinstance(value, str) and bool(value.strip())
+
+
+def _text_list(value: object) -> bool:
+    return isinstance(value, list) and bool(value) and all(_text(v) for v in value)
+
+
+def _claim_prefix(seen: dict, prefix: str, owner: str, ignore: tuple) -> None:
+    if prefix.startswith(ignore):
+        raise RegistryError(
+            f"prefix {prefix!r} of {owner} lies under an ignored folder"
+        )
+    if prefix in seen:
+        raise RegistryError(
+            f"prefix {prefix!r} is held by both {seen[prefix]} and {owner}"
+        )
+    seen[prefix] = owner
+
+
+def build_registry(data: object) -> dict:
+    """Validate registry JSON and return ``{repository, ignore, rules}``.
+
+    ``rules`` is a list of ``(prefix, entry name, sources or None)``; ``sources``
+    is the list of a ``restates`` link, None for an entry prefix. Raises
+    ``RegistryError`` with the cause when a rule is broken.
+    """
+    if not isinstance(data, dict):
+        raise RegistryError("the registry is not a JSON object")
+    ignore = data.get("ignore")
+    if not _text_list(ignore) or any(r not in ignore for r in REQUIRED_IGNORE):
+        raise RegistryError(f"ignore must be a list that holds {list(REQUIRED_IGNORE)}")
+    ignore = tuple(ignore)
+    entries = data.get("entries")
+    if not isinstance(entries, list) or not entries:
+        raise RegistryError("the registry has no entries")
+    names: list[str] = []
+    rules: list[tuple[str, str, list | None]] = []
+    seen: dict[str, str] = {}
+    for i, entry in enumerate(entries):
+        if not isinstance(entry, dict):
+            raise RegistryError(f"entry {i} is not an object")
+        for field in ENTRY_FIELDS:
+            if not _text(entry.get(field)):
+                raise RegistryError(
+                    f"entry {i} ({entry.get('name')!r}) has an empty {field}"
+                )
+        if not _text_list(entry.get("prefixes")):
+            raise RegistryError(
+                f"entry {i} ({entry['name']!r}) has an empty prefix list"
+            )
+        names.append(entry["name"])
+        for prefix in entry["prefixes"]:
+            _claim_prefix(seen, prefix, entry["name"], ignore)
+            rules.append((prefix, entry["name"], None))
+    if len(set(names)) != len(names):
+        raise RegistryError("entry names are not unique")
+    links = data.get("restates", [])
+    if not isinstance(links, list):
+        raise RegistryError("restates is not a list")
+    for i, link in enumerate(links):
+        if (
+            not isinstance(link, dict)
+            or not _text(link.get("prefix"))
+            or not _text_list(link.get("sources"))
+        ):
+            raise RegistryError(
+                f"restates link {i} needs a prefix and a non-empty list of sources"
+            )
+        if link.get("entry") not in names:
+            raise RegistryError(
+                f"restates link {i} names an unknown entry {link.get('entry')!r}"
+            )
+        _claim_prefix(seen, link["prefix"], f"restates {link['prefix']}", ignore)
+        if any(s.startswith(ignore) for s in link["sources"]):
+            raise RegistryError(f"restates link {i} lists an ignored path as a source")
+        rules.append((link["prefix"], link["entry"], link["sources"]))
+    return {"repository": data.get("repository"), "ignore": ignore, "rules": rules}
+
+
+def load_registry(path: Path, repo: str) -> tuple[dict | None, str | None]:
+    """Read, validate and repository-check a registry; never raises.
+
+    Returns ``(registry, None)`` or ``(None, cause)``.
+    """
+    try:
+        data = json.loads(Path(path).read_text(encoding="utf-8"))
+        registry = build_registry(data)
+    except (OSError, ValueError) as exc:  # ValueError covers bad JSON and bad UTF-8
+        return None, f"cannot use the registry {path}: {exc}"
+    except RegistryError as exc:
+        return None, f"invalid registry {path}: {exc}"
+    held = registry["repository"]
+    if not isinstance(held, str) or held.lower() != repo.lower():
+        return None, f"the registry {path} is for {held!r}, not {repo}"
+    return registry, None
+
+
+def read_registry_path(constants_file: str) -> tuple[str | None, str | None]:
+    """The ``registry_path`` of the one ``estimate_constants`` block of the file.
+
+    Returns ``(path, None)`` or ``(None, cause)``; never raises.
+    """
+    try:
+        text = Path(constants_file).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        return None, f"unreadable constants file {constants_file}: {exc}"
+    blocks = []
+    for match in _FENCED_BLOCK.finditer(text):
+        try:
+            data = json.loads(match.group(1))
+        except ValueError:
+            continue
+        if isinstance(data, dict) and "estimate_constants" in data:
+            blocks.append(data["estimate_constants"])
+    if len(blocks) != 1 or not isinstance(blocks[0], dict):
+        return None, f"{constants_file} has {len(blocks)} estimate_constants blocks"
+    path = blocks[0].get("registry_path")
+    if not _text(path):
+        return None, "the constants block has no registry_path"
+    return path, None
+
+
+def bucket(path: str, registry: dict) -> tuple[str, str | None, list | None]:
+    """``("ignored", None, None)``, ``("mapped", name, sources or None)`` or
+    ``("unmapped", "unmapped:<top folder>", None)``: ignore list first, then the
+    longest matching prefix."""
+    if path.startswith(registry["ignore"]):
+        return "ignored", None, None
+    best = None
+    for prefix, name, sources in registry["rules"]:
+        if path.startswith(prefix) and (best is None or len(prefix) > len(best[0])):
+            best = (prefix, name, sources)
+    if best is None:
+        top = path.split("/", 1)[0] if "/" in path else "."
+        return "unmapped", f"unmapped:{top}", None
+    return "mapped", best[1], best[2]
+
+
+def classify_paths(paths: list[str], registry: dict) -> dict:
+    """Classify every path of one change: ``{"entries": [...], "unmapped": [...]}``.
+
+    ``entries`` are the distinct entry names, sorted. A ``restates`` path adds
+    its entry only when no path of the change starts with a listed source.
+    """
+    entries: set[str] = set()
+    labels: set[str] = set()
+    for path in paths:
+        kind, name, sources = bucket(path, registry)
+        if kind == "unmapped":
+            labels.add(name)
+        elif kind == "mapped":
+            if sources is None or not any(p.startswith(tuple(sources)) for p in paths):
+                entries.add(name)
+    return {"entries": sorted(entries), "unmapped": sorted(labels)}
+
+
+def flag_labels(labels: list[str] | None) -> list[str]:
+    """The ``security`` and ``data-migration`` labels among ``labels``, sorted."""
+    return sorted({str(x).strip().lower() for x in labels or []} & set(FLAG_LABELS))
+
+
+def structural_result(paths: list[str], registry: dict, labels: list[str]) -> dict:
+    """The five-key result of ``classify`` for the paths of a change."""
+    entries = classify_paths(paths, registry)["entries"]
+    flagged = bool(flag_labels(labels))
+    word = (
+        COMPLEX if len(entries) >= MIN_ENTRIES_FOR_COMPLEX or flagged else NOT_COMPLEX
+    )
+    hint = None if paths else "no predicted paths"
+    return _classified(entries, word, hint)
+
+
+def _classified(entries: list[str], word: str | None, hint: str | None) -> dict:
+    return {
+        "entries": entries,
+        "count": len(entries),
+        "complex": word == COMPLEX,
+        "word": word,
+        "basis_hint": hint,
+    }
+
+
+def classify_file(
+    path: str,
+    repo: str,
+    root: str,
+    labels: list[str],
+    constants: str | None = None,
+    registry_file: str | None = None,
+) -> dict:
+    """Read a run output and classify its predicted paths; never raises."""
+    breakdown = validate_breakdown_file(path)
+    if not breakdown["valid"]:
+        return _classified([], None, f"invalid breakdown: {breakdown['cause']}")
+    no_registry = _classified([], None, f"no subsystem registry for {repo}")
+    if registry_file is None:
+        relative, _cause = read_registry_path(constants or str(_DEFAULT_CONSTANTS))
+        if relative is None:
+            return no_registry
+        registry_file = str(Path(root) / relative)
+    registry, _cause = load_registry(Path(registry_file), repo)
+    if registry is None:
+        return no_registry
+    paths = [p for piece in breakdown["pieces"] for p in piece["paths"]]
+    return structural_result(paths, registry, labels)
+
+
 def cmd_validate_breakdown(args: argparse.Namespace) -> int:
     print(json.dumps(validate_breakdown_file(args.input)))
     return 0
 
 
+def cmd_classify(args: argparse.Namespace) -> int:
+    labels = [x for x in args.labels.split(",") if x.strip()]
+    result = classify_file(
+        args.input, args.repo, args.root, labels, args.constants, args.registry
+    )
+    print(json.dumps(result))
+    return 0
+
+
 def build_parser() -> argparse.ArgumentParser:
     parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
     commands = parser.add_subparsers(dest="command", required=True)
@@ -216,6 +490,17 @@ def build_parser() -> argparse.ArgumentParser:
     )
     validate.add_argument("--in", dest="input", required=True, metavar="RUN_OUTPUT")
     validate.set_defaults(func=cmd_validate_breakdown)
+    classify = commands.add_parser(
+        "classify",
+        help="map the predicted paths of the breakdown to registry entries",
+    )
+    classify.add_argument("--in", dest="input", required=True, metavar="RUN_OUTPUT")
+    classify.add_argument("--repo", required=True, metavar="OWNER/REPO")
+    classify.add_argument("--root", required=True, metavar="REPO_ROOT")
+    classify.add_argument("--labels", default="", metavar="LIST")
+    classify.add_argument("--constants", default=None, metavar="ESTIMATE_MD")
+    classify.add_argument("--registry", default=None, metavar="REGISTRY_JSON")
+    classify.set_defaults(func=cmd_classify)
     return parser
 
 
diff --git a/tests/skills/test_issue_estimate_lookup.py b/tests/skills/test_issue_estimate_lookup.py
index 0ab8bcf58..c53dde873 100644
--- a/tests/skills/test_issue_estimate_lookup.py
+++ b/tests/skills/test_issue_estimate_lookup.py
@@ -1,8 +1,12 @@
-"""Behavior tests for the /sc:issue estimate lookup script, ``validate-breakdown``.
+"""Behavior tests for the /sc:issue estimate lookup script.
+
+Covers ``validate-breakdown`` and ``classify``.
 
 Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, the
 same way test_issue_repo_resolution.py loads origin_repo.py, and the exit-code and
-stdout contract is also checked through a real subprocess.
+stdout contract is also checked through a real subprocess. The ``classify`` rules
+are a copy of the package classifier, so a cross-check runs both on the stored
+snapshot and requires identical results.
 """
 
 import importlib.util
@@ -16,10 +20,15 @@ from pathlib import Path
 
 import pytest
 
+from superclaude.cli.estimate import classify_paths as cp
+
+_REPO_ROOT = Path(__file__).resolve().parents[2]
 _SCRIPT = (
-    Path(__file__).resolve().parents[2]
-    / "src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py"
+    _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py"
 )
+_ESTIMATE_MD = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/refs/estimate.md"
+_REAL_REGISTRY = _REPO_ROOT / ".dev/estimation/subsystems.json"
+_SNAPSHOT = _REPO_ROOT / ".dev/estimation/dataset/4ee616f7a807/dataset.jsonl"
 _spec = importlib.util.spec_from_file_location("estimate_lookup", _SCRIPT)
 el = importlib.util.module_from_spec(_spec)
 _spec.loader.exec_module(el)
@@ -311,6 +320,525 @@ def test_cli_no_subcommand_exits_nonzero(tmp_path):
     assert _run(tmp_path).returncode == 2
 
 
+# --- classify: fixtures ----------------------------------------------------------
+
+REPO = "Owner/Repo"
+NO_REGISTRY = f"no subsystem registry for {REPO}"
+RESULT_KEYS = {"entries", "count", "complex", "word", "basis_hint"}
+
+
+def _entry(name, *prefixes):
+    return {
+        "name": name,
+        "capability": f"{name} capability",
+        "boundary": f"{name} boundary",
+        "prefixes": list(prefixes),
+    }
+
+
+def _registry_data():
+    """A registry with the layout of the real one: source, test, mirror, docs."""
+    return {
+        "repository": REPO,
+        "ignore": [".dev/", ".claude/"],
+        "entries": [
+            _entry("alpha", "src/pkg/alpha/", "plugins/pkg/alpha/", "tests/test_alpha"),
+            _entry("core", "src/pkg/"),
+            _entry("special", "src/pkg/special/"),
+            _entry("documentation", "docs/"),
+        ],
+        "restates": [
+            {
+                "prefix": "docs/guide.md",
+                "sources": ["src/pkg/alpha/", "plugins/pkg/alpha/"],
+                "entry": "documentation",
+            }
+        ],
+    }
+
+
+def _write_registry(tmp_path, data=None, name="registry.json"):
+    path = tmp_path / name
+    path.write_text(json.dumps(_registry_data() if data is None else data))
+    return str(path)
+
+
+def _output(tmp_path, *piece_paths):
+    pieces = [
+        f"- p{i} | code | 1 hours | {', '.join(paths)} | text"
+        for i, paths in enumerate(piece_paths, 1)
+    ]
+    path = tmp_path / "output.md"
+    path.write_text(_breakdown(pieces, f"- Total: {len(pieces)} hours"))
+    return str(path)
+
+
+def _classify(tmp_path, *piece_paths, labels=(), registry=None, repo=REPO):
+    registry = _write_registry(tmp_path) if registry is None else registry
+    out = _output(tmp_path, *piece_paths)
+    return el.classify_file(out, repo, str(tmp_path), list(labels), None, registry)
+
+
+# --- classify: counting ------------------------------------------------------------
+
+
+def test_one_folder_under_one_entry_counts_one(tmp_path):
+    result = _classify(tmp_path, ["src/pkg/special/a.py", "src/pkg/special/b.py"])
+    assert result == {
+        "entries": ["special"],
+        "count": 1,
+        "complex": False,
+        "word": "not-complex",
+        "basis_hint": None,
+    }
+
+
+def test_source_test_sync_copy_and_mirror_count_one(tmp_path):
+    paths = [
+        "src/pkg/alpha/x.py",  # the source
+        "tests/test_alpha_x.py",  # its test
+        ".claude/pkg/alpha/x.py",  # its sync copy (ignored)
+        "plugins/pkg/alpha/x.py",  # its plugin mirror
+    ]
+    result = _classify(tmp_path, paths)
+    assert result["entries"] == ["alpha"] and result["count"] == 1
+    assert result["word"] == "not-complex" and result["complex"] is False
+
+
+def test_two_entries_in_one_folder_count_two_and_longest_prefix_wins(tmp_path):
+    result = _classify(tmp_path, ["src/pkg/b.py", "src/pkg/special/c.py"])
+    assert result["entries"] == ["core", "special"]
+    assert result["count"] == 2
+    assert result["word"] == "complex" and result["complex"] is True
+
+
+def test_ignore_list_is_applied_first_and_adds_nothing(tmp_path):
+    result = _classify(tmp_path, [".dev/tasks/x.md", ".claude/skills/y.md"])
+    assert result["entries"] == [] and result["count"] == 0
+    assert result["word"] == "not-complex" and result["basis_hint"] is None
+
+
+def test_pieces_are_one_change(tmp_path):
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], ["docs/other.md"])
+    assert result["entries"] == ["alpha", "documentation"] and result["count"] == 2
+    assert result["word"] == "complex"
+
+
+def test_unmapped_path_adds_no_entry_and_is_labelled_by_top_folder():
+    registry = el.build_registry(_registry_data())
+    got = el.classify_paths(["zz/q.py", "setup.cfg", "src/pkg/alpha/a.py"], registry)
+    assert got == {"entries": ["alpha"], "unmapped": ["unmapped:.", "unmapped:zz"]}
+    assert el.bucket("zz/q.py", registry) == ("unmapped", "unmapped:zz", None)
+
+
+def test_unmapped_path_alone_is_not_complex_with_no_entry(tmp_path):
+    result = _classify(tmp_path, ["zz/q.py"])
+    assert result["entries"] == [] and result["count"] == 0
+    assert result["word"] == "not-complex" and result["basis_hint"] is None
+
+
+def test_restates_path_counts_zero_only_with_a_listed_source(tmp_path):
+    with_source = _classify(tmp_path, ["docs/guide.md", "src/pkg/alpha/a.py"])
+    assert with_source["entries"] == ["alpha"]  # the document adds nothing
+    without = _classify(tmp_path, ["docs/guide.md"])
+    assert without["entries"] == ["documentation"] and without["count"] == 1
+    other_source = _classify(tmp_path, ["docs/guide.md", "src/pkg/b.py"])
+    assert other_source["entries"] == ["core", "documentation"]
+    # the source may sit in another piece of the same change
+    split = _classify(tmp_path, ["docs/guide.md"], ["plugins/pkg/alpha/a.py"])
+    assert split["entries"] == ["alpha"]
+
+
+def test_a_plain_entry_path_beside_a_restates_path_still_counts(tmp_path):
+    result = _classify(tmp_path, ["docs/guide.md", "docs/other.md"])
+    assert result["entries"] == ["documentation"] and result["count"] == 1
+
+
+# --- classify: flags and the empty change -----------------------------------------
+
+
+def test_security_flag_with_one_entry_is_complex(tmp_path):
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=["security"])
+    assert result["entries"] == ["alpha"] and result["count"] == 1
+    assert result["word"] == "complex" and result["complex"] is True
+
+
+@pytest.mark.parametrize("label", ["data-migration", "Security", " DATA-MIGRATION "])
+def test_flag_labels_are_case_insensitive(tmp_path, label):
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=["bug", label])
+    assert result["word"] == "complex"
+
+
+def test_other_labels_are_no_flag(tmp_path):
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=["bug", "docs"])
+    assert result["word"] == "not-complex"
+    assert el.flag_labels(["Security", "x", "data-migration", "security"]) == [
+        "data-migration",
+        "security",
+    ]
+
+
+def test_zero_predicted_paths_is_not_complex_with_its_basis(tmp_path):
+    out = tmp_path / "output.md"
+    out.write_text(
+        _breakdown(["- a | docs | 2 hours |  | none"], "- Total: 2 hours"),
+        encoding="utf-8",
+    )
+    result = el.classify_file(
+        str(out), REPO, str(tmp_path), [], None, _write_registry(tmp_path)
+    )
+    assert result == {
+        "entries": [],
+        "count": 0,
+        "complex": False,
+        "word": "not-complex",
+        "basis_hint": "no predicted paths",
+    }
+
+
+def test_zero_predicted_paths_with_a_flag_keeps_the_flag_rule():
+    registry = el.build_registry(_registry_data())
+    result = el.structural_result([], registry, ["security"])
+    assert result["word"] == "complex"
+    assert result["basis_hint"] == "no predicted paths"
+
+
+# --- classify: failed discovery and missing or bad registry -----------------------
+
+
+@pytest.mark.parametrize(
+    "text, cause",
+    [
+        ("", "empty file"),
+        (_breakdown(total="- Total: 99 hours"), "total does not equal the sum"),
+        (_breakdown(["- a | code | 0 hours | x.py | t"], "- Total: 1 hours"), "line"),
+        ("# nothing\n- Total: 1 hours\n", "no pieces"),
+    ],
+)
+def test_invalid_breakdown_never_gives_not_complex(tmp_path, text, cause):
+    out = tmp_path / "output.md"
+    out.write_text(text, encoding="utf-8")
+    result = el.classify_file(
+        str(out), REPO, str(tmp_path), [], None, _write_registry(tmp_path)
+    )
+    assert set(result) == RESULT_KEYS
+    assert result["word"] is None and result["complex"] is False
+    assert result["entries"] == [] and result["count"] == 0
+    assert result["basis_hint"].startswith("invalid breakdown: ")
+    assert cause in result["basis_hint"]
+
+
+def test_missing_input_file_is_a_failed_discovery(tmp_path):
+    result = el.classify_file(
+        str(tmp_path / "none.md"),
+        REPO,
+        str(tmp_path),
+        [],
+        None,
+        _write_registry(tmp_path),
+    )
+    assert result["word"] is None
+    assert result["basis_hint"].startswith("invalid breakdown: unreadable file")
+
+
+def test_missing_registry_gives_no_structural_result(tmp_path):
+    missing = str(tmp_path / "nope.json")
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=missing)
+    assert result == {
+        "entries": [],
+        "count": 0,
+        "complex": False,
+        "word": None,
+        "basis_hint": NO_REGISTRY,
+    }
+
+
+@pytest.mark.parametrize(
+    "change",
+    [
+        lambda d: d["entries"][0].update(name=""),  # the empty name of the task
+        lambda d: d["entries"][0].update(name="   "),
+        lambda d: d["entries"][0].update(capability=""),
+        lambda d: d["entries"][0].update(boundary=" "),
+        lambda d: d["entries"][0].update(prefixes=[]),
+        lambda d: d["entries"][0].pop("prefixes"),
+        lambda d: d["entries"][1].update(name="alpha"),  # names not unique
+        lambda d: d["entries"][1].update(prefixes=["src/pkg/alpha/"]),  # shared prefix
+        lambda d: d["entries"][1].update(prefixes=[".dev/x/"]),  # under ignore
+        lambda d: d.update(ignore=[".dev/"]),  # .claude/ missing
+        lambda d: d.pop("ignore"),
+        lambda d: d.update(entries=[]),
+        lambda d: d.update(entries=["alpha"]),
+        lambda d: d["restates"][0].update(entry="nobody"),
+        lambda d: d["restates"][0].update(sources=[]),
+        lambda d: d["restates"][0].update(sources=[".dev/x"]),
+        lambda d: d.update(restates={"prefix": "x"}),
+    ],
+)
+def test_invalid_registry_gives_no_structural_result(tmp_path, change):
+    data = _registry_data()
+    change(data)
+    registry = _write_registry(tmp_path, data)
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=registry)
+    assert result["word"] is None and result["complex"] is False
+    assert result["basis_hint"] == NO_REGISTRY
+    with pytest.raises(el.RegistryError):
+        el.build_registry(data)
+
+
+def test_registry_that_is_not_json_or_not_an_object(tmp_path):
+    for text in ("{not json", "[]", "", "\xff"):
+        path = tmp_path / "bad.json"
+        path.write_text(text, encoding="utf-8")
+        result = _classify(tmp_path, ["src/pkg/a.py"], registry=str(path))
+        assert result["basis_hint"] == NO_REGISTRY and result["word"] is None
+    binary = tmp_path / "bin.json"
+    binary.write_bytes(b"\xff\xfe\x00\x80")
+    result = _classify(tmp_path, ["src/pkg/a.py"], registry=str(binary))
+    assert result["basis_hint"] == NO_REGISTRY
+
+
+def test_registry_of_another_repository_counts_as_no_registry(tmp_path):
+    data = _registry_data()
+    data["repository"] = "Someone/Else"
+    registry = _write_registry(tmp_path, data)
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=registry)
+    assert result["basis_hint"] == NO_REGISTRY and result["word"] is None
+    del data["repository"]
+    registry = _write_registry(tmp_path, data)
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=registry)
+    assert result["basis_hint"] == NO_REGISTRY
+
+
+def test_repository_match_ignores_case(tmp_path):
+    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], repo="OWNER/repo")
+    assert result["entries"] == ["alpha"] and result["basis_hint"] is None
+
+
+def test_registry_draft_notice_is_not_required(tmp_path):
+    data = _registry_data()
+    assert "draft_notice" not in data
+    assert el.build_registry(data)["repository"] == REPO
+
+
+# --- classify: the constants block and the registry path --------------------------
+
+
+def _write_constants(tmp_path, registry_path, name="estimate.md", extra=""):
+    block = json.dumps(
+        {"estimate_constants": {"phase": 1, "registry_path": registry_path}}
+    )
+    path = tmp_path / name
+    path.write_text(f"# Constants\n\n```json\n{block}\n```\n{extra}")
+    return str(path)
+
+
+def test_registry_path_is_read_from_the_shipped_constants_block(tmp_path):
+    data = json.loads(
+        re.search(r"```json\n(.*?)```", _ESTIMATE_MD.read_text(), re.DOTALL).group(1)
+    )
+    relative = data["estimate_constants"]["registry_path"]
+    assert el.read_registry_path(str(_ESTIMATE_MD)) == (relative, None)
+    # no --constants and no --registry: the default is refs/estimate.md of the skill
+    target = tmp_path / relative
+    target.parent.mkdir(parents=True)
+    target.write_text(json.dumps(_registry_data()))
+    out = _output(tmp_path, ["src/pkg/alpha/a.py"])
+    result = el.classify_file(out, REPO, str(tmp_path), [], None, None)
+    assert result["entries"] == ["alpha"] and result["basis_hint"] is None
+
+
+def test_registry_path_of_a_given_constants_file_is_joined_to_root(tmp_path):
+    (tmp_path / "conf").mkdir()
+    (tmp_path / "conf" / "r.json").write_text(json.dumps(_registry_data()))
+    constants = _write_constants(tmp_path, "conf/r.json")
+    out = _output(tmp_path, ["src/pkg/special/a.py"])
+    result = el.classify_file(out, REPO, str(tmp_path), [], constants, None)
+    assert result["entries"] == ["special"]
+
+
+def test_registry_option_replaces_the_constants_lookup(tmp_path):
+    constants = _write_constants(tmp_path, "does/not/exist.json")
+    out = _output(tmp_path, ["src/pkg/special/a.py"])
+    registry = _write_registry(tmp_path)
+    result = el.classify_file(out, REPO, str(tmp_path), [], constants, registry)
+    assert result["entries"] == ["special"]
+
+
+def test_constants_file_without_a_usable_block_is_no_registry(tmp_path):
+    out = _output(tmp_path, ["src/pkg/special/a.py"])
+    block = json.dumps({"estimate_constants": {"registry_path": "r.json"}})
+    (tmp_path / "r.json").write_text(json.dumps(_registry_data()))
+    cases = {
+        "none.md": "no block at all\n",
+        "twice.md": f"```json\n{block}\n```\n\n```json\n{block}\n```\n",
+        "broken.md": '```json\n{"estimate_constants": \n```\n',
+        "nopath.md": '```json\n{"estimate_constants": {"phase": 1}}\n```\n',
+        "badpath.md": '```json\n{"estimate_constants": {"registry_path": 5}}\n```\n',
+        "notdict.md": '```json\n{"estimate_constants": []}\n```\n',
+    }
+    for name, text in cases.items():
+        (tmp_path / name).write_text(text)
+        result = el.classify_file(
+            out, REPO, str(tmp_path), [], str(tmp_path / name), None
+        )
+        assert result["basis_hint"] == NO_REGISTRY, name
+    missing = el.classify_file(
+        out, REPO, str(tmp_path), [], str(tmp_path / "gone.md"), None
+    )
+    assert missing["basis_hint"] == NO_REGISTRY
+
+
+def test_a_missing_registry_file_named_by_the_constants_is_no_registry(tmp_path):
+    constants = _write_constants(tmp_path, ".dev/estimation/subsystems.json")
+    out = _output(tmp_path, ["src/pkg/special/a.py"])
+    result = el.classify_file(out, REPO, str(tmp_path), [], constants, None)
+    assert result["basis_hint"] == NO_REGISTRY and result["word"] is None
+
+
+# --- classify: the command line ---------------------------------------------------
+
+
+def test_main_prints_one_five_key_json_line_and_returns_zero(tmp_path, capsys):
+    out = _output(tmp_path, ["src/pkg/alpha/a.py", "docs/x.md"])
+    registry = _write_registry(tmp_path)
+    argv = ["classify", "--in", out, "--repo", REPO, "--root", str(tmp_path)]
+    assert el.main([*argv, "--registry", registry, "--labels", "bug,security"]) == 0
+    text = capsys.readouterr().out
+    assert text.count("\n") == 1
+    result = json.loads(text)
+    assert set(result) == RESULT_KEYS
+    assert result["entries"] == ["alpha", "documentation"] and result["count"] == 2
+    assert result["complex"] is True and result["word"] == "complex"
+
+
+def test_cli_classify_subprocess(tmp_path):
+    out = _output(tmp_path, ["src/pkg/alpha/a.py"])
+    registry = _write_registry(tmp_path)
+    proc = _run(
+        tmp_path,
+        *["classify", "--in", out, "--repo", REPO, "--root", str(tmp_path)],
+        "--registry",
+        registry,
+    )
+    assert proc.returncode == 0, proc.stderr
+    assert json.loads(proc.stdout) == {
+        "entries": ["alpha"],
+        "count": 1,
+        "complex": False,
+        "word": "not-complex",
+        "basis_hint": None,
+    }
+
+
+def test_cli_classify_data_problems_exit_zero(tmp_path):
+    out = tmp_path / "output.md"
+    out.write_text("", encoding="utf-8")
+    base = ["classify", "--repo", REPO, "--root", str(tmp_path)]
+    proc = _run(tmp_path, *base, "--in", str(out))
+    assert proc.returncode == 0, proc.stderr
+    assert json.loads(proc.stdout)["basis_hint"] == "invalid breakdown: empty file"
+    good = _output(tmp_path, ["src/pkg/a.py"])
+    proc = _run(tmp_path, *base, "--in", good)  # no registry at the root
+    assert proc.returncode == 0, proc.stderr
+    assert json.loads(proc.stdout)["basis_hint"] == NO_REGISTRY
+
+
+@pytest.mark.parametrize("drop", ["--in", "--repo", "--root"])
+def test_cli_classify_missing_argument_exits_nonzero(tmp_path, drop):
+    args = {"--in": "x.md", "--repo": REPO, "--root": str(tmp_path)}
+    del args[drop]
+    proc = _run(tmp_path, "classify", *[v for kv in args.items() for v in kv])
+    assert proc.returncode == 2
+    assert proc.stdout == ""
+
+
+# --- classify: the real registry --------------------------------------------------
+
+
+@pytest.mark.skipif(not _REAL_REGISTRY.is_file(), reason="registry file is absent")
+def test_real_registry_layout_source_test_sync_copy_and_mirror_count_one(tmp_path):
+    out = _output(
+        tmp_path,
+        [
+            "src/superclaude/skills/sc-workflow-protocol/SKILL.md",
+            "tests/skills/test_workflow_plan.py",
+            ".claude/skills/sc-workflow-protocol/SKILL.md",
+            "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md",
+        ],
+    )
+    result = el.classify_file(
+        out, "ironbellyorg/ironclaude", str(_REPO_ROOT), [], None, str(_REAL_REGISTRY)
+    )
+    assert result["entries"] == ["workflow-and-implementation"]
+    assert result["count"] == 1 and result["word"] == "not-complex"
+
+
+# --- classify: cross-check against the package classifier --------------------------
+
+
+def _snapshot_rows():
+    if not _SNAPSHOT.is_file() or not _REAL_REGISTRY.is_file():
+        pytest.skip("the snapshot or the registry file is absent")
+    with _SNAPSHOT.open(encoding="utf-8") as handle:
+        return [json.loads(line) for line in handle if line.strip()]
+
+
+def _real_registries():
+    package = cp.load_registry(_REAL_REGISTRY)
+    script, cause = el.load_registry(_REAL_REGISTRY, "IronbellyOrg/IronClaude")
+    assert script is not None, cause
+    return package, script
+
+
+def test_cross_check_against_the_package_classifier_on_the_snapshot():
+    rows = [r for r in _snapshot_rows() if r["subsystems"]["basis"] == "paths"]
+    package_registry, script_registry = _real_registries()
+    differences = []
+    for row in rows:
+        sub = row["subsystems"]
+        truncated = {p["number"]: p["files_truncated"] for p in sub["prs"]}
+        prs = [
+            {
+                "number": pr["number"],
+                "paths": pr["changed_paths"],
+                "files_truncated": truncated[pr["number"]],
+            }
+            for pr in row["merged_prs"]
+        ]
+        expected = cp.classify_change(prs, package_registry, sub["flag_labels"])
+        every = [p for pr in prs for p in pr["paths"]]
+        got = el.structural_result(every, script_registry, sub["flag_labels"])
+        if (got["entries"], got["word"], got["count"]) != (
+            expected["entries"],
+            expected["structural"],
+            expected["entry_count"],
+        ):
+            differences.append(row["record_key"])
+    print(f"CROSS-CHECK compared={len(rows)} differences={len(differences)}")
+    assert len(rows) == 50
+    assert differences == []
+
+
+def test_cross_check_records_without_a_linked_pull_request():
+    rows = [r for r in _snapshot_rows() if r["subsystems"]["basis"] == "no-linked-pr"]
+    package_registry, script_registry = _real_registries()
+    for row in rows:
+        flags = row["subsystems"]["flag_labels"]
+        expected = cp.classify_change([], package_registry, flags)
+        got = el.structural_result([], script_registry, flags)
+        assert row["merged_prs"] == [] and got["entries"] == expected["entries"] == []
+        assert got["basis_hint"] == "no predicted paths"
+        if flags:  # a flag makes both complex
+            assert got["word"] == expected["structural"] == "complex"
+        else:  # the script says not-complex where the package gives no word
+            assert got["word"] == "not-complex"
+            assert expected["structural"] is None
+            assert row["subsystems"]["structural"] is None
+    print(f"CROSS-CHECK no-linked-pr records={len(rows)}")
+    assert len(rows) == 5
+
+
 # --- static checks on the script text ---------------------------------------------
 
 

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t9-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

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
