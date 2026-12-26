abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
family: missed-stop
defect form: a line of the pull request skill that leaves a named decision to a person and has no entry, its ledger row ruled out or missing
command: grep -rn -e 'needs_human_decision' -e 'HALT_HUMAN' -e 'for a person to decide' src/superclaude/skills/sc-pr-submit-protocol/ src/superclaude/commands/pr-submit.md
before:
15 hits
src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:52: the end state `HALT_HUMAN`, reached when a finding needs a human decision; no ledger row. SITE
src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:83: the rule that this halt holds even at level L3; no ledger row. SITE
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:455: the error table row of the same halt; ledger row ruled out. SITE
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:353: says a refusal of the plan check would stop the run "for a person to decide"; the plan check is the second family below
src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:133, 163, 193, 205, 208; src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md:32, 84; src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:200, 284; src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md:60; src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:366: each names the state or the flag inside a routing rule of the run and shows a person nothing more than line 52 does: not sites
coupled sites: a new entry for the halt, the coverage row of `src/superclaude/skills/sc-pr-submit-protocol`, the places ledger, artifacts/t4-claims.md, artifacts/t4-dispositions-r4.tsv, artifacts/t4-messages.tsv
family: same-stop-both-files
defect form: a line of one of the 19 folders that runs the same check as a stop already entered, with a ledger row that is ruled out and no mention in that entry
command: grep -rn -e 'remediate.py gate' -e 'plan_gate_refused' src/superclaude/skills/ src/superclaude/commands
before:
4 hits
src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54: the stop of entry P-62: not a site
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:347: the pull request skill runs the same check and halts on a refusal; ledger row ruled out, entry P-62 does not name it. SITE
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:353: says what a run with `--frozen-head` skips and that a refusal would otherwise stop the run "for a person to decide"; its ledger row is ruled out for the y/n question of entry P-33 and stays so; entry P-62 will quote the line
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:283: names the check among the commands that run in the worktree folder; a rule for the agent: not a site
coupled sites: entry P-62 ("File and step" and "What is asked"), the coverage row of `src/superclaude/skills/sc-pr-submit-protocol`, ledger row of line 347, artifacts/t4-claims.md, artifacts/t4-dispositions-r4.tsv
after:
family missed-stop: the ledger rows of state-machine.md lines 52 and 83 and of SKILL.md line 455 carry P-129; entry P-129 exists; the same grep prints the same 15 hits (the source is unchanged)
family same-stop-both-files: the ledger row of SKILL.md line 347 carries P-62; entry P-62 names line 347 and quotes line 353; the coverage row of the pull request skill lists P-62 and P-129
