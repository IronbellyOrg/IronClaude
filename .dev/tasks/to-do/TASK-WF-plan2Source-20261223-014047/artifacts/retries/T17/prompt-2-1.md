f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6
Review one task for spec compliance.

Task brief: ## Task 17: Build claim verification

Depends on: Task 4, Task 5, Task 15, Task 16

Builds from: `.dev/issues/917/spec/decide-spec.md` section 7 and section 11; `./source.md` section 5 (S3); `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Seat tools and the verifier"). Create `src/superclaude/cli/review/decide/pipeline/claims.py`, replace the `claims` stub (extraction, 100 percent disposition of claims, per-card counts), add `refs/roles/verifier.md`, and edit spec section 7 in `.dev/issues/917/spec/decide-spec.md` so that the read-only `gh` and `git show` use is done by the collector script and the verifier works from `claims.json` and the snapshots. Implement up to two repairs per card, after which the card and its dependents are BLOCKED.

Covers: REQ-917003, REQ-917004

Acceptance criteria:
- T17.AC1: Removing one claim row among forty makes `claims` fail coverage; a contradicted claim returns the card to the judge and a third repair is refused with the card BLOCKED.
- T17.AC2: The verifier brief names no tool beyond `Read`, `Grep` and `Glob`, and a test shows it receives snapshots and claim rows only.
- T17.AC3: A verifier brief that runs in a context that collected, classified or advocated is rejected by a test on the run record.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99
Global constraints: the plan's `## Constraints` section, quoted in full:
- Authority: the head section of `./source.md` (the refresh of 2026-12-23) binds over every later section of it and over the track files; `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md`, `.dev/issues/917/owner-direction-20261217-addendum-2.md` and `.dev/issues/917/owner-direction-20261217-addendum-3.md` (G-769, SH-1, SH-4, A-1, A-2) (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (merged by pull requests 1577 and 1621 and test fix 1655): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Built by issue 1623 (pull request 1644) and not rebuilt by this plan: `superclaude asks decide build`, `route`, `reply-text`, `delivered` and `sent` (`src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/cli/asks/decision_decide.py`, reference `docs/reference/decision-ledger.md`); the coordinator's Decide step in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`; the worker contract paragraph "Decide on a relayed Dispatch question (issue 1623)" in `src/superclaude/core/WORKER-CONTRACT.md`; the `[coordinator` prefix, the `re_relay` reopen and the `multi_select` flag of the ask store. The five ask categories `fact`, `prior-answer`, `open-decision`, `high-stakes` and `owner-only` of the ledger are the classes F, P, D, H and N of the design; there is no second class table. Where this plan changes that code it changes it in place.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only; `runner.py` and `calls.py` of the eval package are edited by Task 9 only (`runner.py` in `Run.__init__`, `keys_of` and the dispatch entry, `calls.py` in `read_calls`) (MF-02, MF-03); `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Task 24 only; `src/superclaude/cli/asks/decision_decide.py`, `src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order; `refs/watch.md` of the coordinator protocol by Tasks 23 and 28 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only, and the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py` and `tests/asks/test_decision_decide_docs.py` by Tasks 22 and 25 in that order, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Task 5 may start once Task 2 is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met), B7 (kept with the 40 percent reversal test) and SH-1 to SH-4. Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Every owner answer (G-769, A-1, A-2 and SH-1 to SH-4 of source section 7 included) is built and cited by its addendum file, and SH-3 stands as written; no gated edit remains. A-1 answered: the repository is treated as public, so real cases and the owner's answers (keys) stay out of every checkout and scores are committed.
- Drafts only, never live (owner, 2026-12-23, chat: "no for now, with a timeline to proceed to straight to workers after a trial period"): no task turns live answering on, and none removes, renames or changes the default of the `--live` switch of `asks decide route`. Every Decide result stays a draft that the coordinator shows to the person. The timeline the owner mentions has not been given and no task invents one.
- Model names are read, not written in: pull request 1654 (open, another person) replaces Claude Opus 5.5 and Claude Sonnet 5.5 with 5.6 in `src/superclaude/cli/review/data/review-tiers.default.json`. A task or a freeze reads that file as it is on the day it runs and records its hash; no task hard-codes a model version as an expected value.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 30, the study 3 run). They are the owner's to start (owner, 2026-12-23): a task that names one prepares everything, makes no live model call, ends with one `DECISION NEEDED:` line that names the run and its ready command, and finishes when the run notes record the owner's start. The ready command of LR-5 and LR-7 includes `eval judge` and the owner's start covers it (LR-6 is outside scoring and has nothing to judge); calibration (`eval calibrate`) is a fourth owner-started step when a study needs it (MF-07). No other task makes a live model call. The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore. The launcher (the code that builds a `decide` arm's launch profile) is outside the freeze "for now" (owner, 2026-12-22); each analysis plan says so in one line.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest. The shadow results files (SH-4) hold hashes and option ids only, never question or option text.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it.
Start sha: f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T17/diff-2-1.diff (it is `git diff` of the start snapshot tree f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/917/spec/decide-spec.md b/.dev/issues/917/spec/decide-spec.md
index 92f06ac0a..f3f3b0702 100644
--- a/.dev/issues/917/spec/decide-spec.md
+++ b/.dev/issues/917/spec/decide-spec.md
@@ -36,7 +36,7 @@ revised_2: 2026-12-17, step 0 catch-up against everything merged since 2026-11-2
 | 11 | Sections 11, new 19 | The spec had no invocation path. The code that finds open asks and relays them exists and is the starting point: the sweep (`src/superclaude/cli/sweep/asks.py`) and the ask relay (`src/superclaude/cli/asks/relay.py`, `module.py`), now engine modules. The word `decide` is also used by `superclaude coordinator-standing decide` (issue 1399); no collision, a shared word | Accuracy check rows 29 and 32; analysis finding M6 and L2 |
 | 12 | New sections 17 to 20 | The owner's direction of 2026-12-17 adds a depth option, an invocation path, a decider agent, a standing decision session, a v0 baseline and a 30-case eval. Sections 17 to 20 hold each requirement word for word from the direction file and the contract it must meet; the tracks fill them in | Direction file |
 | 13 | Section 4, "Script check" | **[rev 2026-12-23]** The quotation check was "verbatim"; the owner answered "Loose", so it is now the same words in the same order, any spacing. There is no strict option | `.dev/issues/917/owner-direction-20261217-addendum-2.md` |
-| 14 | Section 7, "The verifier" | **[rev 2026-12-23]** The verifier works from `claims.json` and the snapshots; the collector script does the `gh` and `git show` reads | `source.md` of plan 2, row S3 |
+| 14 | Sections 7 and 11 | **[rev 2026-12-23]** The panel's `verify` seat runs the verifier brief. It works from `claims.json` and the snapshots; the collector script does the `gh` and `git show` reads | `source.md` of plan 2, row S3 |
 
 The shared request, card and result formats that all three tracks build against are written down once, in `.dev/issues/917/spec/contract.md`, and section 11's "Contract" paragraph points to it.
 
@@ -285,7 +285,7 @@ Each advocate call covers at most five open cards. The three stances are three s
 
 <!-- Source: V2 s7 (base); V1 s7 and s4 (quote re-fetch); V4 s7 (digest invalidation); plan conflict 3 -->
 
-**The verifier.** `decide-grader` (sonnet-alias) runs the verifier brief in a fresh context that did not collect, classify, advocate or author, with its own input contract and its own result file, never merged with the semantic-grader use in section 1. **[rev 2026-12-23]** Its inputs are the claim rows of `claims.json` and the source snapshots the collector saved, and nothing else. It receives no conclusion from the orchestrator and not the judge's private reasoning. **[rev 2026-12-23]** The collector script, not the verifier, does the read-only `gh` and `git show` use and saves what it reads as snapshots; the verifier has `Read`, `Grep` and `Glob` only.
+**The verifier.** **[rev 2026-12-23]** The review panel's `verify` seat runs the verifier brief in a fresh context that did not collect, classify, advocate or author, with its own input contract and its own result file, never merged with the semantic-grader use in section 1. **[rev 2026-12-23]** Its inputs are the claim rows of `claims.json` and the source snapshots the collector saved, and nothing else. It receives no conclusion from the orchestrator and not the judge's private reasoning. **[rev 2026-12-23]** The collector script, not the verifier, does the read-only `gh` and `git show` use and saves what it reads as snapshots; the verifier has `Read`, `Grep` and `Glob` only.
 
 **Full claim inventory.**
 1. `superclaude review decide claims` extracts from every card each file path, line number, issue or pull request number, question code, quotation, count (for example "407 of 407"), "owner said" claim and label claim into `claims.json`.
@@ -416,7 +416,7 @@ Controls address propagation, not just wording: correcting a label after the deb
 | `decide-collector.md` | haiku-alias | Read, Grep, read-only Bash | Evidence and legend reading (section 4) |
 | `decide-advocate.md` | sonnet-alias | Read | One stance per launch (section 6) |
 | `decide-judge.md` | sonnet-alias | Read | Judge; also the classifier and sensitivity briefs |
-| `decide-grader.md` | sonnet-alias | Read | Blind-read grade and, in a fresh context with a separate input contract, the verifier brief |
+| `decide-grader.md` | sonnet-alias | Read | Blind-read grade. **[rev 2026-12-23]** The verifier brief runs in the review panel's `verify` seat |
 | `decide-reader.md` | haiku-alias | None | The blind reader (section 1) |
 
 Five agent files plus briefs, not ten: V3's ten-agent list is not adopted.
diff --git a/src/superclaude/cli/review/decide/pipeline/claims.py b/src/superclaude/cli/review/decide/pipeline/claims.py
index 70a30b8d1..73904f186 100644
--- a/src/superclaude/cli/review/decide/pipeline/claims.py
+++ b/src/superclaude/cli/review/decide/pipeline/claims.py
@@ -38,8 +38,6 @@ CLAIMS_FILE = "claims.json"
 CHECKS_FILE = "checks.json"
 REPAIRS = 2  # per card, plus one for each regeneration an owner answer asks for
 STATUSES = ("supported", "contradicted", "unverified")
-# the stages whose context may not verify: it collected, classified, advocated or wrote cards
-PRODUCERS = ("evidence", "classify", "debate", "sensitivity")
 EXIT_REPAIR, EXIT_BLOCKED = 3, 20
 MARK = "UNVERIFIED: "
 
@@ -52,11 +50,13 @@ NO_CLAIM = frozenset(
 NO_STATEMENT = frozenset(
     "title question class confidence_level answer_question name".split()
 )
+# further numbers of the same list: "issues 915 and 916", "lines 91, 93 and 100"
+MORE = r"(?:(?:, (?:and |or )?| and | or )#?\d+(?:-\d+)?\b)*"
 TYPED = {
     "path": r"(?<![\w.-])/?(?:[\w.-]+/)+[\w-]+\.[A-Za-z0-9]+(?::\d+(?:-\d+)?)?"
     r"|\b[\w-]+\.(?:py|md|json|ya?ml|toml|sh|txt|ts|js):\d+(?:-\d+)?",
-    "line": r"\b(?i:lines?) \d+(?:(?:-| to )\d+)?\b",
-    "issue": r"(?:#|\b(?i:issues?|pull requests?|PRs?) #?)\d+\b",
+    "line": r"\b(?i:lines?) \d+(?:(?:-| to )\d+)?\b" + MORE,
+    "issue": r"(?:#|\b(?i:issues?|pull requests?|PRs?) #?)\d+\b" + MORE,
     "code": r"\bQ\d+[a-z]?\b",
     "quotation": r"[\"“][^\"“”]{4,}[\"”]",
     "count": r"\b\d[\d,]*(?: out)? of \d[\d,]*\b|\b\d+(?:\.\d+)?%",
@@ -81,6 +81,15 @@ def _strings(value: Any, where: tuple = ()) -> Iterator[tuple[tuple, str]]:
                 yield from _strings(item, (*where, key))
 
 
+def _each(kind: str, text: str) -> list[str]:
+    """One claim for each number of a listed line or issue reference."""
+    numbers = re.findall(r"\d+(?:-\d+)?", text) if kind in ("line", "issue") else []
+    if len(numbers) < 2:
+        return [text]
+    head = text[: text.index(numbers[0])].rstrip(" #")
+    return [f"{head} {n}".strip() if head else f"#{n}" for n in numbers]
+
+
 def extract_card(card: dict[str, Any]) -> list[dict[str, Any]]:
     """Every reference in the card is a claim, and so is every sentence without one."""
     rows: list[dict[str, Any]] = []
@@ -102,11 +111,17 @@ def extract_card(card: dict[str, Any]) -> list[dict[str, Any]]:
 
     for where, value in _strings(card):
         named = [k for k in where if isinstance(k, str)]
-        for sentence in re.split(r"(?<=[.?!])\s+", value.removeprefix(MARK).strip()):
+        whole = value.removeprefix(MARK).strip()
+        # a quotation may run over several sentences, so it is read from the whole field
+        for match in re.finditer(TYPED["quotation"], whole):
+            add("quotation", match[0], whole, where)
+        for sentence in re.split(r"(?<=[.?!])\s+", whole):
             found = [
-                (kind, match[0])
+                (kind, text)
                 for kind, pattern in TYPED.items()
+                if kind != "quotation"
                 for match in re.finditer(pattern, sentence)
+                for text in _each(kind, match[0])
             ]
             if named[:1] == ["authority_labels"]:
                 found = [("label", sentence)]
@@ -172,7 +187,8 @@ def extract(run_dir: Path) -> dict[str, int]:
 
 
 def verifier_brief(run_dir: Path) -> str:
-    """The role, the claim rows and the snapshot files: no card, pick or earlier reasoning."""
+    """The role, the claim rows and the snapshot files. No card file, option id or private
+    reasoning goes along; the sentences of a card are in the claim rows."""
     keys = ("id", "card", "kind", "text", "sentence")
     claims = [{k: c[k] for k in keys} for c in _load(run_dir, CLAIMS_FILE, "claims")]
     snapshots = [
@@ -196,7 +212,7 @@ def require_fresh_context(run_dir: Path, context: str) -> None:
     try:
         for line in path.read_text(encoding="utf-8").splitlines():
             row = json.loads(line)
-            if row.get("stage") in PRODUCERS and row.get("context"):
+            if row.get("stage") != "verify" and row.get("context"):
                 ran[str(row["context"])] = row["stage"]
     except (OSError, ValueError, AttributeError) as exc:
         raise ClaimsError(f"E-CONTEXT: the run record cannot be read: {exc}") from None
@@ -235,7 +251,8 @@ def _reply_rows(text: str) -> list[dict[str, Any]]:
 def _by_card(
     claims: list[dict[str, Any]], rows: list[dict[str, Any]], pending: set[str]
 ) -> dict[str, list[dict[str, Any]]]:
-    """Every claim of a pending card has exactly one row; other rows are the verifier's own."""
+    """Every claim of a pending card has exactly one row. A row the verifier adds names the
+    claim whose sentence holds it, and takes its card and field from that claim."""
     asked = {c["id"]: c for c in claims if c["card"] in pending}
     ids = [r["id"] for r in rows]
     if len(ids) != len(set(ids)):
@@ -246,22 +263,27 @@ def _by_card(
     out: dict[str, list[dict[str, Any]]] = {card: [] for card in pending}
     for row in rows:
         claim = asked.get(row["id"])
-        if claim is None:
-            own = row["id"].startswith("added-") and row.get("card") in pending
+        added = claim is None
+        if added:
+            of = row.get("of")
+            claim = asked.get(of) if isinstance(of, str) else None
+            own = row["id"].startswith("added-") and claim is not None
             if not (own and isinstance(row.get("text"), str) and row["text"]):
                 raise ClaimsError(f"E-CLAIMS-REPLY: unknown claim {row['id']}")
-            out[row["card"]].append({**row, "added": True})
-        else:
-            out[claim["card"]].append({**row, "where": claim["where"]})
+        kept = {"id": row["id"], "status": row["status"], "added": added}
+        out[claim["card"]].append({**kept, "where": claim["where"]})
     return out
 
 
 def _mark(card: dict[str, Any], where: list[Any]) -> None:
-    """Rewrite the field of an unverified claim as UNVERIFIED, once."""
+    """Rewrite the field of an unverified claim as UNVERIFIED, once. An authority label is
+    one of seven fixed words, so it becomes the label `Unverified`."""
     holder: Any = card
     for key in where[:-1]:
         holder = holder[key]
-    if not holder[where[-1]].startswith(MARK):
+    if where[0] == "authority_labels":
+        holder[where[-1]] = lg.UNVERIFIED
+    elif not holder[where[-1]].startswith(MARK):
         holder[where[-1]] = MARK + holder[where[-1]]
 
 
@@ -304,8 +326,7 @@ def check(run_dir: Path, reply: str, context: str) -> dict[str, Any]:
         else:
             held["state"] = "blocked"
         for row in unsure:
-            if "where" in row:
-                _mark(card, row["where"])
+            _mark(card, row["where"])
         card["claims_total"] = card["claims_checked"] = len(rows)
         _write(path, card)
         held.update(
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md b/src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md
index 13430c4fb..c062bc8b0 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md
@@ -22,7 +22,7 @@ Give one row for every claim id below, exactly once:
 
 `source`, `method`, `revision` and `effect` are never empty.
 
-Also add a row for every other checkable statement you find in a claim's sentence that no row covers: give it a new `id` that starts with `added-`, plus `card` (the card id) and `text` (the statement).
+Also add a row for every other checkable statement you find in a claim's sentence that no row covers: give it a new `id` that starts with `added-`, plus `of` (the id of the claim row whose sentence holds it) and `text` (the statement). An added row needs the same fields as any other row.
 
 Return only this JSON object:
 `{"claims": [{"id", "source", "method", "revision", "status", "effect", "correction"}]}`
diff --git a/tests/review/decide/test_claims.py b/tests/review/decide/test_claims.py
index 14f0661d2..f570e2e9c 100644
--- a/tests/review/decide/test_claims.py
+++ b/tests/review/decide/test_claims.py
@@ -125,7 +125,8 @@ def test_a_contradicted_card_goes_back_twice_and_is_then_blocked(run, capsys):
 def test_an_unverified_claim_is_marked_once_and_added_claims_are_counted(run):
     claims.extract(run)
     rows = json.loads(reply(run, d1_2="unverified"))["claims"]
-    rows.append({**rows[0], "id": "added-1", "card": "d1", "text": "The door is new."})
+    added = {**rows[0], "id": "added-1", "of": "d1-3", "text": "The door is new."}
+    rows.append({**added, "status": "unverified", "correction": "-", "where": ["id"]})
     checks = claims.check(run, json.dumps({"claims": rows}), "agent-2")
     held = checks["d1"]
     assert (held["state"], held["extracted"], held["added"]) == ("passed", 40, 1)
@@ -133,6 +134,8 @@ def test_an_unverified_claim_is_marked_once_and_added_claims_are_counted(run):
     assert written["claims_total"] == written["claims_checked"] == 41
     assert written["constraints"][1] == "UNVERIFIED: " + FACTS[1]
     assert written["constraints"][0] == FACTS[0]
+    assert written["constraints"][2] == "UNVERIFIED: " + FACTS[2]  # the added claim
+    assert written["id"] == "d1"  # a field path in the reply is not obeyed
     assert claims.extract(run) == {}
 
 
@@ -164,6 +167,39 @@ def test_the_verifier_gets_only_claim_rows_and_snapshots(run):
     assert not re.search(r"\b(Bash|Write|Edit|WebFetch|Agent tool|gh|git)\b", brief)
 
 
+def test_an_unverified_authority_label_becomes_the_unverified_label(run):
+    write_card(run, card("d1", authority_labels=["Owner answer", "Inference"]))
+    claims.extract(run)
+    label = next(
+        c for c in read(run, "claims.json")["claims"] if c["text"] == "Owner answer"
+    )
+    claims.check(
+        run, reply(run, **{label["id"].replace("-", "_"): "unverified"}), "agent-2"
+    )
+    assert read(run, "cards/d1.json")["authority_labels"] == ["Unverified", "Inference"]
+
+
+def test_each_number_of_a_list_and_a_long_quotation_are_claims():
+    said = (
+        "Issues 915 and 916 are closed. See lines 91, 93, 99 and 100. "
+        'Also #12 and #13. The owner said "Keep it green. Never paint it red."'
+    )
+    texts = [r["text"] for r in claims.extract_card(card("d1", constraints=[said]))]
+    for one in ("Issues 915", "Issues 916", "lines 91", "lines 100", "#12", "#13"):
+        assert one in texts
+    assert '"Keep it green. Never paint it red."' in texts
+
+
+@pytest.mark.parametrize("stage", ("evidence", "collect", "classify", "debate"))
+def test_a_collecting_classifying_or_advocating_context_is_rejected(run, stage):
+    claims.extract(run)
+    (run / "run-record.jsonl").write_text(
+        json.dumps({"stage": stage, "context": "agent-9"}) + "\n"
+    )
+    with pytest.raises(claims.ClaimsError, match="E-CONTEXT"):
+        claims.check(run, reply(run), "agent-9")
+
+
 @pytest.mark.parametrize("context", ("agent-1", ""))
 def test_a_verifier_in_a_producing_context_is_rejected(run, context):
     claims.extract(run)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:59 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:59 chk=n,y,n,n family=extraction fix=match every number in a list ("issues 915 and 916", "lines 91, 93, 99 and 100") as its own claim, and add a test first=A1 origin=new: the code says every reference in a card is a claim, but "Issues 915 and 916 are closed." yields only "Issues 915" and "lines 91, 93, 99 and 100" yields only "lines 91", so the other numbers never need a verifier answer.
F1.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:259 anchor="`.dev/issues/917/spec/contract.md` binds as amended" chk=n,n,n,y family=unverified-rewrite fix=when an unverified claim sits in `authority_labels` (the card's list of who said each premise), replace that entry with the label `Unverified` instead of adding a prefix first=A1 origin=new: today it becomes "UNVERIFIED: Owner answer", which is not one of the seven labels the contract allows and still reads "Owner answer".
F1.5 sev=blocking trigger=B1 ac=T17.AC3 at=src/superclaude/cli/review/decide/pipeline/claims.py:42 anchor="A verifier brief that runs in a context that collected, classified or advocated is rejected by a test on the run record." chk=y,n,n,n family=fresh-context fix=reject a context that appears on any run-record line whose stage is not `verify`, and test a collecting and a classifying context as well as an advocating one first=A1 origin=new: only the advocate case is tested, and the check trusts a fixed list of stage names that the stage table does not spell out, so a collector recorded as `collect` would be accepted as the verifier.
F1.6 sev=blocking trigger=B2 ac=scope at=.dev/issues/917/spec/decide-spec.md:288 anchor=src/superclaude/agents/decide-grader.md:5 chk=n,y,n,n family=spec-text fix=name the review panel's `verify` seat as the one that runs the verifier brief first=A1 origin=new: the rewritten paragraph still says `decide-grader` (the agent that grades the blind read) runs it and has `Read`, `Grep` and `Glob`, but that agent has only `Read`, and the new stage-table row in this same change names the panel seat.
F1.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:175 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:117 chk=n,y,n,n family=brief-docstring fix=say that the brief holds no card file, option ids or private reasoning, but does hold the card's sentences as claim rows first=A1 origin=new: the description says "no card, pick or earlier reasoning", while the sentences explaining the pick are extracted as claims and sent.
Saved-probe re-check hit locations (may be empty): .dev/issues/917/spec/decide-spec.md:111
.dev/issues/917/spec/decide-spec.md:419
.dev/issues/917/spec/decide-spec.md:437
.dev/issues/917/spec/decide-spec.md:555
src/superclaude/cli/review/decide/pipeline/claims.py:4
src/superclaude/cli/review/decide/pipeline/claims.py:9
src/superclaude/cli/review/decide/pipeline/claims.py:12
src/superclaude/cli/review/decide/pipeline/claims.py:55
src/superclaude/cli/review/decide/pipeline/claims.py:73
src/superclaude/cli/review/decide/pipeline/claims.py:76
src/superclaude/cli/review/decide/pipeline/claims.py:81
src/superclaude/cli/review/decide/pipeline/claims.py:98
src/superclaude/cli/review/decide/pipeline/claims.py:99
src/superclaude/cli/review/decide/pipeline/claims.py:100
src/superclaude/cli/review/decide/pipeline/claims.py:108
src/superclaude/cli/review/decide/pipeline/claims.py:112
src/superclaude/cli/review/decide/pipeline/claims.py:113
src/superclaude/cli/review/decide/pipeline/claims.py:116
src/superclaude/cli/review/decide/pipeline/claims.py:117
src/superclaude/cli/review/decide/pipeline/claims.py:121
src/superclaude/cli/review/decide/pipeline/claims.py:123
src/superclaude/cli/review/decide/pipeline/claims.py:126
src/superclaude/cli/review/decide/pipeline/claims.py:129
src/superclaude/cli/review/decide/pipeline/claims.py:132
src/superclaude/cli/review/decide/pipeline/claims.py:164
src/superclaude/cli/review/decide/pipeline/claims.py:190
src/superclaude/cli/review/decide/pipeline/claims.py:191
src/superclaude/cli/review/decide/pipeline/claims.py:207
src/superclaude/cli/review/decide/pipeline/claims.py:208
src/superclaude/cli/review/decide/pipeline/claims.py:215
src/superclaude/cli/review/decide/pipeline/claims.py:216
src/superclaude/cli/review/decide/pipeline/claims.py:221
src/superclaude/cli/review/decide/pipeline/claims.py:223
src/superclaude/cli/review/decide/pipeline/claims.py:225
src/superclaude/cli/review/decide/pipeline/claims.py:226
src/superclaude/cli/review/decide/pipeline/claims.py:274
src/superclaude/cli/review/decide/pipeline/claims.py:278
src/superclaude/cli/review/decide/pipeline/claims.py:282
src/superclaude/cli/review/decide/pipeline/claims.py:284
src/superclaude/cli/review/decide/pipeline/claims.py:285
src/superclaude/cli/review/decide/pipeline/claims.py:286
src/superclaude/cli/review/decide/pipeline/claims.py:287
src/superclaude/cli/review/decide/pipeline/claims.py:306
src/superclaude/cli/review/decide/pipeline/claims.py:308
src/superclaude/cli/review/decide/pipeline/claims.py:329
src/superclaude/cli/review/decide/pipeline/claims.py:352
src/superclaude/cli/review/decide/pipeline/claims.py:363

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
