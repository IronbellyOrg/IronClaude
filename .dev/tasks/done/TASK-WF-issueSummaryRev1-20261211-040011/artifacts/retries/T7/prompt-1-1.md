7b2e7b291f499c678369a423409b8763cdf87a7d
Review one task for spec compliance.

Task brief: ## Task 7: Remove `--entry-key` from the command file

Depends on: Task 6

Covers: REQ-1088001, REQ-1088003

Edit `src/superclaude/commands/closeout.md`. Front matter: remove "the work report entry and" from the `description` and change `argument-hint` to `"<PR> [--issue <N>] [--dispatch <id>]"`. Opening paragraph: "settles two items". Replace the entry-and-task bullet with a single bullet for the worker's Orca task (set to completed, settled or escalated when Orca or its Run is missing). Usage line: drop `[--entry-key <key>]`. Delete the `--entry-key <key>` row of the options table. In the STOP rules paragraph delete the clause about an `--entry-key` that holds characters other than letters, digits, `_`, `.` and `-` (an unknown flag, which now includes `--entry-key`, already prints the usage block and stops with no write). Change the last example to `/sc:closeout 661 --dispatch <id>`. In `**Will:**` replace the entry-and-task bullet with "Settle the task by read-then-write, or escalate with the reason." (it must equal the `Will Do` bullet written in Task 5). Update the outputs paragraph that lists "the status of the issue, the entry and the task". Copy to `plugins/superclaude/commands/closeout.md`.

Acceptance criteria:
- The options table lists `<PR>`, `--issue` and `--dispatch` only, and a search of the file for `entry` and `--entry-key` finds nothing.
- The file stays at most 100 lines and keeps the usage-block STOP rule for "an unknown flag", so `/sc:closeout 661 --entry-key k` prints the usage block and writes nothing.
- The `**Will:**` and `**Will Not:**` bullets equal the `Will Do` and `Will Not Do` bullets of `SKILL.md`.
- `cmp` of `src/superclaude/commands/closeout.md` and `plugins/superclaude/commands/closeout.md` prints nothing.

AC ids (source order):
T7.AC1: The options table lists `<PR>`, `--issue` and `--dispatch` only, and a search of the file for `entry` and `--entry-key` finds nothing.
T7.AC2: The file stays at most 100 lines and keeps the usage-block STOP rule for "an unknown flag", so `/sc:closeout 661 --entry-key k` prints the usage block and writes nothing.
T7.AC3: The `**Will:**` and `**Will Not:**` bullets equal the `Will Do` and `Will Not Do` bullets of `SKILL.md`.
T7.AC4: `cmp` of `src/superclaude/commands/closeout.md` and `plugins/superclaude/commands/closeout.md` prints nothing.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 7b2e7b291f499c678369a423409b8763cdf87a7d
Diff against the start snapshot: diff --git a/plugins/superclaude/commands/closeout.md b/plugins/superclaude/commands/closeout.md
index 6d4ce4496..82bded4d0 100644
--- a/plugins/superclaude/commands/closeout.md
+++ b/plugins/superclaude/commands/closeout.md
@@ -1,20 +1,20 @@
 ---
 name: closeout
 version: "1.0.0"
-description: "Settle a merged pull request on the origin repo: check that it really merged, decide whether its issue is done and close it or leave it open with a note of what remains, and settle the work report entry and the worker's Orca task"
+description: "Settle a merged pull request on the origin repo: check that it really merged, decide whether its issue is done and close it or leave it open with a note of what remains, and settle the worker's Orca task"
 category: workflow
 complexity: standard
 mcp-servers: []
 personas: [analyzer]
-argument-hint: "<PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]"
+argument-hint: "<PR> [--issue <N>] [--dispatch <id>]"
 ---
 
 # /sc:closeout: Settle a Merged Pull Request
 
-After a pull request merged on the repository that `origin` points at, `/sc:closeout <PR>` settles three items and prints one fixed-shape result:
+After a pull request merged on the repository that `origin` points at, `/sc:closeout <PR>` settles two items and prints one fixed-shape result:
 
 - **The issue.** A script reads the pull request state first; only a merged pull request goes on. Then the skill decides whether the issue is done by reading its own criteria against what the pull request and its linked pull requests delivered. A done issue is closed once, with a note that says why and who merged. An issue that is not done stays open with one short marked note of what remains, and the result hands the unmet criteria back to the orchestrator. A case it still cannot tell is escalated. The words `Fixes`, `Closes` and `Refs` decide nothing.
