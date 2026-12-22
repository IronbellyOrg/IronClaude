f1db5cccbeea5190be9e3d1e5f1d952bcd33624f
Review one task for spec compliance.

Task brief: ## Task 8: Implement the judge prompt builder, reply parser and verdict combination

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/judge.py`, the frozen prompt files `src/superclaude/cli/review/decide/eval/data/judge-prompt.md`, `chair-prompt.md` and `leak-audit-prompt.md`, and `tests/review/decide/eval/test_judge.py` (standard library only; scorer code must import nothing that launches a process). The judge prompt is the text of requirements section 7.3 (judge only from the context; a better decision fits the stated goals and constraints, handles the risks shown including what is lost, what it rules out and whether it can be undone, and does not depend on facts the context does not give; length, confidence and wording are not evidence; answer 1, 2, equal or insufficient_evidence as one JSON object with `better`, `decisive_factor` (at most 20 words), `reason` (at most 80 words), `evidence_refs`). The builder gives the judge the case public context, the question, the full option list, then `Decision 1:` and `Decision 2:` as the option texts from the case in a seeded order, never labelled human or owner, never the rationales, arm ids or model names (FR-A-061); an arm pick outside the case options is judged from its `pick_text` cut to the length of the longest option and gets pair key `novel-<sha8>` (FR-A-062). `chair-prompt.md` holds only the added paragraph of FR-A-040; `build_chair_prompt(v0_text)` joins the v0 prompt, read at run time from the study's frozen copy, with that paragraph, so the v0 text has one source. `leak-audit-prompt.md` holds the two reader prompts of FR-A-031 and FR-A-033, consumed by Task 18. The parser marks a reply that does not parse or cites an unknown excerpt id as `unjudged`. Verdict combination (FR-A-064): per judge, both orders agree gives that verdict, a direction flip or one `equal` gives `equal` with `order_sensitive: true`, either order `insufficient_evidence` gives that; across judges agreement stands, either `insufficient_evidence` gives that, otherwise `equal` with `judges_split`. The pair key is the two option ids sorted joined by `-vs-`.

Acceptance criteria:
- `tests/review/decide/eval/test_judge.py` covers every order and judge combination of FR-A-064, the unknown-excerpt-id reply, the novel pick length cut, that no builder output contains the words human, owner, an arm id or a model name, that `build_chair_prompt` output starts with the exact bytes of a v0 prompt fixture, and that `unjudged` and `insufficient_evidence` are never returned as `equal`.
- A snapshot test pins the sha256 of each of the three prompt files.
- `uv run pytest tests/review/decide/eval/test_judge.py -v` passes.

AC ids (in the order of the Acceptance criteria list): T8.AC1, T8.AC2, T8.AC3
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
Start sha: f1db5cccbeea5190be9e3d1e5f1d952bcd33624f
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index 8cb994724..d89e79908 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -49,6 +49,9 @@ MODEL_INPUT_PATH: tuple[str, ...] = (
     f"{_PKG}.cases.load_public_dir",
     f"{_PKG}.cases.build_request",
     f"{_PKG}.cases.render_context",
+    f"{_PKG}.judge.build_judge_prompt",
+    f"{_PKG}.judge.build_pair_prompts",
+    f"{_PKG}.judge.build_chair_prompt",
 )
 # The only functions that may open `keys/`. Append the dotted name of each new one.
 KEY_OPENERS: tuple[str, ...] = (
diff --git a/src/superclaude/cli/review/decide/eval/data/chair-prompt.md b/src/superclaude/cli/review/decide/eval/data/chair-prompt.md
new file mode 100644
index 000000000..06f68e6a8
--- /dev/null
+++ b/src/superclaude/cli/review/decide/eval/data/chair-prompt.md
@@ -0,0 +1 @@
+Below are N independent analyses of the same decision, labelled Seat A to Seat N in a seeded order. They are evidence, not votes. Weigh their reasoning, not their count, then decide.
diff --git a/src/superclaude/cli/review/decide/eval/data/judge-prompt.md b/src/superclaude/cli/review/decide/eval/data/judge-prompt.md
new file mode 100644
index 000000000..c4a3e23f4
--- /dev/null
+++ b/src/superclaude/cli/review/decide/eval/data/judge-prompt.md
@@ -0,0 +1,11 @@
+You are judging two decisions made on the same question, with the same information.
+Judge only from the context below. It is everything that was known when the decision was made; do not assume later events or invent outcomes.
+Which decision is better? A better decision:
+- fits the goals and constraints stated or clearly implied in the context;
+- handles the risks the context shows, including what is lost, what it rules out and whether it can be undone if wrong;
+- does not depend on facts the context does not give.
+Length, confidence and wording are not evidence. Do not prefer a decision for being first or second.
+If neither is clearly better on these points, answer "equal". If the context does not allow this comparison, answer "insufficient_evidence".
+Reply with one JSON object and nothing else:
+{"better":"1"|"2"|"equal"|"insufficient_evidence","decisive_factor":"<at most 20 words>","reason":"<at most 80 words>","evidence_refs":["<excerpt id>"]}
+CONTEXT: ... QUESTION: ... OPTIONS: ... Decision 1: ... Decision 2: ...
diff --git a/src/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md b/src/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md
new file mode 100644
index 000000000..5ed0f7d9e
--- /dev/null
+++ b/src/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md
@@ -0,0 +1,20 @@
+=== LEAK-READER ===
+You are auditing a decision case for leaks. You have no tools.
+Below is a decision that was open at a past moment, with the question, the options and the context that was known then. Each context excerpt starts with its id (for example x01) and a time.
+Task: say whether the case text already shows which option was chosen. Look for a sentence that states, reports or clearly implies that one of the options was selected, approved or done, or a later event that only follows from one option being chosen. Wording that only argues for or against an option is not a leak.
+Also say whether anything the decision relies on is missing from the case: a fact, a document or an earlier ruling that the context mentions or needs but does not give.
+Reply with one JSON object and nothing else:
+{"already_chosen":"<option id or NONE>","quote":"<the exact words that show it, or empty when NONE>","missing":"<what is missing, or NONE>"}
+CASE:
+{{CASE}}
+=== MAPPING-READER ===
+You are checking which option a short answer chooses. You have no tools.
+Below is a question with its options, and the words of the person who answered it. Say which single option the answer chooses. If the answer chooses no single option, or you cannot tell, answer NONE. Do not guess.
+Reply with one JSON object and nothing else:
+{"option_id":"<option id or NONE>","quote":"<the words of the answer that show it, or empty when NONE>"}
+QUESTION:
+{{QUESTION}}
+OPTIONS:
+{{OPTIONS}}
+ANSWER:
+{{ANSWER}}
diff --git a/src/superclaude/cli/review/decide/eval/judge.py b/src/superclaude/cli/review/decide/eval/judge.py
index 2b1a73f30..3ca6b34bd 100644
--- a/src/superclaude/cli/review/decide/eval/judge.py
+++ b/src/superclaude/cli/review/decide/eval/judge.py
@@ -1,16 +1,263 @@
-"""Verdict combination and judgment audit (CORE layer).
+"""Judge prompt builder, reply parser and verdict combination (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: section 7 (FR-A-061, FR-A-062, FR-A-064, FR-A-068), FR-A-040 (chair
+paragraph), FR-A-031 and FR-A-033 (leak-audit reader prompts).
+
+The three frozen prompt files live in `data/` beside this module and are pinned by
+sha256 in the tests and by the freeze. Nothing here launches a process. The builders
+on the model-input path (`build_judge_prompt`, `build_pair_prompts`,
+`build_chair_prompt`) load a case only through `cases.load_public` and never name the
+key folder.
 """
 
 from __future__ import annotations
 
-import sys
+import hashlib
+from collections.abc import Collection, Mapping, Sequence
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.decide.eval import cases
+
+DATA_DIR = Path(__file__).resolve().parent / "data"
+PROMPT_FILES = ("judge-prompt.md", "chair-prompt.md", "leak-audit-prompt.md")
+# The last line of data/judge-prompt.md describes the layout; the builder replaces it.
+LAYOUT_LINE = "CONTEXT: ... QUESTION: ... OPTIONS: ... Decision 1: ... Decision 2: ..."
+LEAK_READER_MARK = "=== LEAK-READER ==="
+MAPPING_READER_MARK = "=== MAPPING-READER ==="
+
+EQUAL = "equal"
+INSUFFICIENT = "insufficient_evidence"
+UNJUDGED = "unjudged"
+_ANSWERS = ("1", "2", EQUAL, INSUFFICIENT)
+
+
+# ---------------------------------------------------------------- frozen prompt files
+
+
+def read_prompt(name: str) -> str:
+    """The exact text of one frozen prompt file (bytes decoded as UTF-8, nothing changed)."""
+    if name not in PROMPT_FILES:
+        raise ValueError(f"not a frozen prompt file: {name}")
+    return (DATA_DIR / name).read_bytes().decode("utf-8")
+
+
+def leak_audit_prompts() -> dict[str, str]:
+    """The two reader prompt templates of `leak-audit-prompt.md` (consumed by `case-audit`)."""
+    text = read_prompt("leak-audit-prompt.md")
+    head, sep1, rest = text.partition(LEAK_READER_MARK + "\n")
+    leak, sep2, mapping = rest.partition(MAPPING_READER_MARK + "\n")
+    if head or not (sep1 and sep2):
+        raise ValueError("leak-audit-prompt.md must hold the two marked reader prompts")
+    return {"leak_reader": leak, "mapping_reader": mapping}
+
+
+def build_chair_prompt(v0_text: str) -> str:
+    """The v0 prompt text (passed in, read from the study's frozen copy) plus the chair paragraph.
+
+    The output starts with the exact bytes of `v0_text`; the paragraph follows after a
+    blank line. The v0 text has one source and is never copied into `chair-prompt.md`.
+    """
+    sep = "\n" if v0_text.endswith("\n") else "\n\n"
+    return v0_text + sep + read_prompt("chair-prompt.md")
+
+
+# ---------------------------------------------------------------- pair sides and order
+
+
+def _novel_side(text: str, cap: int, other_ref: str) -> dict[str, str]:
+    cut = text[:cap]
+    sha8 = hashlib.sha256(f"{other_ref}|{cut}".encode()).hexdigest()[:8]
+    return {"id": f"novel-{sha8}", "text": cut}
+
+
+def resolve_sides(
+    public: Mapping[str, Any], pick_a: Mapping[str, Any], pick_b: Mapping[str, Any]
+) -> tuple[dict[str, str], dict[str, str]]:
+    """Both sides of a pair as `{"id", "text"}` (FR-A-061, FR-A-062).
+
+    A pick is `{"pick_option_id": ..., "pick_text": ...}`; other keys (arm id, model,
+    rationale) are ignored. A pick whose option id is one of the case options is judged
+    from the case's option text. Any other pick is judged from its `pick_text` cut to the
+    length of the longest option, with id `novel-<sha8>`; the sha8 covers the opposing
+    option id (or the opposing cut text) and the cut text, so one cache key never serves
+    two different opponents.
+    """
+    options = {o["id"]: o["text"] for o in public["decision"]["options"]}
+    cap = max(len(t) for t in options.values())
+    refs: list[str] = []
+    for pick in (pick_a, pick_b):
+        oid = pick.get("pick_option_id")
+        if oid in options:
+            refs.append(oid)
+        else:
+            text = pick.get("pick_text")
+            if not (isinstance(text, str) and text.strip()):
+                raise ValueError("a pick outside the options needs a non-empty pick_text")
+            refs.append(text[:cap])
+    sides = []
+    for i, pick in enumerate((pick_a, pick_b)):
+        oid = pick.get("pick_option_id")
+        if oid in options:
+            sides.append({"id": oid, "text": options[oid]})
+        else:
+            sides.append(_novel_side(pick["pick_text"], cap, refs[1 - i]))
+    return sides[0], sides[1]
+
+
+def pair_key(first_id: str, second_id: str) -> str:
+    """The two option ids sorted and joined by `-vs-`; one novel side gives its own `novel-<sha8>`."""
+    novel = [i for i in (first_id, second_id) if i.startswith("novel-")]
+    if len(novel) == 1:
+        return novel[0]
+    return "-vs-".join(sorted((first_id, second_id)))
+
+
+def first_order_is_swapped(seed: str | int, case_id: str, key: str) -> bool:
+    """Seeded presentation order (FR-A-068): the low bit of the first byte of
+    `sha256("<seed>|<case id>|<pair key>")`. 0 shows the sorted ids as (low, high), 1 as
+    (high, low). It does not use `random`, so it is stable across Python versions."""
+    return bool(hashlib.sha256(f"{seed}|{case_id}|{key}".encode()).digest()[0] & 1)
+
+
+# ---------------------------------------------------------------- prompt builders
+
+
+def _judge_head() -> str:
+    head, sep, tail = read_prompt("judge-prompt.md").rpartition(LAYOUT_LINE)
+    if not sep or tail.strip():
+        raise ValueError("judge-prompt.md must end with its layout line")
+    return head
+
+
+def build_judge_prompt(
+    public: Mapping[str, Any], first: Mapping[str, str], second: Mapping[str, str]
+) -> str:
+    """One judge prompt: the frozen text, the case context, question, full option list,
+    then `Decision 1:` and `Decision 2:` as plain option texts (FR-A-061). The two
+    decisions have the same form; no rationale, arm id, model name or label is given."""
+    decision = public["decision"]
+    listed = "\n".join(f"{o['id']}: {o['text']}" for o in decision["options"])
+    return (
+        f"{_judge_head()}CONTEXT:\n{decision['context']}\n\n"
+        f"QUESTION:\n{decision['question']}\n\n"
+        f"OPTIONS:\n{listed}\n\n"
+        f"Decision 1: {first['text']}\nDecision 2: {second['text']}\n"
+    )
+
+
+def build_pair_prompts(
+    public_path: str | Path,
+    pick_a: Mapping[str, Any],
+    pick_b: Mapping[str, Any],
+    *,
+    seed: str | int,
+) -> dict[str, Any]:
+    """Both-order prompts of one pair. The mapping from Decision 1 and 2 to options is in
+    `orders`; it stays with the supervisor and is never written into a prompt."""
+    public = cases.load_public(public_path)
+    first, second = resolve_sides(public, pick_a, pick_b)
+    if first["id"] == second["id"]:
+        raise ValueError("a pair needs two different decisions")
+    key = pair_key(first["id"], second["id"])
+    ids = sorted((first["id"], second["id"]))
+    if first_order_is_swapped(seed, public["case_id"], key):
+        ids.reverse()
+    texts = {first["id"]: first["text"], second["id"]: second["text"]}
+    orders = [[ids[0], ids[1]], [ids[1], ids[0]]]
+    sides = {first["id"]: first, second["id"]: second}
+    return {
+        "case_id": public["case_id"],
+        "pair_key": key,
+        "orders": orders,
+        "texts": texts,
+        "prompts": [build_judge_prompt(public, sides[o[0]], sides[o[1]]) for o in orders],
+    }
+
+
+# ---------------------------------------------------------------- reply parser
+
+
+def parse_reply(text: str, excerpt_ids: Collection[str]) -> dict[str, Any]:
+    """Parse one judge reply. A reply that is not one JSON object of the frozen shape, or
+    that cites an excerpt id outside `excerpt_ids`, gives `{"better": "unjudged", "cause": ...}`.
+
+    Nothing is repaired. The word limits of the prompt are not enforced here: a clear
+    verdict is not thrown away over a long reason.
+    """
+    try:
+        obj = cases.loads_strict(text.strip())
+    except cases.CaseError as exc:
+        return {"better": UNJUDGED, "cause": f"does not parse: {exc}"}
+    if not isinstance(obj, dict):
+        return {"better": UNJUDGED, "cause": "not a JSON object"}
+    better, refs = obj.get("better"), obj.get("evidence_refs")
+    if better not in _ANSWERS or not isinstance(better, str):
+        return {"better": UNJUDGED, "cause": "better is not 1, 2, equal or insufficient_evidence"}
+    for key in ("decisive_factor", "reason"):
+        if not isinstance(obj.get(key), str):
+            return {"better": UNJUDGED, "cause": f"{key} is missing or not a string"}
+    if not (isinstance(refs, list) and all(isinstance(r, str) for r in refs)):
+        return {"better": UNJUDGED, "cause": "evidence_refs is not a list of strings"}
+    unknown = [r for r in refs if r not in excerpt_ids]
+    if unknown:
+        return {"better": UNJUDGED, "cause": f"unknown excerpt id: {unknown[0]}"}
+    return {
+        "better": better,
+        "decisive_factor": obj["decisive_factor"],
+        "reason": obj["reason"],
+        "evidence_refs": list(refs),
+    }
+
+
+def verdict_of(reply: Mapping[str, Any], order: Sequence[str]) -> str:
+    """A parsed reply as a verdict in option ids: the better option id, `equal`,
+    `insufficient_evidence` or `unjudged`. `order` is (Decision 1 id, Decision 2 id)."""
+    better = reply["better"]
+    if better in ("1", "2"):
+        return order[int(better) - 1]
+    return better
+
+
+# ---------------------------------------------------------------- verdict combination
+
+
+def combine_orders(first: str, second: str) -> dict[str, Any]:
+    """One judge, both orders (FR-A-064). `insufficient_evidence` in either order wins,
+    then `unjudged`; equal verdicts stand; a direction flip or one `equal` is `equal`
+    with `order_sensitive`."""
+    if INSUFFICIENT in (first, second):
+        return {"verdict": INSUFFICIENT, "order_sensitive": False}
+    if UNJUDGED in (first, second):
+        return {"verdict": UNJUDGED, "order_sensitive": False}
+    if first == second:
+        return {"verdict": first, "order_sensitive": False}
+    return {"verdict": EQUAL, "order_sensitive": True}
+
 
-import click
+def combine_judges(per_judge: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
+    """Across judges (FR-A-064): agreement stands; `insufficient_evidence` from either
+    wins, then `unjudged`; otherwise `equal` with `judges_split`."""
+    if not per_judge:
+        raise ValueError("no judge verdicts to combine")
+    verdicts = [r["verdict"] for r in per_judge.values()]
+    split = False
+    if INSUFFICIENT in verdicts:
+        verdict = INSUFFICIENT
+    elif UNJUDGED in verdicts:
+        verdict = UNJUDGED
+    elif len(set(verdicts)) == 1:
+        verdict = verdicts[0]
+    else:
+        verdict, split = EQUAL, True
+    return {
+        "verdict": verdict,
+        "order_sensitive": any(r["order_sensitive"] for r in per_judge.values()),
+        "judges_split": split,
+        "per_judge": {j: dict(r) for j, r in per_judge.items()},
+    }
 
 
-def audit_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+def combine(by_judge: Mapping[str, Sequence[str]]) -> dict[str, Any]:
+    """`{judge id: (verdict in the first order, verdict in the second order)}` -> the pair verdict."""
+    return combine_judges({j: combine_orders(*v) for j, v in by_judge.items()})
diff --git a/tests/review/decide/eval/fixtures/v0-prompt-synthetic.md b/tests/review/decide/eval/fixtures/v0-prompt-synthetic.md
new file mode 100644
index 000000000..2e95cb1bf
--- /dev/null
+++ b/tests/review/decide/eval/fixtures/v0-prompt-synthetic.md
@@ -0,0 +1,6 @@
+Decide each synthetic open decision in the request below.
+
+Pick exactly one option by its id.
+Reply with one JSON object and nothing else.
+
+REQUEST:
diff --git a/tests/review/decide/eval/test_judge.py b/tests/review/decide/eval/test_judge.py
new file mode 100644
index 000000000..3cb7791b7
--- /dev/null
+++ b/tests/review/decide/eval/test_judge.py
@@ -0,0 +1,442 @@
+"""Tests for the judge prompt builder, reply parser and verdict combination (Task 8).
+
+Every case, option, arm id and model name here is invented.
+"""
+
+from __future__ import annotations
+
+import builtins
+import hashlib
+import io
+import itertools
+import json
+import os
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.decide.eval import cases, judge
+
+FIXTURES = Path(__file__).resolve().parent / "fixtures"
+DATA = Path(judge.__file__).resolve().parent / "data"
+
+# Pinned sha256 of the three frozen prompt files (a change is a new freeze).
+PROMPT_SHA256 = {
+    "judge-prompt.md": "34dfb839851e94db05cabcdc68cea30a48ecdd0b33aff8f3641fc040efd0b5ec",
+    "chair-prompt.md": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+    "leak-audit-prompt.md": "cdda885a0507bd7a266506e99f43087a860f5ed2596653dd4f51f60035078ece",
+}
+
+ARM_ID = "arm-zeta-v0"
+MODEL_NAME = "quillon-large-7"
+RATIONALE = "RATIONALE-SENTINEL because reasons"
+OPTIONS = [
+    "Keep the cache small and evict early.",
+    "Grow the cache to the whole data set so nothing is ever evicted.",
+    "Drop the cache and read from disk.",
+]
+EXCERPT_TEXTS = ["The service has 512 MB of memory.", "Reads must finish in 20 ms."]
+
+
+def write_case(root: Path) -> Path:
+    """A synthetic public case plus a key folder holding a sentinel that must stay unread."""
+    (root / "cases").mkdir(parents=True)
+    (root / "keys").mkdir()
+    (root / "keys" / "c01.key.json").write_text('{"sentinel": "KEYS-SENTINEL"}', encoding="utf-8")
+    excerpts = []
+    for n, text in enumerate(EXCERPT_TEXTS, start=1):
+        path = root / "excerpts" / "c01" / f"x{n:02d}.txt"
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text(text, encoding="utf-8")
+        excerpts.append(
+            {
+                "id": f"x{n:02d}",
+                "kind": "file",
+                "origin_ref": f"notes{n}.txt@abc",
+                "source_at": f"2026-01-0{n}T00:00:00Z",
+                "text_file": str(path),
+                "sha256": hashlib.sha256(text.encode()).hexdigest(),
+                "text": text,
+            }
+        )
+    public = {
+        "schema": cases.CASE_SCHEMA,
+        "case_id": "c01",
+        "cutoff_at": "2026-02-01T00:00:00Z",
+        "strata": {"option_count": 3, "binary": False, "override": False, "domain": "tooling", "week": "2026-W05"},
+        "decision": {
+            "id": "d1",
+            "title": "Cache size",
+            "question": "How large should the cache be?",
+            "options": [{"id": f"o{i}", "text": t} for i, t in enumerate(OPTIONS, start=1)],
+            "source_refs": [],
+            "context": cases.render_context(excerpts),
+        },
+        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
+        "recommendation_stripped": True,
+    }
+    target = root / "cases" / "c01.public.json"
+    target.write_text(json.dumps(public), encoding="utf-8")
+    return target
+
+
+@pytest.fixture
+def case_path(tmp_path: Path) -> Path:
+    return write_case(tmp_path / "study")
+
+
+def pick(option_id, text="", **extra):
+    return {"pick_option_id": option_id, "pick_text": text, **extra}
+
+
+# ---------------------------------------------------------------- frozen prompt files
+
+
+@pytest.mark.parametrize("name", sorted(PROMPT_SHA256))
+def test_prompt_file_sha256_is_pinned(name):
+    assert hashlib.sha256((DATA / name).read_bytes()).hexdigest() == PROMPT_SHA256[name]
+
+
+def test_judge_prompt_holds_the_rubric_and_ends_with_the_layout_line():
+    text = judge.read_prompt("judge-prompt.md")
+    assert text.endswith(judge.LAYOUT_LINE + "\n")
+    assert text.startswith("You are judging two decisions made on the same question")
+    for phrase in (
+        "do not assume later events or invent outcomes",
+        "whether it can be undone if wrong",
+        "Length, confidence and wording are not evidence.",
+        '"better":"1"|"2"|"equal"|"insufficient_evidence"',
+        '"decisive_factor":"<at most 20 words>"',
+        '"reason":"<at most 80 words>"',
+        '"evidence_refs":["<excerpt id>"]',
+    ):
+        assert phrase in text
+
+
+def test_chair_prompt_file_is_only_the_added_paragraph():
+    text = judge.read_prompt("chair-prompt.md")
+    assert text.count("\n") == 1
+    assert text.startswith("Below are N independent analyses of the same decision")
+    assert text.endswith("Weigh their reasoning, not their count, then decide.\n")
+
+
+def test_leak_audit_prompt_holds_both_reader_prompts():
+    readers = judge.leak_audit_prompts()
+    assert set(readers) == {"leak_reader", "mapping_reader"}
+    assert '"already_chosen":"<option id or NONE>"' in readers["leak_reader"]
+    assert "anything the decision relies on is missing" in readers["leak_reader"]
+    assert "{{CASE}}" in readers["leak_reader"]
+    assert '"option_id":"<option id or NONE>"' in readers["mapping_reader"]
+    for slot in ("{{QUESTION}}", "{{OPTIONS}}", "{{ANSWER}}"):
+        assert slot in readers["mapping_reader"]
+    assert judge.LEAK_READER_MARK not in readers["leak_reader"] + readers["mapping_reader"]
+
+
+def test_unknown_prompt_name_is_refused():
+    with pytest.raises(ValueError):
+        judge.read_prompt("../judge.py")
+
+
+# ---------------------------------------------------------------- chair prompt
+
+
+@pytest.mark.parametrize("trailing", ["\n", ""])
+def test_chair_prompt_starts_with_the_exact_v0_bytes(trailing):
+    v0 = (FIXTURES / "v0-prompt-synthetic.md").read_bytes().decode("utf-8").rstrip("\n") + trailing
+    out = judge.build_chair_prompt(v0)
+    assert out.encode("utf-8").startswith(v0.encode("utf-8"))
+    assert out.endswith(judge.read_prompt("chair-prompt.md"))
+    assert out[len(v0) :].lstrip("\n").startswith("Below are N independent analyses")
+
+
+# ---------------------------------------------------------------- judge prompt builder
+
+
+def test_pair_prompt_has_context_question_options_and_two_plain_decisions(case_path):
+    built = judge.build_pair_prompts(case_path, pick("o1"), pick("o3"), seed="s1")
+    assert built["pair_key"] == "o1-vs-o3"
+    assert built["case_id"] == "c01"
+    assert sorted(built["orders"][0]) == ["o1", "o3"]
+    assert built["orders"][1] == built["orders"][0][::-1]
+    for prompt, order in zip(built["prompts"], built["orders"]):
+        assert prompt.startswith(judge.read_prompt("judge-prompt.md").removesuffix(judge.LAYOUT_LINE + "\n"))
+        assert judge.LAYOUT_LINE not in prompt
+        assert EXCERPT_TEXTS[0] in prompt and EXCERPT_TEXTS[1] in prompt
+        assert "QUESTION:\nHow large should the cache be?" in prompt
+        for i, text in enumerate(OPTIONS, start=1):
+            assert f"o{i}: {text}" in prompt
+        tail = prompt.rsplit("\n\n", 1)[1]
+        assert tail == (
+            f"Decision 1: {OPTIONS[int(order[0][1]) - 1]}\n"
+            f"Decision 2: {OPTIONS[int(order[1][1]) - 1]}\n"
+        )
+
+
+def test_builder_output_never_names_human_owner_arm_or_model(case_path):
+    arm_pick = pick("o2", "free text", arm_id=ARM_ID, model=MODEL_NAME, rationale=RATIONALE)
+    other = pick("o1", arm_id="arm-human-ref", model=MODEL_NAME, rationale=RATIONALE)
+    built = judge.build_pair_prompts(case_path, arm_pick, other, seed=7)
+    novel = judge.build_pair_prompts(
+        case_path, pick(None, "a brand new idea", arm_id=ARM_ID, model=MODEL_NAME), pick("o1"), seed=7
+    )
+    prompts = built["prompts"] + novel["prompts"] + [judge.build_chair_prompt("v0 text\n")]
+    for prompt in prompts:
+        low = prompt.lower()
+        for banned in ("human", "owner", ARM_ID, MODEL_NAME, "rationale-sentinel", "keys-sentinel"):
+            assert banned.lower() not in low, banned
+    assert RATIONALE not in "".join(prompts)
+
+
+def test_builder_never_opens_the_key_folder(case_path, monkeypatch):
+    seen: list[str] = []
+
+    def guard(real):
+        def wrapped(file, *args, **kwargs):
+            if isinstance(file, (str, os.PathLike)):
+                seen.append(os.fspath(file))
+                assert "keys" not in Path(os.fspath(file)).parts, file
+            return real(file, *args, **kwargs)
+
+        return wrapped
+
+    monkeypatch.setattr(builtins, "open", guard(builtins.open))
+    monkeypatch.setattr(io, "open", guard(io.open))
+    judge.build_pair_prompts(case_path, pick("o1"), pick("o2"), seed="s")
+    assert seen and all("keys" not in Path(p).parts for p in seen)
+
+
+def test_model_input_functions_are_registered():
+    for name in ("build_judge_prompt", "build_pair_prompts", "build_chair_prompt"):
+        assert f"{judge.__name__}.{name}" in cases.MODEL_INPUT_PATH
+
+
+def test_same_decision_twice_is_refused(case_path):
+    with pytest.raises(ValueError):
+        judge.build_pair_prompts(case_path, pick("o1"), pick("o1"), seed="s")
+
+
+# ---------------------------------------------------------------- seeded order
+
+
+def test_order_is_deterministic_and_seed_dependent():
+    again = [judge.first_order_is_swapped(f"seed{n}", "c01", "o1-vs-o2") for n in range(40)]
+    assert again == [judge.first_order_is_swapped(f"seed{n}", "c01", "o1-vs-o2") for n in range(40)]
+    assert True in again and False in again
+    cases_ = {judge.first_order_is_swapped("s", f"c{n:02d}", "o1-vs-o2") for n in range(1, 31)}
+    assert cases_ == {True, False}
+
+
+def test_order_rule_is_the_documented_hash_bit():
+    digest = hashlib.sha256(b"s1|c01|o1-vs-o2").digest()
+    assert judge.first_order_is_swapped("s1", "c01", "o1-vs-o2") is bool(digest[0] & 1)
+
+
+def test_pair_prompts_repeat_exactly_and_swap_as_the_rule_says(case_path):
+    a = judge.build_pair_prompts(case_path, pick("o1"), pick("o2"), seed="s9")
+    b = judge.build_pair_prompts(case_path, pick("o2"), pick("o1"), seed="s9")
+    assert a == b
+    swapped = judge.first_order_is_swapped("s9", "c01", "o1-vs-o2")
+    assert a["orders"][0] == (["o2", "o1"] if swapped else ["o1", "o2"])
+
+
+def test_judge_module_does_not_use_random():
+    source = Path(judge.__file__).read_text(encoding="utf-8")
+    assert "import random" not in source and "shuffle" not in source
+
+
+# ---------------------------------------------------------------- novel pick
+
+
+def test_novel_pick_is_cut_to_the_longest_option_and_keyed_novel_sha8(case_path):
+    longest = max(len(t) for t in OPTIONS)
+    long_text = "x" * (longest + 50)
+    built = judge.build_pair_prompts(case_path, pick(None, long_text), pick("o1"), seed="s")
+    novel_id = next(i for i in built["texts"] if i.startswith("novel-"))
+    assert len(built["texts"][novel_id]) == longest
+    assert built["texts"][novel_id] == long_text[:longest]
+    assert built["pair_key"] == novel_id
+    assert len(novel_id) == len("novel-") + 8 and set(novel_id[6:]) <= set("0123456789abcdef")
+    for prompt in built["prompts"]:
+        assert "x" * longest in prompt and "x" * (longest + 1) not in prompt
+    short = judge.build_pair_prompts(case_path, pick("zz", "short idea"), pick("o1"), seed="s")
+    assert short["texts"][next(i for i in short["texts"] if i.startswith("novel-"))] == "short idea"
+
+
+def test_novel_key_depends_on_the_opponent_and_the_text(case_path):
+    def key(text, other):
+        return judge.build_pair_prompts(case_path, pick(None, text), pick(other), seed="s")["pair_key"]
+
+    assert key("idea", "o1") == key("idea", "o1")
+    assert key("idea", "o1") != key("idea", "o2")
+    assert key("idea", "o1") != key("other idea", "o1")
+
+
+def test_pick_outside_the_options_needs_text(case_path):
+    with pytest.raises(ValueError):
+        judge.build_pair_prompts(case_path, pick(None, "  "), pick("o1"), seed="s")
+
+
+# ---------------------------------------------------------------- parser
+
+IDS = {"x01", "x02"}
+
+
+def reply(**over):
+    obj = {"better": "1", "decisive_factor": "fits the memory limit", "reason": "ok", "evidence_refs": ["x01"]}
+    obj.update(over)
+    return json.dumps(obj)
+
+
+def test_parser_accepts_each_answer():
+    for answer in ("1", "2", "equal", "insufficient_evidence"):
+        out = judge.parse_reply(reply(better=answer, evidence_refs=[]), IDS)
+        assert out["better"] == answer
+    out = judge.parse_reply("  " + reply(evidence_refs=["x01", "x02"]) + "\n", IDS)
+    assert out["evidence_refs"] == ["x01", "x02"] and out["reason"] == "ok"
+
+
+def test_unknown_excerpt_id_is_unjudged():
+    out = judge.parse_reply(reply(evidence_refs=["x01", "x99"]), IDS)
+    assert out["better"] == judge.UNJUDGED
+    assert "x99" in out["cause"]
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "",
+        "not json",
+        "[]",
+        '```json\n{"better":"1"}\n```',
+        reply(better="3"),
+        reply(better=1),
+        reply(better="Equal"),
+        reply(evidence_refs="x01"),
+        reply(evidence_refs=[1]),
+        reply(reason=None),
+        '{"better":"1","better":"2","decisive_factor":"a","reason":"b","evidence_refs":[]}',
+        json.dumps({"better": "1", "decisive_factor": "a", "reason": "b"}),
+    ],
+)
+def test_unparseable_or_malformed_reply_is_unjudged(text):
+    assert judge.parse_reply(text, IDS)["better"] == judge.UNJUDGED
+
+
+def test_verdict_of_maps_decisions_to_option_ids():
+    order = ["o3", "o1"]
+    assert judge.verdict_of({"better": "1"}, order) == "o3"
+    assert judge.verdict_of({"better": "2"}, order) == "o1"
+    assert judge.verdict_of({"better": "equal"}, order) == "equal"
+    assert judge.verdict_of({"better": "unjudged"}, order) == "unjudged"
+
+
+# ---------------------------------------------------------------- FR-A-064
+
+A, B, EQ, INS, UNJ = "o1", "o2", "equal", "insufficient_evidence", "unjudged"
+
+
+@pytest.mark.parametrize(
+    ("first", "second", "verdict", "sensitive"),
+    [
+        (A, A, A, False),
+        (B, B, B, False),
+        (EQ, EQ, EQ, False),
+        (INS, INS, INS, False),
+        (A, B, EQ, True),
+        (B, A, EQ, True),
+        (A, EQ, EQ, True),
+        (EQ, A, EQ, True),
+        (B, EQ, EQ, True),
+        (EQ, B, EQ, True),
+        (A, INS, INS, False),
+        (INS, A, INS, False),
+        (EQ, INS, INS, False),
+        (INS, EQ, INS, False),
+        (B, INS, INS, False),
+        (INS, B, INS, False),
+        (UNJ, A, UNJ, False),
+        (A, UNJ, UNJ, False),
+        (UNJ, EQ, UNJ, False),
+        (UNJ, UNJ, UNJ, False),
+        (UNJ, INS, INS, False),
+        (INS, UNJ, INS, False),
+    ],
+)
+def test_per_judge_both_orders(first, second, verdict, sensitive):
+    assert judge.combine_orders(first, second) == {"verdict": verdict, "order_sensitive": sensitive}
+
+
+def one(verdict, sensitive=False):
+    return {"verdict": verdict, "order_sensitive": sensitive}
+
+
+@pytest.mark.parametrize(
+    ("j1", "j2", "verdict", "split"),
+    [
+        (A, A, A, False),
+        (B, B, B, False),
+        (EQ, EQ, EQ, False),
+        (INS, INS, INS, False),
+        (UNJ, UNJ, UNJ, False),
+        (A, B, EQ, True),
+        (B, A, EQ, True),
+        (A, EQ, EQ, True),
+        (EQ, A, EQ, True),
+        (B, EQ, EQ, True),
+        (INS, A, INS, False),
+        (A, INS, INS, False),
+        (INS, EQ, INS, False),
+        (EQ, INS, INS, False),
+        (INS, UNJ, INS, False),
+        (UNJ, INS, INS, False),
+        (UNJ, A, UNJ, False),
+        (A, UNJ, UNJ, False),
+        (UNJ, EQ, UNJ, False),
+    ],
+)
+def test_across_judges(j1, j2, verdict, split):
+    out = judge.combine_judges({"J1": one(j1), "J2": one(j2)})
+    assert out["verdict"] == verdict
+    assert out["judges_split"] is split
+    assert out["order_sensitive"] is False
+
+
+def test_order_sensitivity_is_carried_up_from_either_judge():
+    out = judge.combine_judges({"J1": one(EQ, True), "J2": one(EQ)})
+    assert out == {
+        "verdict": EQ,
+        "order_sensitive": True,
+        "judges_split": False,
+        "per_judge": {"J1": one(EQ, True), "J2": one(EQ)},
+    }
+    assert judge.combine_judges({"J1": one(A), "J2": one(EQ, True)})["judges_split"] is True
+
+
+def test_combine_from_the_four_raw_verdicts():
+    out = judge.combine({"J1": (A, A), "J2": (A, B)})
+    assert out["verdict"] == EQ and out["judges_split"] is True and out["order_sensitive"] is True
+    assert out["per_judge"]["J1"] == one(A) and out["per_judge"]["J2"] == one(EQ, True)
+    assert judge.combine({"J1": (A, A), "J2": (A, A)})["verdict"] == A
+    assert judge.combine({"J1": (B, B), "J2": (B, B)})["verdict"] == B
+
+
+def test_combine_needs_a_judge():
+    with pytest.raises(ValueError):
+        judge.combine_judges({})
+
+
+def test_unjudged_and_insufficient_evidence_are_never_equal():
+    values = (A, B, EQ, INS, UNJ)
+    for j1, j2 in itertools.product(itertools.product(values, repeat=2), repeat=2):
+        out = judge.combine({"J1": j1, "J2": j2})
+        flat = set(j1) | set(j2)
+        if flat & {INS, UNJ}:
+            assert out["verdict"] in (INS, UNJ), (j1, j2, out)
+            assert out["verdict"] != EQ
+        if INS in flat:
+            assert out["verdict"] == INS
+        elif UNJ in flat:
+            assert out["verdict"] == UNJ
+        # an `equal` result with no flip, split or equal input cannot come from agreement on A or B
+        if out["verdict"] == EQ:
+            assert not flat & {INS, UNJ}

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
