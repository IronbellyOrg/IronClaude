e993838490819fa7a0cfb58d064ec7c1e5b6899d
Review one task for spec compliance.

Task brief: ## Task 5: Implement harvest, eligibility, strata and the seeded draw

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/harvest.py` and `tests/review/decide/eval/test_harvest.py`. `superclaude review decide eval harvest --out <pool.jsonl>` scans four read-only sources and writes one candidate row per past decision holding references only (path plus line or comment id, timestamps, option count, strata tags) and no text: S1 session transcripts under `~/.claude/projects/-home-coder-workspaces-IronClaude*/*.jsonl` and under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-*/*.jsonl` (an assistant message with a `DECISION NEEDED:` line or an `AskUserQuestion` with options, followed in the same session by an owner message), S2 decision records (index only), S3 the owner memory folder (pointer only), S4 owner issue comments read with `gh` against `IronbellyOrg/IronClaude` only. A candidate needs a primary source (S1 or S4) with a UTC timestamp (FR-A-020); duplicates collapse to the earliest ask (FR-A-021). Eligibility rules E1 to E13 of requirements section 4.2 (verbatim owner words in a primary source; at least 2 explicit options; answer maps to exactly one option; a source dated before the answer; not about Decide or this eval; not a bare go or stop; no chat-only fact; secret scan clean; the owner's own typed message or a relay quoting it; not "you decide" or "later"; context fits 120 KB; one ask yields at most two cases; not an issue 409 decision) with each exclusion logged to `excluded.jsonl` under its rule id. The issue 409 matcher compares candidates with `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` by question text and answer date (FR-A-032). Strata (FR-A-023) and quotas (FR-A-024): binary at most 12; three or more options at least 10; override at least 6 when the pool has 6; at most 3 per source file or session, 6 per ISO week, 10 per domain and 2 per issue number. Draw (FR-A-025): shuffle the eligible pool with seed `int(sha256(pool.jsonl bytes)[:16], 16)`, walk it in order, take each candidate that keeps every quota satisfiable, write `selection.json` with the chosen ids, order and every skipped candidate with its rule or quota id, and the eligible candidates beyond the drawn 30 in the same walk order, the ordered tail that Tasks 16 and 18 read (F1); the tail holds only candidates after the 30th pick, each eligible and not skipped, so a candidate skipped for a quota on the way to the 30th pick is not in it (L8). Count E before any freeze (FR-A-026): E at least 30 takes 30; when the quota-satisfying draw has fewer than 30 cases, or E is below 30, it prints one `DECISION NEEDED:` line offering n equal to the draw size or wider sources, relaxes no quota and pads nothing. It also reports the count of eligible decisions available beyond the drawn 30.

Acceptance criteria:
- Tests on synthetic transcripts and comments show each of E1 to E13 excluding or admitting, the 409 matcher, each quota, determinism (same pool bytes give byte-identical `selection.json`), replacement by the next seeded candidate, the quota-shortfall stop line (a pool of 40 with 12 non-binary cases gives a 24-case draw and the `DECISION NEEDED:` line) and the E below 30 stop line, and that a worktree-session transcript under the second S1 pattern is read.
- The harvest writes no case text into `pool.jsonl` (a test asserts only reference fields are present) and refuses an output path inside a git checkout.
- `uv run pytest tests/review/decide/eval/test_harvest.py -v` passes; the `gh` call goes through `_proc.py` and tests replace it.

AC ids (in the order of the Acceptance criteria list): T5.AC1, T5.AC2, T5.AC3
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
Start sha: e993838490819fa7a0cfb58d064ec7c1e5b6899d
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/harvest.py b/src/superclaude/cli/review/decide/eval/harvest.py
index 0c83ae1c9..dafc9dbae 100644
--- a/src/superclaude/cli/review/decide/eval/harvest.py
+++ b/src/superclaude/cli/review/decide/eval/harvest.py
@@ -1,16 +1,937 @@
-"""Harvest of eligible past decisions (CORE layer).
+"""Harvest of eligible past decisions, the issue 409 matcher and the seeded draw (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: section 4.1 to 4.3 (FR-A-020 to FR-A-026), FR-A-032, FR-A-035.
+
+`eval harvest --out <pool.jsonl>` scans four read-only sources:
+
+- S1 session transcripts (two folder patterns, main checkout and worktree sessions),
+- S2 decision records and S3 the owner memory folder (file names only, never opened:
+  they are pointers and never make a candidate),
+- S4 owner issue comments, read with `gh api` against `IronbellyOrg/IronClaude` only,
+  through `_proc.run_readonly`.
+
+Text is read in memory to judge eligibility (E1 to E13) and is never written: a row of
+`pool.jsonl` holds references (`POOL_KEYS`) only. Eligible candidates go to `pool.jsonl`,
+every exclusion to `excluded.jsonl` beside it. `eval select` (`select_main`) is the
+seeded, quota-bound draw that reads `pool.jsonl` and writes `selection.json`.
+
+This module reads no key files (`cases.KEY_OPENERS` is not touched) and holds no
+model-input function.
 """
 
 from __future__ import annotations
 
+import argparse
+import hashlib
+import json
+import random
+import re
 import sys
+from collections import Counter
+from dataclasses import dataclass, field
+from datetime import datetime
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.decide.eval import _proc, cases
+
+REPO = "IronbellyOrg/IronClaude"
+# The owner's GitHub login: an explicit run input (`--owner-login`); the default is the
+# login named in the repository's own decision records. A login alone proves nothing
+# (an agent can post under it), so S4 answers also pass the E9 agent-marker check.
+DEFAULT_OWNER_LOGIN = "ironbelly"
+S1_PATTERNS = (
+    "-home-coder-workspaces-IronClaude*/*.jsonl",
+    "-home-coder-workspaces-worktrees-IronClaude-*/*.jsonl",
+)
+DEFAULT_409 = (
+    ".dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/"
+    "open-decisions.md"
+)
+S2_GLOB = ".dev/**/owner-questions*.md"
+N = 30
+CONTEXT_LIMIT_BYTES = 120 * 1024
+# Caps and floors of FR-A-024.
+CAP_BINARY, CAP_SESSION, CAP_WEEK, CAP_DOMAIN, CAP_ISSUE = 12, 3, 6, 10, 2
+FLOOR_MULTI, FLOOR_OVERRIDE = 10, 6
+SELECTION_SCHEMA = "decide-eval-selection/1"
+
+POOL_KEYS = frozenset(
+    {
+        "id",
+        "source",
+        "session",
+        "ask_ref",
+        "answer_ref",
+        "decision_index",
+        "ask_at",
+        "answer_at",
+        "issue",
+        "strata",
+    }
+)
+STRATA_KEYS = frozenset({"option_count", "binary", "override", "domain", "week"})
+# Which failing rule is logged when several fail (the others stay in `rules`).
+RULE_PRIORITY = (
+    "E1", "E2", "E5", "E13", "E8", "E9", "E6", "E10", "E7", "E3", "E4", "E11", "E12",
+)  # fmt: skip
+
+
+class HarvestError(Exception):
+    """A named harvest problem; `code` is printed on exit 1."""
+
+    def __init__(self, code: str, message: str) -> None:
+        super().__init__(message)
+        self.code = code
+
+
+# ---------------------------------------------------------------- small text helpers
+
+
+def _norm(text: str) -> str:
+    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))
+
+
+_DN_RE = re.compile(r"(?m)^[ \t>*_-]*DECISION NEEDED:")
+_OPT_RE = re.compile(
+    r"^\s*(?:[-*]\s+)?(?:\*\*)?"
+    r"(?:\(?(?:option\s+)?([A-Za-z]|\d{1,2})[).:]|option\s+([A-Za-z0-9]+)\s*[:.)-])"
+    r"\s*(?:\*\*)?\s*(\S.*)$",
+    re.IGNORECASE,
+)
+_TAG_RE = re.compile(r"(?i)\s*\(recommended\)")
+_REC_RE = re.compile(
+    r"(?i)\brecommend(?:s|ed|ation)?\b[^.\n]{0,20}?\boption\s+\(?([A-Za-z]|\d{1,2})\b"
+)
+_LEAD_RE = re.compile(
+    r"(?i)^\s*(?:option\s+)?\(?([A-Za-z]|\d{1,2})\)?\s*(?:[.,:;!)\u2014-]|$)"
+)
+_ISSUE_RE = re.compile(r"(?i)(?:#|\bissues?\s+)(\d{2,5})\b")
+
+
+def _label_index(label: str) -> int:
+    return int(label) - 1 if label.isdigit() else ord(label.lower()) - ord("a")
+
+
+def parse_options(text: str) -> tuple[list[str], int | None]:
+    """Options of a text ask (first run `A) ..`, `1. ..`) and the recommended index."""
+    marker = _DN_RE.search(text)
+    body = text[marker.start() :] if marker else text
+    runs: list[tuple[list[str], int | None]] = []
+    run: list[str] = []
+    run_rec: int | None = None
+    for line in body.splitlines():
+        m = _OPT_RE.match(line)
+        if not m:
+            continue
+        idx = _label_index(m.group(1) or m.group(2) or "")
+        if idx == 0 and run:
+            runs.append((run, run_rec))
+            run, run_rec = [], None
+        if idx != len(run):
+            continue
+        if _TAG_RE.search(m.group(3)):
+            run_rec = idx
+        run.append(_TAG_RE.sub("", m.group(3)).strip(" *"))
+    if run:
+        runs.append((run, run_rec))
+    options, recommended = next(
+        (r for r in runs if len(r[0]) >= 2), runs[0] if runs else ([], None)
+    )
+    rec_match = _REC_RE.search(body)
+    if rec_match and recommended is None:
+        recommended = _label_index(rec_match.group(1))
+    if recommended is not None and recommended >= len(options):
+        recommended = None
+    return options, recommended
+
+
+def map_answer(answer: str, options: list[str]) -> int | None:
+    """Index of the one option the answer names, or None (off-list or ambiguous)."""
+    texts = [_norm(t) for t in options]
+    flat = _norm(answer)
+    if flat and texts.count(flat) == 1:
+        return texts.index(flat)
+    lead = _LEAD_RE.match(answer)
+    by_label = _label_index(lead.group(1)) if lead else None
+    if by_label is not None and by_label >= len(options):
+        by_label = None
+    hits = [
+        i
+        for i, t in enumerate(texts)
+        if len(t) >= 3 and re.search(rf"\b{re.escape(t)}\b", flat)
+    ]
+    hits = [i for i in hits if not any(j != i and texts[i] in texts[j] for j in hits)]
+    if by_label is not None:
+        return by_label if not hits or by_label in hits else None
+    return hits[0] if len(hits) == 1 else None
+
+
+_DOMAIN_WORDS = (
+    ("models", r"\b(model|opus|sonnet|haiku|tier|alias|llm)s?\b"),
+    ("release", r"\b(release|version|changelog|publish|tag)s?\b"),
+    ("orchestration", r"\b(orchestrat\w*|coordinator|worker|worktree|watcher|dispatch)s?\b"),
+    ("tooling", r"\b(cli|tool|hook|lint|command|skill|script|test)s?\b"),
+    ("process", r"\b(process|workflow|policy|rule|plan|review|issue|pr)s?\b"),
+)  # fmt: skip
+
+
+def classify_domain(text: str) -> str:
+    for name, pattern in _DOMAIN_WORDS:
+        if re.search(pattern, text, re.IGNORECASE):
+            return name
+    return "other"
+
+
+# ---------------------------------------------------------------- eligibility patterns
+
+_DECIDE_RE = re.compile(
+    r"(?i)(/sc:decide|sc-decide|decide[-_ ]eval|decide[-_ ]request|decide[-_ ]result"
+    r"|owner30|\bdecide (?:eval|track|command|pipeline|baseline)"
+    r"|(?:#|\bissues?\s+)917\b)"
+)
+_BARE = frozenset(
+    {
+        "yes", "y", "ok", "okay", "go", "go ahead", "approved", "approve", "proceed",
+        "stop", "no", "sure", "do it", "lgtm", "yep", "agreed", "accepted", "fine",
+        "default", "recommended", "the default", "go with the recommendation",
+        "go with the default", "go with recommended", "do the recommended",
+        "looks good",
+    }
+)  # fmt: skip
+_DEFER_STRONG_RE = re.compile(
+    r"(?i)\b(you decide|you choose|you pick|your call|up to you|ask me again"
+    r"|ask me later|not now|defer(?:red)?)\b"
+)
+_LATER_RE = re.compile(r"(?i)\blater\b")
+_CHAT_ONLY_RE = re.compile(
+    r"(?i)\b(as i (?:said|mentioned|told)|i (?:told|mentioned) you"
+    r"|on the (?:dashboard|other terminal|other screen)"
+    r"|in (?:the |an? )?(?:other|another) (?:terminal|session|chat))\b"
+)
+_MACHINE_PREFIXES = (
+    "<task-notification", "<system-reminder", "<command-name", "<command-message",
+    "<local-command", "[Request interrupted", "Caveat:",
+)  # fmt: skip
+_DELEGATED_RE = re.compile(
+    r"(?i)\b(delegated authority|under (?:the )?(?:standing|delegated) "
+    r"(?:rule|authority)|(?:coordinator|agent) (?:ruled|decided|approved|answered)"
+    r"|ruling:)"
+)
+_RELAY_RE = re.compile(
+    r"(?i)\b(?:the )?(?:owner|he|she)\s+(?:said|answered|wrote|replied|ruled|approved|chose)\b"
+)
+_QUOTE_RE = re.compile(r"[\"\u201c\u201d]|(?m:^>)")
+_AGENT_COMMENT_RE = re.compile(
+    r"(?i)(generated with \[?claude code|co-authored-by|\U0001f916|<!-- sc:"
+    r"|posted by (?:the )?(?:coordinator|agent))"
+)
+
+
+# ---------------------------------------------------------------- candidates
+
+
+@dataclass
+class Cand:
+    source: str  # "S1" or "S4"
+    session: str  # transcript path or "issue <N>"
+    ask_ref: str
+    answer_ref: str
+    index: int
+    ask_at: str | None
+    answer_at: str | None
+    question: str
+    options: list[str]
+    recommended: int | None
+    answer: str
+    context_bytes: int
+    other_before: bool
+    answer_kind: str  # typed | selection | machine | comment | agent-comment
+    issue: int | None
+    superseded: bool = False
+    partial: bool = False
+    rules: list[str] = field(default_factory=list)
+    matched_409: str | None = None
+    duplicate_of: str | None = None
+
+    @property
+    def cid(self) -> str:
+        raw = f"{self.source}|{self.session}|{self.ask_ref}|{self.index}"
+        return "d" + hashlib.sha256(raw.encode("utf-8")).hexdigest()[:10]
+
+    @property
+    def dedup_key(self) -> str:
+        words = _norm(self.question)[:400] + "|" + "|".join(_norm(o) for o in self.options)
+        return hashlib.sha256(words.encode("utf-8")).hexdigest()
+
+    def sort_key(self) -> tuple[str, str, int, str]:
+        return (self.ask_at or "", self.ask_ref, self.index, self.source)
+
+
+def _utc(value: Any) -> tuple[str | None, datetime | None]:
+    try:
+        moment = cases._parse_iso(value)
+    except cases.CaseError:
+        return None, None
+    return cases.format_utc(moment), moment
+
+
+def _result_text(block: dict[str, Any]) -> str:
+    content = block.get("content")
+    if isinstance(content, str):
+        return content
+    if isinstance(content, list):
+        return "\n".join(
+            b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"
+        )
+    return ""
+
+
+_PAIR_RE = re.compile(r'"([^"]+)"="([^"]*)"')
+
+
+def _asks_in(entry: dict[str, Any]) -> list[dict[str, Any]]:
+    """The asks of one assistant entry: a DECISION NEEDED text or AskUserQuestion calls."""
+    asks: list[dict[str, Any]] = []
+    text = cases._entry_text(entry)
+    if _DN_RE.search(text):
+        options, rec = parse_options(text)
+        asks.append(
+            {"question": text[_DN_RE.search(text).start() :], "options": options,
+             "recommended": rec, "tool_id": None}
+        )  # fmt: skip
+    for block in cases._blocks(entry):
+        if not (isinstance(block, dict) and block.get("type") == "tool_use"):
+            continue
+        if block.get("name") != "AskUserQuestion":
+            continue
+        for q in (block.get("input") or {}).get("questions") or []:
+            raw = [o for o in q.get("options") or [] if isinstance(o, dict)]
+            labels = [str(o.get("label", "")) for o in raw]
+            rec = next((i for i, lb in enumerate(labels) if _TAG_RE.search(lb)), None)
+            asks.append(
+                {
+                    "question": f"{q.get('header', '')} {q.get('question', '')}".strip(),
+                    "options": [_TAG_RE.sub("", lb).strip() for lb in labels],
+                    "recommended": rec,
+                    "tool_id": block.get("id"),
+                    "raw_question": str(q.get("question", "")),
+                }
+            )
+    return asks
+
+
+def _is_sidechain(entry: dict[str, Any]) -> bool:
+    return bool(entry.get("isSidechain"))
+
+
+def s1_candidates(path: Path) -> list[Cand]:
+    """Every ask in one session file that is followed by an owner message."""
+    entries = cases.read_transcript(path)
+    lines = sorted(entries)
+    stamps = sorted(
+        (m, n) for n in lines if (m := _utc(entries[n].get("timestamp"))[1]) is not None
+    )
+    out: list[Cand] = []
+    for pos, n in enumerate(lines):
+        entry = entries[n]
+        if _is_sidechain(entry) or cases._role(entry) != "assistant":
+            continue
+        asks = _asks_in(entry)
+        if not asks:
+            continue
+        ask_at, ask_dt = _utc(entry.get("timestamp"))
+        tool_ids = {a["tool_id"] for a in asks if a["tool_id"]}
+        answer_line, tool_text = None, None
+        superseded = False
+        between_text = len(cases._entry_text(entry).encode("utf-8"))
+        for m in lines[pos + 1 :]:
+            later = entries[m]
+            if _is_sidechain(later):
+                continue
+            if cases._role(later) == "user":
+                result = next(
+                    (
+                        b
+                        for b in cases._blocks(later)
+                        if isinstance(b, dict)
+                        and b.get("type") == "tool_result"
+                        and b.get("tool_use_id") in tool_ids
+                    ),
+                    None,
+                )
+                if result is not None:
+                    answer_line, tool_text = m, _result_text(result)
+                    break
+                if cases._is_owner_turn(later):
+                    answer_line = m
+                    break
+            elif cases._role(later) == "assistant":
+                between_text += len(cases._entry_text(later).encode("utf-8"))
+                if _asks_in(later):
+                    superseded = True
+        if answer_line is None:
+            continue
+        answer = entries[answer_line]
+        answer_at, answer_dt = _utc(answer.get("timestamp"))
+        if answer_dt is not None:
+            others = [m for m, ln in stamps if ln != n][:1]
+            other_before = bool(others) and others[0] < answer_dt
+        else:
+            other_before = False
+        raw_text = cases._entry_text(answer)
+        pairs = dict(_PAIR_RE.findall(tool_text)) if tool_text is not None else {}
+        for index, ask in enumerate(asks):
+            partial = False
+            if tool_text is not None and ask["tool_id"]:
+                words = pairs.get(ask["raw_question"], "")
+                partial = not words
+                kind = "selection"
+            else:
+                words = raw_text
+                kind = (
+                    "machine"
+                    if raw_text.lstrip().startswith(_MACHINE_PREFIXES)
+                    else "typed"
+                )
+            out.append(
+                Cand(
+                    source="S1", session=str(path), ask_ref=f"{path}:{n}",
+                    answer_ref=f"{path}:{answer_line}", index=index, ask_at=ask_at,
+                    answer_at=answer_at, question=ask["question"],
+                    options=ask["options"], recommended=ask["recommended"],
+                    answer=words, context_bytes=between_text, other_before=other_before,
+                    answer_kind=kind, issue=_first_issue(ask["question"]),
+                    superseded=superseded, partial=partial,
+                )
+            )  # fmt: skip
+    return out
+
+
+def _first_issue(text: str) -> int | None:
+    found = _ISSUE_RE.search(text)
+    return int(found.group(1)) if found else None
+
+
+def _json_arrays(text: str) -> list[dict[str, Any]]:
+    """`gh api --paginate` prints one JSON array per page, back to back."""
+    decoder, pos, out = json.JSONDecoder(), 0, []
+    while pos < len(text):
+        while pos < len(text) and text[pos].isspace():
+            pos += 1
+        if pos >= len(text):
+            break
+        value, pos = decoder.raw_decode(text, pos)
+        out.extend(value if isinstance(value, list) else [value])
+    return [v for v in out if isinstance(v, dict)]
+
+
+def fetch_comments() -> list[dict[str, Any]]:
+    """Issue comments of the fork, read with `gh api` through `_proc` (read-only)."""
+    path = f"repos/{REPO}/issues/comments?per_page=100&sort=created&direction=asc"
+    try:
+        result = _proc.run_readonly(["gh", "api", path, "--paginate"])
+        if result.returncode != 0:
+            raise HarvestError("E-GH", f"gh api exited {result.returncode}")
+        return _json_arrays(result.stdout)
+    except HarvestError:
+        raise
+    except Exception as exc:  # gh missing, refused or timed out
+        raise HarvestError("E-GH", f"gh could not be run: {type(exc).__name__}") from exc
+
+
+def s4_candidates(comments: list[dict[str, Any]], owner_login: str) -> list[Cand]:
+    """An owner comment that answers an earlier comment of the same issue that holds options."""
+    threads: dict[int, list[dict[str, Any]]] = {}
+    for cm in comments:
+        url = str(cm.get("issue_url", ""))
+        if url.rsplit("/", 1)[-1].isdigit() and cm.get("id") is not None:
+            threads.setdefault(int(url.rsplit("/", 1)[-1]), []).append(cm)
+    out: list[Cand] = []
+    for number, thread in sorted(threads.items()):
+        thread.sort(key=lambda c: (str(c.get("created_at", "")), int(c["id"])))
+        for k, ask in enumerate(thread):
+            body = str(ask.get("body") or "")
+            options, rec = parse_options(body)
+            if not (_DN_RE.search(body) or len(options) >= 2):
+                continue
+            later = [c for c in thread[k + 1 :] if _login(c) == owner_login]
+            if not later:
+                continue
+            ans = later[0]
+            between = thread[k + 1 : thread.index(ans)]
+            ask_at, _ = _utc(ask.get("created_at"))
+            answer_at, answer_dt = _utc(ans.get("created_at"))
+            text = str(ans.get("body") or "")
+            kind = "agent-comment" if _AGENT_COMMENT_RE.search(text) else "comment"
+            out.append(
+                Cand(
+                    source="S4", session=f"issue {number}",
+                    ask_ref=f"comment {ask['id']}", answer_ref=f"comment {ans['id']}",
+                    index=0, ask_at=ask_at, answer_at=answer_at, question=body,
+                    options=options, recommended=rec, answer=text,
+                    context_bytes=sum(
+                        len(str(c.get("body") or "").encode("utf-8")) for c in [ask, *between]
+                    ),
+                    other_before=answer_dt is not None, answer_kind=kind,
+                    issue=number,
+                    superseded=any(
+                        _DN_RE.search(str(c.get("body") or ""))
+                        or len(parse_options(str(c.get("body") or ""))[0]) >= 2
+                        for c in between
+                    ),
+                )
+            )  # fmt: skip
+    return out
 
-import click
+
+def _login(comment: dict[str, Any]) -> str:
+    return str((comment.get("user") or {}).get("login", ""))
+
+
+# ---------------------------------------------------------------- issue 409 matcher
+
+
+@dataclass
+class Row409:
+    qid: str
+    topic: str
+    dates: frozenset[str]
+
+
+_ROW_RE = re.compile(r"^\|\s*(Q\d+)\s*\|(.*)$")
+_HEAD_RE = re.compile(r"^#{2,4}\s+(Q\d+)\.\s+(.+)$")
+_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
+
+
+def load_409(path: str | Path) -> list[Row409]:
+    """Question rows and card titles of the issue 409 decision record (fail closed if absent)."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except OSError as exc:
+        raise HarvestError("E-409-MISSING", f"cannot read the issue 409 record: {path}") from exc
+    rows: list[Row409] = []
+    for line in text.splitlines():
+        row, head = _ROW_RE.match(line), _HEAD_RE.match(line)
+        if row:
+            topic = row.group(2).split("|", 1)[0]
+            rows.append(Row409(row.group(1), topic.strip(), frozenset(_DATE_RE.findall(line))))
+        elif head:
+            rows.append(Row409(head.group(1), head.group(2).strip(), frozenset()))
+    if not rows:
+        raise HarvestError("E-409-MISSING", f"no question rows found in {path}")
+    return rows
+
+
+def match_409(rows: list[Row409], question: str, answer_at: str | None) -> str | None:
+    """The 409 question id a candidate matches by question text and answer date.
+
+    Text matches when the record's topic appears in the question, or at least 80 percent
+    of the topic's words (3 or more) do. When the record row carries dates (of any card
+    with that id) the answer date must be one of them; a row with no date matches on
+    text alone.
+    """
+    flat = _norm(question)
+    words = set(flat.split())
+    dates: dict[str, set[str]] = {}
+    for r in rows:
+        dates.setdefault(r.qid, set()).update(r.dates)
+    for r in rows:
+        topic = _norm(r.topic)
+        tokens = set(topic.split())
+        if len(tokens) < 3:
+            continue
+        text_hit = topic in flat or len(tokens & words) / len(tokens) >= 0.8
+        if not text_hit:
+            continue
+        day = (answer_at or "")[:10]
+        if not dates[r.qid] or day in dates[r.qid]:
+            return r.qid
+    return None
+
+
+# ---------------------------------------------------------------- eligibility
+
+
+def failed_rules(c: Cand) -> list[str]:
+    """Rule ids E1 to E11 that fail for one candidate (E12 and E13 are set by the caller)."""
+    failed: list[str] = []
+    mapped = None if (c.superseded or c.partial) else map_answer(c.answer, c.options)
+    combined = f"{c.question}\n{' '.join(c.options)}\n{c.answer}"
+    flat = _norm(c.answer)
+    if not (c.ask_at and c.answer_at and (flat or c.partial)):
+        failed.append("E1")
+    if len(c.options) < 2:
+        failed.append("E2")
+    if mapped is None:
+        failed.append("E3")
+    if not c.other_before:
+        failed.append("E4")
+    if _DECIDE_RE.search(combined):
+        failed.append("E5")
+    if flat in _BARE:
+        failed.append("E6")
+    if _CHAT_ONLY_RE.search(c.answer):
+        failed.append("E7")
+    if cases._secret_hit(combined):
+        failed.append("E8")
+    relay = _RELAY_RE.search(c.answer) and not _QUOTE_RE.search(c.answer)
+    if (
+        c.answer_kind in ("machine", "agent-comment")
+        or _DELEGATED_RE.search(c.answer)
+        or relay
+    ):
+        failed.append("E9")
+    if (
+        c.partial
+        or _DEFER_STRONG_RE.search(c.answer)
+        or (_LATER_RE.search(c.answer) and len(flat.split()) <= 6)
+    ):
+        failed.append("E10")
+    if c.context_bytes > CONTEXT_LIMIT_BYTES:
+        failed.append("E11")
+    return failed
+
+
+def strata_of(c: Cand) -> dict[str, Any]:
+    mapped = map_answer(c.answer, c.options)
+    answer_dt = cases.parse_utc(c.answer_at or "1970-01-01T00:00:00Z")
+    return {
+        "option_count": len(c.options),
+        "binary": len(c.options) == 2,
+        "override": c.recommended is not None
+        and mapped is not None
+        and mapped != c.recommended,
+        "domain": classify_domain(f"{c.question}\n{c.answer}"),
+        "week": answer_dt.strftime("%G-W%V"),
+    }
+
+
+def pool_row(c: Cand) -> dict[str, Any]:
+    """References only: no question, option or answer text."""
+    return {
+        "id": c.cid, "source": c.source, "session": c.session, "ask_ref": c.ask_ref,
+        "answer_ref": c.answer_ref, "decision_index": c.index, "ask_at": c.ask_at,
+        "answer_at": c.answer_at, "issue": c.issue, "strata": strata_of(c),
+    }  # fmt: skip
+
+
+def excluded_row(c: Cand) -> dict[str, Any]:
+    return {
+        "id": c.cid, "source": c.source, "session": c.session, "ask_ref": c.ask_ref,
+        "answer_ref": c.answer_ref, "decision_index": c.index, "rule": c.rules[0],
+        "rules": c.rules, "matched_409": c.matched_409, "duplicate_of": c.duplicate_of,
+    }  # fmt: skip
+
+
+@dataclass
+class Harvest:
+    rows: list[dict[str, Any]]
+    excluded: list[dict[str, Any]]
+    stats: dict[str, Any]
+
+
+def classify(cands: list[Cand], rows409: list[Row409]) -> tuple[list[Cand], list[Cand]]:
+    """Collapse duplicates (FR-A-021), apply E1 to E13; returns (eligible, excluded)."""
+    cands = sorted(cands, key=Cand.sort_key)
+    first: dict[str, Cand] = {}
+    kept: list[Cand] = []
+    excluded: list[Cand] = []
+    for c in cands:
+        earlier = first.get(c.dedup_key)
+        if earlier is None:
+            first[c.dedup_key] = c
+            kept.append(c)
+        else:
+            c.rules, c.duplicate_of = ["DUP"], earlier.cid
+            excluded.append(c)
+    survivors: list[Cand] = []
+    for c in kept:
+        c.matched_409 = match_409(rows409, c.question, c.answer_at)
+        found = failed_rules(c) + (["E13"] if c.matched_409 else [])
+        if found:
+            c.rules = [r for r in RULE_PRIORITY if r in found]
+            excluded.append(c)
+        else:
+            survivors.append(c)
+    per_ask: Counter[tuple[str, str]] = Counter()
+    eligible: list[Cand] = []
+    for c in survivors:  # E12: one ask yields at most two cases
+        per_ask[(c.session, c.ask_ref)] += 1
+        if per_ask[(c.session, c.ask_ref)] > 2:
+            c.rules = ["E12"]
+            excluded.append(c)
+        else:
+            eligible.append(c)
+    return eligible, sorted(excluded, key=Cand.sort_key)
+
+
+def _list_names(root: Path, pattern: str) -> int:
+    """Pointer index: count file names only; the files are never opened."""
+    return sum(1 for p in root.glob(pattern) if p.is_file()) if root.is_dir() else 0
+
+
+def harvest(
+    *,
+    s1_root: Path | None = None,
+    s2_root: Path | None = None,
+    s3_dir: Path | None = None,
+    matcher_file: Path | None = None,
+    owner_login: str = DEFAULT_OWNER_LOGIN,
+) -> Harvest:
+    """Scan S1 to S4 and return the eligible pool rows and the logged exclusions."""
+    s1_root = s1_root or Path.home() / ".claude" / "projects"
+    s3_dir = s3_dir or (
+        Path.home() / ".claude" / "projects" / "-home-coder-workspaces-IronClaude" / "memory"
+    )
+    rows409 = load_409(matcher_file or Path(DEFAULT_409))
+    cands: list[Cand] = []
+    files = unreadable = 0
+    seen: set[Path] = set()
+    for pattern in S1_PATTERNS:
+        for path in sorted(s1_root.glob(pattern)):
+            if path in seen or not path.is_file():
+                continue
+            seen.add(path)
+            files += 1
+            try:
+                cands += s1_candidates(path)
+            except (cases.CaseError, UnicodeDecodeError):
+                unreadable += 1
+    comments = fetch_comments()
+    s4 = s4_candidates(comments, owner_login)
+    eligible, excluded = classify(cands + s4, rows409)
+    counts = Counter(c.rules[0] for c in excluded)
+    stats = {
+        "s1_files": files, "s1_unreadable": unreadable, "s1_candidates": len(cands),
+        "s4_comments": len(comments), "s4_candidates": len(s4),
+        "s2_pointer_files": _list_names(s2_root or Path.cwd(), S2_GLOB),
+        "s3_pointer_files": _list_names(s3_dir, "*.md"),
+        "eligible": len(eligible), "excluded_by_rule": dict(sorted(counts.items())),
+    }  # fmt: skip
+    return Harvest([pool_row(c) for c in eligible], [excluded_row(c) for c in excluded], stats)
+
+
+# ---------------------------------------------------------------- seeded draw (FR-A-025)
+
+
+def seed_of(data: bytes) -> int:
+    """`int(sha256(data)[:16], 16)`: the first 16 hex digits of the digest, read as hex."""
+    return int(hashlib.sha256(data).hexdigest()[:16], 16)
+
+
+def shuffled(rows: list[dict[str, Any]], seed: int) -> list[dict[str, Any]]:
+    """Fisher-Yates on `random.Random(seed).random()` (reproducible across versions)."""
+    rng, out = random.Random(seed), list(rows)
+    for i in range(len(out) - 1, 0, -1):
+        j = int(rng.random() * (i + 1))
+        out[i], out[j] = out[j], out[i]
+    return out
+
+
+def floors_feasible(slots: int, need_multi: int, need_override: int, rest: dict[str, int]) -> str | None:
+    """None when both floors can still be met, else the quota id that cannot."""
+    if need_multi > min(slots, rest["multi"]):
+        return "Q-FLOOR-MULTI"
+    if need_override > min(slots, rest["override"]):
+        return "Q-FLOOR-OVERRIDE"
+    overlap = min(need_multi, need_override, rest["both"])
+    if need_multi + need_override - overlap > slots:
+        return "Q-FLOOR-BOTH"
+    return None
+
+
+def _flags(row: dict[str, Any]) -> tuple[bool, bool]:
+    s = row["strata"]
+    return (not s["binary"], bool(s["override"]))
+
+
+def draw(rows: list[dict[str, Any]], seed: int, n: int = N) -> dict[str, Any]:
+    """Walk the seeded shuffle; take each candidate that keeps every quota satisfiable."""
+    walk = shuffled(rows, seed)
+    pool_multi = sum(1 for r in rows if _flags(r)[0])
+    pool_override = sum(1 for r in rows if _flags(r)[1])
+    floor_multi, floor_override = min(FLOOR_MULTI, pool_multi), min(FLOOR_OVERRIDE, pool_override)
+    suffix = [{"multi": 0, "override": 0, "both": 0}]
+    for r in reversed(walk):
+        multi, over = _flags(r)
+        prev = suffix[-1]
+        suffix.append(
+            {
+                "multi": prev["multi"] + multi,
+                "override": prev["override"] + over,
+                "both": prev["both"] + (multi and over),
+            }
+        )
+    suffix.reverse()  # suffix[i] counts walk[i:]
+    chosen: list[dict[str, Any]] = []
+    skipped: list[dict[str, str]] = []
+    tail: list[str] = []
+    count: Counter[tuple[str, Any]] = Counter()
+    got_multi = got_override = 0
+    for i, row in enumerate(walk):
+        if len(chosen) >= n:
+            tail.append(row["id"])
+            continue
+        s = row["strata"]
+        multi, over = _flags(row)
+        why = None
+        if s["binary"] and count[("binary", True)] >= CAP_BINARY:
+            why = "Q-BINARY-MAX"
+        elif count[("session", row["session"])] >= CAP_SESSION:
+            why = "Q-SESSION-MAX"
+        elif count[("week", s["week"])] >= CAP_WEEK:
+            why = "Q-WEEK-MAX"
+        elif count[("domain", s["domain"])] >= CAP_DOMAIN:
+            why = "Q-DOMAIN-MAX"
+        elif row["issue"] is not None and count[("issue", row["issue"])] >= CAP_ISSUE:
+            why = "Q-ISSUE-MAX"
+        else:
+            why = floors_feasible(
+                n - len(chosen) - 1,
+                max(0, floor_multi - got_multi - multi),
+                max(0, floor_override - got_override - over),
+                suffix[i + 1],
+            )
+        if why:
+            skipped.append({"id": row["id"], "rule": why})
+            continue
+        chosen.append(row)
+        got_multi += multi
+        got_override += over
+        count[("binary", True)] += bool(s["binary"])
+        count[("session", row["session"])] += 1
+        count[("week", s["week"])] += 1
+        count[("domain", s["domain"])] += 1
+        if row["issue"] is not None:
+            count[("issue", row["issue"])] += 1
+    return {
+        "schema": SELECTION_SCHEMA,
+        "seed": seed,
+        "n": n,
+        "eligible": len(rows),
+        "chosen": [r["id"] for r in chosen],
+        "walk_order": [r["id"] for r in walk],
+        "skipped": skipped,
+        "tail": tail,
+        "beyond_drawn": len(tail),
+        "floors": {
+            "multi": {"nominal": FLOOR_MULTI, "required": floor_multi, "got": got_multi},
+            "override": {
+                "nominal": FLOOR_OVERRIDE,
+                "required": floor_override,
+                "got": got_override,
+            },
+        },
+    }
+
+
+def stop_line(drawn: int, eligible: int) -> str:
+    """The one `DECISION NEEDED:` line of FR-A-026 (no quota relaxed, nothing padded)."""
+    return (
+        f"DECISION NEEDED: only {drawn} cases satisfy the quotas ({eligible} eligible "
+        f"past decisions); run with n = {drawn}, or widen the sources? No quota is "
+        "relaxed and no case is padded."
+    )
+
+
+# ---------------------------------------------------------------- files and commands
+
+
+def read_pool(data: bytes) -> list[dict[str, Any]]:
+    rows: list[dict[str, Any]] = []
+    for number, line in enumerate(data.decode("utf-8").splitlines(), start=1):
+        if not line.strip():
+            continue
+        row = cases.loads_strict(line)
+        if not isinstance(row, dict) or set(row) != POOL_KEYS:
+            raise HarvestError("E-POOL", f"pool line {number} does not have the reference keys")
+        if not isinstance(row["strata"], dict) or set(row["strata"]) != STRATA_KEYS:
+            raise HarvestError("E-POOL", f"pool line {number} has bad strata")
+        rows.append(row)
+    return rows
+
+
+def _jsonl(rows: list[dict[str, Any]]) -> str:
+    return "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows)
+
+
+def _fail(exc: Exception) -> None:
+    code = getattr(exc, "code", "E-ERROR")
+    print(f"{code}: {exc}", file=sys.stderr)
+    sys.exit(1)
 
 
 def harvest_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`harvest --out <pool.jsonl> [--owner-login L] [--s1-root D] [--s2-root D]
