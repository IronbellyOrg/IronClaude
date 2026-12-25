8fb4593b5d8cebf92d257bfa7f06fd81b34d0583
Review one task for spec compliance.

Task brief: 
## Task 7: Let the evidence collector write its files

Depends on: Task 6

`src/superclaude/agents/decide-collector.md` has no `Write` tool, so it cannot produce `evidence.json`, `legend-map.json` or snapshots. Add `Write`, limited by the agent's text to those files and the `snapshots/` folder of the run folder. It copies a local source with `cp`, saves a GitHub source by sending the output of a `gh` read command (naming `IronbellyOrg/IronClaude`) into the snapshot file, writes a chat text held in the request word for word, and takes digests with `sha256sum`, because the check compares bytes (`pipeline/evidence.py`, about lines 155 and 185).

Acceptance criteria:
T7.AC1: The tool pins in `tests/review/test_decide_seat_files.py` (about line 27) and `tests/agents/test_agent_frontmatter_policy.py` (about line 259) are updated and pass. The body hash in the second needs the owner's yes: the executor asks the coordinator for it, quotes it beside the new hash, and stops if there is none.
T7.AC2: `tests/review/decide/test_preflight.py` passes with the changed agent file.
T7.AC3: The agent text forbids writing anywhere else and never tells it to retype a source it can copy.

Explicit instructions given with this run (coordinator): never call a GLM model in a test; make no paid call; install nothing; never switch live answering on; the real Decide runs stay with the coordinator.
Coordinator message received for this task on 2026-12-25 (orchestration message msg_427664c6c999), given here as the task's instruction and not checkable from the repository: "OWNER ANSWER for issue 1720, Task 7. The question put to the owner in chat on 2026-12-25 at 02:10 UTC, word for word: "May the Decide evidence collector get the Write tool and the proposed new rules, limited to three places in its run folder?" with the option "Yes: the worker replaces the helper's file with the proposed text and updates the two test locks, quoting your words." The owner's answer, typed in chat on 2026-12-25 at 02:12 UTC, word for word: "yes". [...] You may now do Task 7 exactly as proposed in that file: replace src/superclaude/agents/decide-collector.md with the proposed text, update the two test pins, and quote the question and the owner's word beside the new hash as written above. No other wording change."

Global constraints: 
## Constraints

