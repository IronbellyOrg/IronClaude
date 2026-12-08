# Reviewer brief 2 (qa)

Review task (UC-1 pre-execution): audit the PLAN against its SOURCE and against the real repository. You are read-only: return your findings as plain text in your final message, do not write any file. Do not run any command (you have none).
Output format (markdown): `# Reflect Reviewer - Findings`, persona, then a table `| # | Grade | Location (file:line) | Finding | Evidence | Affected action |`. Grade each finding strictly by the review severity rule in your agent definition: `Blocking (Decision)`, `Blocking (Missing)`, `Blocking (Safety)`, `Medium`, or `Note`; for any Blocking name the affected action and the evidence. Then `## Coverage` with one line per INF-001..INF-020 saying covered/partial/absent plus the plan location, then `## Verdict` with exactly PASS or FAIL (FAIL only for a Blocking finding), then `## Self-reported confidence` (0.00-1.00) and `reviewer_model_self_report: <the model you are running as, one line>`. Every citation must be a real file:line you Read; cite repo-relative paths. Verify claims about the live repo by reading it. Keep the whole reply under 9000 characters; if you need more, send labelled parts in separate messages.

## T1 card excerpt

# Tier 1 reflection card (UC-1, orchestrator self-analysis; calibrated separately)

mode: pre. plan: .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/TASK-WF-ironclaudeAddend-20261208-005415.md (9 tasks, 5 phases). source: .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/source.md (31 lines, requirements R1 to R9 plus constraints; no hyphenated requirement ids).

Coverage (deterministic, artifacts/coverage-matrix.md): parsed_count 0, inferred_count 20, coverage_pct_union 0.85, unmapped by the lexical matcher INF-010 (routing guide wording), INF-019 (validation list), INF-020 (independent reviews). The lexical matcher under-matches; all three are semantically covered (Task 5, Task 9, plan Constraints and the executor-owned review). coverage_degraded: parsed-sparse, so Tier 2 is forced.

Hypotheses I could not rule out, in order of concern:
- H1 (possible contradiction): Task 1 adds the relay to the WC-3 "Scope (everywhere the person confirms)" bullet, which says the same rules apply wherever the contract asks for the person's go. The S14 rule (WORKER-CONTRACT.md line 328 and the terminal ask rules) says only the person's own answer settles a terminal ask. The plan leaves S14 unedited and only records how they read together in Task 9, so the contract could contradict itself after the edit. Confidence 0.55 that this is a real blocker.
- H2 (checkable?): T1.AC1 says "one of these two channels" no longer occurs anywhere in the file. WORKER-CONTRACT.md has it at lines 60 and 65 only (grep count 2), so the check is satisfiable. Confidence 0.85 fine.
- H3 (hidden dependent): Task 4 adds a ledger example line; tests/skills/test_implement_severity_static.py holds an allow-list that the new lines must join. The plan names it. The allow-list format (20-character prefix, class word) was read at lines 326-337. Confidence 0.8 fine.
- H4 (order): Tasks 1 to 6 change text that tests pin; tests are updated only in Tasks 7 and 8, so the targeted tests are red between Task 6 and Task 8 but nothing runs them in between. Each task's reviewer sees only its own diff. Confidence 0.8 fine.
- H5 (overreach vs source): Task 5 words the routing-guide change as "a coordinator's relay of your lead's own words that names the exact step", while the source only says the restatement "names the relay channel too". Slight paraphrase, no contradiction. Confidence 0.8 fine.
- H6 (stale line numbers): the plan cites line numbers of the current merge commit; Task 1 to 6 edits keep line counts mostly stable, and each task also quotes text anchors. Confidence 0.85 fine.

Grounding: every file and quoted anchor named by the plan was checked to exist (codegraph-grounding.md Pre-check; 14 of 14 files). Codegraph run state: index_state fresh, checked_at 2026-12-08T00:54:50Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1223; Markdown and Python tests are decided by Grep and Read.

Self-reported confidence: 0.70


Persona lens: qa. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. The deterministic matcher is lexical and under-matches; decide semantic coverage yourself against the plan text. Also judge whether every acceptance criterion is checkable, whether the tests the plan names will really fail when the pinned sentence is dropped, whether a task could be done wrongly and still pass its criteria, and whether any file that states the two-channel rule is missing from the plan (search the repository, for example for the phrases 'two channels', 'either channel', 'chat message', 'dashboard response').

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-08T00:54:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1223 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1223 (the files are Markdown and Python tests: use Grep and Read)

