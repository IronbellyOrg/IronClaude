"""Dispositions for the hits of final-family-search.py that had no ledger row (187 lines, first run).

Each disposition below was written by the session after reading the source line; the script only
turns the list into final-dispositions.tsv and checks that every hit of the first run has exactly one.

usage (from the repository root):
  uv run --no-project python <this file> <file with the output of the first run>
"""
import pathlib
import re
import sys

S = "src/superclaude/"
d = {}


def put(path, lines, disp):
    for n in lines:
        assert (S + path, n) not in d, (path, n)
        d[(S + path, n)] = disp


OFFER4 = "ruled out: names the offer of entry P-4 (its flag, its switch-off for worker runs, a result field, an example or a later mention); the offer itself is entered once, as P-4"
OFFER16 = "ruled out: names or shows the offer of entry P-16 (a flag row, an output line, a heading or an example in a code block); the offer itself is entered once, as P-16"
OFFER29 = "ruled out: names or shows the offer of entry P-29 (a heading or an example in a code block); the offer itself is entered once, as P-29"
NEVER = "ruled out: a line of the list of things the command or skill never does; no person is asked"
NOASK = "ruled out: a rule that says the step must not ask a person or make an offer"
RULE = "ruled out: a rule for the session or a worker on its own work (what it never does by hand or does itself); no person is asked"
ONEWAY = "ruled out: a message or table row that names one remedy for the person; it leaves no choice between ways on and waits for nothing"
NOTE = "ruled out: the search word matched in a description, a comment or an explanation; no question or choice is on this line"
TIER = "ruled out: 'offered' here means the model tiers the tool lists for the model picker of Claude Code; the tool puts no question on this line"
MANUAL = "ruled out: describes a manual path a person may take, or says that none is printed; the step puts no question and no choice"
P59 = "ruled out: a comment, docstring or help text of the script behind the owner's choice of entry P-59; the choice is put by the commit step, which that entry names"
P9 = "ruled out: a further mention of the offer that is part of the confirmation step of entry P-9 (skill file, line 148)"
SKIPPED = "ruled out: a report line that names one further command (the run without `--no-pty`); it leaves no choice between ways on and waits for nothing"
ORCA = "ruled out: 'offer' here means that Orca lists a terminal as releasable; no person is asked"
DRAFT = "ruled out: a one-line notice to the person about a Decide draft; it puts no question (the relayed question is entry P-49)"
CARD = "ruled out: a rule on the wording of a card; the card itself is entry P-56"
UNREADABLE = "ruled out: a stop that says which input is unreadable or empty; it puts no question and no choice"
PLANCHECK = "ruled out: names the plan check of the run; its refusal is entry P-62 and this line asks nothing"

put("commands/auggie-review.md", [8, 55, 58, 126, 141, 142], OFFER4)
put("commands/closeout.md", [79], NEVER)
put("commands/closeout.md", [81], NOASK)
put("commands/coordinator.md", [14], "ruled out: describes the command in one paragraph; the waits it names are entered for the coordinator (P-10 and P-46 to P-50)")
put("commands/decide.md", [57], NOASK)
put("commands/handoff.md", [25], RULE)
put("commands/issue.md", [100], "P-145")
put("commands/iteration-plan.md", [4], "ruled out: the one-line description of the command; the approval it names is entry P-13")
put("commands/post-release.md", [110], NEVER)
put("commands/pr-submit.md", [59, 89], PLANCHECK)
put("commands/pr-submit.md", [91], "P-144")
put("commands/reflect.md", [60, 107, 137, 202, 207, 222], OFFER16)
put("commands/release-prep.md", [69], NOASK)
put("commands/release-testing.md", [23], "ruled out: an overview sentence; the stop it names is entry P-18")
put("commands/release-testing.md", [65], NOASK)
put("commands/release-testing.md", [74], NEVER)
put("commands/research.md", [151, 154], "P-142")
put("commands/spec-panel-stoprule.md", [267], UNREADABLE)
put("commands/spec-panel-stoprule.md", [274], RULE)
put("commands/spec-panel.md", [258], UNREADABLE)
put("commands/swarm-wizard.md", [3], "ruled out: the one-line description of the command; the offer it names is entry P-26")
put("commands/troubleshoot.md", [42, 132, 136, 141, 147], OFFER29)

put("skills/ccsession-tag/README.md", [341, 572], NOTE)
put("skills/ccsession-tag/README.md", [637], "ruled out: says when the question of entry P-36 is put; the question itself is on the lines that entry names")
put("skills/ccsession-tag/README.md", [775, 821, 842, 966], TIER)
put("skills/ccsession-tag/README.md", [811], "ruled out: describes a status print; it puts no question and no choice")
put("skills/ccsession-tag/ccsession", [1549], TIER)
put("skills/ccsession-tag/local-gateway-alias-proxy.py", [1159], NOTE)
put("skills/ccsession-tag/models.py", [20, 910], TIER)
put("skills/ccsession-tag/retention.py", [230], ONEWAY)
put("skills/ccsession-tag/session_keep.py", [988], "ruled out: a comment in the script; the confirmation it names is entry P-35")