+    [--s3-dir D] [--matcher-file F]`; exit 0, 1 on a named error, 2 on usage."""
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide eval harvest", allow_abbrev=False
+    )
+    parser.add_argument("--out", required=True)
+    parser.add_argument("--owner-login", default=DEFAULT_OWNER_LOGIN)
+    parser.add_argument("--s1-root")
+    parser.add_argument("--s2-root")
+    parser.add_argument("--s3-dir")
+    parser.add_argument("--matcher-file")
+    ns = parser.parse_args(args)
+    out = Path(ns.out)
+    try:
+        cases.assert_outside_git(out.parent)
+        result = harvest(
+            s1_root=Path(ns.s1_root) if ns.s1_root else None,
+            s2_root=Path(ns.s2_root) if ns.s2_root else None,
+            s3_dir=Path(ns.s3_dir) if ns.s3_dir else None,
+            matcher_file=Path(ns.matcher_file) if ns.matcher_file else None,
+            owner_login=ns.owner_login,
+        )
+        cases.write_text(out, _jsonl(result.rows))
+        cases.write_text(out.with_name("excluded.jsonl"), _jsonl(result.excluded))
+    except (HarvestError, cases.CaseError, OSError) as exc:
+        _fail(exc)
+    st = result.stats
+    print(f"pool: {out} ({st['eligible']} eligible); excluded: {out.with_name('excluded.jsonl')}")
+    print(
+        f"sources: S1 files={st['s1_files']} (unreadable {st['s1_unreadable']}) "
+        f"candidates={st['s1_candidates']}; S4 comments={st['s4_comments']} "
+        f"candidates={st['s4_candidates']}; S2 pointers={st['s2_pointer_files']}; "
+        f"S3 pointers={st['s3_pointer_files']}"
+    )
+    print(f"E={st['eligible']}; excluded by rule: {json.dumps(st['excluded_by_rule'])}")
+    if st["eligible"] < N:
+        print(stop_line(st["eligible"], st["eligible"]))
+    sys.exit(0)
+
+
+def select_main(args: list[str]) -> None:
+    """`select --pool <pool.jsonl> [--out <selection.json>]`: the seeded draw.
+
+    Exit 0 (also when the draw is short: the `DECISION NEEDED:` line says so), 1 on a
+    named error, 2 on usage.
+    """
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide eval select", allow_abbrev=False
+    )
+    parser.add_argument("--pool", required=True)
+    parser.add_argument("--out")
+    ns = parser.parse_args(args)
+    pool = Path(ns.pool)
+    out = Path(ns.out) if ns.out else pool.with_name("selection.json")
+    try:
+        cases.assert_outside_git(out.parent)
+        data = pool.read_bytes()
+        selection = draw(read_pool(data), seed_of(data))
+        selection["pool_sha256"] = hashlib.sha256(data).hexdigest()
+        cases.write_json(out, selection)
+    except (HarvestError, cases.CaseError, OSError) as exc:
+        _fail(exc)
+    drawn = len(selection["chosen"])
+    print(f"selection: {out}; E={selection['eligible']}; drawn={drawn}; skipped={len(selection['skipped'])}")
+    print(f"eligible decisions available beyond the drawn {N}: {selection['beyond_drawn']}")
+    floors = selection["floors"]
+    for name, f in floors.items():
+        if f["got"] < f["nominal"]:
+            print(f"shortfall: {name} floor {f['got']} of {f['nominal']}")
+    if drawn < N:
+        print(stop_line(drawn, selection["eligible"]))
+    sys.exit(0)
diff --git a/tests/review/decide/eval/test_harvest.py b/tests/review/decide/eval/test_harvest.py
new file mode 100644
index 000000000..63a5c10a5
--- /dev/null
+++ b/tests/review/decide/eval/test_harvest.py
@@ -0,0 +1,640 @@
+"""Harvest, eligibility E1 to E13, the issue 409 matcher, strata, quotas and the seeded draw.
+
+Synthetic data only: every transcript, comment and decision record below is invented.
+The real session folders, the owner memory folder and `gh` are never touched: scan roots
+are `tmp_path` folders and `_proc.run_readonly` is patched.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+from datetime import datetime, timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.decide.eval import _proc, harvest
+
+T0 = datetime(2026, 3, 2, 9, 0, tzinfo=timezone.utc)
+MAIN = "-home-coder-workspaces-IronClaude-main"
+WORKTREE = "-home-coder-workspaces-worktrees-IronClaude-issue-9"
+OWNER = "owner-x"
+SECRET = "sk-" + "x" * 24
+STAND_IN_409 = """# Synthetic stand-in for the issue 409 record
+
+| Q | Topic | State | Decided |
+|---|---|---|---|
+| Q1 | Retry budget policy for the nightly sync job | ANSWERED | 2026-03-02 option 2 |
+| Q7 | How should the cache entries expire | ANSWERED | 2026-03-02 fixed |
+| Q8 | Where the report archive lives | ACCEPTED | |
+
+### Q9. Which reviewer owns the audit rota
+"""
+
+
+def ts(minutes: float) -> str:
+    return (T0 + timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
+
+
+def user(text, m, **extra):
+    entry = {"type": "user", "timestamp": ts(m), "message": {"role": "user", "content": text}}
+    return {**entry, **extra}
+
+
+def agent(text, m):
+    return {
+        "type": "assistant",
+        "timestamp": ts(m),
+        "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
+    }
+
+
+def ask_tool(questions, m, tool_id="tu1"):
+    block = {
+        "type": "tool_use",
+        "id": tool_id,
+        "name": "AskUserQuestion",
+        "input": {
+            "questions": [
+                {
+                    "question": q,
+                    "header": "Pick",
+                    "multiSelect": False,
+                    "options": [{"label": lb, "description": "d"} for lb in labels],
+                }
+                for q, labels in questions
+            ]
+        },
+    }
+    return {
+        "type": "assistant",
+        "timestamp": ts(m),
+        "message": {"role": "assistant", "content": [block]},
+    }
+
+
+def tool_result(text, m, tool_id="tu1"):
+    block = {"type": "tool_result", "tool_use_id": tool_id, "content": text}
+    return {
+        "type": "user",
+        "timestamp": ts(m),
+        "message": {"role": "user", "content": [block]},
+    }
+
+
+def decision_text(question, options=("Fixed time to live", "Sliding window"), rec=None):
+    lines = [f"DECISION NEEDED: {question}"]
+    for i, opt in enumerate(options):
+        tag = " (Recommended)" if rec == i else ""
+        lines.append(f"{chr(ord('A') + i)}) {opt}{tag}")
+    return "\n".join(lines)
+
+
+def session(
+    question="how should module alpha cache expire?",
+    answer="Option B: sliding window, it keeps hot entries.",
+    options=("Fixed time to live", "Sliding window"),
+    rec=None,
+    start=0.0,
+    lead=True,
+    answer_ts=True,
+    gap=None,
+):
+    """Entries of one synthetic session: lead-in, an ask, a note, the owner's answer."""
+    out = []
+    if lead:
+        out.append(user("Please settle the open cache question.", start))
+        out.append(agent("I read the cache module.", start + 1))
+    out.append(agent(decision_text(question, options, rec), start + 2))
+    if gap != "":
+        out.append(agent(gap or "Noted the memory cost.", start + 3))
+    final = user(answer, start + 10)
+    if not answer_ts:
+        del final["timestamp"]
+    out.append(final)
+    return out
+
+
+def write_session(root: Path, folder: str, name: str, entries) -> Path:
+    path = root / folder / f"{name}.jsonl"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text("\n".join(json.dumps(e) for e in entries) + "\n", encoding="utf-8")
+    return path
+
+
+class FakeGh:
+    def __init__(self) -> None:
+        self.calls: list[list[str]] = []
+        self.comments: list[dict] = []
+        self.returncode = 0
+
+    def __call__(self, argv, **kwargs):
+        self.calls.append(list(argv))
+        out = json.dumps(self.comments) if self.returncode == 0 else ""
+        return subprocess.CompletedProcess(argv, self.returncode, stdout=out, stderr="")
+
+
+@pytest.fixture
+def gh(monkeypatch):
+    fake = FakeGh()
+    monkeypatch.setattr(_proc, "run_readonly", fake)
+    return fake
+
+
+@pytest.fixture
+def roots(tmp_path: Path):
+    matcher = tmp_path / "stand-in-409.md"
+    matcher.write_text(STAND_IN_409, encoding="utf-8")
+    s1 = tmp_path / "projects"
+    s1.mkdir()
+    return s1, matcher
+
+
+def run(roots, **kw):
+    s1, matcher = roots
+    return harvest.harvest(
+        s1_root=s1, matcher_file=matcher, owner_login=OWNER, s3_dir=s1 / "none",
+        s2_root=s1 / "none", **kw,
+    )  # fmt: skip
+
+
+def one(roots, gh, entries, **kw):
+    """Harvest a single synthetic session; return (eligible rows, excluded rows)."""
+    write_session(roots[0], MAIN, "s1", entries)
+    result = run(roots, **kw)
+    return result.rows, result.excluded
+
+
+# ---------------------------------------------------------------- E1 to E13
+
+
+def test_base_session_is_eligible(roots, gh):
+    rows, excluded = one(roots, gh, session())
+    assert len(rows) == 1 and excluded == []
+    row = rows[0]
+    assert row["source"] == "S1" and row["ask_at"] == ts(2)[:19] + "Z"
+    assert row["strata"]["option_count"] == 2 and row["strata"]["binary"] is True
+
+
+def long_gap():
+    return "x " * (harvest.CONTEXT_LIMIT_BYTES // 2 + 10)
+
+
+EXCLUDED = [
+    ("E1", dict(answer_ts=False)),
+    ("E2", dict(options=("the only way",), answer="Option A: the only way")),
+    ("E3", dict(answer="Neither of those; rebuild the whole thing on a database.")),
+    ("E4", dict(lead=False, gap="")),
+    ("E5", dict(question="how should the /sc:decide baseline cache expire?")),
+    ("E6", dict(answer="yes")),
+    ("E7", dict(answer="Option B, as I said on the dashboard")),
+    ("E8", dict(answer=f"Option B; the key is {SECRET}")),
+    ("E9", dict(answer="<task-notification>Option B</task-notification>")),
+    ("E9", dict(answer="The owner said option B, sliding window")),
+    ("E10", dict(answer="You decide, either is fine")),
+    ("E10", dict(answer="Option A, later")),
+    ("E11", dict(gap=long_gap())),
+    ("E13", dict(question="how should the cache entries expire?")),
+]
+
+
+@pytest.mark.parametrize(("rule", "mods"), EXCLUDED, ids=lambda v: v if isinstance(v, str) else "")
+def test_each_rule_excludes(roots, gh, rule, mods):
+    rows, excluded = one(roots, gh, session(**mods))
+    assert rows == []
+    assert [e["rule"] for e in excluded] == [rule]
+    assert rule in excluded[0]["rules"]
+
+
+ADMITTED = [
+    dict(answer="B"),
+    dict(answer="B. it is simpler"),
+    dict(answer="The owner said \"Option B, sliding window\" and moved on"),
+    dict(answer="Option A, we can revisit the expiry numbers later in the quarter"),
+    dict(question="how should the cache entries expire?", start=60 * 24 * 7),  # E13 date differs
+    dict(answer="Go with the fixed time to live, it is simpler"),
+]
+
+
+@pytest.mark.parametrize("mods", ADMITTED, ids=lambda m: m["answer"] if "answer" in m else "date")
+def test_admitting_variants(roots, gh, mods):
+    rows, excluded = one(roots, gh, session(**mods))
+    assert (len(rows), excluded) == (1, [])
+
+
+def test_e12_one_ask_yields_at_most_two_cases(roots, gh):
+    asks = [(f"question number {n}?", (f"Alpha {n}", f"Beta {n}")) for n in (1, 2, 3)]
+    entries = [
+        user("Please settle three things.", 0),
+        agent("I read the notes.", 1),
+        ask_tool(asks, 2),
+        tool_result(
+            'User has answered your questions: "question number 1?"="Alpha 1", '
+            '"question number 2?"="Beta 2", "question number 3?"="Alpha 3".',
+            9,
+        ),
+    ]
+    rows, excluded = one(roots, gh, entries)
+    assert [r["decision_index"] for r in rows] == [0, 1]
+    assert [(e["rule"], e["decision_index"]) for e in excluded] == [("E12", 2)]
+
+
+def test_ask_user_question_partial_answer_is_e10(roots, gh):
+    asks = [("first thing?", ("Alpha 1", "Beta 1")), ("second thing?", ("Alpha 2", "Beta 2"))]
+    entries = [
+        user("Please settle two things.", 0),
+        ask_tool(asks, 2),
+        tool_result('User has answered your questions: "first thing?"="Beta 1".', 9),
+    ]
+    rows, excluded = one(roots, gh, entries)
+    assert [r["decision_index"] for r in rows] == [0]
+    assert [(e["rule"], e["decision_index"]) for e in excluded] == [("E10", 1)]
+
+
+def test_sidechain_and_unanswered_asks_make_no_candidate(roots, gh):
+    entries = session()
+    entries[2]["isSidechain"] = True
+    write_session(roots[0], MAIN, "side", entries)
+    write_session(roots[0], MAIN, "open", session()[:-1])  # no owner message follows
+    result = run(roots)
+    assert result.rows == [] and result.excluded == []
+
+
+# ---------------------------------------------------------------- duplicates, sources
+
+
+def test_duplicates_collapse_to_the_earliest_ask(roots, gh):
+    write_session(roots[0], MAIN, "late", session(start=30))
+    write_session(roots[0], WORKTREE, "early", session(start=0))
+    result = run(roots)
+    assert [r["session"].endswith("early.jsonl") for r in result.rows] == [True]
+    assert [(e["rule"], e["duplicate_of"]) for e in result.excluded] == [
+        ("DUP", result.rows[0]["id"])
+    ]
+
+
+def test_worktree_session_under_the_second_pattern_is_read(roots, gh):
+    write_session(roots[0], WORKTREE, "wt", session())
+    write_session(roots[0], "-home-coder-workspaces-elsewhere", "x", session())
+    result = run(roots)
+    assert result.stats["s1_files"] == 1
+    assert [r["session"].endswith(f"{WORKTREE}/wt.jsonl") for r in result.rows] == [True]
+
+
+def test_memory_and_decision_records_are_pointers_only(roots, gh, tmp_path):
+    memory = tmp_path / "memory"
+    memory.mkdir()
+    (memory / "owner-answer.md").write_text(
+        decision_text("a memory-only question?") + "\nOption A", encoding="utf-8"
+    )
+    s2 = tmp_path / "repo"
+    (s2 / ".dev" / "x").mkdir(parents=True)
+    (s2 / ".dev" / "x" / "owner-questions-1.md").write_text("Q: 1", encoding="utf-8")
+    result = harvest.harvest(
+        s1_root=roots[0], matcher_file=roots[1], owner_login=OWNER, s3_dir=memory, s2_root=s2
+    )
+    assert result.rows == [] and result.excluded == []
+    assert (result.stats["s3_pointer_files"], result.stats["s2_pointer_files"]) == (1, 1)
+
+
+def comment(cid, login, body, minute, issue=5):
+    return {
+        "id": cid,
+        "user": {"login": login},
+        "body": body,
+        "created_at": ts(minute)[:19] + "Z",
+        "issue_url": f"https://api.github.com/repos/{harvest.REPO}/issues/{issue}",
+    }
+
+
+def test_s4_owner_comment_answering_an_options_comment(roots, gh):
+    gh.comments = [
+        comment(11, "helper-bot", decision_text("which retry style for issue 5?"), 0),
+        comment(12, "someone-else", "Option A", 1),
+        comment(13, OWNER, "Option B: sliding window, it keeps hot entries.", 5),
+        comment(14, "helper-bot", decision_text("a second question?"), 6),
+        comment(15, OWNER, "Option A: fixed\n\n\U0001f916 Generated with [Claude Code](x)", 9),
+    ]
+    result = run(roots)
+    assert [(r["source"], r["ask_ref"], r["answer_ref"], r["issue"]) for r in result.rows] == [
+        ("S4", "comment 11", "comment 13", 5)
+    ]
+    assert [(e["rule"], e["answer_ref"]) for e in result.excluded] == [("E9", "comment 15")]
+
+
+def test_gh_goes_through_proc_against_the_fork_only(roots, gh):
+    run(roots)
+    (argv,) = gh.calls
+    assert argv[:2] == ["gh", "api"]
+    assert argv[2].startswith("repos/IronbellyOrg/IronClaude/")
+    assert harvest.REPO == "IronbellyOrg/IronClaude"
+    _proc.check_allowed(argv)  # the real allow-list accepts the call (read-only)
+    assert "subprocess" not in vars(harvest)
+
+
+def test_gh_failure_is_a_named_error(roots, gh):
+    gh.returncode = 4
+    with pytest.raises(harvest.HarvestError) as err:
+        run(roots)
+    assert err.value.code == "E-GH"
+
+
+# ---------------------------------------------------------------- the issue 409 matcher
+
+
+def test_409_matcher_needs_the_question_text_and_the_answer_date(tmp_path):
+    path = tmp_path / "rec.md"
+    path.write_text(STAND_IN_409, encoding="utf-8")
+    rows = harvest.load_409(path)
+    assert {r.qid for r in rows} == {"Q1", "Q7", "Q8", "Q9"}
+    question = "DECISION NEEDED: how should the cache entries expire, fixed or sliding?"
+    assert harvest.match_409(rows, question, "2026-03-02T09:10:00Z") == "Q7"
+    assert harvest.match_409(rows, question, "2026-03-03T09:10:00Z") is None  # other day
+    assert harvest.match_409(rows, "what about the report archive", "2026-01-01T00:00:00Z") is None
+    assert (  # a record row with no date matches on the text alone
+        harvest.match_409(rows, "Decide where the report archive lives", "2026-05-05T00:00:00Z")
+        == "Q8"
+    )
+    assert harvest.match_409(rows, "which reviewer owns the audit rota", None) == "Q9"
+    assert harvest.match_409(rows, "an unrelated question about colours", "2026-03-02T00:00:00Z") is None
+
+
+def test_409_exclusion_is_logged_with_the_question_id(roots, gh):
+    _, excluded = one(roots, gh, session(question="how should the cache entries expire?"))
+    assert [(e["rule"], e["matched_409"]) for e in excluded] == [("E13", "Q7")]
+
+
+def test_missing_409_record_stops_the_harvest(roots, gh, tmp_path, capsys):
+    out = tmp_path / "out" / "pool.jsonl"
+    with pytest.raises(SystemExit) as stop:
+        harvest.harvest_main(["--out", str(out), "--s1-root", str(roots[0]),
+                              "--matcher-file", str(tmp_path / "absent.md")])  # fmt: skip
+    assert stop.value.code == 1
+    assert "E-409-MISSING" in capsys.readouterr().err and not out.exists()
+
+
+# ---------------------------------------------------------------- strata and pool files
+
+
+def test_strata_tags(roots, gh):
+    entries = session(
+        question="which model alias should the cli use?",
+        options=("Haiku", "Sonnet", "Opus"),
+        rec=0,
+        answer="Option C: opus",
+    )
+    rows, _ = one(roots, gh, entries)
+    answered = T0 + timedelta(minutes=10)
+    week = answered.strftime("%G-W%V")
+    assert rows[0]["strata"] == {
+        "option_count": 3, "binary": False, "override": True, "domain": "models", "week": week,
+    }  # fmt: skip
+
+
+def run_main(roots, tmp_path, capsys, extra=()):
+    out = tmp_path / "private" / "pool.jsonl"
+    with pytest.raises(SystemExit) as stop:
+        harvest.harvest_main(
+            ["--out", str(out), "--s1-root", str(roots[0]), "--matcher-file", str(roots[1]),
+             "--owner-login", OWNER, "--s3-dir", str(tmp_path / "no3"),
+             "--s2-root", str(tmp_path / "no2"), *extra]
+        )  # fmt: skip
+    return out, stop.value.code, capsys.readouterr().out
+
+
+def test_pool_holds_references_only(roots, gh, tmp_path, capsys):
+    write_session(roots[0], MAIN, "s1", session(answer="Option B: purple walrus window."))
+    write_session(roots[0], MAIN, "s2", session(question="which retry style?", answer="yes"))
+    out, code, _ = run_main(roots, tmp_path, capsys)
+    assert code == 0
+    pool = [json.loads(ln) for ln in out.read_text(encoding="utf-8").splitlines()]
+    assert len(pool) == 1 and set(pool[0]) == harvest.POOL_KEYS
+    assert set(pool[0]["strata"]) == harvest.STRATA_KEYS
+    excluded_text = out.with_name("excluded.jsonl").read_text(encoding="utf-8")
+    for text in (out.read_text(encoding="utf-8"), excluded_text):
+        for word in ("purple", "walrus", "sliding", "retry style", "Fixed time"):
+            assert word not in text
+    assert json.loads(excluded_text)["rule"] == "E6"
+    assert harvest.read_pool(out.read_bytes()) == pool
+
+
+def test_read_pool_refuses_a_row_with_text(tmp_path):
+    row = {k: None for k in harvest.POOL_KEYS} | {"strata": {}, "question": "text"}
+    with pytest.raises(harvest.HarvestError):
+        harvest.read_pool((json.dumps(row) + "\n").encode())
+
+
+def test_refuses_an_output_path_inside_a_git_checkout(roots, gh, tmp_path, capsys):
+    checkout = tmp_path / "checkout"
+    (checkout / ".git").mkdir(parents=True)
+    out = checkout / "sub" / "pool.jsonl"
+    with pytest.raises(SystemExit) as stop:
+        harvest.harvest_main(["--out", str(out), "--s1-root", str(roots[0]),
+                              "--matcher-file", str(roots[1])])  # fmt: skip
+    assert stop.value.code == 1
+    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
+    assert not out.exists() and gh.calls == []
+    pool = tmp_path / "pool.jsonl"
+    pool.write_text("", encoding="utf-8")
+    with pytest.raises(SystemExit) as stop:
+        harvest.select_main(["--pool", str(pool), "--out", str(checkout / "selection.json")])
+    assert stop.value.code == 1
+
+
+def test_fewer_than_thirty_eligible_prints_one_stop_line(roots, gh, tmp_path, capsys):
+    for i in range(5):
+        write_session(roots[0], MAIN, f"s{i}", session(question=f"how should module m{i} expire?"))
+    _, code, out = run_main(roots, tmp_path, capsys)
+    lines = [ln for ln in out.splitlines() if ln.startswith("DECISION NEEDED:")]
+    assert code == 0 and len(lines) == 1 and "n = 5" in lines[0]
+    assert "E=5" in out
+
+
+def test_thirty_eligible_prints_no_stop_line(roots, gh, tmp_path, capsys):
+    for i in range(30):
+        write_session(
+            roots[0], MAIN, f"s{i}",
+            session(question=f"how should module m{i} expire?", start=i * 2000),
+        )  # fmt: skip
+    _, code, out = run_main(roots, tmp_path, capsys)
+    assert code == 0 and "DECISION NEEDED" not in out and "E=30" in out
+
+
+# ---------------------------------------------------------------- the draw
+
+
+def mk(i, *, binary=False, override=False, session=None, week=None, domain=None, issue=None):
+    domains = harvest.cases.DOMAINS
+    return {
+        "id": f"d{i:04d}", "source": "S1", "session": session or f"s{i}",
+        "ask_ref": f"s{i}:1", "answer_ref": f"s{i}:2", "decision_index": 0,
+        "ask_at": ts(i), "answer_at": ts(i + 1), "issue": issue,
+        "strata": {
+            "option_count": 2 if binary else 3, "binary": binary, "override": override,
+            "domain": domain or domains[i % len(domains)],
+            "week": week or f"2026-W{10 + i % 10}",
+        },
+    }  # fmt: skip
+
+
+def counts(rows, chosen, key):
+    by_id = {r["id"]: r for r in rows}
+    out: dict = {}
+    for cid in chosen:
+        value = key(by_id[cid])
+        out[value] = out.get(value, 0) + 1
+    return out
+
+
+def test_seed_is_the_first_sixteen_hex_digits_of_the_digest():
+    assert harvest.seed_of(b"") == int("e3b0c44298fc1c14", 16)
+
+
+def test_binary_at_most_twelve(roots):
+    rows = [mk(i, binary=i < 20) for i in range(40)]
+    sel = harvest.draw(rows, 7)
+    assert len(sel["chosen"]) == 30
+    assert counts(rows, sel["chosen"], lambda r: r["strata"]["binary"])[True] == 12
+    assert {s["rule"] for s in sel["skipped"]} == {"Q-BINARY-MAX"}
+
+
+@pytest.mark.parametrize("seed", range(8))
+def test_override_floor_takes_every_override_when_the_pool_has_six(seed):
+    rows = [mk(i, override=i < 6) for i in range(40)]
+    sel = harvest.draw(rows, seed)
+    assert len(sel["chosen"]) == 30
+    assert counts(rows, sel["chosen"], lambda r: r["strata"]["override"])[True] == 6
+    assert sel["floors"]["override"] == {"nominal": 6, "required": 6, "got": 6}
+
+
+def test_override_floor_takes_all_available_when_fewer_than_six():
+    rows = [mk(i, override=i < 3) for i in range(40)]
+    sel = harvest.draw(rows, 3)
+    assert sel["floors"]["override"] == {"nominal": 6, "required": 3, "got": 3}
+
+
+def test_multi_option_floor_check():
+    rest = {"multi": 4, "override": 0, "both": 0}
+    assert harvest.floors_feasible(5, 4, 0, rest) is None
+    assert harvest.floors_feasible(3, 4, 0, rest) == "Q-FLOOR-MULTI"
+    assert harvest.floors_feasible(5, 5, 0, rest) == "Q-FLOOR-MULTI"
+    assert harvest.floors_feasible(5, 0, 1, rest) == "Q-FLOOR-OVERRIDE"
+    both = {"multi": 6, "override": 6, "both": 0}
+    assert harvest.floors_feasible(11, 6, 6, both) == "Q-FLOOR-BOTH"
+    assert harvest.floors_feasible(12, 6, 6, both) is None
+    assert harvest.floors_feasible(6, 6, 6, {"multi": 6, "override": 6, "both": 6}) is None
+
+
+def test_three_or_more_options_at_least_ten():
+    rows = [mk(i, binary=i < 25) for i in range(40)]  # only 15 multi: binary cap leaves 15
+    sel = harvest.draw(rows, 11)
+    multi = counts(rows, sel["chosen"], lambda r: r["strata"]["binary"])[False]
+    assert multi >= 10 and sel["floors"]["multi"]["got"] == multi
+
+
+@pytest.mark.parametrize(
+    ("cap", "rule", "make"),
+    [
+        (3, "Q-SESSION-MAX", lambda i: dict(session=f"s{i % 4}")),
+        (6, "Q-WEEK-MAX", lambda i: dict(week=f"2026-W{10 + i % 3}")),
+        (10, "Q-DOMAIN-MAX", lambda i: dict(domain=("tooling", "process")[i % 2])),
+        (2, "Q-ISSUE-MAX", lambda i: dict(issue=900 + i % 5)),
+    ],
+)
+def test_each_cap(cap, rule, make):
+    rows = [mk(i, **make(i)) for i in range(60)]
+    sel = harvest.draw(rows, 5)
+    key = {
+        "Q-SESSION-MAX": lambda r: r["session"],
+        "Q-WEEK-MAX": lambda r: r["strata"]["week"],
+        "Q-DOMAIN-MAX": lambda r: r["strata"]["domain"],
+        "Q-ISSUE-MAX": lambda r: r["issue"],
+    }[rule]
+    got = counts(rows, sel["chosen"], key)
+    assert max(got.values()) == cap and rule in {s["rule"] for s in sel["skipped"]}
+    assert len(sel["chosen"]) == cap * len(got) < 30 or len(sel["chosen"]) == 30
+
+
+def test_a_skipped_candidate_is_replaced_by_the_next_seeded_one():
+    rows = [mk(i, binary=True, session="same" if i < 8 else None) for i in range(12)]
+    saw_skip = False
+    for seed in range(10):
+        sel = harvest.draw(rows, seed, n=6)
+        walk = sel["walk_order"]
+        skipped = {s["id"] for s in sel["skipped"]}
+        saw_skip |= bool(skipped)
+        assert all(s["rule"] == "Q-SESSION-MAX" for s in sel["skipped"])
+        assert sel["chosen"] == [cid for cid in walk if cid not in skipped][:6]
+        assert sorted(walk) == sorted(r["id"] for r in rows)
+    assert saw_skip
+
+
+def test_tail_holds_only_candidates_after_the_thirtieth_pick():
+    rows = [mk(i, binary=i % 2 == 0) for i in range(70)]
+    sel = harvest.draw(rows, 9)
+    walk, chosen = sel["walk_order"], sel["chosen"]
+    assert len(chosen) == 30 and sel["skipped"]
+    last = walk.index(chosen[-1])
+    assert sel["tail"] == walk[last + 1 :]
+    assert not set(sel["tail"]) & (set(chosen) | {s["id"] for s in sel["skipped"]})
+    assert all(walk.index(s["id"]) < last for s in sel["skipped"])
+    assert sel["beyond_drawn"] == len(sel["tail"])
+
+
+def write_pool(path: Path, rows) -> None:
+    path.write_text(harvest._jsonl(rows), encoding="utf-8")
+
+
+def test_same_pool_bytes_give_byte_identical_selection(tmp_path, capsys):
+    rows = [mk(i, binary=i % 3 == 0, override=i % 7 == 0) for i in range(60)]
+    pool = tmp_path / "pool.jsonl"
+    write_pool(pool, rows)
+    outs = []
+    for name in ("a.json", "b.json"):
+        with pytest.raises(SystemExit) as stop:
+            harvest.select_main(["--pool", str(pool), "--out", str(tmp_path / name)])
+        assert stop.value.code == 0
+        outs.append((tmp_path / name).read_bytes())
+    assert outs[0] == outs[1]
+    sel = json.loads(outs[0])
+    assert sel["seed"] == harvest.seed_of(pool.read_bytes())
+    other = tmp_path / "other.jsonl"
+    write_pool(other, list(reversed(rows)))
+    assert harvest.seed_of(other.read_bytes()) != sel["seed"]
+    assert "beyond the drawn 30" in capsys.readouterr().out
+
+
+def test_quota_shortfall_draws_24_and_prints_one_stop_line(tmp_path, capsys):
+    rows = [mk(i, binary=i >= 12) for i in range(40)]  # 12 non-binary, 28 binary
+    pool = tmp_path / "pool.jsonl"
+    write_pool(pool, rows)
+    with pytest.raises(SystemExit) as stop:
+        harvest.select_main(["--pool", str(pool)])
+    out = capsys.readouterr().out
+    sel = json.loads((tmp_path / "selection.json").read_text(encoding="utf-8"))
+    lines = [ln for ln in out.splitlines() if ln.startswith("DECISION NEEDED:")]
+    assert stop.value.code == 0 and len(sel["chosen"]) == 24 and sel["tail"] == []
+    assert len(lines) == 1 and "n = 24" in lines[0] and "40 eligible" in lines[0]
+    assert {s["rule"] for s in sel["skipped"]} == {"Q-BINARY-MAX"}
+
+
+def test_full_draw_prints_no_stop_line_and_reports_the_count_beyond(tmp_path, capsys):
+    pool = tmp_path / "pool.jsonl"
+    write_pool(pool, [mk(i) for i in range(44)])
+    with pytest.raises(SystemExit):
+        harvest.select_main(["--pool", str(pool)])
+    out = capsys.readouterr().out
+    assert "DECISION NEEDED" not in out
+    assert "beyond the drawn 30: 14" in out
+
+
+def test_select_is_reachable_through_cases_select_main(tmp_path, capsys):
+    from superclaude.cli.review.decide.eval import cases
+
+    pool = tmp_path / "pool.jsonl"
+    write_pool(pool, [mk(i) for i in range(35)])
+    with pytest.raises(SystemExit) as stop:
+        cases.select_main(["--pool", str(pool)])
+    assert stop.value.code == 0 and (tmp_path / "selection.json").is_file()
+    assert "DECISION NEEDED" not in capsys.readouterr().out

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