### .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/TASK-WF-ironclaudeAddend-20261208-005415.md:1-143
```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-ironclaudeAddend-20261208-005415
version: "1"
priority: Medium
created_date: "2026-12-08"
---

# Three-channel confirmation rule: add the coordinator's specific relay

Source: ./source.md
Goal: Change every statement of the two-channel rule for a person's confirmation to the owner's three-channel rule (chat message, dashboard response, or a coordinator's specific relay of the person's own confirmation), keeping every other safeguard of production and every integration rule, and pin the new wording in the existing tests. The change is delivered as one separate follow-up commit after merge commit 9f048cc63, made by the top-level job after review.

## Constraints

- Work only in this checkout on ironbelly/issue-1223, starting from merge commit 9f048cc634d9c09236cdf9d510f58f977831a366. Never amend, rebase or rewrite that commit. The executor does not commit; after the executor and the independent final review finish, the top-level job commits this change as one separate follow-up commit with the required Co-Authored-By line, pushes only this feature branch and uses /sc:pr-submit --monitor 3. The executor never pushes, merges, tags, releases, installs or updates a shared tool, calls Orca or binds a Run.
- Owner decision, relayed by the coordinator session COORD-IronClaude from the owner's words typed in the coordinator chat on 2026-12-08 at 00:38 UTC, and then ordered for this session by the owner in this session's own chat: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly".
- Canonical wording, used verbatim wherever a task says "the canonical clause": a confirmation counts only when it is one of three channels, naming the exact scope: (a) chat, the person's own chat message in the current conversation; (b) dashboard, a dashboard response (unchanged definition); (c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time. Only clause (b) waits for the release of the dashboard answer path; clauses (a) and (c) have no release gate. What never counts: another agent's message; a coordinator's own word, inference or summary; a relay that does not quote the person's words or is not specific to the exact scope; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create.
- Short form, used in the restatements: "a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope".
- Change only text that states the confirmation rule, and its pins in tests. Keep every other production safeguard and every integration rule. Not edited: the S14 terminal-ask rule, the standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] mechanism about worker asks, the Never bullet's grant-row parenthetical, imported historical .dev evidence and all code. The GitHub approval evidence of an issue plan stays as it is. Make no code change: reading a dashboard response or a relay in the plan-approval flow stays a stated code follow-up.
- Keep source and plugin mirror pairs byte-identical. Run make sync-dev, then make verify-sync. Stage .dev/tasks and the changed files explicitly; never stage generated .claude content and never run git add . Keep evidence under ./artifacts/.

## Phase 1: Define the rule once in the worker contract

## Task 1: Rewrite the WC-3 definition block and the Ruling-halt bullet in WORKER-CONTRACT.md

Edit only src/superclaude/core/WORKER-CONTRACT.md, in the WC-3 section, lines 59 to 65 before the edit. Before editing, read the S14 terminal-ask rule (line 328 and the terminal ask rules), the standing orders (lines 314 to 328) and the [ASK-RELAY] lines (about 137 to 174), and leave them unchanged.
Line 59, the bullet starting "A Ruling halt is never asked": keep that a Ruling halt is reported blocked and never asked; change the reason so that a coordinator's own reply is "another agent's message", which is not acceptance, while the coordinator's relay of the person's confirmation under clause (c) of the definition below is; after "The person gives the Ruling in chat, in their own session or in the coordinator's session" add that the coordinator then relays it, as clause (c) says, to the agent that records it; keep "or through the dashboard" and the decision D2 wording.
Line 60, the definition bullet: keep the heading wording "the single governing definition" and the quoted owner words "a chat message OR dashboard response counts and nothing else", and add that the owner extended the rule on 2026-12-08 with the words "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts"; replace "one of these two channels" with "one of these three channels" and add clause (c) in the canonical wording after clause (b).
Line 61, the Scope bullet: keep the phrase "a dashboard response counts as much as a chat message" unchanged and add that a coordinator's relay that meets clause (c) counts as much as a chat message too, under the same exact-scope and never-counts rules; keep the sentence that the GitHub approval evidence of an issue plan (WC-17) stays as it is and is not replaced.
Line 62, What never counts: replace the item "a coordinator's reply or relay of a message" with the two items "a coordinator's own word, inference or summary" and "a relay that does not quote the person's words or is not specific to the exact scope"; keep every other item.
Line 63, Timing: clause (b) alone waits for the release of the dashboard answer path (the release 1.8 gates pass); until then clauses (a) and (c) count; state that clause (c) has no release gate.
Line 64, Recording: keep it, and add that for a relay the agent records the person's quoted words as relayed and the relaying coordinator's name, in addition to the existing chat and dashboard provenance, and that the person is never asked to write a file.
Line 65: "without one of these two channels" becomes "without one of these three channels"; the term "executor-invented approval" stays.

Acceptance criteria:
- T1.AC1: src/superclaude/core/WORKER-CONTRACT.md line 60 states "one of these three channels, naming the exact scope" and lists chat (a), dashboard (b) and relay (c) in the canonical wording; the owner quote "a chat message OR dashboard response counts and nothing else" and the 2026-12-08 extension quote are both present; the text "one of these two channels" no longer occurs anywhere in the file.
- T1.AC2: The What never counts bullet lists "a coordinator's own word, inference or summary" and "a relay that does not quote the person's words or is not specific to the exact scope" and still lists the other items: another agent's message, any file, silence, a generic go-ahead, an answer to a different question or a different scope, a row written by an agent's login, a row that the person's own login did not create.
- T1.AC3: The Timing bullet gates only clause (b) on the release of the dashboard answer path and says clauses (a) and (c) count without it; the Scope bullet keeps "a dashboard response counts as much as a chat message", the unchanged GitHub approval evidence sentence and adds the relay.
- T1.AC4: The Ruling-halt bullet at line 59 says a coordinator's own reply is not acceptance but its relay under clause (c) is, still says a Ruling halt is reported blocked and never asked, and keeps decision D2.
- T1.AC5: The S14 line (328), the standing orders (314 to 328) and the [ASK-RELAY] lines are byte-identical to the merge commit (a git diff of the file against HEAD shows hunks only inside the lines of the WC-3 block); tests/skills/test_confirmation_channels.py, test_worker_contract.py and test_task_workspace_lifecycle.py are updated by Tasks 7 and 8, not here.

## Phase 2: Restate the rule where the contract approves plans

## Task 2: Add the relay to the WC-17 line and the Issue pipeline duties Plan approval bullet

Depends on: Task 1

Edit only src/superclaude/core/WORKER-CONTRACT.md. Two places.
The line starting "- **WC-17." (line 67): its sentence "The approval the coordinator carries in that reply is the GitHub evidence the issue-pipeline rules accept or, once the dashboard answer path is released, the person's dashboard response as WC-3 defines it; the coordinator's own word is never the approval." becomes: the GitHub evidence the issue-pipeline rules accept or, once the dashboard answer path is released, the person's dashboard response, or the coordinator's relay of the person's approval, each as WC-3 defines it; the coordinator's own word is never the approval. Keep the six own-ask steps, the standing order O1 closing sentence and "A mismatch is refused" unchanged. Exactly one line in the file starts with "- **WC-17.".
The coordinator's Issue pipeline duties bullet starting "- **Plan approval.**" (line 453): the two sentences production added ("The approval is the GitHub evidence `stage-status` accepts or, once the dashboard answer path is released, the person's dashboard response (WC-3), never the coordinator's own word. Reading a dashboard response in this flow is a code follow-up: `approval_record` accepts only the label, comment and reply channels today.") become: the approval is the GitHub evidence `stage-status` accepts or, once the dashboard answer path is released, the person's dashboard response (WC-3), or the coordinator's relay of the person's approval as WC-3 defines it, never the coordinator's own word; and reading a dashboard response or a relay in this flow is a code follow-up (`approval_record` accepts only the label, comment and reply channels today). Do not touch the Never bullet (line 471): its parenthetical "(a grant row is recorded from the person's confirmation as WC-3 defines it)" already points at WC-3, and the bullet must still end with its settlement-limit sentence.

Acceptance criteria:
- T2.AC1: The WC-17 line contains the six own-ask steps ("(1) runs `superclaude issue-pipeline plan-hash" through "(6) continues only on `applied`"), the standing order O1 clause "needs no ask, no `check-approval` and no reply", the phrase "the coordinator's own word is never the approval" and the relay of the person's approval as WC-3 defines it; src/superclaude/core/WORKER-CONTRACT.md has exactly one line starting "- **WC-17.".
- T2.AC2: The Plan approval bullet contains "never the coordinator's own word", "once the dashboard answer path is released", the relay as WC-3 defines it, and "Reading a dashboard response or a relay in this flow is a code follow-up" with the `approval_record` sentence; no code file changed.
- T2.AC3: The Never bullet is byte-identical to the merge commit and still ends with the settlement-limit sentence; a grep finds no line starting with <<<<<<<, ======= or >>>>>>> in src/superclaude/core/WORKER-CONTRACT.md.

