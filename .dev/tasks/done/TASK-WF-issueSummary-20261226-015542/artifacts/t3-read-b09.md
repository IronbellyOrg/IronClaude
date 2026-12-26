FILE: src/superclaude/skills/sc-coordinator-protocol/SKILL.md
LINES: 118
RANGES: 1-118
PLACES:
- 31 | Ask for permission to merge and wait for the person's answer. | "show the gate output and wait for the person's go"
- 62 | Obtain the person's answer when a plan review is missing or the repair process needs escalation. | "the person's own answer is recorded only after a missing review or an escalation"
- 64 | Present worker questions and draft answers to the person when they cannot be answered by rule. | "every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation"
- 66 | Obtain permission to merge a pull request not covered by standing permission. | "the person's typed go for that one pull request is recorded"
- 67 | Seek renewed approval for unfinished work handed back to the person. | "every not-done issue is handed back for re-approval"
- 105 | Show the merge checks and ask for permission to proceed, except where standing permission applies. | "Show the merge gate output and wait for the person's typed go"

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/chain.md
LINES: 8
RANGES: 1-8
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md
LINES: 8
RANGES: 1-8
PLACES:
- 5 | Return unfinished work for renewed approval. | "hand work that is not done back for a new approval."
- 8 | Require the person's approval before unfinished work can restart. | "every not-done issue is handed back with a written hand-back that needs the person's re-approval."

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
LINES: 8
RANGES: 1-8
PLACES:
- 5 | Wait for the person's permission before merging a pull request not covered by standing permission. | "on every other pull request it waits for the person's typed go"
- 8 | End the permission request with a question and record the person's answer before merging. | "The message that waits for the go ends with one line that starts exactly `DECISION NEEDED:` followed by the question."

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md
LINES: 36
RANGES: 1-36
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md
LINES: 8
RANGES: 1-8
PLACES:
- 5 | Put a missing review or an escalated repair to the person for approval. | "only a missing review, or an escalation"
- 8 | Record the person's answer before allowing work to proceed after a missing review or escalation. | "the person's own answer is recorded first; only then is the worker told to go on."

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md
LINES: 8
RANGES: 1-8
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md
LINES: 34
RANGES: 1-34
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
LINES: 8
RANGES: 1-8
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/wake.md
LINES: 8
RANGES: 1-8
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
LINES: 54
RANGES: 1-54
PLACES:
- 11 | Present the worker's relayed question to the person. | "Show the relay to the person first, word for word, as the worker contract already requires."
- 17 | Present the new question beside the person's earlier answer rather than reusing that answer. | "show the owner's earlier words beside the new question; never reuse the earlier answer yourself."
- 22 | Put a question originating in the coordinator checkout directly to the person. | "A relay whose worktree is the Coordinator checkout is shown to the person and never run through Decide"
- 25 | Send the question to the person without a draft when preparing the decision run fails. | "the question goes to the person as today, with no draft."
- 28 | Present an unresolved decision with a recommendation rather than an answer. | "A draft (any result that is not `answer`) is shown to the person labelled "a recommendation, not an owner decision"."
- 29 | Relay the question to the person when the worker's question-message identifier is unknown. | "When that id is not known, send nothing, run no `delivered` and relay the ask to the person."
- 31 | Ask the person when checking the terminal or sending the answer is refused. | "When the probe or `type-answer` refuses, type nothing and ask the person."
- 33 | Escalate the question with the proposed choice and its reasons. | "On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`."
- 34 | Leave the listed questions and approvals for the person to answer. | "Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person."
- 38 | Present the outstanding decisions to the person. | "Whenever you show the outstanding decisions"

FILE: src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh
LINES: 33
RANGES: 1-33
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/templates/entry.md
LINES: 25
RANGES: 1-25
PLACES:
- none

FILE: src/superclaude/skills/sc-coordinator-protocol/templates/escalation.md
LINES: 21
RANGES: 1-21
PLACES:
- 13 | Present the decision the person must make, followed by what each answer does. | "## What the person must decide"

FILE: src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md
LINES: 21
RANGES: 1-21
PLACES:
- 17 | Request approval before restarting unfinished work. | "## Approval needed before the work restarts"