put("skills/sc-auggie-review-protocol/SKILL.md", [3, 64, 65, 446, 468, 471, 481, 523], OFFER4)
put("skills/sc-auggie-review-protocol/SKILL.md", [44, 172, 524], "P-139")
put("skills/sc-auggie-review-protocol/SKILL.md", [196], RULE)
put("skills/sc-auggie-review-protocol/refs/remediation-handoff.md", [3, 15, 17, 20, 21, 22, 26, 28], OFFER4)
put("skills/sc-auggie-review-protocol/refs/remediation-handoff.md", [100], "ruled out: says what follows one answer to the question of entry P-39 (lines 98 and 99); it puts no second question")
put("skills/sc-auggie-review-protocol/refs/remediation-handoff.md", [157], "ruled out: a notice to the user before a resume; it puts no question and no choice")

put("skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md", [49], "ruled out: a row of the table of verdict words; the files that need a person's decision are entry P-42")

put("skills/sc-cli-eval-protocol/SKILL.md", [129], RULE)
put("skills/sc-cli-eval-protocol/SKILL.md", [148], "P-9")
put("skills/sc-cli-eval-protocol/SKILL.md", [154, 214, 219], P9)
put("skills/sc-cli-eval-protocol/SKILL.md", [216], SKIPPED)
put("skills/sc-cli-eval-protocol/refs/run-pipeline.md", [21], "ruled out: part of the menu step of entry P-8 (lines 16 and 18): one more thing the menu may show")
put("skills/sc-cli-eval-protocol/refs/run-pipeline.md", [34], P9)
put("skills/sc-cli-eval-protocol/refs/run-pipeline.md", [78], SKIPPED)

put("skills/sc-closeout-protocol/LICENSE", [77, 166], "ruled out: the text of a licence; no step of the skill")
put("skills/sc-closeout-protocol/PROVENANCE.md", [14], NOTE)
put("skills/sc-closeout-protocol/SKILL.md", [63, 66, 69], RULE)
put("skills/sc-closeout-protocol/SKILL.md", [129], NEVER)
put("skills/sc-closeout-protocol/SKILL.md", [131], NOASK)
put("skills/sc-closeout-protocol/refs/result.md", [44], RULE)
put("skills/sc-closeout-protocol/refs/result.md", [77], "ruled out: a condition the caller checks before a terminal is released; no person is asked on this line")
put("skills/sc-closeout-protocol/refs/settle.md", [31, 95], ORCA)
put("skills/sc-closeout-protocol/refs/settle.md", [57], "P-140")
put("skills/sc-closeout-protocol/refs/settle.md", [59], "P-141")
put("skills/sc-closeout-protocol/refs/settle.md", [62, 63, 138, 146], ONEWAY)
put("skills/sc-closeout-protocol/refs/settle.md", [158], "ruled out: a note on a later change that is left to the owner; this version of the skill has no step for it")

put("skills/sc-coordinator-protocol/refs/return-contract.md", [30], "ruled out: a field description of the result file; it names the channels of an answer and puts no question itself")
put("skills/sc-coordinator-protocol/refs/watch.md", [30, 50], DRAFT)
put("skills/sc-coordinator-protocol/refs/watch.md", [36], "ruled out: says who answers a question shown on a worker's screen; the showing is entry P-49")
put("skills/sc-crash-recovery/SKILL.md", [69], "ruled out: a one-line summary shown to the user; it puts no question and no choice")

put("skills/sc-decide-protocol/SKILL.md", [32, 39], RULE)
put("skills/sc-decide-protocol/refs/roles/judge.md", [11, 14], CARD)
put("skills/sc-decide-protocol/refs/roles/verifier.md", [9], "ruled out: a rule on what counts as evidence of the owner's words; no person is asked")
put("skills/sc-decide-protocol/refs/stages.md", [44], RULE)

put("skills/sc-git-protocol/SKILL.md", [65], RULE)
put("skills/sc-git-protocol/refs/commit.md", [36], "ruled out: a warning in the report that does not block the commit; it puts no question and no choice")
put("skills/sc-git-protocol/refs/commit.md", [65], "P-138")
put("skills/sc-git-protocol/refs/safety.md", [39], ONEWAY)
put("skills/sc-git-protocol/refs/safety.md", [93], "P-137")
put("skills/sc-git-protocol/refs/status.md", [25, 26], "P-136")
put("skills/sc-git-protocol/refs/submodule.md", [5], RULE)
put("skills/sc-git-protocol/refs/submodule.md", [30, 50], "P-133")
put("skills/sc-git-protocol/refs/submodule.md", [42], "ruled out: the heading row of the table of refusal reasons; the rows that leave a choice are entries P-57, P-132, P-133 and P-134")
put("skills/sc-git-protocol/refs/submodule.md", [44], ONEWAY)
put("skills/sc-git-protocol/refs/submodule.md", [45], "P-132")
put("skills/sc-git-protocol/refs/submodule.md", [52], "P-134")
put("skills/sc-git-protocol/refs/submodule.md", [98], "P-135")
put("skills/sc-git-protocol/scripts/vcs.py", [95, 100, 101, 102, 585, 733], P59)
put("skills/sc-git-protocol/scripts/vcs_plan.py", [71, 2313, 2502, 2904, 2905, 3025, 3029], P59)