## Phase 3: Restate the rule in the implement skill, the routing guide and the architecture reference

## Task 3: Update the QA references (Ruling paragraph, provenance paragraph, Halt table row, accepted-minor cell) in both mirrors

Depends on: Task 1

Edit src/superclaude/skills/sc-implement-protocol/refs/qa.md and make plugins/superclaude/skills/sc-implement-protocol/refs/qa.md byte-identical to it afterwards. Four places, found by line before the edit.
Line 217, the accepted-minor comparison table cell "The user, by a chat message in the current conversation or by a dashboard response (two channels only, below)": name the three channels ("three channels only, below").
Line 248, the Halt table row "clear user confirmation (a chat message or a dashboard response)": add the coordinator's specific relay as the third channel.
Line 254, the paragraph starting "A Ruling counts only when it is eligible": keep the eligibility sentence, the commit-boundary cost clause ("when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section)"), "authorizes only that explained scope" and the final clause "and neither is anything else that WC-3 lists as never counting". Change the channels sentence to "A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope." Keep "The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass)" and change "until then only chat counts" to "until then chat and a specific relay count". Change "A clear confirmation through either channel is sufficient" to "A clear confirmation through any of the three channels is sufficient". The paragraph stays one line.
Line 256, the paragraph starting "The executor MUST automatically append": the `<what>` provenance names the user's chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name.

Acceptance criteria:
- T3.AC1: Line 254 of src/superclaude/skills/sc-implement-protocol/refs/qa.md is one line that contains "the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once", the three channels, "until then chat and a specific relay count", "through any of the three channels", the commit-boundary clause, the eligibility sentence and "neither is anything else that WC-3 lists as never counting"; the text "through either channel" and "two channels" no longer occur in the file.
- T3.AC2: The Halt table row and the accepted-minor cell name the three channels, and the line 256 provenance sentence names the relaying coordinator for a relay.
- T3.AC3: src/superclaude/skills/sc-implement-protocol/refs/qa.md and plugins/superclaude/skills/sc-implement-protocol/refs/qa.md are byte-identical (cmp exits 0), and no line in either starts with <<<<<<<, ======= or >>>>>>>.

## Task 4: Update the implement SKILL.md row and the ledger Ruling text and example, in both mirrors

Depends on: Task 1

