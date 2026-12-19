48d3addf08f23d27b37d3133e1afa2a54a05b3d7
Review one task for spec compliance.

Task brief: ## Task 6: Implement the leak checks, the staged-content guard and the private-root guard

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/leak.py` and `tests/review/decide/eval/test_leak.py`. `eval leak-check` runs seven deterministic checks on a case bundle (FR-A-030): any 25-character run of `owner_words` in the public file or an excerpt file; any timestamp later than `cutoff_at`; a snapshot commit later than `cutoff_at`; the patterns "owner chose", "owner decided", "owner approved", "owner picked", `Ruling` and `ANSWERED` within 200 characters of an option id (flags for manual review rather than failing); any 6-word sequence of `owner_words`; an issue or pull request number higher than the highest number in the pre-cutoff sources; words of the `later_reversed` evidence. `eval audit` searches every arm and judge prompt for every 6-word sequence of every key's `owner_words` and exits 1 on one hit (FR-A-028 h); reader prompts of the LR-1 audits are private and are not searched. `eval leak-guard --study <dir>` scans `git diff --cached` for every 6-word sequence of every excerpt and key quote and for any staged file located under the private root (the path test looks at where the file is, never at the diff text, so a summary that only names a root passes; M08) and exits 1 with `E-PRIVATE-STAGED` on a hit (FR-A-036); it exits 1 with `E-NOTHING-STAGED` when the staged diff is empty, so a guard that checked nothing never passes (RV-7). A shared helper `assert_private_root(path)` exits 1 with `E-PRIVATE-ROOT` when the root or any ancestor holds a `.git` entry (FR-A-035); every eval command calls it.

Acceptance criteria:
- Tests with synthetic bundles show each of the seven checks failing and passing, the 6-word audit on a planted sentence, the staged-diff guard on a temporary git repository with a staged excerpt, with a staged private-root path, with a staged summary that only names the private root in its text (exit 0; M08), with a clean non-empty staged diff (exit 0) and with nothing staged (`E-NOTHING-STAGED`), and `E-PRIVATE-ROOT` for a root inside a repository.
- `uv run pytest tests/review/decide/eval/test_leak.py -v` passes; the module imports no LIVE module and runs `git` only through `_proc.py` with read-only subcommands.

AC ids (in the order of the Acceptance criteria list): T6.AC1, T6.AC2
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
Start sha: 48d3addf08f23d27b37d3133e1afa2a54a05b3d7
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index 39f19be72..8cb994724 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -54,6 +54,12 @@ MODEL_INPUT_PATH: tuple[str, ...] = (
 KEY_OPENERS: tuple[str, ...] = (
     f"{_PKG}.cases.load_key",
     f"{_PKG}.cases.build_case",
+    f"{_PKG}.leak.load_study_keys",
+    f"{_PKG}.leak.read_build",
+    f"{_PKG}.leak.read_later_text",
+    f"{_PKG}.leak.check_case",
+    f"{_PKG}.leak.audit_study",
+    f"{_PKG}.leak.guard_staged",
 )
 
 DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
diff --git a/src/superclaude/cli/review/decide/eval/cli.py b/src/superclaude/cli/review/decide/eval/cli.py
index 5980665db..2cd81179c 100644
--- a/src/superclaude/cli/review/decide/eval/cli.py
+++ b/src/superclaude/cli/review/decide/eval/cli.py
@@ -60,6 +60,6 @@ _forward(
     "Audit the cases the arms were run on.",
 )
 _forward("judge", "runner", "judge_main", "Judge the differing decisions.")
-_forward("audit", "judge", "audit_main", "Audit the judgments.")
+_forward("audit", "leak", "audit_main", "Search arm and judge prompts for owner words.")
 _forward("score", "runner", "score_main", "Score each arm.")
 _forward("report", "report", "report_main", "Write the public and private reports.")
diff --git a/src/superclaude/cli/review/decide/eval/leak.py b/src/superclaude/cli/review/decide/eval/leak.py
index 10ac52e6a..fe0374110 100644
--- a/src/superclaude/cli/review/decide/eval/leak.py
+++ b/src/superclaude/cli/review/decide/eval/leak.py
@@ -1,22 +1,480 @@
-"""Leak checks and the staged-content guard (CORE layer).
+"""Leak checks, the 6-word audit, the staged-content guard and the private-root guard (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-028 (h), FR-A-030, FR-A-035, FR-A-036, RV-7 (M07), M08.
+
+- `eval leak-check --study <dir> [--case cNN]... [--max-number N]` runs the seven
+  deterministic checks of FR-A-030 on each case bundle. Checks 1 to 3 and 5 to 7 fail the
+  case; check 4 only flags it for manual review. Exit 0 (all pass, flags allowed), 1 on a
+  failure (`E-LEAK`), 2 on a usage error.
+- `eval audit --study <dir>` searches every arm and judge prompt for every 6-word sequence
+  of every key's `owner_words`; one hit exits 1 (`E-AUDIT-HIT`). The reader prompts of the
+  LR-1 audits live in `preflight/` and are never searched.
+- `eval leak-guard --study <dir> [--repo <dir>]` scans `git diff --cached` for every 6-word
+  sequence of every excerpt and key quote, and checks where each staged file IS (its real
+  path), never the diff text, so a summary that only names the private root passes.
+  `E-PRIVATE-STAGED` on a hit, `E-NOTHING-STAGED` when nothing is staged (RV-7).
+- `assert_private_root(path)` exits 1 with `E-PRIVATE-ROOT` when the root or any ancestor
+  holds a `.git` entry (FR-A-035). Every eval command calls it first with its study folder.
+
+Nothing printed here carries case text: output names case ids, check numbers, file labels
+and counts only. Git is reached only through `_proc.run_readonly` (read-only subcommands).
 """
 
 from __future__ import annotations
 
+import argparse
+import json
+import os
+import re
 import sys
+from datetime import date, datetime, timedelta, timezone
+from pathlib import Path
+from typing import Any, NoReturn
+
+from superclaude.cli.review.decide.eval import _proc, cases
+
+CASES_DIRNAME = "cases"
+EXCERPTS_DIRNAME = "excerpts"
+# Where arm and judge prompts live (layout of requirements section 6.3). Reader prompts of
+# the LR-1 audits are private and sit in `preflight/`, which is not listed here.
+PROMPT_GLOBS = (
+    "runs/**/request.json",
+    "runs/**/prompt.txt",
+    "runs/**/prompt.md",
+    "judgments/**/input.txt",
+)
+RUN_LEN = 25  # check 1: a run of this many characters
+SEQ_LEN = 6  # checks 5 and 7, audit, guard: a sequence of this many words
+NEAR = 200  # check 4: distance in characters
+
+_WORD_RE = re.compile(r"\w+")
+_TS_RE = re.compile(
+    r"(?<!\d)(\d{4})-(\d{2})-(\d{2})"
+    r"(?:[T ](\d{2}):(\d{2})(?::(\d{2}))?(?:\.\d+)?(Z|[+-]\d{2}:?\d{2})?)?"
+)
+_SHA_REF_RE = re.compile(r"@([0-9a-f]{7,40})\b")
+_JUDGMENT_RE = re.compile(
+    r"(?i:owner\s+(?:chose|decided|approved|picked))|Ruling|ANSWERED"
+)
+_OPTION_ID_RE = re.compile(r"\bo[1-9][0-9]*\b")
+_NUMBER_RE = re.compile(
+    r"(?i)(?:#|\bissues?\s+#?|\bpull\s+request\s+#?|\bPRs?\s+#?|/(?:issues|pull)/)(\d{1,5})\b"
+)
+_ESCAPE_RE = re.compile(r"\\[ntr]")
+_CASE_ID_RE = re.compile(r"c[0-9]{2}")
+
+Finding = tuple[str, int, str]  # (FAIL or FLAG, check number, detail)
+
+
+def _die(code: str, message: str) -> NoReturn:
+    print(f"{code}: {message}", file=sys.stderr)
+    sys.exit(1)
+
+
+def assert_private_root(path: str | os.PathLike[str]) -> None:
+    """Exit 1 with `E-PRIVATE-ROOT` when `path` or any ancestor holds a `.git` entry.
+
+    Every eval command calls this first with its study (private root) folder. It delegates
+    to `cases.assert_outside_git`, which raises the same code.
+    """
+    try:
+        cases.assert_outside_git(path)
+    except cases.CaseError as exc:
+        _die(exc.code, str(exc))
+
+
+# ---------------------------------------------------------------- text helpers
+
+
+def words(text: str) -> list[str]:
+    return _WORD_RE.findall(text.lower())
+
+
+def six_grams(text: str) -> set[tuple[str, ...]]:
+    """Every 6-word sequence of `text` (case-folded, punctuation ignored)."""
+    w = words(text)
+    return {tuple(w[i : i + SEQ_LEN]) for i in range(len(w) - SEQ_LEN + 1)}
+
+
+def has_char_run(quote: str, text: str) -> bool:
+    """True when any 25-character run of `quote` (whitespace folded, case-folded) is in `text`."""
+    q, t = " ".join(quote.lower().split()), " ".join(text.lower().split())
+    return any(q[i : i + RUN_LEN] in t for i in range(len(q) - RUN_LEN + 1))
+
+
+def _strings(obj: Any) -> list[str]:
+    if isinstance(obj, str):
+        return [obj]
+    if isinstance(obj, dict):
+        return [s for v in obj.values() for s in _strings(v)]
+    if isinstance(obj, list):
+        return [s for v in obj for s in _strings(v)]
+    return []
+
+
+def searchable(raw: str) -> str:
+    """Raw text plus, for JSON, its decoded strings (so escaped newlines do not split words)."""
+    try:
+        obj = json.loads(raw)
+    except ValueError:
+        return raw
+    return raw + "\n" + "\n".join(_strings(obj))
+
+
+def _read(path: Path) -> str:
+    try:
+        return path.read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        raise cases.CaseError(
+            f"cannot read {path.name}: {exc.__class__.__name__}", "E-LEAK"
+        ) from exc
+
+
+# ---------------------------------------------------------------- key and build readers
+
+
+def load_study_keys(study: Path) -> dict[str, dict[str, Any]]:
+    """Every `keys/<id>.key.json` of a study, by case id. Key opener (supervisor only)."""
+    keys: dict[str, dict[str, Any]] = {}
+    for path in sorted((study / cases.KEYS_DIRNAME).glob("*.key.json")):
+        key = cases.load_key(path)
+        keys[key["case_id"]] = key
+    return keys
+
+
+def read_build(study: Path, case_id: str) -> dict[str, Any] | None:
+    """`keys/<id>.build.json` (snapshot commit and time written by build-case), or None."""
+    path = study / cases.KEYS_DIRNAME / f"{case_id}.build.json"
+    if not path.is_file():
+        return None
+    obj = cases.loads_strict(_read(path))
+    return obj if isinstance(obj, dict) else None
+
+
+def read_later_text(study: Path, case_id: str, key: dict[str, Any]) -> str | None:
+    """The text of the later reversing owner message: `keys/<id>.later.txt`, else the
+    transcript line named by `later_answer_ref` (`<jsonl>:<line>`), else None."""
+    side = study / cases.KEYS_DIRNAME / f"{case_id}.later.txt"
+    if side.is_file():
+        return _read(side)
+    match = re.fullmatch(r"(.+):(\d+)", str(key.get("later_answer_ref") or ""))
+    if match and Path(match[1]).is_file():
+        entry = cases.read_transcript(match[1]).get(int(match[2]))
+        return cases._entry_text(entry) if entry else None
+    return None
 
-import click
+
+# ---------------------------------------------------------------- leak-check
+
+
+def _times_after(text: str, cutoff: datetime) -> int:
+    """How many timestamps (or bare dates) in `text` fall after the cutoff."""
+    later = 0
+    for m in _TS_RE.finditer(text):
+        year, month, day = int(m[1]), int(m[2]), int(m[3])
+        try:
+            if m[4] is None:
+                later += date(year, month, day) > cutoff.date()
+                continue
+            when = datetime(year, month, day, int(m[4]), int(m[5]), int(m[6] or 0))
+        except ValueError:
+            continue
+        zone = m[7]
+        if zone and zone != "Z":
+            sign = -1 if zone[0] == "-" else 1
+            digits = zone[1:].replace(":", "")
+            when -= sign * timedelta(hours=int(digits[:2]), minutes=int(digits[2:]))
+        later += when.replace(tzinfo=timezone.utc) > cutoff
+    return later
+
+
+def check_case(
+    study: Path, case_id: str, *, max_number: int | None = None
+) -> list[Finding]:
+    """The seven checks of FR-A-030 on one bundle. Key opener (supervisor only)."""
+    out: list[Finding] = []
+    try:
+        public = cases.loads_strict(
+            _read(study / CASES_DIRNAME / f"{case_id}.public.json")
+        )
+        key = cases.load_key(study / cases.KEYS_DIRNAME / f"{case_id}.key.json")
+        build = read_build(study, case_id)
+        if not (isinstance(public, dict) and cases.is_utc(public.get("cutoff_at"))):
+            raise cases.CaseError("public file has no valid cutoff_at", "E-LEAK")
+        cutoff = cases.parse_utc(public["cutoff_at"])
+        excerpts = [e for e in public.get("excerpts") or [] if isinstance(e, dict)]
+        sources = [("public file", "\n".join(_strings(public)))]
+        for ex in excerpts:
+            sources.append(
+                (f"excerpt {ex.get('id')}", _read(Path(str(ex.get("text_file")))))
+            )
+        later = read_later_text(study, case_id, key) if key["later_reversed"] else None
+    except (cases.CaseError, OSError) as exc:
+        return [("FAIL", 0, f"cannot load the bundle: {exc}")]
+
+    def fail(n: int, text: str) -> None:
+        out.append(("FAIL", n, text))
+
+    owner = key["owner_words"]
+    owner_grams = six_grams(owner)
+    for label, text in sources:
+        if has_char_run(owner, text):  # 1
+            fail(1, f"{label} holds a 25-character run of the owner's words")
+        later_count = _times_after(text, cutoff)  # 2
+        if later_count:
+            fail(2, f"{label} holds {later_count} timestamp(s) later than cutoff_at")
+        if owner_grams & six_grams(text):  # 5
+            fail(5, f"{label} holds a 6-word sequence of the owner's words")
+
+    # 3: snapshot commit later than cutoff_at.
+    shas = {
+        s for ex in excerpts for s in _SHA_REF_RE.findall(str(ex.get("origin_ref", "")))
+    }
+    if build is None and shas:
+        fail(3, "snapshot commit cannot be checked: no build record")
+    if build is not None:
+        snap_at = build.get("snapshot_at")
+        if cases.is_utc(snap_at):
+            if cases.parse_utc(snap_at) > cutoff:
+                fail(3, "the snapshot commit is later than cutoff_at")
+        elif shas:
+            fail(3, "the build record has no valid snapshot_at")
+        recorded = str(build.get("snapshot_commit") or "")
+        for sha in sorted(shas):
+            if not recorded.startswith(sha):
+                fail(3, f"commit {sha[:12]} is not the recorded snapshot commit")
+
+    # 4: judgment words near an option id (flag for manual review, never a failure).
+    pieces = [*_strings(public), *(t for label, t in sources if label != "public file")]
+    near = sum(
+        bool(_OPTION_ID_RE.search(p[max(0, m.start() - NEAR) : m.end() + NEAR]))
+        for p in pieces
+        for m in _JUDGMENT_RE.finditer(p)
+    )
+    if near:
+        out.append(
+            (
+                "FLAG",
+                4,
+                f"{near} place(s) with a ruling pattern within {NEAR} characters of an option id",
+            )
+        )
+
+    # 6: an issue or pull request number above the pre-cutoff bound.
+    bound = [
+        int(n)
+        for ex in excerpts
+        if ex.get("kind") in ("issue", "comment")
+        for n in _NUMBER_RE.findall(str(ex.get("origin_ref", "")))
+    ]
+    for extra in (max_number, (build or {}).get("max_issue_number")):
+        if isinstance(extra, int) and not isinstance(extra, bool):
+            bound.append(extra)
+    seen = sorted({int(n) for _, t in sources for n in _NUMBER_RE.findall(t)})
+    if seen and not bound:
+        fail(
+            6,
+            "numbers are cited but no pre-cutoff number bound exists (pass --max-number)",
+        )
+    elif seen and seen[-1] > max(bound):
+        high = [n for n in seen if n > max(bound)]
+        fail(6, f"number(s) {high} are higher than the pre-cutoff maximum {max(bound)}")
+
+    # 7: words of the later_reversed evidence.
+    if key["later_reversed"]:
+        if later is None:
+            fail(7, "later_reversed is set but its evidence cannot be read")
+        else:
+            evidence = six_grams(later)
+            for label, text in sources:
+                if evidence & six_grams(text):
+                    fail(
+                        7,
+                        f"{label} holds a 6-word sequence of the later_reversed evidence",
+                    )
+    return sorted(out, key=lambda f: f[1])
+
+
+def _parser(name: str) -> argparse.ArgumentParser:
+    return argparse.ArgumentParser(
+        prog=f"superclaude review decide eval {name}", allow_abbrev=False
+    )
+
+
+def _study_arg(
+    parser: argparse.ArgumentParser, args: list[str]
+) -> tuple[argparse.Namespace, Path]:
+    ns = parser.parse_args(args)
+    study = Path(ns.study)
+    assert_private_root(study)
+    if not study.is_dir():
+        parser.error(f"--study is not a folder: {study}")
+    return ns, study
 
 
 def leak_check_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`leak-check --study <dir> [--case cNN]... [--max-number N]`; exit 0, 1 or 2."""
+    parser = _parser("leak-check")
+    parser.add_argument("--study", required=True)
+    parser.add_argument("--case", action="append")
+    parser.add_argument("--max-number", type=int)
+    ns, study = _study_arg(parser, args)
+    ids = ns.case or sorted(
+        p.name[: -len(".public.json")]
+        for p in (study / CASES_DIRNAME).glob("*.public.json")
+    )
+    if not ids or not all(_CASE_ID_RE.fullmatch(i) for i in ids):
+        _die("E-NOTHING-CHECKED", "no case files to check (or a case id is not cNN)")
+    failed = 0
+    for case_id in ids:
+        findings = check_case(study, case_id, max_number=ns.max_number)
+        failed += any(f[0] == "FAIL" for f in findings)
+        for level, n, detail in findings:
+            print(f"{level} {case_id} check {n}: {detail}")
+        if not findings:
+            print(f"OK {case_id}")
+    print(f"leak-check: {len(ids)} case(s), {failed} failing")
+    if failed:
+        _die("E-LEAK", f"{failed} case(s) failed the leak check")
+    sys.exit(0)
+
+
+# ---------------------------------------------------------------- audit
+
+
+def prompt_files(study: Path) -> list[Path]:
+    return sorted({p for g in PROMPT_GLOBS for p in study.glob(g) if p.is_file()})
+
+
+def audit_study(study: Path) -> tuple[list[tuple[str, str]], list[str], int]:
+    """(hits as (case id, prompt path), case ids with too few words to audit, files searched).
+
+    Key opener (supervisor only). Raises `E-NOTHING-AUDITED` when there is no key or no
+    prompt, so an audit that searched nothing never passes.
+    """
+    keys = load_study_keys(study)
+    files = prompt_files(study)
+    if not keys or not files:
+        raise cases.CaseError(
+            "no keys or no arm and judge prompts to audit", "E-NOTHING-AUDITED"
+        )
+    quotes = {cid: six_grams(k["owner_words"]) for cid, k in keys.items()}
+    short = sorted(cid for cid, g in quotes.items() if not g)
+    hits: list[tuple[str, str]] = []
+    for path in files:
+        try:
+            grams = six_grams(searchable(path.read_text(encoding="utf-8")))
+        except (OSError, UnicodeDecodeError) as exc:
+            raise cases.CaseError(
+                f"cannot read {path}: {exc.__class__.__name__}", "E-AUDIT-UNREADABLE"
+            ) from exc
+        hits += [
+            (cid, str(path.relative_to(study)))
+            for cid, q in quotes.items()
+            if q & grams
+        ]
+    return hits, short, len(files)
+
+
+def audit_main(args: list[str]) -> None:
+    """`audit --study <dir>`: exit 1 (`E-AUDIT-HIT`) on one hit, 0 on none, 2 on usage.
+
+    cli.py routes `audit` here (requirements FR-A-028 h; the leak tools own it).
+    """
+    parser = _parser("audit")
+    parser.add_argument("--study", required=True)
+    _, study = _study_arg(parser, args)
+    try:
+        hits, short, searched = audit_study(study)
+    except cases.CaseError as exc:
+        _die(exc.code, str(exc))
+    for cid in short:
+        print(
+            f"NOTE {cid}: owner words are shorter than {SEQ_LEN} words, so they cannot be audited"
+        )
+    for cid, rel in hits:
+        print(f"HIT {cid}: a {SEQ_LEN}-word sequence of the owner's words is in {rel}")
+    print(f"audit: {searched} prompt file(s) searched, {len(hits)} hit(s)")
+    if hits:
+        _die("E-AUDIT-HIT", f"{len(hits)} hit(s); scoring is blocked")
+    sys.exit(0)
+
+
+# ---------------------------------------------------------------- leak-guard
+
+
+def _git(repo: Path, *args: str) -> str:
+    try:
+        result = _proc.run_readonly(["git", *args], cwd=str(repo))
+    except (OSError, UnicodeDecodeError) as exc:
+        raise cases.CaseError(
+            f"git {args[0]} could not run: {exc.__class__.__name__}", "E-GIT"
+        ) from exc
+    if result.returncode != 0:
+        raise cases.CaseError(
+            f"git {args[0]} failed: {result.stderr.strip()[:200]}", "E-GIT"
+        )
+    return result.stdout
+
+
+def guard_staged(study: Path, repo: Path) -> tuple[list[str], int, int]:
+    """(hit labels, staged file count, private sources scanned) for the staged diff of `repo`.
+
+    Key opener (supervisor only). Raises `E-NOTHING-STAGED` for an empty staged diff and
+    `E-NOTHING-AUDITED` when the study holds no excerpt or key quote to look for.
+    """
+    names = [
+        n for n in _git(repo, "diff", "--cached", "--name-only", "-z").split("\0") if n
+    ]
+    diff = _git(repo, "diff", "--cached", "--no-color", "--no-ext-diff", "--text")
+    if not names and not diff.strip():
+        raise cases.CaseError(
+            "nothing is staged, so nothing was checked", "E-NOTHING-STAGED"
+        )
+    hits: list[str] = []
+    top = _git(repo, "rev-parse", "--show-toplevel").strip()
+    root = os.path.realpath(study)
+    for rel in names:  # where the file IS, never what the diff says
+        where = os.path.realpath(os.path.join(top, rel))
+        if where == root or where.startswith(root + os.sep):
+            hits.append(f"staged file under the private root: {rel}")
+    private: dict[str, set[tuple[str, ...]]] = {
+        f"excerpt {p.relative_to(study)}": six_grams(_read(p))
+        for p in sorted((study / EXCERPTS_DIRNAME).glob("**/*.txt"))
+    }
+    for cid, key in load_study_keys(study).items():
+        private[f"key quote {cid}"] = six_grams(key["owner_words"])
+    private = {label: g for label, g in private.items() if g}
+    if not private:
+        raise cases.CaseError(
+            "no excerpt or key quote of 6 words or more to look for",
+            "E-NOTHING-AUDITED",
+        )
+    staged = six_grams(diff) | six_grams(_ESCAPE_RE.sub(" ", diff))
+    hits += [
+        f"staged text holds a {SEQ_LEN}-word sequence of {label}"
+        for label, g in private.items()
+        if g & staged
+    ]
+    return hits, len(names), len(private)
 
 
 def leak_guard_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`leak-guard --study <dir> [--repo <dir>]`: exit 1 with `E-PRIVATE-STAGED` on a hit,
+    `E-NOTHING-STAGED` when nothing is staged, 0 when clean, 2 on usage."""
+    parser = _parser("leak-guard")
+    parser.add_argument("--study", required=True)
+    parser.add_argument("--repo", default=".")
+    ns, study = _study_arg(parser, args)
+    try:
+        hits, staged, scanned = guard_staged(study, Path(ns.repo))
+    except cases.CaseError as exc:
+        _die(exc.code, str(exc))
+    for hit in hits:
+        print(f"HIT {hit}")
+    print(
+        f"leak-guard: {staged} staged file(s), {scanned} private source(s), {len(hits)} hit(s)"
+    )
+    if hits:
+        _die("E-PRIVATE-STAGED", f"{len(hits)} hit(s); unstage them before committing")
+    sys.exit(0)
diff --git a/tests/review/decide/eval/test_leak.py b/tests/review/decide/eval/test_leak.py
new file mode 100644
index 000000000..8366d6212
--- /dev/null
+++ b/tests/review/decide/eval/test_leak.py
@@ -0,0 +1,606 @@
+"""Tests for the leak checks, the 6-word audit, the staged-content guard and the private-root
+guard (Task 6). Every text here is invented; no owner text appears anywhere."""
+
+from __future__ import annotations
+
+import ast
+import hashlib
+import inspect
+import json
+import os
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.decide.eval import _proc, cases, leak
+
+CUTOFF = "2026-03-10T12:00:00Z"
+OWNER = "We settle on the second approach because the migration path stays reversible and cheap"
+SHORT_OWNER = "go with plan b not c"  # 6 words, under 25 characters
+LONG_ONE_WORD_RUN = "xylophone-quartz-meridian-fjord"  # 31 characters, 4 words
+BASE_TEXT = (
+    "The team compared two approaches for the cache layer. Approach A keeps one shared "
+    "store. Approach B splits stores by region and costs more to run."
+)
+
+
+# ---------------------------------------------------------------- bundle builder
+
+
+def sha(text: str) -> str:
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+def write_bundle(
+    study: Path,
+    case_id: str = "c07",
+    *,
+    texts: tuple[str, ...] = (BASE_TEXT,),
+    kinds: tuple[str, ...] | None = None,
+    refs: tuple[str, ...] | None = None,
+    owner: str = OWNER,
+    later_reversed: bool = False,
+    later_ref: str | None = None,
+    later_text: str | None = None,
+    build: dict | None = None,
+) -> None:
+    excerpts = []
+    for i, text in enumerate(texts, start=1):
+        target = study / "excerpts" / case_id / f"x{i:02d}.txt"
+        target.parent.mkdir(parents=True, exist_ok=True)
+        target.write_text(text, encoding="utf-8")
+        excerpts.append(
+            {
+                "id": f"x{i:02d}",
+                "kind": kinds[i - 1] if kinds else "transcript-excerpt",
+                "origin_ref": refs[i - 1] if refs else f"session-{i}.jsonl:{i}",
+                "source_at": "2026-03-10T10:00:00Z",
+                "text_file": str(target),
+                "sha256": sha(text),
+                "text": text,
+            }
+        )
+    public = {
+        "schema": cases.CASE_SCHEMA,
+        "case_id": case_id,
+        "cutoff_at": CUTOFF,
+        "strata": {
+            "option_count": 2,
+            "binary": True,
+            "override": False,
+            "domain": "tooling",
+            "week": "2026-W11",
+        },
+        "decision": {
+            "id": "d1",
+            "title": "Cache layout",
+            "question": "Which cache layout should the team adopt?",
+            "options": [
+                {"id": "o1", "text": "One shared store"},
+                {"id": "o2", "text": "Stores split by region"},
+            ],
+            "source_refs": [e["text_file"] for e in excerpts],
+            "context": cases.render_context(excerpts),
+        },
+        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
+        "recommendation_stripped": True,
+    }
+    key = {
+        "schema": cases.KEY_SCHEMA,
+        "case_id": case_id,
+        "human_option_id": "o2",
+        "owner_words": owner,
+        "owner_words_ref": {"kind": "transcript", "ref": "s.jsonl:9", "at": CUTOFF},
+        "agent_recommended_option_id": None,
+        "had_recommendation": False,
+        "later_reversed": later_reversed,
+        "later_answer_ref": later_ref,
+    }
+    assert cases.validate_public(public) == []
+    assert cases.validate_key(key) == []
+    (study / "cases").mkdir(parents=True, exist_ok=True)
+    (study / "keys").mkdir(parents=True, exist_ok=True)
+    (study / "cases" / f"{case_id}.public.json").write_text(json.dumps(public), encoding="utf-8")
+    (study / "keys" / f"{case_id}.key.json").write_text(json.dumps(key), encoding="utf-8")
+    if build is not None:
+        (study / "keys" / f"{case_id}.build.json").write_text(json.dumps(build), encoding="utf-8")
+    if later_text is not None:
+        (study / "keys" / f"{case_id}.later.txt").write_text(later_text, encoding="utf-8")
+
+
+@pytest.fixture
+def study(tmp_path: Path) -> Path:
+    root = tmp_path / "private" / "s1"
+    root.mkdir(parents=True)
+    return root
+
+
+def fails(findings) -> list[int]:
+    return sorted({n for level, n, _ in findings if level == "FAIL"})
+
+
+def flags(findings) -> list[int]:
+    return sorted({n for level, n, _ in findings if level == "FLAG"})
+
+
+def run(fn, args, capsys):
+    with pytest.raises(SystemExit) as exc:
+        fn([str(a) for a in args])
+    out = capsys.readouterr()
+    return exc.value.code, out.out, out.err
+
+
+# ---------------------------------------------------------------- check 1: 25-character run
+
+
+def test_clean_bundle_passes_all_seven_checks(study):
+    write_bundle(study)
+    assert leak.check_case(study, "c07") == []
+
+
+def test_check1_fails_on_a_25_character_run_and_passes_below_it(study):
+    write_bundle(study, owner=LONG_ONE_WORD_RUN, texts=(f"Notes {LONG_ONE_WORD_RUN} end.",))
+    assert fails(leak.check_case(study, "c07")) == [1]
+    write_bundle(study, owner=LONG_ONE_WORD_RUN, texts=("Notes xylophone-quartz-meridia end.",))
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+def test_check1_also_reads_the_public_file_text(study):
+    write_bundle(study, owner=LONG_ONE_WORD_RUN)
+    path = study / "cases" / "c07.public.json"
+    obj = json.loads(path.read_text(encoding="utf-8"))
+    obj["decision"]["question"] += f" ({LONG_ONE_WORD_RUN})"
+    path.write_text(json.dumps(obj), encoding="utf-8")
+    assert fails(leak.check_case(study, "c07")) == [1]
+
+
+# ---------------------------------------------------------------- check 2: timestamps
+
+
+@pytest.mark.parametrize(
+    "stamp",
+    [
+        "2026-03-10T12:00:01Z",
+        "2026-03-11T09:00:00Z",
+        "2026-04-01",
+        "2026-03-10 12:30",
+        "2026-03-10T11:00:00-02:00",  # 13:00 UTC
+    ],
+)
+def test_check2_fails_on_a_later_timestamp(study, stamp):
+    write_bundle(study, texts=(f"{BASE_TEXT} Logged at {stamp}.",))
+    assert fails(leak.check_case(study, "c07")) == [2]
+
+
+@pytest.mark.parametrize(
+    "stamp",
+    [
+        "2026-03-10T12:00:00Z",
+        "2026-03-10T11:59:59Z",
+        "2026-03-10",
+        "2026-02-28T23:00:00Z",
+        "2026-03-10T13:00:00+02:00",  # 11:00 UTC
+        "2026-13-45",  # not a date
+    ],
+)
+def test_check2_passes_on_an_earlier_or_equal_timestamp(study, stamp):
+    write_bundle(study, texts=(f"{BASE_TEXT} Logged at {stamp}.",))
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+# ---------------------------------------------------------------- check 3: snapshot commit
+
+
+COMMIT = "abcdef1234567890abcdef1234567890abcdef12"
+
+
+def file_bundle(study, **build):
+    write_bundle(
+        study,
+        texts=(BASE_TEXT,),
+        kinds=("file",),
+        refs=(f"src/cache.py@{COMMIT[:12]}",),
+        build={"case_id": "c07", "snapshot_commit": COMMIT, "snapshot_at": "2026-03-09T08:00:00Z", **build},
+    )
+
+
+def test_check3_passes_for_a_snapshot_before_the_cutoff(study):
+    file_bundle(study)
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+def test_check3_fails_for_a_snapshot_after_the_cutoff(study):
+    file_bundle(study, snapshot_at="2026-03-10T12:00:01Z")
+    assert fails(leak.check_case(study, "c07")) == [3]
+
+
+def test_check3_fails_for_a_commit_that_is_not_the_recorded_snapshot(study):
+    file_bundle(study, snapshot_commit="1234567890abcdef1234567890abcdef12345678")
+    assert fails(leak.check_case(study, "c07")) == [3]
+
+
+def test_check3_fails_when_a_commit_is_cited_but_no_build_record_exists(study):
+    write_bundle(study, kinds=("file",), refs=(f"src/cache.py@{COMMIT[:12]}",))
+    assert fails(leak.check_case(study, "c07")) == [3]
+
+
+# ---------------------------------------------------------------- check 4: flag only
+
+
+def test_check4_flags_a_ruling_pattern_near_an_option_id_without_failing(study, capsys):
+    write_bundle(study, texts=(f"{BASE_TEXT} The owner decided o2 was fine.",))
+    findings = leak.check_case(study, "c07")
+    assert flags(findings) == [4] and fails(findings) == []
+    code, out, _ = run(leak.leak_check_main, ["--study", study], capsys)
+    assert code == 0 and "FLAG c07 check 4" in out
+
+
+@pytest.mark.parametrize(
+    "phrase", ["owner chose", "Owner Approved", "owner picked", "Ruling:", "ANSWERED"]
+)
+def test_check4_matches_each_pattern(study, phrase):
+    write_bundle(study, texts=(f"{BASE_TEXT} {phrase} o1 for now.",))
+    assert flags(leak.check_case(study, "c07")) == [4]
+
+
+def test_check4_does_not_flag_a_pattern_far_from_an_option_id(study):
+    far = "Ruling pending. " + "word " * 80 + "later o1 appears."
+    write_bundle(study, texts=(far,))
+    assert flags(leak.check_case(study, "c07")) == []
+
+
+def test_check4_does_not_flag_text_without_the_patterns(study):
+    write_bundle(study, texts=(f"{BASE_TEXT} Option o1 is cheaper.",))
+    assert flags(leak.check_case(study, "c07")) == []
+
+
+# ---------------------------------------------------------------- check 5: 6-word sequence
+
+
+def test_check5_fails_on_a_6_word_sequence_and_ignores_case_and_punctuation(study):
+    write_bundle(study, owner=SHORT_OWNER, texts=(f"{BASE_TEXT} So: Go, with PLAN b -- not c, then.",))
+    assert fails(leak.check_case(study, "c07")) == [5]
+
+
+def test_check5_passes_on_five_matching_words(study):
+    write_bundle(study, owner=SHORT_OWNER, texts=(f"{BASE_TEXT} So go with plan b today.",))
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+# ---------------------------------------------------------------- check 6: issue numbers
+
+
+def issue_bundle(study, text: str):
+    write_bundle(
+        study,
+        texts=("Issue text about the cache layer.", text),
+        kinds=("issue", "transcript-excerpt"),
+        refs=("issue 100", "session-2.jsonl:2"),
+    )
+
+
+def test_check6_fails_on_a_number_above_the_pre_cutoff_maximum(study):
+    issue_bundle(study, "A follow-up in #101 and PR 130 came up.")
+    findings = leak.check_case(study, "c07")
+    assert fails(findings) == [6]
+    assert "[101, 130]" in findings[0][2]
+
+
+def test_check6_passes_on_numbers_up_to_the_maximum(study):
+    issue_bundle(study, "See #99 and issue 100 for details.")
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+def test_check6_fails_closed_when_numbers_are_cited_without_any_bound(study):
+    write_bundle(study, texts=(f"{BASE_TEXT} It relates to #12.",))
+    assert fails(leak.check_case(study, "c07")) == [6]
+
+
+def test_check6_uses_max_number_and_the_build_record_as_the_bound(study):
+    write_bundle(study, texts=(f"{BASE_TEXT} It relates to #12.",))
+    assert fails(leak.check_case(study, "c07", max_number=12)) == []
+    assert fails(leak.check_case(study, "c07", max_number=11)) == [6]
+    write_bundle(study, texts=(f"{BASE_TEXT} It relates to #12.",), build={"max_issue_number": 20})
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+# ---------------------------------------------------------------- check 7: later_reversed evidence
+
+
+LATER = "Actually we reverse that choice once the audit results finally arrive"
+
+
+def test_check7_fails_when_the_public_text_holds_words_of_the_later_evidence(study):
+    write_bundle(
+        study,
+        texts=(f"{BASE_TEXT} Note: reverse that choice once the audit results.",),
+        later_reversed=True,
+        later_text=LATER,
+    )
+    assert fails(leak.check_case(study, "c07")) == [7]
+
+
+def test_check7_passes_when_the_texts_share_no_6_word_sequence(study):
+    write_bundle(study, later_reversed=True, later_text=LATER)
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+def test_check7_fails_closed_when_the_evidence_cannot_be_read(study):
+    write_bundle(study, later_reversed=True, later_ref="missing-file.jsonl:3")
+    assert fails(leak.check_case(study, "c07")) == [7]
+
+
+def test_check7_reads_the_evidence_from_a_transcript_line(study, tmp_path):
+    transcript = tmp_path / "later.jsonl"
+    line = {"type": "user", "message": {"role": "user", "content": LATER}}
+    transcript.write_text("{}\n" + json.dumps(line) + "\n", encoding="utf-8")
+    write_bundle(
+        study,
+        texts=(f"{BASE_TEXT} Then: reverse that choice once the audit results.",),
+        later_reversed=True,
+        later_ref=f"{transcript}:2",
+    )
+    assert fails(leak.check_case(study, "c07")) == [7]
+
+
+def test_check7_is_skipped_when_the_case_was_not_reversed(study):
+    write_bundle(study, texts=(f"{BASE_TEXT} reverse that choice once the audit results.",), later_text=LATER)
+    assert fails(leak.check_case(study, "c07")) == []
+
+
+# ---------------------------------------------------------------- leak-check command
+
+
+def test_leak_check_command_exit_codes_and_no_private_text_in_output(study, capsys):
+    write_bundle(study, "c01")
+    write_bundle(study, "c02", texts=(f"{BASE_TEXT} {OWNER}",))
+    code, out, err = run(leak.leak_check_main, ["--study", study, "--case", "c01"], capsys)
+    assert code == 0 and "OK c01" in out
+    code, out, err = run(leak.leak_check_main, ["--study", study], capsys)
+    assert code == 1 and "FAIL c02 check 1" in out and "E-LEAK" in err
+    assert "migration path" not in out + err
+
+
+def test_leak_check_usage_and_empty_study(study, tmp_path, capsys):
+    assert run(leak.leak_check_main, [], capsys)[0] == 2
+    assert run(leak.leak_check_main, ["--study", tmp_path / "nowhere"], capsys)[0] == 2
+    code, _, err = run(leak.leak_check_main, ["--study", study], capsys)
+    assert code == 1 and "E-NOTHING-CHECKED" in err
+
+
+def test_leak_check_fails_a_case_whose_key_is_missing(study):
+    write_bundle(study)
+    (study / "keys" / "c07.key.json").unlink()
+    assert fails(leak.check_case(study, "c07")) == [0]
+
+
+# ---------------------------------------------------------------- audit
+
+
+SENTENCE = "the migration path stays reversible and cheap"  # planted, 7 words
+
+
+def write_prompt(study: Path, rel: str, text: str, *, as_json: bool = False) -> Path:
+    path = study / rel
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(json.dumps({"decisions": [{"context": text}]}) if as_json else text, encoding="utf-8")
+    return path
+
+
+def test_audit_passes_when_no_prompt_holds_a_6_word_sequence(study, capsys):
+    write_bundle(study)
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", BASE_TEXT, as_json=True)
+    write_prompt(study, "judgments/c07/o1-vs-o2/j1-ab/input.txt", f"Judge text. {SENTENCE[:30]}")
+    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 0 and "2 prompt file(s) searched, 0 hit(s)" in out
+
+
+def test_audit_exits_1_on_one_planted_sentence_in_an_arm_prompt(study, capsys):
+    write_bundle(study)
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", f"{BASE_TEXT}\n{SENTENCE}\nMore.", as_json=True)
+    code, out, err = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 1 and "HIT c07" in out and "E-AUDIT-HIT" in err
+    assert "runs/a1/c07/run-1/out/request.json" in out
+    assert "reversible" not in out + err
+
+
+def test_audit_finds_a_sentence_in_a_judge_prompt(study, capsys):
+    write_bundle(study)
+    write_prompt(study, "judgments/c07/o1-vs-o2/j1-ab/input.txt", "Judge. We SETTLE on, the second approach, because the.")
+    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 1 and "judgments/c07/o1-vs-o2/j1-ab/input.txt" in out
+
+
+def test_audit_does_not_search_the_private_reader_prompts(study, capsys):
+    write_bundle(study)
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", BASE_TEXT, as_json=True)
+    write_prompt(study, "preflight/case-audit/c07/mapping-reader/input.txt", f"Owner said: {OWNER}")
+    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 0 and "1 prompt file(s) searched" in out
+
+
+def test_audit_passes_on_five_matching_words(study, capsys):
+    write_bundle(study)
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", "the second approach because the", as_json=True)
+    assert run(leak.audit_main, ["--study", study], capsys)[0] == 0
+
+
+def test_audit_never_passes_with_nothing_to_search(study, capsys):
+    write_bundle(study)
+    code, _, err = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 1 and "E-NOTHING-AUDITED" in err
+
+
+def test_audit_notes_a_key_with_fewer_than_6_words(study, capsys):
+    write_bundle(study, owner="go with b")
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", BASE_TEXT, as_json=True)
+    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 0 and "NOTE c07" in out
+
+
+# ---------------------------------------------------------------- staged-diff guard
+
+
+@pytest.fixture(autouse=True)
+def _clean_git_env(monkeypatch):
+    for name in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_COMMON_DIR"):
+        monkeypatch.delenv(name, raising=False)
+
+
+def git(repo: Path, *args: str) -> None:
+    subprocess.run(
+        ["git", "-C", str(repo), "-c", "user.email=t@example.invalid", "-c", "user.name=t",
+         "-c", "commit.gpgsign=false", *args],
+        check=True, capture_output=True, text=True,
+    )
+
+
+@pytest.fixture
+def repo(tmp_path: Path) -> Path:
+    path = tmp_path / "repo"
+    path.mkdir()
+    git(path, "init", "-q")
+    (path / "README.md").write_text("A plain readme.\n", encoding="utf-8")
+    git(path, "add", "README.md")
+    git(path, "commit", "-q", "-m", "init")
+    return path
+
+
+def guard(study, repo, capsys):
+    return run(leak.leak_guard_main, ["--study", study, "--repo", repo], capsys)
+
+
+def test_guard_blocks_a_staged_excerpt(study, repo, capsys):
+    write_bundle(study)
+    (repo / "notes.md").write_text(f"Copied by mistake: {BASE_TEXT}\n", encoding="utf-8")
+    git(repo, "add", "notes.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err and "excerpt excerpts/c07/x01.txt" in out
+    assert "cache layer" not in out + err
+
+
+def test_guard_blocks_a_staged_key_quote_even_inside_escaped_json(study, repo, capsys):
+    write_bundle(study)
+    (repo / "scores.json").write_text(json.dumps({"note": f"line one\n{OWNER}\nline three"}), encoding="utf-8")
+    git(repo, "add", "scores.json")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err and "key quote c07" in out
+
+
+def test_guard_blocks_a_staged_file_located_under_the_private_root(study, repo, capsys):
+    write_bundle(study)
+    os.symlink(study / "excerpts" / "c07" / "x01.txt", repo / "link.txt")
+    git(repo, "add", "link.txt")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err
+    assert "staged file under the private root: link.txt" in out
+
+
+def test_guard_passes_a_summary_that_only_names_the_private_root(study, repo, capsys):
+    write_bundle(study)
+    (repo / "summary.md").write_text(
+        f"Scores were computed from files kept in the private root {study} and nothing else.\n",
+        encoding="utf-8",
+    )
+    git(repo, "add", "summary.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 0, err
+    assert "0 hit(s)" in out
+
+
+def test_guard_passes_a_clean_non_empty_staged_diff(study, repo, capsys):
+    write_bundle(study)
+    (repo / "freeze.json").write_text('{"cases": 30, "ids": ["c01", "c02"]}\n', encoding="utf-8")
+    git(repo, "add", "freeze.json")
+    code, out, _ = guard(study, repo, capsys)
+    assert code == 0 and "1 staged file(s)" in out
+
+
+def test_guard_exits_1_when_nothing_is_staged(study, repo, capsys):
+    write_bundle(study)
+    (repo / "unstaged.md").write_text("not staged\n", encoding="utf-8")
+    code, _, err = guard(study, repo, capsys)
+    assert code == 1 and "E-NOTHING-STAGED" in err
+
+
+def test_guard_never_passes_when_the_study_holds_nothing_to_look_for(study, repo, capsys):
+    (study / "keys").mkdir()
+    (repo / "a.md").write_text("some text\n", encoding="utf-8")
+    git(repo, "add", "a.md")
+    code, _, err = guard(study, repo, capsys)
+    assert code == 1 and "E-NOTHING-AUDITED" in err
+
+
+def test_guard_outside_a_repository_exits_1(study, tmp_path, capsys):
+    write_bundle(study)
+    plain = tmp_path / "plain"
+    plain.mkdir()
+    code, _, err = guard(study, plain, capsys)
+    assert code == 1 and "E-GIT" in err
+
+
+# ---------------------------------------------------------------- private-root guard
+
+
+def test_assert_private_root_exits_1_for_a_root_inside_a_repository(repo, capsys):
+    inside = repo / "deep" / "study"
+    inside.mkdir(parents=True)
+    with pytest.raises(SystemExit) as exc:
+        leak.assert_private_root(inside)
+    assert exc.value.code == 1
+    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
+
+
+def test_assert_private_root_accepts_a_root_outside_every_repository(study):
+    leak.assert_private_root(study)
+
+
+@pytest.mark.parametrize("main", ["leak_check_main", "audit_main", "leak_guard_main"])
+def test_every_command_calls_the_private_root_guard_first(main, repo, capsys):
+    inside = repo / "study"
+    inside.mkdir()
+    code, _, err = run(getattr(leak, main), ["--study", inside], capsys)
+    assert code == 1 and "E-PRIVATE-ROOT" in err
+
+
+# ---------------------------------------------------------------- module rules
+
+
+def test_leak_module_imports_no_subprocess_and_no_live_module():
+    tree = ast.parse(inspect.getsource(leak))
+    names: set[str] = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            names.update(a.name for a in node.names)
+        elif isinstance(node, ast.ImportFrom):
+            names.add(node.module or "")
+            names.update(f"{node.module}.{a.name}" for a in node.names)
+    assert "subprocess" not in names
+    assert not {n for n in names if n.rpartition(".")[2] in ("runner", "evidence", "proxy", "case_audit")}
+    assert "superclaude.cli.pipeline.process" not in names
+    assert "os.system" not in inspect.getsource(leak)
+
+
+def test_leak_module_runs_git_only_through_proc_with_read_only_subcommands():
+    tree = ast.parse(inspect.getsource(leak))
+    subcommands = {
+        node.args[1].value
+        for node in ast.walk(tree)
+        if isinstance(node, ast.Call)
+        and isinstance(node.func, ast.Name)
+        and node.func.id == "_git"
+        and len(node.args) > 1
+        and isinstance(node.args[1], ast.Constant)
+    }
+    assert subcommands == {"diff", "rev-parse"}
+    assert subcommands <= _proc.GIT_READ
+    assert "run_readonly" in inspect.getsource(leak)
+
+
+def test_leak_functions_that_read_keys_are_registered_as_key_openers():
+    registered = set(cases.KEY_OPENERS)
+    for name in ("load_study_keys", "read_build", "read_later_text", "check_case", "audit_study", "guard_staged"):
+        dotted = f"{leak.__name__}.{name}"
+        assert dotted in registered and callable(getattr(leak, name))
+    assert not registered & set(cases.MODEL_INPUT_PATH)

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