-- **The work report entry** (through the orchestrator's report command) and **the worker's Orca task** (set to completed): each is settled, or escalated when its command or Run is not there.
+- **The worker's Orca task** (set to completed): settled, or escalated when Orca or its Run is not there.
 
 Each item ends with a stated final status or an escalation that says why. "Completed" means merged; the word "deployed" is never written. `/sc:closeout` is for a person or the orchestrator, never a worker.
 
@@ -25,7 +25,7 @@ Explicit only: the user types `/sc:closeout <PR>`, or the orchestrator calls it
 ## Usage
 
 ```text
-/sc:closeout <PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]
+/sc:closeout <PR> [--issue <N>] [--dispatch <id>]
 ```
 
 ## Options
@@ -35,23 +35,22 @@ Explicit only: the user types `/sc:closeout <PR>`, or the orchestrator calls it
 | `<PR>` | yes | A pull request number (`661` or `#661`) or its URL on the origin repo; a URL for another repo is refused |
 | `--issue <N>` | no | The issue to settle, when the pull request names none or more than one |
 | `--dispatch <id>` | no | The worker's Dispatch id; used only to find the worker's task |
-| `--entry-key <key>` | no | The work report entry key; default `<owner>__<repo>__<issue number>` |
 
 ## STOP rules (checked before Activation)
 
-Print the usage block and stop, with no write, for: no `<PR>`; a `<PR>` that is neither a number nor a URL; an unknown flag; a flag with no value; a repeated flag; an `--entry-key` that holds anything but letters, digits, `_`, `.` and `-` (so a bad key never stops the run after the issue was already settled).
+Print the usage block and stop, with no write, for: no `<PR>`; a `<PR>` that is neither a number nor a URL; an unknown flag; a flag with no value; a repeated flag.
 
 ## Examples
 
 ```text
 /sc:closeout 661
 /sc:closeout https://github.com/<owner>/<repo>/pull/661
-/sc:closeout 661 --dispatch <id> --entry-key <key>
+/sc:closeout 661 --dispatch <id>
 ```
 
 ## Outputs
 
-One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue, the entry and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
+One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
 
 ## Boundaries
 
@@ -62,7 +61,7 @@ One YAML result block, printed last and also after a stop (a stop of the skill,
 - Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name.
 - Leave an issue that is not done open with one short marked note of what remains, and return the unmet criteria in the result for the orchestrator to continue the work.
 - Escalate only a case it still cannot tell after investigating.
-- Settle the entry and the task by read-then-write, or escalate with the reason.
+- Settle the task by read-then-write, or escalate with the reason.
 - Print the result block last, also after a stop.
 
 **Will Not:**
diff --git a/src/superclaude/commands/closeout.md b/src/superclaude/commands/closeout.md
index 6d4ce4496..82bded4d0 100644
--- a/src/superclaude/commands/closeout.md
+++ b/src/superclaude/commands/closeout.md
@@ -1,20 +1,20 @@
 ---
 name: closeout
 version: "1.0.0"
-description: "Settle a merged pull request on the origin repo: check that it really merged, decide whether its issue is done and close it or leave it open with a note of what remains, and settle the work report entry and the worker's Orca task"
+description: "Settle a merged pull request on the origin repo: check that it really merged, decide whether its issue is done and close it or leave it open with a note of what remains, and settle the worker's Orca task"
 category: workflow
 complexity: standard
 mcp-servers: []
 personas: [analyzer]
-argument-hint: "<PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]"
+argument-hint: "<PR> [--issue <N>] [--dispatch <id>]"
 ---
 
 # /sc:closeout: Settle a Merged Pull Request
 
-After a pull request merged on the repository that `origin` points at, `/sc:closeout <PR>` settles three items and prints one fixed-shape result:
+After a pull request merged on the repository that `origin` points at, `/sc:closeout <PR>` settles two items and prints one fixed-shape result:
 
 - **The issue.** A script reads the pull request state first; only a merged pull request goes on. Then the skill decides whether the issue is done by reading its own criteria against what the pull request and its linked pull requests delivered. A done issue is closed once, with a note that says why and who merged. An issue that is not done stays open with one short marked note of what remains, and the result hands the unmet criteria back to the orchestrator. A case it still cannot tell is escalated. The words `Fixes`, `Closes` and `Refs` decide nothing.
-- **The work report entry** (through the orchestrator's report command) and **the worker's Orca task** (set to completed): each is settled, or escalated when its command or Run is not there.
+- **The worker's Orca task** (set to completed): settled, or escalated when Orca or its Run is not there.
 
 Each item ends with a stated final status or an escalation that says why. "Completed" means merged; the word "deployed" is never written. `/sc:closeout` is for a person or the orchestrator, never a worker.
 
@@ -25,7 +25,7 @@ Explicit only: the user types `/sc:closeout <PR>`, or the orchestrator calls it
 ## Usage
 
 ```text
-/sc:closeout <PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]
+/sc:closeout <PR> [--issue <N>] [--dispatch <id>]
 ```
 
 ## Options
@@ -35,23 +35,22 @@ Explicit only: the user types `/sc:closeout <PR>`, or the orchestrator calls it
 | `<PR>` | yes | A pull request number (`661` or `#661`) or its URL on the origin repo; a URL for another repo is refused |
 | `--issue <N>` | no | The issue to settle, when the pull request names none or more than one |
 | `--dispatch <id>` | no | The worker's Dispatch id; used only to find the worker's task |
-| `--entry-key <key>` | no | The work report entry key; default `<owner>__<repo>__<issue number>` |
 
 ## STOP rules (checked before Activation)
 
-Print the usage block and stop, with no write, for: no `<PR>`; a `<PR>` that is neither a number nor a URL; an unknown flag; a flag with no value; a repeated flag; an `--entry-key` that holds anything but letters, digits, `_`, `.` and `-` (so a bad key never stops the run after the issue was already settled).
+Print the usage block and stop, with no write, for: no `<PR>`; a `<PR>` that is neither a number nor a URL; an unknown flag; a flag with no value; a repeated flag.
 
 ## Examples
 
 ```text
 /sc:closeout 661
 /sc:closeout https://github.com/<owner>/<repo>/pull/661
-/sc:closeout 661 --dispatch <id> --entry-key <key>
+/sc:closeout 661 --dispatch <id>
 ```
 
 ## Outputs
 
-One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue, the entry and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
+One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
 
 ## Boundaries
 
@@ -62,7 +61,7 @@ One YAML result block, printed last and also after a stop (a stop of the skill,
 - Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name.
 - Leave an issue that is not done open with one short marked note of what remains, and return the unmet criteria in the result for the orchestrator to continue the work.
 - Escalate only a case it still cannot tell after investigating.
-- Settle the entry and the task by read-then-write, or escalate with the reason.
+- Settle the task by read-then-write, or escalate with the reason.
 - Print the result block last, also after a stop.
 
 **Will Not:**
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