Edit src/superclaude/skills/sc-implement-protocol/SKILL.md (line 42, the E-NO-RULING row: "a clear confirmation by chat message in the current conversation or by dashboard response is sufficient" names the coordinator's specific relay as the third channel and still points at the `refs/qa.md` Halt table) and src/superclaude/skills/sc-implement-protocol/refs/ledger.md (line 68, the sentence "On a clear confirmation by the user through a chat message or a dashboard response (the two channels `~/.claude/WORKER-CONTRACT.md` defines in WC-3; ...)": name the three channels, keep the dashboard release timing, and extend the provenance sentence so that `<what>` carries, for a relay, the person's words as relayed and the relaying coordinator's name; "A coordinator's reply or relay is never the provenance" becomes "A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance"). Add after the dashboard Ruling example (the example line starting "T2: Ruling: accept T2 missing pagination; user confirmed by dashboard answer row") one sentence "The same Ruling recorded from a coordinator's relay of the person's own confirmation (the person's words as relayed and the relaying coordinator are the provenance):" and one example line "T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated" that matches the existing Ruling regex (three non-empty fields separated by em dashes). Make the two plugin mirrors (plugins/superclaude/skills/sc-implement-protocol/SKILL.md and plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md) byte-identical to their sources. tests/skills/test_implement_severity_static.py holds an allow-list of ledger.md lines (the entries near lines 326 to 337 for the Ruling examples); add one entry, in the same form and with the "definition" class, for the new sentence prefix and for the new example line prefix so that test keeps passing; change nothing else in that test file.

Acceptance criteria:
- T4.AC1: The E-NO-RULING row in src/superclaude/skills/sc-implement-protocol/SKILL.md names the coordinator's specific relay and still contains "`refs/qa.md` Halt table"; the ledger.md line 68 sentence names the three channels, keeps the dashboard release timing and the relay provenance, and no longer says a coordinator's reply or relay is never the provenance.
- T4.AC2: The new relay example line in src/superclaude/skills/sc-implement-protocol/refs/ledger.md starts with "T2: Ruling:" and matches the regex ^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$; the existing chat and dashboard examples are unchanged.
- T4.AC3: The two source and plugin pairs (SKILL.md and ledger.md) are byte-identical (cmp exits 0); tests/skills/test_implement_severity_static.py passes with its two new allow-list entries and no relaxed entry.

## Task 5: Update the routing guide restatement in both mirrors

Depends on: Task 1

Edit src/superclaude/core/HOW-WE-WORK.md line 114, in the E-HALT-QA step: the clause "in the current conversation or, once the dashboard answer path is released, by a dashboard response (no other channel counts)" becomes "in the current conversation, by a coordinator's relay of your lead's own words that names the exact step, or, once the dashboard answer path is released, by a dashboard response (no other channel counts)", keeping the rest of the bullet. Apply the identical change to plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md. The other mentions of "relay" in HOW-WE-WORK.md (for example line 382) are about screens and asks, not confirmations: leave them unchanged.

Acceptance criteria:
- T5.AC1: Line 114 of src/superclaude/core/HOW-WE-WORK.md names the three channels (the current conversation, a coordinator's relay that names the exact step, a dashboard response once released) and keeps "(no other channel counts)".
- T5.AC2: src/superclaude/core/HOW-WE-WORK.md and plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md are byte-identical (cmp exits 0), and a diff of HOW-WE-WORK.md against the merge commit changes only line 114.

## Task 6: Update the three restatements in the architecture reference

Depends on: Task 1

Edit docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md in three places: line 720 (the item "Ruling rule end to end", which cites WORKER-CONTRACT.md:57-62 and says a person's confirmation is their own chat message or a dashboard response), line 725 (the table row citing WORKER-CONTRACT.md:57-63) and line 2207 (the glossary row "Ruling", "from the person's chat message or dashboard response"). State the three channels in each (chat message, dashboard response, the coordinator's specific relay that quotes the person's words and names the exact scope), keep the dashboard release timing, and replace the stale citations with the real lines of the WC-3 definition block in src/superclaude/core/WORKER-CONTRACT.md (the definition block now starts at the line holding "A person's confirmation (the single governing definition"; read the live file and cite its line range). Change nothing else in the file.

Acceptance criteria:
- T6.AC1: Lines 720, 725 and 2207 each name the coordinator's specific relay as a third channel next to chat and the dashboard response, and each keeps the statement that the dashboard clause applies once the dashboard answer path is released (lines 720 and 725).
- T6.AC2: The WORKER-CONTRACT.md line ranges cited in those lines equal the live line range of the WC-3 definition block (the line starting "    - **A person's confirmation" through the executor-invented approval bullet), checked by reading the live file; a diff of the reference against the merge commit changes only those three lines.

## Phase 4: Pin the new wording in the existing tests

## Task 7: Update tests/skills/test_confirmation_channels.py to the three channels

Depends on: Task 3

Edit only tests/skills/test_confirmation_channels.py. The constants CHANNELS, SCOPE, NEVER_COUNTS and TIMING (lines 20 to 44), the checker `missing_from_contract`, `test_the_checker_fails_when_a_required_piece_is_removed`, `test_qa_points_to_the_definition_and_names_both_channels`, `test_no_rule_text_lets_a_coordinator_relay_count` (RELAY regex at line 47 and NEGATORS) and the Ruling-paragraph test (`test_the_ruling_paragraph_keeps_both_the_two_channels_and_the_commit_boundary`) must describe and pin the three channels in the wording of Tasks 1 and 3: CHANNELS gains the relay clause (c) text; SCOPE says "one of these three channels, naming the exact scope"; NEVER_COUNTS replaces "a coordinator's reply or relay of a message" with "a coordinator's own word, inference or summary" and "a relay that does not quote the person's words or is not specific to the exact scope"; TIMING says clause (b) alone waits for the release and clauses (a) and (c) count until then; the relay-line scan lets a line that defines clause (c) mention a relay but still requires a negator on every other line that names a coordinator's reply or relay; the qa.md checks pin "through any of the three channels", "until then chat and a specific relay count" and the three-channel sentence. Add three small tests: the definition says a relay counts only when it quotes the person's words and names the exact scope; a generic relay and the coordinator's own word are in the never-counts bullet; clause (c) has no release gate (the Timing bullet gates only clause (b)). Rename the Ruling-paragraph test's name only if it still says "two channels"; keep all its other assertions. Do not weaken or delete a check except where the sentence it pins is intentionally changed, and then replace it with an equivalent pin of the new wording.

Acceptance criteria:
- T7.AC1: uv run pytest tests/skills/test_confirmation_channels.py passes against the three-channel text of Tasks 1 and 3, and the file contains no remaining pin of "one of these two channels", "the two channels" or "through either channel".
- T7.AC2: The three new tests exist and fail when, respectively, the relay's "quotes the person's words and names the exact scope" requirement, the never-counts items for the coordinator's own word and a generic relay, or the statement that clause (c) has no release gate is removed from a throwaway copy of the contract text.
- T7.AC3: Every assertion of the file's earlier checks that still describes unchanged text is retained: the owner quote "a chat message OR dashboard response counts and nothing else", "the person is never asked to write a file", the Ruling regex checks and the plugin equality check of the Ruling paragraph.

## Task 8: Update the worker-contract and lifecycle tests to the three channels

Depends on: Task 7

Edit tests/skills/test_worker_contract.py and tests/skills/test_task_workspace_lifecycle.py only. In tests/skills/test_worker_contract.py: `test_owner_records_are_given_in_chat_and_recorded_by_the_agent` (the pins near lines 4723 to 4738 for "one of these two channels, naming the exact scope" and "records without one of these two channels for that exact scope") now pin "one of these three channels" and "records without one of these three channels for that exact scope", and the decision D2 pin keeps the "extended to the dashboard channel by the owner on 2026-11-26" wording; `test_the_older_rules_carry_the_standing_order_reconciliations` (the WC-17 source-of-approval pin near line 4668) pins the sentence with the relay of the person's approval as WC-3 defines it, keeps the single "- **WC-17." line check; `test_issue_pipeline_duties_keep_production_confirmation_additions` (near line 5913) pins "or the coordinator's relay of the person's approval", "Reading a dashboard response or a relay in this flow is a code follow-up" and keeps the grant-row parenthetical and settlement-limit pins unchanged. In tests/skills/test_task_workspace_lifecycle.py, `test_session_confirmation_contract_and_documented_ruling` (lines 343 to 347) pins the new qa.md wording: the three-channel sentence of Task 3 and "a clear confirmation through any of the three channels is sufficient"; leave its other assertions. Do not weaken any check.

Acceptance criteria:
- T8.AC1: uv run pytest tests/skills/test_worker_contract.py tests/skills/test_task_workspace_lifecycle.py tests/skills/test_implement_severity_static.py passes; the two files contain no remaining pin of "one of these two channels" or "through either channel".
- T8.AC2: A throwaway mutation run (kept outside the repository, its output saved as ./artifacts/t8-mutation-check.log) shows each changed pin fails when its sentence is removed or the relay wording is dropped: the WC-3 three-channel sentence, the "records without one of these three channels" sentence, the WC-17 relay sentence, the Plan approval relay and code-follow-up sentences, and the qa.md three-channel pin.

## Phase 5: Record the decisions and the local checks

## Task 9: Record the decisions and run the local checks

Depends on: Task 8

Write ./artifacts/addendum-decisions.md with plain sections: each place checked (the S14 terminal-ask rule, standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] lines, HOW-WE-WORK line 382, the Never bullet grant-row parenthetical), what was changed and what was deliberately left, and how the S14 rule that only the person's own answer settles a terminal ask reads next to clause (c) (S14 concerns a terminal ask that the person answers; a relay does not change it, and "No order changes WC-3" stays true); record that the three-channel text rests on the owner's words quoted in the Constraints, relayed by the coordinator session and ordered for this session by the owner. Then run, in this order, and save each command's output and real exit status under ./artifacts/: make sync-dev; make verify-sync; uv run pytest on tests/skills/test_confirmation_channels.py, tests/skills/test_worker_contract.py, tests/skills/test_implement_severity_static.py and tests/skills/test_task_workspace_lifecycle.py; make lint; make verify-deps; make lint-architecture; make test. Write ./artifacts/local-checks.md in plain sections with one row per check (exact command, exit status, pass or failure, log line), the checks not run (shared install or update, live dashboard and Orca checks, release, tag and promotion, commit, push and PR) with the reason, and any failure with its cause and the evidence that separates it from this change. A failure is negative evidence, not a pass, and is never waived or skipped. After the last edit of the task: stage the changed files and .dev/tasks explicitly with git add (never git add . and never generated .claude content), then record in ./artifacts/final-state.log the marker grep over the four WC-3 related files, git diff --quiet over them, the list of unmerged paths, the staged .claude check, and git status --porcelain -- .dev/tasks with no untracked or unstaged entry.

Acceptance criteria:
- T9.AC1: ./artifacts/addendum-decisions.md exists, names every place listed above with a changed or left-alone decision, and states how the S14 rule reads next to clause (c).
- T9.AC2: make sync-dev then make verify-sync, the four targeted test files, make lint, make verify-deps, make lint-architecture and make test each have a saved log and a real exit status in ./artifacts/; successes and any failure are listed separately in ./artifacts/local-checks.md, and no failure is inferred from silence.
- T9.AC3: ./artifacts/local-checks.md states that the shared install or update, live dashboard and Orca checks, release, tag and promotion, and commit, push and PR actions were not performed or are out of scope; ./artifacts/final-state.log shows an empty marker grep over src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/qa.md, plugins/superclaude/skills/sc-implement-protocol/refs/qa.md and src/superclaude/skills/sc-implement-protocol/refs/ledger.md, git diff --quiet exiting 0 over them, no unmerged paths, no staged .claude content, and no untracked or unstaged entry under .dev/tasks; no commit, push or PR action ran inside this task.
```

### .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/source.md:1-30
```text
# Addendum: a coordinator's specific relay of the person's confirmation counts (three-channel rule)

Context. The merge of origin/master into integration on ironbelly/issue-1223 is committed as merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 (parents f77a110b6478fbd479e7bb66063a5c23a1664ffe and e20e8cce6d4ed41657556467783f4ffee71f3171). Production's rule says a person's confirmation counts through two channels only: (a) the person's own chat message in the current conversation, (b) a dashboard response (once the dashboard answer path is released). This addendum changes that rule to three channels, in a separate follow-up commit made after the merge commit. Work only in this checkout.

Owner decision (relayed by COORD-IronClaude, the coordinator session, from the owner's words typed in the coordinator chat on 2026-12-08 at 00:38 UTC; the owner then told this session in its own chat to do the refactor here, as an addendum plan and a separate follow-up commit): "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly".

The new rule (the single definition, kept once in WC-3 of src/superclaude/core/WORKER-CONTRACT.md): a person's confirmation of a Ruling, a grant row or a pass record counts only when it is one of three channels, naming the exact scope:
(a) chat: the person's own chat message in the current conversation;
(b) dashboard: a dashboard response (unchanged definition and unchanged timing: takes effect only once the dashboard answer path is released);
(c) relay: a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which counts only when it quotes the person's words and is specific to exactly what is being confirmed (the same exact scope as (a) and (b): the task id, grant row, plan hash or other named item). Clause (c) has no release gate.
What never counts, after the change: another agent's message; a coordinator's own word, its own inference or summary, or a relay that is generic or not specific to the exact scope or does not quote the person's words; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create. A Ruling line, grant row or pass record recorded without one of the three channels for that exact scope stays "executor-invented approval". Recording: the agent in the session that holds the confirmation records the Ruling line, grant row or pass record naming the exact scope, the person's quoted words (chat or relay), the relaying coordinator's name for a relay, the answer row id for the dashboard, and the date; the person is never asked to write a file.

Requirements (edit only the text that states the two-channel rule; keep all of production's safeguards and all of integration's rules otherwise):
R1. src/superclaude/core/WORKER-CONTRACT.md, WC-3 definition block (the bullets "A person's confirmation", "Scope", "What never counts", "Timing", "Recording" and the "executor-invented approval" bullet, now at lines 60 to 65), and the sentence in the "A Ruling halt is never asked" bullet (line 59) that says a coordinator's reply is not acceptance: it must say that the coordinator's own reply is not acceptance but its specific relay of the person's confirmation under clause (c) is.
R2. The same file, the worker plan-approval line WC-17 (line 67): its source-of-approval sentence names the GitHub evidence the issue-pipeline rules accept, or, once the dashboard answer path is released, the person's dashboard response; add the coordinator's specific relay of the person's approval as WC-3 defines it, keep "the coordinator's own word is never the approval", keep the six own-ask steps and the standing-order O1 clause, and keep exactly one line starting "- **WC-17.". The existing statement in the Scope bullet that the GitHub approval evidence of an issue plan stays as it is and is not replaced stays.
R3. The same file, the coordinator's Issue pipeline duties "Plan approval" bullet (line 453): same change as R2 for its source-of-approval sentence; the code follow-up sentence is extended to say that reading a dashboard response or a relay in this flow is a code follow-up (approval_record accepts only the label, comment and reply channels today). Make no code change. The Never bullet's grant-row parenthetical (line 471) already points at WC-3 and stays unchanged, and the Never bullet must still end with its settlement-limit sentence.
R4. src/superclaude/skills/sc-implement-protocol/refs/qa.md and its byte-identical mirror plugins/superclaude/skills/sc-implement-protocol/refs/qa.md, the Ruling paragraph (line 254) and the next paragraph (line 256): state the three channels (chat, dashboard, relay), keep the dashboard release timing, keep the commit-boundary cost clause and the eligibility sentence, and keep the reference to what WC-3 lists as never counting. The provenance sentence on line 256 names the relaying coordinator for a relay. The paragraph stays one line.
R5. src/superclaude/skills/sc-implement-protocol/SKILL.md (E-NO-RULING row, line 42) and its mirror plugins/superclaude/skills/sc-implement-protocol/SKILL.md; src/superclaude/skills/sc-implement-protocol/refs/ledger.md (Ruling line text at line 68 and the example Rulings) and its mirror plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md: name the third channel and the relay provenance; add one relay example Ruling line that matches the existing Ruling line regex. Source and plugin mirrors stay byte-identical.
R6. src/superclaude/core/HOW-WE-WORK.md (line 114) and its mirror plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md: the restatement "in the current conversation or, once the dashboard answer path is released, by a dashboard response (no other channel counts)" names the relay channel too. Mirrors stay byte-identical. Also check the other HOW-WE-WORK mentions of "relay" and leave them if they are about asks or screens, not confirmations.
R7. docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (lines 720, 725 and 2207): update the three restatements to the three-channel rule, and while there make the cite of the WC-3 definition point at its real lines.
R8. Tests, minimal and in the existing files only: tests/skills/test_confirmation_channels.py (CHANNELS, SCOPE, NEVER_COUNTS, TIMING and the relay-line scan must describe the three channels; every existing check that still describes the unchanged parts keeps passing; add checks that the relay clause requires the person's quoted words and the exact scope, that a generic relay and the coordinator's own word still never count, and that clause (c) has no release gate), tests/skills/test_worker_contract.py (the WC-17 and Plan approval checks added by the merge keep their behavior and pin the relay wording; WC-3 pins), tests/skills/test_task_workspace_lifecycle.py if it pins any changed sentence. Do not weaken or delete a check except where the sentence it pins is intentionally changed, and then replace it with an equivalent pin of the new wording.
R9. Before editing, check what integration already says about relays and confirmations, so the change neither duplicates nor contradicts it: the S14 rule that only the person's own answer settles a terminal ask (line 328 and the terminal ask rules), the standing orders O1 to O9 (lines 314 to 328), WC-13 and WC-20 stay unchanged and "No order changes WC-3" stays true; the [ASK-RELAY] mechanism (lines 137 to 174) relays worker asks to the person and is a different thing from a relay of a confirmation, so it is not edited. Record in ./artifacts/merge-decisions.md-style notes (file ./artifacts/addendum-decisions.md) each place checked, what was changed and what was deliberately left, and how the S14 terminal-ask rule reads next to clause (c).

Constraints:
- Work only in this checkout on ironbelly/issue-1223 after the merge commit 9f048cc63. Do not amend, rebase or rewrite the merge commit; the change is one separate follow-up commit made by the top-level job, not by the executor.
- No push, PR, merge, tag, release, shared install or update, Orca call or Run binding by the executor. The top-level job pushes only ironbelly/issue-1223 and opens the PR through /sc:pr-submit --monitor 3.
- Change only text that states the confirmation rule (and its pins). No speculative cleanup, no unrelated policy rewrite, no code change, no change to imported historical .dev evidence.
- Keep source/plugin pairs byte-identical. Run make sync-dev then make verify-sync. Never stage generated .claude content. Stage .dev/tasks.
- Validate: targeted tests/skills/test_confirmation_channels.py, test_worker_contract.py, test_implement_severity_static.py and test_task_workspace_lifecycle.py; then make lint; then the full make test (the checkout .venv now has the dev dependencies); save outputs and exit codes under ./artifacts/ and write ./artifacts/local-checks.md. Report failures honestly.
- Independent per-task review and a final review by fresh read-only reviewers; the final review covers the merge commit 9f048cc63 and this follow-up together.
```

### Evidence by reference (Read these in the live checkout; HEAD is merge commit 9f048cc634d9c09236cdf9d510f58f977831a366)
- src/superclaude/core/WORKER-CONTRACT.md: the WC-3 definition block (lines 59-65: Ruling-halt bullet, "A person's confirmation", Scope, What never counts, Timing, Recording, executor-invented approval), WC-17 (line 67), the S14 terminal-ask rule (search "S14" and "terminal ask", about lines 137-175 and line 328), the standing orders (lines 314-328), the coordinator Issue pipeline duties Plan approval bullet (line 453) and Never bullet (line 471).
- src/superclaude/skills/sc-implement-protocol/refs/qa.md lines 217, 248, 254, 256 and its byte-identical mirror plugins/superclaude/skills/sc-implement-protocol/refs/qa.md; src/superclaude/skills/sc-implement-protocol/SKILL.md line 42; src/superclaude/skills/sc-implement-protocol/refs/ledger.md lines 68 and 196-205 and the plugin mirrors.
- src/superclaude/core/HOW-WE-WORK.md line 114 and plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 720, 725, 2207.
- Tests the plan names: tests/skills/test_confirmation_channels.py (whole file), tests/skills/test_worker_contract.py (test_owner_records_are_given_in_chat_and_recorded_by_the_agent near line 4723, test_the_older_rules_carry_the_standing_order_reconciliations near line 4654, test_issue_pipeline_duties_keep_production_confirmation_additions near line 5913), tests/skills/test_task_workspace_lifecycle.py (test_session_confirmation_contract_and_documented_ruling near line 339), tests/skills/test_implement_severity_static.py (ledger allow-list near lines 318-345).
- Plan grounding record: .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/artifacts/codegraph-grounding.md (Resolved symbols, Dependents, Pre-check).
- Context: the owner's decision is quoted in the plan's Constraints; the earlier release-sync plan and its merge are done and are not under review.

## Coverage slice

# Coverage matrix (UC-1, Pass 2 only; deterministic containment rule)

Pass 1 (ID_REGEX R-NNN, REQ-NNN, SPEC-NNN, T-NNN; the source uses R1..R9 without a hyphen, which the regex does not match): parsed_count 0. All rows are inferred. Items matched against: Constraints and Task 1..9.

| id | source | quote (verbatim) | citation | matched item | ratio |
|---|---|---|---|---|---|
| INF-001 | inferred | This addendum changes that rule to three channels, in a separate follow-up commit made after the merge commit. | source.md:3 | Constraints | 0.7273 |
| INF-002 | inferred | (c) relay: a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which counts only when it quotes the person's words and is specific to exactly what is being confirmed | source.md:10 | Constraints | 0.9375 |
| INF-003 | inferred | What never counts, after the change: another agent's message; a coordinator's own word, its own inference or summary, or a relay that is generic or not specific to the exact scope or does not quote the person's words; | source.md:11 | Constraints | 1.0 |
| INF-004 | inferred | Recording: the agent in the session that holds the confirmation records the Ruling line, grant row or pass record naming the exact scope, the person's quoted words (chat or relay), the relaying coordinator's name for a relay, the answer row id for the dashboard, and the date; the person is never asked to write a file. | source.md:11 | Task 1 | 0.8387 |
| INF-005 | inferred | and the sentence in the "A Ruling halt is never asked" bullet (line 59) that says a coordinator's reply is not acceptance: it must say that the coordinator's own reply is not acceptance but its specific relay of the person's confirmation under clause (c) is. | source.md:14 | Task 1 | 0.9091 |
| INF-006 | inferred | keep "the coordinator's own word is never the approval", keep the six own-ask steps and the standing-order O1 clause, and keep exactly one line starting "- **WC-17.". | source.md:15 | Task 2 | 0.9412 |
| INF-007 | inferred | the code follow-up sentence is extended to say that reading a dashboard response or a relay in this flow is a code follow-up (approval_record accepts only the label, comment and reply channels today). Make no code change. | source.md:16 | Task 2 | 0.7895 |
| INF-008 | inferred | state the three channels (chat, dashboard, relay), keep the dashboard release timing, keep the commit-boundary cost clause and the eligibility sentence, and keep the reference to what WC-3 lists as never counting. | source.md:17 | Task 3 | 0.7895 |
| INF-009 | inferred | name the third channel and the relay provenance; add one relay example Ruling line that matches the existing Ruling line regex. Source and plugin mirrors stay byte-identical. | source.md:18 | Task 4 | 0.8333 |
| INF-010 | inferred | names the relay channel too. Mirrors stay byte-identical. | source.md:19 | none | 0.5714 |
| INF-011 | inferred | update the three restatements to the three-channel rule, and while there make the cite of the WC-3 definition point at its real lines. | source.md:20 | Task 6 | 0.75 |
| INF-012 | inferred | add checks that the relay clause requires the person's quoted words and the exact scope, that a generic relay and the coordinator's own word still never count, and that clause (c) has no release gate | source.md:21 | Task 7 | 0.95 |
| INF-013 | inferred | the S14 rule that only the person's own answer settles a terminal ask (line 328 and the terminal ask rules), the standing orders O1 to O9 (lines 314 to 328), WC-13 and WC-20 stay unchanged and "No order changes WC-3" stays true; | source.md:22 | Task 9 | 0.8148 |
| INF-014 | inferred | Record in ./artifacts/merge-decisions.md-style notes (file ./artifacts/addendum-decisions.md) each place checked, what was changed and what was deliberately left, and how the S14 terminal-ask rule reads next to clause (c). | source.md:22 | Task 9 | 0.8421 |
| INF-015 | inferred | Do not amend, rebase or rewrite the merge commit; the change is one separate follow-up commit made by the top-level job, not by the executor. | source.md:25 | Constraints | 0.8462 |
| INF-016 | inferred | No push, PR, merge, tag, release, shared install or update, Orca call or Run binding by the executor. | source.md:26 | Task 9 | 0.6923 |
| INF-017 | inferred | Change only text that states the confirmation rule (and its pins). No speculative cleanup, no unrelated policy rewrite, no code change, no change to imported historical .dev evidence. | source.md:27 | Constraints | 0.6875 |
| INF-018 | inferred | Keep source/plugin pairs byte-identical. Run make sync-dev then make verify-sync. Never stage generated .claude content. Stage .dev/tasks. | source.md:28 | Constraints | 0.7692 |
| INF-019 | inferred | Validate: targeted tests/skills/test_confirmation_channels.py, test_worker_contract.py, test_implement_severity_static.py and test_task_workspace_lifecycle.py; then make lint; then the full make test (the checkout .venv now has the dev dependencies); save outputs and exit codes under ./artifacts/ and write ./artifacts/local-checks.md. | source.md:29 | none | 0.4091 |
| INF-020 | inferred | Independent per-task review and a final review by fresh read-only reviewers; the final review covers the merge commit 9f048cc63 and this follow-up together. | source.md:30 | none | 0.4615 |

parsed_count: 0
inferred_count: 20
coverage_pct: null (parsed_total 0)
coverage_pct_union: 0.85
unmapped_requirements_union: ['INF-010', 'INF-019', 'INF-020']
coverage_degraded: parsed-sparse (inferred_count > parsed_count; Tier-1 stop forbidden, Tier 2 forced)

S_dev_density = unmapped_union/total_union = 0.15 (no missing implementations apply).