put("skills/sc-graph-protocol/SKILL.md", [77], "ruled out: a result row that says a rebuild is not offered; no person is asked")
put("skills/sc-handoff-protocol/SKILL.md", [25], RULE)
put("skills/sc-handoff-protocol/SKILL.md", [89], "ruled out: 'offered' here means a retry of a model seat; no person is asked")

put("skills/sc-implement-protocol/refs/commit-step.md", [11], ONEWAY)
put("skills/sc-implement-protocol/refs/commit-step.md", [93], "ruled out: says what the owner's line must state; part of the stop of entry P-59, whose lines that entry names")
put("skills/sc-implement-protocol/refs/retry.md", [232], ONEWAY)
put("skills/sc-implement-protocol/refs/unattended.md", [135, 160], NOASK)
put("skills/sc-implement-protocol/scripts/unattended_report.py", [399], "P-23")  # corrected after the second final review
put("skills/sc-implement-protocol/scripts/unattended_report.py", [470, 702], "ruled out: a comment in the script that builds the blocked question of entry P-60")

put("skills/sc-init-lite-protocol/SKILL.md", [32], "P-143")

put("skills/sc-issue-protocol/SKILL.md", [41], "ruled out: names a step of the claim; this line asks nothing")
put("skills/sc-issue-protocol/SKILL.md", [172], "P-145")
put("skills/sc-issue-protocol/SKILL.md", [208], ONEWAY)
put("skills/sc-issue-protocol/refs/claim.md", [27], RULE)
put("skills/sc-issue-protocol/refs/claim.md", [107, 131], NOTE)
put("skills/sc-issue-protocol/refs/claim.md", [139, 202, 206, 225, 226], MANUAL)
put("skills/sc-issue-protocol/refs/claim.md", [222], "P-145")  # corrected after the second final review
put("skills/sc-issue-protocol/refs/claim.md", [160], "P-145")
put("skills/sc-issue-protocol/refs/claim.md", [180, 181, 182], ONEWAY)
put("skills/sc-issue-protocol/refs/labels.md", [84], "ruled out: a note that a maintainer may run two set-up commands once; the skill never runs them and asks nothing")
put("skills/sc-issue-protocol/scripts/estimate_lookup.py", [1722], NOTE)
put("skills/sc-issue-protocol/scripts/jev_trial.py", [68, 95], "ruled out: a comment that marks the values the owner confirms; the owner's answer is entry P-63")
put("skills/sc-issue-protocol/scripts/orca_worktree.py", [251, 2265], NOTE)
put("skills/sc-issue-protocol/scripts/orca_worktree.py", [2294], ONEWAY)
put("skills/sc-issue-protocol/templates/launch-prompt.md", [16, 32, 39, 42, 73, 82], RULE)
put("skills/sc-issue-protocol/templates/launch-prompt.md", [35], "ruled out: names the plan boundary of a worker; the approval is entry P-46 (line 37)")
put("skills/sc-issue-protocol/templates/precedent.md", [1], NOTE)

# the two added patterns, run over the 19 Task 4 folders
put("skills/sc-reflect-protocol/refs/remediation-handoff.md", [3], "ruled out: an overview of the reference file; the offer it leads to is entry P-16")
put("skills/sc-release-prep-protocol/SKILL.md", [62], "ruled out: a rule that says nothing is printed for the owner to run; no person is asked")

hits = []
for line in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").split("\n"):
    m = re.match(r"(src/\S+?):(\d+): \[", line)
    if m:
        hits.append((m.group(1), int(m.group(2))))
assert len(hits) == len(set(hits)) == 187, len(hits)
assert set(hits) == set(d), (set(hits) - set(d), set(d) - set(hits))
FOUND = "family search after the final review, coordinator order"
out = pathlib.Path(__file__).resolve().parent / "final-dispositions.tsv"
out.write_text("".join(f"{p}\t{n}\t{d[(p, n)]}\t{FOUND}\n" for p, n in hits), encoding="utf-8")
ids = sorted({v for v in d.values() if re.fullmatch(r"P-\d+", v)}, key=lambda x: int(x[2:]))
print(f"{len(hits)} dispositions written to {out.name}; {sum(1 for v in d.values() if re.fullmatch(r'P-[0-9]+', v))} rows carry an entry id ({', '.join(ids)}); {sum(1 for v in d.values() if v.startswith('ruled out:'))} are ruled out")