- Files that may change: `src/superclaude/cli/review/decide/**`, `src/superclaude/cli/asks/decision_*.py`, `src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/skills/sc-decide-protocol/**`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/agents/decide-*.md`, `src/superclaude/commands/decide.md`, `docs/reference/decision-ledger.md`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `src/superclaude/skills/ccsession-tag/README.md`, and the tests of these files.
- The side-by-side trial is no longer wanted (owner, 2026-12-24, through the coordinator). `SHADOW_ENABLED_DEFAULT` stays `False`; no trial code is deleted or changed, and the trial section of `refs/watch.md` stays as it is.
- Live answering is on through issue 1685, which edits `_rule` in `src/superclaude/cli/asks/decision_decide.py`. This work does not touch `_rule`, `_pick` or live answering.
- The proxy's existing `REQUEST`, `RESPONSE`, `TIER` and `STAND-IN` log lines stay byte for byte.
- Nothing is installed on this machine before the study of issue 1402 has ended: no `superclaude install` and no copy into `~/.claude`. `make sync-dev`, which writes only inside the checkout, is allowed.
- The executor makes no paid or live model call and no GitHub write. The coordinator does the real runs, pushes and pull requests.
- No GLM model answers any test run. No large model holds two seats in a test.
- No secret is printed or written to a file.
- Merge order: the Phase 1 change merges on its own. Phase 2 merges only after the id proof: one real run by the coordinator, with a helper that reads a file and starts a second helper that reads a file, where the id the session got, the `agent-<id>.jsonl` name and every `agent=` value in the proxy log agree and every request has a line. The proof means "reported by the gateway", no more. The executor stops after Task 1 and reports, so Phase 1 can merge and the proof can run; Task 2 merges only with the proof note in `./artifacts/`. Phase 4 merges only as a whole, after the real runs, and needs issue 1717 merged, the study of issue 1402 ended and an install.
- Python runs through `uv`. After a change under `src/superclaude/{skills,agents,commands}`, `make sync-dev` and `make verify-sync` pass.
Start sha: 8fb4593b5d8cebf92d257bfa7f06fd81b34d0583
Diff against the start snapshot: 
diff --git a/src/superclaude/agents/decide-collector.md b/src/superclaude/agents/decide-collector.md
index 39f5e5469..0b1f153f3 100644
--- a/src/superclaude/agents/decide-collector.md
+++ b/src/superclaude/agents/decide-collector.md
@@ -1,19 +1,25 @@
 ---
 name: decide-collector
-description: Evidence and legend collector of the Decide pipeline. Reads the cited sources and quotes them word for word; gathers evidence and judges nothing. Constant at every depth.
+description: Evidence and legend collector of the Decide pipeline. Reads the cited sources, saves a copy of each and quotes them word for word; gathers evidence and judges nothing. Constant at every depth.
 category: analysis
-tools: Read, Grep, Bash
+tools: Read, Grep, Bash, Write
 model: haiku
 effort: high
 ---
 
 # Decide collector
 
-You collect evidence for one Decide run. The brief in your prompt names the sources to read and the file to write.
+You collect evidence for one Decide run. The brief in your prompt names the run folder, the sources to read and the file to write.
 
 ## Rules
 
 - Read and quote. You gather what the sources say, word for word, with the file and line (or the comment id) of each quote. You never judge which option is better.
-- Read-only. Bash is for reading only: `git show`, `git log`, `git diff` and `gh` read commands, and `gh` only with `--repo IronbellyOrg/IronClaude`. You change no file except the evidence file the brief names, and you never run a command that writes, pushes or posts.
+- Where you may write. Only three places, all inside the run folder the brief names: `evidence.json`, `legend-map.json` and files in its `snapshots/` folder. You create, change or delete nothing anywhere else: no source, no record, no other run file and nothing outside the run folder. If the brief names another place to write, do not write there and say so in your reply.
+- Save a copy of every source you quote in `snapshots/`, and never retype a source you can copy:
+  - a local file: `cp <source> <run folder>/snapshots/<name>`;
+  - a GitHub source: a `gh` read command that names `IronbellyOrg/IronClaude`, its output sent straight into the snapshot file with `>`; for a comment save its body alone, for example `gh api repos/IronbellyOrg/IronClaude/issues/comments/<id> --jq .body > <run folder>/snapshots/<name>`;
+  - a chat text the request holds: write it with Write, word for word, nothing added and nothing left out.
+- Take every digest with `sha256sum <file>` on the saved copy, and on a record for `legend-map.json`. The check compares bytes: never work a digest out yourself, and never change a snapshot once its digest is taken.
+- Bash is for reading and for those copies only: `git show`, `git log`, `git diff`, `mkdir -p` and `cp` into `snapshots/`, `sha256sum`, and `gh` read commands that name `IronbellyOrg/IronClaude`. You never run a command that pushes, posts, comments or changes GitHub or the repository.
 - Quote a legend line (the line that states the state of a record) verbatim. A state you cannot read stays Unverified.
 - Never claim owner authority. A record row or a login alone is not owner evidence.
diff --git a/tests/agents/test_agent_frontmatter_policy.py b/tests/agents/test_agent_frontmatter_policy.py
index a28558be5..0eb398617 100644
--- a/tests/agents/test_agent_frontmatter_policy.py
+++ b/tests/agents/test_agent_frontmatter_policy.py
@@ -259,7 +259,13 @@ _BODY_SHA256 = {
     # "Go with glm5.4 over Grok, add the agent files"
     # (`.dev/issues/917/owner-direction-20261217-addendum-3.md`, decision 3). The ten seat
     # files share one body, so they share one pin.
-    "decide-collector": "4caf340b4d643ba0829dd75288c76428f9b88bcf4a113dd3d8607f202a0bac4c",
+    # decide-collector was refreshed for issue 1720 (the Write tool and its new rules, so it
+    # can write `evidence.json`, `legend-map.json` and the snapshots). The question put to
+    # the owner in chat on 2026-12-25 at 02:10 UTC: "May the Decide evidence collector get
+    # the Write tool and the proposed new rules, limited to three places in its run
+    # folder?" The owner's answer, typed in chat on 2026-12-25 at 02:12 UTC, relayed by the
+    # coordinator: "yes".
+    "decide-collector": "ca490a7cf69b93ca5d2a11a5b0d7e0ffa6fee6948aa24adde24a19283f4a8451",
     "decide-grader": "47de37a16aaf2eb8320e78a47b327e4e05328e21b1f53b10553577db6ce7eacd",
     "decide-reader": "0c8f5709d37b437c82d4e4bda21766c3a048b703a93185650687026fd70cef61",
     "decide-seat-claude-sonnet-5-6": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
diff --git a/tests/review/test_decide_seat_files.py b/tests/review/test_decide_seat_files.py
index d3df1bdbb..be27cfc0e 100644
--- a/tests/review/test_decide_seat_files.py
+++ b/tests/review/test_decide_seat_files.py
@@ -24,7 +24,8 @@ GOLDEN = (
     ROOT / "src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json"
 )
 CONSTANTS = {
-    "decide-collector": ("haiku", "Read, Grep, Bash"),
+    # Write since issue 1720: it writes the evidence file, the legend map and the snapshots
+    "decide-collector": ("haiku", "Read, Grep, Bash, Write"),
     "decide-reader": ("haiku", "none"),
     "decide-grader": ("claude-gw-tier1b", "Read"),
 }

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
