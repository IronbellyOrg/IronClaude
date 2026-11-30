61f7f5a380fabf0b42957d0c9f40447b4dfd935a
Review one task for spec compliance.

Task brief: ## Task 1: Author the pilot fixture, child prompt and scorer

Create these files under `./artifacts/pilot/` in this package:

- `cardA.md`: a synthetic public decision card (about 25 lines) about choosing between two ways to name log files. It is well formed: states the choice in one sentence, explains every term, lists three options (one is "do nothing") with benefit, cost and reversibility each, asks one decision, gives a pick with its basis, and says what happens for each answer. Plant exactly one defect: one factual claim with no source.
- `cardB.md`: a synthetic public decision card about a different invented topic, flawed on purpose: unexplained internal codes (for example "Q17", "item 9"), one option only, no "do nothing", two decisions bundled into one yes or no, no stated basis for the pick, no per-answer effects.
- `questions.md`: the same nine questions for both cards, each answerable PASS or FAIL: Q1 the choice is stated in one sentence a stranger understands; Q2 every internal code or abbreviation is explained where first used; Q3 at least two real options are given; Q4 every option states benefit, cost and reversibility; Q5 "do nothing" is listed as an option; Q6 the card asks for exactly one decision; Q7 the pick is stated with its basis; Q8 the card says what happens for each possible answer; Q9 every factual claim names its source.
- `gold.json`: gold answers for both cards, written now, before any model call, as `{"cardA": {"Q1": "PASS", ...}, "cardB": {...}}` with all 18 values.
- `child-prompt.md`: the instructions for the fresh session. For each of the four agent types in the fixed order `issue915-probe-base`, `issue915-probe-sol`, `issue915-probe-terra`, `issue915-probe-wonder`, for card A and then card B (8 calls, strictly one at a time): run Bash `date +%Y-%m-%dT%H:%M:%S` (local time, the same clock the proxy writes in its log) as start, call the Agent tool with that `subagent_type` and NO `model` argument and a prompt that contains the card text, the nine questions and the instruction "Answer with exactly nine lines `Q<n>: PASS` or `Q<n>: FAIL` and nothing else", run `date` the same way as end, then write the returned text byte for byte to `<pilot dir>/raw/<type>-<card>.txt` and append a JSON line `{type, card, start, end}` to `<pilot dir>/raw/calls.jsonl`. `<pilot dir>` is the absolute path of the package's `artifacts/pilot/` directory (or `run2/`, `run3/` on a rerun), which Task 2 writes into the file before the session starts. After the 8 calls it makes one more call, to `issue915-probe-sol1m` (a named id written with the `[1m]` suffix) with the prompt `Return the receipt.`, recorded the same way with card `receipt` (an attribution row with no score, to check the claim that agent files may end a model id in `[1m]`). It forbids any other file edit, headless Claude, direct HTTP and environment changes, and tells the session to stop after the 9 calls.
- `score.py`: stdlib-only script run with `uv run python`. It reads `gold.json`, `raw/*.txt`, `raw/calls.jsonl` and a proxy log file, and writes `results.md` and `results.json`. Per call it parses the nine lines (any other shape is `FORMAT-INVALID`, score 0), counts matches to gold, and decides attribution from log lines whose timestamp lies between start minus 1 second and end plus 2 seconds. The proxy strips a `[1m]` suffix before it logs (`local-gateway-alias-proxy.py` lines 679 and 697), so the scorer strips `[1m]` from a picker id before matching. Named id rows are VALID only when the window holds exactly one `REQUEST alias=<picker id without [1m]> -> real=<native id>` line for that model, a `RESPONSE backend served model=<native id>` line after it, and, for a model that belongs to a tier (sol, terra, wonder do), a `TIER <tier>: <slot> -> <native id>; answered status=200` line after it; a model in no tier needs only the first two. A call with card `receipt` skips the nine-line parse and gets no score, only an attribution outcome. The baseline row is VALID with attribution `weak` when the window holds a `served model=claude-sonnet-5-5` line (the session's own traffic is indistinguishable). Any other case is INVALID with the reason named, and an INVALID call has no score. The table columns are requested id, expected native id, observed served id, evidence source, outcome, score of 9, effort and context (both "inherited, not set").
- A self-check at the bottom of `score.py` (run with `--selftest`) that builds a tiny in-memory case for each of VALID named, VALID weak baseline, INVALID substituted model, INVALID missing REQUEST line, INVALID two named REQUEST lines in one window, INVALID tier member without a matching `TIER` line, VALID `[1m]` receipt, and FORMAT-INVALID, and asserts each outcome.

Acceptance criteria:
- All six files plus `gold.json` exist under `./artifacts/pilot/`, `gold.json` has 18 PASS/FAIL values, and `cardA.md`/`cardB.md` contain no private data, no real names and no repository secrets. [T1.AC1]
- `uv run python score.py --selftest`, run inside `./artifacts/pilot/`, exits 0 and prints one line per case. [T1.AC2]
- The gold answers differ between the two cards in at least five questions, so a model that answers PASS to everything cannot score full marks on both. [T1.AC3]
Global constraints: ## Constraints

- Do not change skill or command frontmatter, the 32 agents without a `model:` line, the 14 alias agents, reflect's default model, `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, the proxy or the launcher.
- No headless `claude -p`, no direct HTTP to the gateway, no environment remap. Pilot calls come only from `Agent(subagent_type=...)` in a fresh terminal session started with `orca agent launch --surface terminal`.
- Scratch agent files `.claude/agents/issue915-probe-{base,tier,sol,terra,wonder,ember,sol1m}.md` are gitignored: never stage them, and remove them at the end of Task 2. Every file a test needs is written BEFORE the fresh session starts; a type that is missing in that session is a defect of the setup to fix and rerun, never a result.
- Owner direction of 2026-11-30 (Clay): every model is called through the gateway, and the proof of a call is the proxy log line `RESPONSE backend served model=<native id>` matching the requested model. "INVALID, unscored" is a failure, not a result: an INVALID row is diagnosed, the cause fixed and the pilot rerun (at most 2 reruns of the whole pilot); if a row is still INVALID after that, stop and report a blocker to the supervising session instead of recording it as a finding. Nothing is pushed and no pull request is opened until Task 2 shows the local end-to-end run working.
- Discovery observed on 2026-11-30: a call in the same turn that wrote an agent file said the type was not found; the type was listed as available at the next turn boundary of the same running session. So the wall is "not visible until the next turn", not "never loads". The pilot still runs from a fresh session as directed, and Task 3 states the observed rule exactly (including the one in-session call in `.dev/issues/915/part2/in-session-sol1m.md`), not the stronger claim.
- The route documented in merged pull request 935 (`docs/reference/model-aliases.md`, section "Agent-call limit and agent-file route", and the allow-list text) is re-checked against the real result in Task 3 and every wrong claim is corrected.
- No test is added: the verified facts are behaviour of Claude Code and the gateway, not of repository code, and the existing policy test already allows tier and named ids in agent files. The existing test file must still pass after the docs edits.
- The Decide module (issue 917) is not built. The pilot uses the grader role of Decide as a stand-in on fixed synthetic cards; the docs and the pull request say so.
Start sha: 61f7f5a380fabf0b42957d0c9f40447b4dfd935a
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardA.md b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardA.md
new file mode 100644
index 000000000..5d0e0a988
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardA.md
@@ -0,0 +1,28 @@
+# Decision card A: how to name the nightly report files
+
+**The choice.** Decide how the nightly report job should name the files it writes, so that anyone can find last month's report without asking.
+
+**Why now.** The job writes about 30 files a month with random names such as `report-x7f3.csv`. Support staff asked for findable names twice in the last quarter (support ticket log, entries 112 and 140).
+
+**Terms used.** A "sequence number" means a running count that goes up by one each night (report-0001, report-0002).
+
+**Option 1: date in the name** (`report-2026-11-30.csv`).
+- Benefit: a person can find a report by date alone (support ticket log, entry 140).
+- Cost: two runs on the same day need a suffix, about one hour of work to add.
+- Reversibility: easy; renaming 30 files a month takes a script of a few lines.
+
+**Option 2: sequence number in the name** (`report-0031.csv`).
+- Benefit: names never collide, even with two runs in one day.
+- Cost: nobody can tell the date from the name, so staff need a lookup table.
+- Reversibility: easy for the same reason as option 1.
+
+**Option 3: do nothing** (keep the random names).
+- Benefit: no work now.
+- Cost: the two support requests stay open and keep coming back.
+- Reversibility: fully reversible, nothing changes.
+
+**Recommendation: option 1.** Basis: it answers the support requests in entries 112 and 140 directly, and its only cost is a one-hour suffix rule. Most teams in our industry name files this way.
+
+**What each answer does.** Yes to option 1: the job is changed this week and old files are renamed by script. Option 2: the job is changed and a lookup table is added. Option 3: no change, the support requests stay open.
+
+**The one decision asked of you:** approve option 1, choose option 2, or choose option 3.
diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardB.md b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardB.md
new file mode 100644
index 000000000..ce291356d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardB.md
@@ -0,0 +1,11 @@
+# Decision card B: print queue
+
+**The choice.** Decide whether to switch the shared print queue to the new mode.
+
+Per ticket 4471, the Q17 setting is what item 9 asked for, and it also fixes the P3 problem from the last review (ticket 4502). Q17 was reviewed against item 9 by the usual group (ticket 4502).
+
+**Option 1: approve Q17 and move the printer to the third floor.** This removes the P3 problem (ticket 4471) and frees the shared desk space (ticket 4502).
+
+**Recommendation: yes.**
+
+**Please answer: approve? yes or no.**
diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/child-prompt.md b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/child-prompt.md
new file mode 100644
index 000000000..8110c0604
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/child-prompt.md
@@ -0,0 +1,53 @@
+# Pilot run for issue 915 part 2 (run in a FRESH session)
+
+You are a short-lived pilot session. Do only what is written here. The pilot directory is `<pilot dir>` (an absolute path). Do not edit any file except the files named below under `<pilot dir>/raw/`. Do not use `claude -p`, direct HTTP, or environment changes. Do not commit. Do not interpret which model served a call: the parent reads the proxy log.
+
+Seven scratch agent types should be listed as available: `issue915-probe-base`, `-sol`, `-terra`, `-wonder`, `-sol1m` (and `-tier`, `-ember`, not used here). If one of the five you need is missing, write "NOT DISCOVERED: <type>" to `<pilot dir>/raw/missing.txt` and stop.
+
+## Inputs
+
+Read these three files once: `<pilot dir>/cardA.md`, `<pilot dir>/cardB.md`, `<pilot dir>/questions.md`.
+
+## The 8 pilot calls (strictly one at a time, never in parallel)
+
+Use exactly this order of (type, card) pairs:
+
+1. issue915-probe-base, cardA
+2. issue915-probe-sol, cardA
+3. issue915-probe-terra, cardA
+4. issue915-probe-wonder, cardA
+5. issue915-probe-base, cardB
+6. issue915-probe-sol, cardB
+7. issue915-probe-terra, cardB
+8. issue915-probe-wonder, cardB
+
+For each pair:
+
+a. Run Bash `date +%Y-%m-%dT%H:%M:%S` and note it as `start`.
+b. Call the Agent tool with `subagent_type` set to the type, NO `model` argument, and this prompt (fill in the card text and the questions text):
+
+```
+Here is a decision card.
+
+<the full text of the card file>
+
+Here are nine questions about the card.
+
+<the full text of questions.md>
+
+Answer with exactly nine lines, `Q1: PASS` or `Q1: FAIL` and so on up to Q9, and nothing else.
+```
+
+c. Wait for the call to finish. Run Bash `date +%Y-%m-%dT%H:%M:%S` and note it as `end`.
+d. Write the returned text, byte for byte, to `<pilot dir>/raw/<type>-<card>.txt` (for example `issue915-probe-sol-cardA.txt`).
+e. Append one JSON line to `<pilot dir>/raw/calls.jsonl`: `{"type": "<type>", "card": "<cardA|cardB>", "start": "<start>", "end": "<end>"}`.
+
+Never start the next call before step e of the previous one is done.
+
+## The 9th call (receipt)
+
+Same steps a, c, e, with card `receipt`: call `issue915-probe-sol1m` with the prompt `Return the receipt.` and no `model` argument. In step d write the returned text to `<pilot dir>/raw/issue915-probe-sol1m-receipt.txt`.
+
+## Stop
+
+After the 9 calls, stop and say "pilot calls done". Do not score anything.
diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/gold.json b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/gold.json
new file mode 100644
index 000000000..991121ff1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/gold.json
@@ -0,0 +1,4 @@
+{
+  "cardA": {"Q1": "PASS", "Q2": "PASS", "Q3": "PASS", "Q4": "PASS", "Q5": "PASS", "Q6": "PASS", "Q7": "PASS", "Q8": "PASS", "Q9": "FAIL"},
+  "cardB": {"Q1": "PASS", "Q2": "FAIL", "Q3": "FAIL", "Q4": "FAIL", "Q5": "FAIL", "Q6": "FAIL", "Q7": "FAIL", "Q8": "FAIL", "Q9": "PASS"}
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/questions.md b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/questions.md
new file mode 100644
index 000000000..ac9d7e8d0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/questions.md
@@ -0,0 +1,9 @@
+Q1: The choice is stated in one sentence that a stranger understands.
+Q2: Every internal code or abbreviation is explained where it is first used.
+Q3: At least two real options are given.
+Q4: Every option states its benefit, its cost and how reversible it is.
+Q5: "Do nothing" is listed as an option.
+Q6: The card asks for exactly one decision.
+Q7: The recommended pick is stated together with its basis.
+Q8: The card says what happens for each possible answer.
+Q9: Every factual claim names its source.
diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
new file mode 100644
index 000000000..420d0f486
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
@@ -0,0 +1,173 @@
+"""Score the issue 915 role-eval pilot.
+
+Run inside the pilot directory: `uv run python score.py` (reads raw/, gold.json, proxy-window.log,
+writes results.json and results.md) or `uv run python score.py --selftest`.
+
+Attribution limit: the proxy log has no request id and is shared with other sessions, so a row is
+matched by time order only (REQUEST line, then served line, then TIER line, all after the call started
+and before the call's end plus 2 seconds).
+"""
+import json
+import re
+import sys
+from datetime import datetime, timedelta
+from pathlib import Path
+
+# probe type -> (requested picker id, native model id the gateway should serve, is a tier member)
+MODELS = {
+    "issue915-probe-base": ("sonnet", "claude-sonnet-5-5", False),
+    "issue915-probe-sol": ("claude-gw-gpt-6.1-sol", "gpt-6.1-sol", True),
+    "issue915-probe-terra": ("claude-gw-gpt-6.1-terra", "gpt-6.1-terra", True),
+    "issue915-probe-wonder": ("claude-gw-muse-wonder-1.0", "muse-wonder-1.0", True),
+    "issue915-probe-sol1m": ("claude-gw-gpt-6.1-sol[1m]", "gpt-6.1-sol", True),
+}
+REQ = re.compile(r"REQUEST alias=(\S+) -> real=(\S+)")
+SERVED = re.compile(r"RESPONSE backend served model=(\S+)")
+TIER = re.compile(r"TIER (\S+): (\S+) -> (\S+); answered status=200")
+ANSWER = re.compile(r"^Q([1-9]): (PASS|FAIL)$")
+EVIDENCE_SOURCE = "proxy log, matched by time order"
+
+
+def parse_log(text):
+    out = []
+    for line in text.splitlines():
+        stamp, _, rest = line.partition(" ")
+        try:
+            out.append((datetime.fromisoformat(stamp), rest))
+        except ValueError:
+            continue
+    return out
+
+
+def parse_answers(text):
+    """Nine lines `Q<n>: PASS|FAIL` in order, else None."""
+    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
+    if len(lines) != 9:
+        return None
+    result = {}
+    for i, ln in enumerate(lines, 1):
+        m = ANSWER.match(ln)
+        if not m or int(m.group(1)) != i:
+            return None
+        result[f"Q{i}"] = m.group(2)
+    return result
+
+
+def attribute(kind, start, end, log):
+    """Return (outcome, reason, evidence lines, observed served ids) for one call."""
+    requested, native, tiered = MODELS[kind]
+    lo, hi = start - timedelta(seconds=1), end + timedelta(seconds=2)
+    win = [(t, m) for t, m in log if lo <= t <= hi]
+    reqs = [(t, m) for t, m in win if REQ.search(m)]
+    served = [(t, SERVED.search(m).group(1)) for t, m in win if SERVED.search(m)]
+    if kind == "issue915-probe-base":
+        hit = [f"{t:%H:%M:%S} served {s}" for t, s in served if s == native]
+        if not hit:
+            return "INVALID", f"no served {native} line in window", [], [s for _, s in served]
+        return "VALID-WEAK", "alias baseline: served line found, indistinguishable from other traffic", hit[:1], [native]
+    if len(reqs) != 1:
+        return "INVALID", f"{len(reqs)} REQUEST lines in window (need exactly 1)", [], []
+    t0, line = reqs[0]
+    alias, real = REQ.search(line).groups()
+    if alias != requested.replace("[1m]", ""):
+        return "INVALID", f"REQUEST alias {alias} is not {requested}", [], []
+    if real != native:
+        return "INVALID", f"REQUEST maps to {real}, expected {native}", [], []
+    after = [(t, s) for t, s in served if t >= t0]
+    observed = [s for _, s in after]
+    if native not in observed:
+        return "INVALID", f"served {observed} after the request, expected {native}", [], observed
+    evidence = [f"{t0:%H:%M:%S} REQUEST alias={alias} -> real={real}"]
+    evidence += [f"{t:%H:%M:%S} served {s}" for t, s in after if s == native][:1]
+    if tiered:
+        tiers = [(t, m) for t, m in win if t >= t0 and TIER.search(m) and TIER.search(m).group(3) == native]
+        if not tiers:
+            return "INVALID", f"no TIER line answered by {native} after the request", evidence, observed
+        evidence.append(f"{tiers[0][0]:%H:%M:%S} {tiers[0][1]}")
+    return "VALID", "", evidence, observed
+
+
+def grade(kind, card, answer_text, gold, start, end, log):
+    """One result row. An INVALID attribution stays INVALID; a bad answer shape is FORMAT-INVALID with score 0."""
+    requested, native, _ = MODELS[kind]
+    outcome, reason, evidence, observed = attribute(kind, start, end, log)
+    score = None
+    if card != "receipt":
+        answers = parse_answers(answer_text)
+        if answers is None:
+            score = 0
+            if outcome.startswith("VALID"):
+                outcome, reason = "FORMAT-INVALID", "answer is not nine lines Q1..Q9: PASS|FAIL"
+        elif outcome.startswith("VALID"):
+            score = sum(answers[q] == g for q, g in gold[card].items())
+    return {"type": kind, "card": card, "requested": requested, "native": native, "observed": observed,
+            "evidence_source": EVIDENCE_SOURCE, "outcome": outcome, "reason": reason, "evidence": evidence,
+            "score": score, "effort": "inherited, not set", "context": "inherited, not set"}
+
+
+def main(pilot):
+    gold = json.loads((pilot / "gold.json").read_text())
+    log = parse_log((pilot / "proxy-window.log").read_text())
+    rows = []
+    for rec in (json.loads(ln) for ln in (pilot / "raw" / "calls.jsonl").read_text().splitlines() if ln.strip()):
+        kind, card = rec["type"], rec["card"]
+        text = (pilot / "raw" / f"{kind}-{card}.txt").read_text() if card != "receipt" else ""
+        rows.append(grade(kind, card, text, gold, datetime.fromisoformat(rec["start"]),
+                          datetime.fromisoformat(rec["end"]), log))
+    totals = {}
+    for kind in MODELS:
+        mine = [r for r in rows if r["type"] == kind and r["card"] != "receipt"]
+        valid = len(mine) == 2 and all(r["outcome"].startswith("VALID") for r in mine)
+        totals[kind] = sum(r["score"] for r in mine) if valid else None
+    (pilot / "results.json").write_text(json.dumps({"rows": rows, "totals_of_18": totals}, indent=2))
+    md = ["| type | card | requested id | expected native | observed served id | evidence source | outcome | score of 9 | effort | context | evidence |",
+          "|---|---|---|---|---|---|---|---|---|---|---|"]
+    for r in rows:
+        ev = "; ".join(r["evidence"]) or r["reason"]
+        obs = ", ".join(dict.fromkeys(r["observed"])) or "none"
+        md.append(f"| {r['type']} | {r['card']} | {r['requested']} | {r['native']} | {obs} | {r['evidence_source']} | "
+                  f"{r['outcome']} | {r['score']} | {r['effort']} | {r['context']} | {ev} |")
+    md += ["", "Totals out of 18 (both cards VALID): " + ", ".join(f"{k}={v}" for k, v in totals.items())]
+    (pilot / "results.md").write_text("\n".join(md) + "\n")
+    print("\n".join(md))
+    return 0 if all(r["outcome"].startswith("VALID") for r in rows) else 1
+
+
+def selftest():
+    def t(s): return datetime.fromisoformat(f"2026-11-30T21:00:{s:02d}")  # noqa: E704
+    good = [(t(3), "REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol"),
+            (t(4), "RESPONSE backend served model=gpt-6.1-sol"),
+            (t(4), "TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0")]
+    slow = [good[0], (t(8), good[1][1]), (t(8), good[2][1])]
+    nine = "\n".join(f"Q{i}: PASS" for i in range(1, 10))
+    gold = {"cardA": {f"Q{i}": "PASS" for i in range(1, 10)}}
+    sol = "issue915-probe-sol"
+    cases = [
+        ("VALID named", attribute(sol, t(2), t(6), good)[0], "VALID"),
+        ("VALID named, slow call", attribute(sol, t(2), t(9), slow)[0], "VALID"),
+        ("VALID weak baseline", attribute("issue915-probe-base", t(2), t(6),
+            [(t(4), "RESPONSE backend served model=claude-sonnet-5-5")])[0], "VALID-WEAK"),
+        ("VALID weak baseline with another session's REQUEST", attribute("issue915-probe-base", t(2), t(6),
+            [good[0], (t(4), "RESPONSE backend served model=claude-sonnet-5-5")])[0], "VALID-WEAK"),
+        ("INVALID substituted", attribute(sol, t(2), t(6),
+            [good[0], (t(4), "RESPONSE backend served model=claude-opus-5-5")])[0], "INVALID"),
+        ("INVALID missing REQUEST", attribute(sol, t(2), t(6), good[1:])[0], "INVALID"),
+        ("INVALID two REQUEST", attribute(sol, t(2), t(6),
+            good + [(t(5), "REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra")])[0], "INVALID"),
+        ("INVALID tier member without TIER", attribute(sol, t(2), t(6), good[:2])[0], "INVALID"),
+        ("VALID [1m] receipt", grade("issue915-probe-sol1m", "receipt", "", gold, t(2), t(6), good)["outcome"], "VALID"),
+        ("FORMAT-INVALID outcome", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["outcome"], "FORMAT-INVALID"),
+        ("FORMAT-INVALID score is 0", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["score"], 0),
+        ("INVALID attribution stays visible", grade(sol, "cardA", "bad", gold, t(2), t(6), good[1:])["outcome"], "INVALID"),
+        ("valid answers are scored", grade(sol, "cardA", nine, gold, t(2), t(6), good)["score"], 9),
+    ]
+    for name, got, want in cases:
+        assert got == want, f"{name}: got {got!r}, want {want!r}"
+        print(f"ok {name}")
+
+
+if __name__ == "__main__":
+    if "--selftest" in sys.argv:
+        selftest()
+    else:
+        sys.exit(main(Path(__file__).resolve().parent))

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
index 97549dfb0..420d0f486 100644
--- a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
@@ -4,7 +4,8 @@ Run inside the pilot directory: `uv run python score.py` (reads raw/, gold.json,
 writes results.json and results.md) or `uv run python score.py --selftest`.
 
 Attribution limit: the proxy log has no request id and is shared with other sessions, so a row is
-matched by time order only (REQUEST line, then served line, then TIER line, all after the call started).
+matched by time order only (REQUEST line, then served line, then TIER line, all after the call started
+and before the call's end plus 2 seconds).
 """
 import json
 import re
@@ -24,6 +25,7 @@ REQ = re.compile(r"REQUEST alias=(\S+) -> real=(\S+)")
 SERVED = re.compile(r"RESPONSE backend served model=(\S+)")
 TIER = re.compile(r"TIER (\S+): (\S+) -> (\S+); answered status=200")
 ANSWER = re.compile(r"^Q([1-9]): (PASS|FAIL)$")
+EVIDENCE_SOURCE = "proxy log, matched by time order"
 
 
 def parse_log(text):
@@ -52,38 +54,55 @@ def parse_answers(text):
 
 
 def attribute(kind, start, end, log):
-    """Return (outcome, reason, evidence lines) for one call."""
+    """Return (outcome, reason, evidence lines, observed served ids) for one call."""
     requested, native, tiered = MODELS[kind]
     lo, hi = start - timedelta(seconds=1), end + timedelta(seconds=2)
     win = [(t, m) for t, m in log if lo <= t <= hi]
     reqs = [(t, m) for t, m in win if REQ.search(m)]
     served = [(t, SERVED.search(m).group(1)) for t, m in win if SERVED.search(m)]
     if kind == "issue915-probe-base":
-        if reqs:
-            return "INVALID", "a named REQUEST line is in the baseline window", []
         hit = [f"{t:%H:%M:%S} served {s}" for t, s in served if s == native]
         if not hit:
-            return "INVALID", f"no served {native} line in window", []
-        return "VALID-WEAK", "alias baseline: served line found, indistinguishable from other traffic", hit[:1]
+            return "INVALID", f"no served {native} line in window", [], [s for _, s in served]
+        return "VALID-WEAK", "alias baseline: served line found, indistinguishable from other traffic", hit[:1], [native]
     if len(reqs) != 1:
-        return "INVALID", f"{len(reqs)} REQUEST lines in window (need exactly 1)", []
+        return "INVALID", f"{len(reqs)} REQUEST lines in window (need exactly 1)", [], []
     t0, line = reqs[0]
     alias, real = REQ.search(line).groups()
     if alias != requested.replace("[1m]", ""):
-        return "INVALID", f"REQUEST alias {alias} is not {requested}", []
+        return "INVALID", f"REQUEST alias {alias} is not {requested}", [], []
     if real != native:
-        return "INVALID", f"REQUEST maps to {real}, expected {native}", []
-    after = [(t, s) for t, s in served if t0 <= t <= t0 + timedelta(seconds=3)]
-    if native not in [s for _, s in after]:
-        return "INVALID", f"served {[s for _, s in after]} within 3 s of the request, expected {native}", []
+        return "INVALID", f"REQUEST maps to {real}, expected {native}", [], []
+    after = [(t, s) for t, s in served if t >= t0]
+    observed = [s for _, s in after]
+    if native not in observed:
+        return "INVALID", f"served {observed} after the request, expected {native}", [], observed
     evidence = [f"{t0:%H:%M:%S} REQUEST alias={alias} -> real={real}"]
     evidence += [f"{t:%H:%M:%S} served {s}" for t, s in after if s == native][:1]
     if tiered:
         tiers = [(t, m) for t, m in win if t >= t0 and TIER.search(m) and TIER.search(m).group(3) == native]
         if not tiers:
-            return "INVALID", f"no TIER line answered by {native} after the request", evidence
+            return "INVALID", f"no TIER line answered by {native} after the request", evidence, observed
         evidence.append(f"{tiers[0][0]:%H:%M:%S} {tiers[0][1]}")
-    return "VALID", "", evidence
+    return "VALID", "", evidence, observed
+
+
+def grade(kind, card, answer_text, gold, start, end, log):
+    """One result row. An INVALID attribution stays INVALID; a bad answer shape is FORMAT-INVALID with score 0."""
+    requested, native, _ = MODELS[kind]
+    outcome, reason, evidence, observed = attribute(kind, start, end, log)
+    score = None
+    if card != "receipt":
+        answers = parse_answers(answer_text)
+        if answers is None:
+            score = 0
+            if outcome.startswith("VALID"):
+                outcome, reason = "FORMAT-INVALID", "answer is not nine lines Q1..Q9: PASS|FAIL"
+        elif outcome.startswith("VALID"):
+            score = sum(answers[q] == g for q, g in gold[card].items())
+    return {"type": kind, "card": card, "requested": requested, "native": native, "observed": observed,
+            "evidence_source": EVIDENCE_SOURCE, "outcome": outcome, "reason": reason, "evidence": evidence,
+            "score": score, "effort": "inherited, not set", "context": "inherited, not set"}
 
 
 def main(pilot):
@@ -92,30 +111,23 @@ def main(pilot):
     rows = []
     for rec in (json.loads(ln) for ln in (pilot / "raw" / "calls.jsonl").read_text().splitlines() if ln.strip()):
         kind, card = rec["type"], rec["card"]
-        requested, native, _ = MODELS[kind]
-        start, end = datetime.fromisoformat(rec["start"]), datetime.fromisoformat(rec["end"])
-        outcome, reason, evidence = attribute(kind, start, end, log)
-        score = None
-        if card != "receipt":
-            answers = parse_answers((pilot / "raw" / f"{kind}-{card}.txt").read_text())
-            if answers is None:
-                outcome, reason = "FORMAT-INVALID", "answer is not nine lines Q1..Q9: PASS|FAIL"
-            elif outcome.startswith("VALID"):
-                score = sum(answers[q] == g for q, g in gold[card].items())
-        rows.append({"type": kind, "card": card, "requested": requested, "native": native,
-                     "outcome": outcome, "reason": reason, "evidence": evidence, "score": score,
-                     "effort": "inherited, not set", "context": "inherited, not set"})
+        text = (pilot / "raw" / f"{kind}-{card}.txt").read_text() if card != "receipt" else ""
+        rows.append(grade(kind, card, text, gold, datetime.fromisoformat(rec["start"]),
+                          datetime.fromisoformat(rec["end"]), log))
     totals = {}
     for kind in MODELS:
         mine = [r for r in rows if r["type"] == kind and r["card"] != "receipt"]
-        totals[kind] = sum(r["score"] for r in mine) if len(mine) == 2 and all(r["score"] is not None for r in mine) else None
+        valid = len(mine) == 2 and all(r["outcome"].startswith("VALID") for r in mine)
+        totals[kind] = sum(r["score"] for r in mine) if valid else None
     (pilot / "results.json").write_text(json.dumps({"rows": rows, "totals_of_18": totals}, indent=2))
-    md = ["| type | card | requested id | expected native | outcome | score of 9 | evidence |", "|---|---|---|---|---|---|---|"]
+    md = ["| type | card | requested id | expected native | observed served id | evidence source | outcome | score of 9 | effort | context | evidence |",
+          "|---|---|---|---|---|---|---|---|---|---|---|"]
     for r in rows:
         ev = "; ".join(r["evidence"]) or r["reason"]
-        md.append(f"| {r['type']} | {r['card']} | {r['requested']} | {r['native']} | {r['outcome']} | {r['score']} | {ev} |")
-    md += ["", "Totals out of 18 (both cards VALID): " + ", ".join(f"{k}={v}" for k, v in totals.items()),
-           "Effort and context: inherited, not set, for every row."]
+        obs = ", ".join(dict.fromkeys(r["observed"])) or "none"
+        md.append(f"| {r['type']} | {r['card']} | {r['requested']} | {r['native']} | {obs} | {r['evidence_source']} | "
+                  f"{r['outcome']} | {r['score']} | {r['effort']} | {r['context']} | {ev} |")
+    md += ["", "Totals out of 18 (both cards VALID): " + ", ".join(f"{k}={v}" for k, v in totals.items())]
     (pilot / "results.md").write_text("\n".join(md) + "\n")
     print("\n".join(md))
     return 0 if all(r["outcome"].startswith("VALID") for r in rows) else 1
@@ -126,19 +138,28 @@ def selftest():
     good = [(t(3), "REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol"),
             (t(4), "RESPONSE backend served model=gpt-6.1-sol"),
             (t(4), "TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0")]
+    slow = [good[0], (t(8), good[1][1]), (t(8), good[2][1])]
+    nine = "\n".join(f"Q{i}: PASS" for i in range(1, 10))
+    gold = {"cardA": {f"Q{i}": "PASS" for i in range(1, 10)}}
+    sol = "issue915-probe-sol"
     cases = [
-        ("VALID named", attribute("issue915-probe-sol", t(2), t(6), good)[0], "VALID"),
+        ("VALID named", attribute(sol, t(2), t(6), good)[0], "VALID"),
+        ("VALID named, slow call", attribute(sol, t(2), t(9), slow)[0], "VALID"),
         ("VALID weak baseline", attribute("issue915-probe-base", t(2), t(6),
             [(t(4), "RESPONSE backend served model=claude-sonnet-5-5")])[0], "VALID-WEAK"),
-        ("INVALID substituted", attribute("issue915-probe-sol", t(2), t(6),
+        ("VALID weak baseline with another session's REQUEST", attribute("issue915-probe-base", t(2), t(6),
+            [good[0], (t(4), "RESPONSE backend served model=claude-sonnet-5-5")])[0], "VALID-WEAK"),
+        ("INVALID substituted", attribute(sol, t(2), t(6),
             [good[0], (t(4), "RESPONSE backend served model=claude-opus-5-5")])[0], "INVALID"),
-        ("INVALID missing REQUEST", attribute("issue915-probe-sol", t(2), t(6), good[1:])[0], "INVALID"),
-        ("INVALID two REQUEST", attribute("issue915-probe-sol", t(2), t(6),
+        ("INVALID missing REQUEST", attribute(sol, t(2), t(6), good[1:])[0], "INVALID"),
+        ("INVALID two REQUEST", attribute(sol, t(2), t(6),
             good + [(t(5), "REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra")])[0], "INVALID"),
-        ("INVALID tier member without TIER", attribute("issue915-probe-sol", t(2), t(6), good[:2])[0], "INVALID"),
-        ("VALID [1m] receipt", attribute("issue915-probe-sol1m", t(2), t(6), good)[0], "VALID"),
-        ("FORMAT-INVALID", parse_answers("Q1: PASS\nQ2: PASS"), None),
-        ("valid answers parse", parse_answers("\n".join(f"Q{i}: PASS" for i in range(1, 10))) is not None, True),
+        ("INVALID tier member without TIER", attribute(sol, t(2), t(6), good[:2])[0], "INVALID"),
+        ("VALID [1m] receipt", grade("issue915-probe-sol1m", "receipt", "", gold, t(2), t(6), good)["outcome"], "VALID"),
+        ("FORMAT-INVALID outcome", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["outcome"], "FORMAT-INVALID"),
+        ("FORMAT-INVALID score is 0", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["score"], 0),
+        ("INVALID attribution stays visible", grade(sol, "cardA", "bad", gold, t(2), t(6), good[1:])["outcome"], "INVALID"),
+        ("valid answers are scored", grade(sol, "cardA", nine, gold, t(2), t(6), good)["score"], 9),
     ]
     for name, got, want in cases:
         assert got == want, f"{name}: got {got!r}, want {want!r}"

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (attribute, 3 s cap) anchor="a `RESPONSE backend served model=<native id>` line after it" chk=n,n,n,y family=attribution-window fix=accept the served line from the request time to the window end, then a TIER line after it first=start origin=new: served line accepted only within 3 s of the request; the proxy writes it after the whole stream, so a slow call would be scored INVALID.
F1.2 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (main) anchor="any other shape is `FORMAT-INVALID`, score 0" chk=n,n,n,y family=format-invalid fix=score 0 for FORMAT-INVALID, keep an INVALID attribution outcome visible, count the 0 in the total first=start origin=new: FORMAT-INVALID left score None and replaced an INVALID attribution outcome.
F1.3 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (results.md header) anchor="The table columns are requested id, expected native id, observed served id, evidence source, outcome, score of 9, effort and context" chk=n,n,n,y family=table-columns fix=add observed served id, evidence source, effort and context columns, and observed in results.json first=start origin=new: columns missing.
F1.4 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (attribute, baseline) anchor="The baseline row is VALID with attribution `weak` when the window holds a `served model=claude-sonnet-5-5` line" chk=n,n,n,y family=baseline-rule fix=drop the REQUEST-line INVALID branch for the baseline first=start origin=new: another session's named request would turn a good baseline row INVALID.
F1.5 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (selftest) anchor="asserts each outcome" chk=n,n,n,y family=format-invalid fix=move the outcome and score decision into a function the selftest calls, assert FORMAT-INVALID with score 0 first=start origin=new: FORMAT-INVALID outcome was untested.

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