FILE: src/superclaude/skills/sc-crash-recovery/SKILL.md
LINES: 151
RANGES: 1-151
PLACES:
- 19 | Present the full inventory of unfinished work for the user to choose where to focus. | "The user picks where to focus; your job is to surface the full inventory accurately."
- 35 | Stop and ask the user to clarify an invalid project path. | "Tell the user the path is invalid and ask them to clarify."
- 37 | Ask whether to continue investigating a project with no signs of prior work. | "ask whether they want to continue anyway."
- 56 | Obtain confirmation before starting investigations across more than six projects. | "Confirm before launching if there are more than 6 projects."
- 91 | Present numbered recovery actions for the user to choose and run. | "Always end the report with a **"Suggested next actions"** block: numbered, copy-pasteable shell commands."
- 95 | Leave the choice of which recovery commands to execute to the user. | "The output ends with the commands; the user decides what to fire."
- 129 | Present conflicting work-state findings for the user to resolve. | "surface the conflict explicitly. Do not pick a side; the user will decide."
- 132 | Ask the user to confirm that a potentially active run should be resumed. | "Recommend they confirm before resuming."
- 141 | Offer the user a fallback search when the usual code search is unavailable. | "offer the user the option to run a Grep-based fallback"

FILE: src/superclaude/skills/sc-crash-recovery/refs/investigators.md
LINES: 171
RANGES: 1-171
PLACES:
- none

FILE: src/superclaude/skills/sc-crash-recovery/refs/pipelines.md
LINES: 58
RANGES: 1-58
PLACES:
- 35 | Require the operator to confirm that the original archive run has stopped before clearing its marker. | "After the operator confirms the original run has stopped"

FILE: src/superclaude/skills/sc-crash-recovery/refs/report-template.md
LINES: 149
RANGES: 1-149
PLACES:
- 71 | Present a numbered set of recovery actions for the user to choose among. | "## Suggested next actions"
- 101 | Present conflicting findings and ambiguities for the user to decide. | "_Surface anything that doesn't line up — the user decides._"

FILE: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
LINES: 177
RANGES: 1-177
PLACES:
- none

FILE: src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py
LINES: 128
RANGES: 1-128
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/SKILL.md
LINES: 58
RANGES: 1-58
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-deep-opus.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-deep.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-quick-duo.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-quick-t3.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-quick-t4.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-quick-trio.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/decide-standard.json
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json
LINES: 224
RANGES: 1-224
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md
LINES: 37
RANGES: 1-37
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md
LINES: 8
RANGES: 1-8
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
LINES: 49
RANGES: 1-49
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md
LINES: 32
RANGES: 1-32
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/refs/rubric.md
LINES: 55
RANGES: 1-55
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/refs/stages.md
LINES: 295
RANGES: 1-295
PLACES:
- 88 | Show the person one decision card at a time, containing the available choices. | "A person sees `views/<id>.md`, one card at a time."

FILE: src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md
LINES: 13
RANGES: 1-13
PLACES:
- none

FILE: src/superclaude/skills/sc-decide-protocol/templates/card.json
LINES: 73
RANGES: 1-73
PLACES:
- 68 | Present the card's question, with the permitted responses and their consequences in the following fields. | ""answer_question": "<text>","

FILE: src/superclaude/skills/sc-git-protocol/SKILL.md
LINES: 111
RANGES: 1-111
PLACES:
- none

FILE: src/superclaude/skills/sc-git-protocol/refs/branch.md
LINES: 47
RANGES: 1-47
PLACES:
- 36 | Present the available worktree inspection, archive and removal operations for the person to choose. | "Otherwise print this route and stop. The person chooses and types the line"

FILE: src/superclaude/skills/sc-git-protocol/refs/commit.md
LINES: 72
RANGES: 1-72
PLACES:
- none

FILE: src/superclaude/skills/sc-git-protocol/refs/safety.md
LINES: 104
RANGES: 1-104
PLACES:
- none

FILE: src/superclaude/skills/sc-git-protocol/refs/status.md
LINES: 40
RANGES: 1-40
PLACES:
- none

FILE: src/superclaude/skills/sc-git-protocol/refs/submodule.md
LINES: 121
RANGES: 1-121
PLACES:
- 48 | Stop and ask how to proceed when updating would leave commits without a branch. | "Stop and ask (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question)."
- 55 | Require the person to confirm the displayed download address by repeating it before cloning. | "The update runs only when the person's line repeats that displayed text, byte for byte, as the `--url` option for that path"
