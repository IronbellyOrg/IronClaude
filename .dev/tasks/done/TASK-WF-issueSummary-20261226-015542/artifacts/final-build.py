"""Apply the coordinator's final-review order to the delivery file and its line table. Run once."""
import pathlib
import re

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-919")
DOC = ROOT / "docs/designs/decide-call-sites.md"
PK = ROOT / ".dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts"
TSV = PK / "t6-line-files.tsv"
S = "src/superclaude/"
SUB = S + "skills/sc-git-protocol/refs/submodule.md"
STATUS = S + "skills/sc-git-protocol/refs/status.md"
SAFETY = S + "skills/sc-git-protocol/refs/safety.md"
COMMIT = S + "skills/sc-git-protocol/refs/commit.md"
AUG = S + "skills/sc-auggie-review-protocol/SKILL.md"
SETTLE = S + "skills/sc-closeout-protocol/refs/settle.md"
RESEARCH = S + "commands/research.md"
INIT = S + "skills/sc-init-lite-protocol/SKILL.md"
PRS = S + "commands/pr-submit.md"
ISSUE = S + "commands/issue.md"
ISK = S + "skills/sc-issue-protocol/SKILL.md"
CLAIM = S + "skills/sc-issue-protocol/refs/claim.md"
CLI = S + "skills/sc-cli-eval-protocol/SKILL.md"
CITE = r"(?i)\blines? (\d+(?:(?:, | and | to |-)\d+)*)"

old = DOC.read_text(encoding="utf-8").split("\n")
assert "131 places" in "\n".join(old), "already applied?"
# items: [old line number or None, text, cites or None]
items = [[i + 1, t, None] for i, t in enumerate(old)]


def edit(no, a, b, cites=None):
    it = items[no - 1]
    assert it[0] == no and it[1].count(a) == 1, (no, a)
    it[1] = it[1].replace(a, b)
    if cites is not None:
        it[2] = cites


def find(prefix):
    hits = [i for i, it in enumerate(items) if it[1].startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


# point 2
edit(35, " No job was given to two large models, and no helper ran on a large model.",
     " These file-reading helpers ran on Haiku. Two other kinds of helper worked on this list later: the readers that filled the table of cited line numbers ran on Sonnet, and the advisers that the build procedure calls after a second failed review ran on Opus.")
# review note: the conditions start two lines earlier
edit(50, "from line 12 on", "from line 10 on", "RENUM")
# P-9: the offer inside the same confirmation step
assert items[381][1].startswith("- What is asked:") and "P-9" in items[377][1]
items[381][1] += ' The same step is to "offer the empty-HOME workaround from the digest" when a check of the settings before the run would fail (skill file, line 148).'
items[381][2] = [(["148"], CLI)]
# review note on P-34
assert items[631][1].startswith("- What is asked:") and "P-34" in items[627][1]
items[631][1] += " The same line of the settings makes clarifying questions optional under this strategy (`clarification: optional`); those questions are entry P-31."
# point 3: the codes, at their first appearance
edit(1169, '"3. The plan report (FR-4, R-51)", line 45.',
     '"3. The plan report (FR-4, R-51)", line 45. FR-4 and R-51 in that heading are requirement numbers of the design the conflict handling was built from; this list does not use them.')
edit(1439, '"TFEP Execution Flow", lines 235 and 236 (also line 161).',
     '"TFEP Execution Flow", lines 235 and 236 (also line 161). TFEP is the skill\'s short name for its Test Failure Escalation Protocol, the rules for what to do when a test fails.')
edit(1549, '"4. Tier 3 HALT message (FR-10, R-210, R-212, J-13)", line 53 (also line 91).',
     '"4. Tier 3 HALT message (FR-10, R-210, R-212, J-13)", line 53 (also line 91); the four codes in that heading are requirement numbers of the same design.')
edit(1660, '"even at L3 (FR-4.4)" (line 83).',
     '"even at L3 (FR-4.4)" (line 83); FR-4.4 is a requirement number of the design of `/sc:pr-submit`.')
edit(1690, "This file lists 131 places", "This file lists 145 places")
# coverage rows
for prefix, a, b in [
    ("| `src/superclaude/commands/research.md` |", "P-31, P-34", "P-31, P-34, P-142"),
    ("| `src/superclaude/commands/issue.md` |", "| P-11 |", "| P-11, P-145 |"),
    ("| `src/superclaude/commands/pr-submit.md` |", "P-33, P-125", "P-33, P-125, P-144"),
    ("| `src/superclaude/skills/sc-auggie-review-protocol` |", "P-4, P-39, P-40, P-41", "P-4, P-39, P-40, P-41, P-139"),
    ("| `src/superclaude/skills/sc-closeout-protocol` |", "| P-45 |", "| P-45, P-140, P-141 |"),
    ("| `src/superclaude/skills/sc-git-protocol` |", "P-57, P-58, P-59, P-64", "P-57, P-58, P-59, P-64, P-132, P-133, P-134, P-135, P-136, P-137, P-138"),
    ("| `src/superclaude/skills/sc-init-lite-protocol` |", "never asks the user anything", "P-143"),
    ("| `src/superclaude/skills/sc-issue-protocol` |", "P-71, P-72", "P-71, P-72, P-145"),
]:
    i = find(prefix)
    assert items[i][1].count(a) == 1, (prefix, a)
    items[i][1] = items[i][1].replace(a, b)
i = find("Other names in the table:")
a = "`/sc:implement` carries out a written plan task by task"
assert items[i][1].count(a) == 1
items[i][1] = items[i][1].replace(a, a + "; `/sc:init-lite` is a read-only audit of what a project loads into a session's context")

# step 4 of the method
i = find("**Step 3: a read of each candidate.**")
STEP4 = ('**Step 4: a search for wordings that leave an act or a choice with a person.** The reviews of this list found places that put no question '
         'but name ways on for a person. Two scripts therefore searched the 46 command files and the 38 skill folders for the wordings of such places '
         '(for example "by hand", "yourself", "offer", "as advice" and "a person decides"). The session read every hit (the matched words and the text '
         'around them, and the whole step where a place could be meant) and gave it an entry or a recorded reason for leaving it out. Entries P-132 to '
         'P-145 come from the last run of this search; both scripts, their output and the reasons are kept with the ledger.')
items[i + 1:i + 1] = [[None, "", None], [None, STEP4, None]]

# new entries
E = []


def entry(pid, title, cmd, table_cmd, kind_short, setting_short, group, filestep, fcites, asked, acites, kind, gain, cost, setting):
    E.append(dict(pid=pid, title=title, cmd=table_cmd, kind=kind_short, setting=setting_short, group=group, lines=[
        (f"### {pid}: {title}", None), ("", None), (f"- Command: {cmd}", None), (f"- File and step: {filestep}", fcites),
        (f"- What is asked: {asked}", acites), (f"- Kind of answer: {kind}", None), (f"- Gain: {gain}", None), (f"- Cost: {cost}", None),
        (f"- Decide setting: {setting}", None), ("", None)]))


CHOICE, OWNER, FACT = "a choice between options", "only the owner may settle it", "a matter of fact"
ADV, BASIC, NONE = "basic, as advice only", "basic", "none is suitable"
NOQ = "The text puts no question; "
entry("P-132", "unstage the changed record of a submodule or commit it first", "`/sc:git`.", "`/sc:git`", CHOICE, ADV, 3,
      f'`{SUB}`, "Preflight, for every path before any write", line 45.', [(["45"], SUB)],
      'when the staging area records another commit for a submodule (a repository kept inside another) than the last commit does, the update of that path is refused and the run is to "Print `git restore --staged -- <path>` as advice for the person to run, or to commit the pointer first." (line 45). ' + NOQ + "it names two ways on.", [(["45"], SUB)],
      "a choice between stated options.", "small. Decide could say which of the two recorded commits the history of the module favours.",
      "one model run; a wrong unstage drops a change of the record that the person meant to commit.", "the basic setting, as advice only.")
entry("P-133", "which commit to keep when a submodule and its record have diverged", "`/sc:git`.", "`/sc:git`", OWNER, ADV, 4,
      f'`{SUB}`, "Preflight, for every path before any write", line 50 (also line 30, under "status").', [(["50", "30"], SUB)],
      'for the reason `submodule-diverged` the update is refused and the person is told: "the two commits have diverged; decide by hand" (line 50). The status step prints the same advice: "`submodule-diverged` says to decide by hand" (line 30). ' + NOQ + "it leaves the decision to the person.", [(["50", "30"], SUB)],
      "something only the owner may settle.", "Decide could compare the two commits.",
      "one model run; a wrong pick could drop commits, so a call can only be advice.", "the basic setting, as advice only.")
entry("P-134", "rename a submodule or run git by hand when its path cannot be quoted", "`/sc:git`.", "`/sc:git`", CHOICE, NONE, 7,
      f'`{SUB}`, "Preflight, for every path before any write", line 52.', [(["52"], SUB)],
      'for a path that "holds a single quote or a control character" the step is to "Refuse it; the person renames the module or runs git by hand" (line 52). ' + NOQ + "it names two ways on.", [(["52"], SUB)],
      "a choice between stated options.", "none worth a call. Both ways are the person's own work outside the command.",
      "a model run for no better answer.", "none is suitable.")
entry("P-135", "push a submodule commit first or fetch, when the commit is not known to be published", "`/sc:git`.", "`/sc:git`", FACT, NONE, 7,
      f'`{SUB}`, "Last fetch and the refusal text for an unpublished target", line 98.', [(["98"], SUB)],
      'for the reason `submodule-unpublished` the run prints a fixed text that names two ways on: "Push it first, or run `git -C <path> fetch` yourself if it is already pushed." (line 98). ' + NOQ + "which way fits depends on whether the commit is already pushed.", [(["98"], SUB)],
      "a matter of fact (whether the commit is already pushed).", 'none. Only a fetch can show it, and the same text says: "`/sc:git` never pushes and never fetches on its own".',
      "a model run for an answer the session cannot check.", "none is suitable.")
entry("P-136", "finish or abort an unfinished git operation, in the status advice", "`/sc:git`.", "`/sc:git`", CHOICE, ADV, 3,
      f'`{STATUS}`, "Next-step advice", line 26 (also line 25).', [(["26", "25"], STATUS)],
      'the status report may add lines of advice. For an unfinished git operation the line is: "finish or abort it with git yourself; this command writes nothing while it runs" (line 26). For files with a conflict the line names one way: "resolve them by hand; this command does not resolve conflicts" (line 25). ' + NOQ + "the first line names two ways on.", [(["26", "25"], STATUS)],
      "a choice between stated options.", "small. Decide could read what the unfinished operation has done so far.",
      "one model run; a wrong abort loses a merge or a rebase in progress, so a call can only be advice.", "the basic setting, as advice only.")
entry("P-137", "restore or keep files that changed outside the commit set, and release the saved state", "`/sc:git`.", "`/sc:git`", OWNER, ADV, 4,
      f'`{SAFETY}`, "Protecting work outside the commit set", step 6, line 93.', [(["93"], SAFETY)],
      'when a file outside the set being committed changed during the commit, the run is to "Stop with that token, make no second commit, and keep the before pin." (a pin is a saved reference to the state before the commit). It is to "print this advice, never run it", a restore command, and "The pin stays until the person says to release it." (line 93). ' + NOQ + "it leaves the restore and the release to the person.", [(["93"], SAFETY)],
      "something only the owner may settle.", "Decide could compare the changed files with the saved state.",
      'one model run; the restore "overwrites any newer edit", so a call can only be advice.', "the basic setting, as advice only.")
entry("P-138", "the two ways to undo a commit, printed after it", "`/sc:git`.", "`/sc:git`", CHOICE, NONE, 7,
      f'`{COMMIT}`, "Report", line 65 (the two lines of advice are lines 67 and 68).', [(["65", "67", "68"], COMMIT)],
      'the report is to end with two ways to undo the commit: "After a commit print, as advice that is never run" (line 65) "`git reset --soft <parent>` keeps the changes staged; use it only for a commit that has not been pushed" (line 67) and "`git revert <sha>` records a new commit that undoes it" (line 68). ' + NOQ + "no decision is open unless the person wants the commit undone.", [(["65", "67", "68"], COMMIT)],
      "a choice between stated options.", "none worth a call. The commit was just made on the person's own order.",
      "a model run after every commit.", "none is suitable.")
entry("P-139", "narrow the target or force the run when a change is too large to review", "`/sc:auggie-review`.", "`/sc:auggie-review`", CHOICE, BASIC, 3,
      f'`{AUG}`, "Required Input (STOP if missing)", line 44 (also lines 172 and 524).', [(["44", "172", "524"], AUG)],
      'when the change is "over 5000 counted lines without `--force`" the run stops with the message "Diff too large (<N> lines). Narrow the target, or rerun with --force." (line 44; lines 172 and 524 hold the same message). ' + NOQ + "it names two ways on.", [(["44", "172", "524"], AUG)],
      "a choice between stated options.", "small. Decide could say from the list of changed files whether a narrower target would still cover the change.",
      "one model run at a stop that a second run of the command solves.", "the basic setting.")
entry("P-140", "an issue that a person reopened after it was closed out", "`/sc:closeout`.", "`/sc:closeout`", OWNER, ADV, 4,
      f'`{SETTLE}`, "3. The escalation sentences", line 57.', [(["57"], SETTLE)],
      'for the word `reopened` the fixed sentence of the result is: "A person reopened the issue after the closeout\'s note. Closeout did not close it again. A person decides." (line 57). ' + NOQ + "it leaves the issue to a person.", [(["57"], SETTLE)],
      "something only the owner may settle.", "Decide could read why the issue was reopened.",
      "one model run; a person has already acted on this issue, so a call can only be advice.", "the basic setting, as advice only.")
entry("P-141", "run the closeout again or close the issue by hand when closing failed", "`/sc:closeout`.", "`/sc:closeout`", CHOICE, NONE, 7,
      f'`{SETTLE}`, "3. The escalation sentences", line 59.', [(["59"], SETTLE)],
      'for the word `close_failed` the fixed sentence is: "The closing note is on the issue but closing the issue failed. Run closeout again (it closes the issue and posts no second note), or close it by hand" (line 59), followed by the command. ' + NOQ + "it names two ways on.", [(["59"], SETTLE)],
      "a choice between stated options.", "none worth a call. Both ways close the same issue.",
      "a model run for no better answer.", "none is suitable.")
entry("P-142", "design or implement next, after a research run", "`/sc:research`.", "`/sc:research`", CHOICE, BASIC, 3,
      f'`{RESEARCH}`, "CRITICAL BOUNDARIES", line 154 (also line 151).', [(["154", "151"], RESEARCH)],
      'the command file ends with: "After research completes, user decides next action. Use `/sc:design` for architecture or `/sc:implement` for coding." (line 154). The report is to hold "Recommendations (for human decision)" (line 151). ' + NOQ + "it leaves the next step to the user and names two commands.", [(["154", "151"], RESEARCH)],
      "a choice between stated options.", "small. Decide could judge from the report which of the two commands fits.",
      "one model run.", "the basic setting.")
entry("P-143", "what to slim down after an audit of what a project loads into context", "`/sc:init-lite`, a read-only audit of what a project loads into a session's context.", "`/sc:init-lite`", OWNER, ADV, 4,
      f'`{INIT}`, "1. Purpose", line 32.', [(["32"], INIT)],
      'the audit is made "so an operator can see what loads into context and decide" (the text adds "by hand") "what to slim down" (line 32). ' + NOQ + "it leaves the decision on the listed items to the operator.", [(["32"], INIT)],
      "something only the owner may settle.", "Decide could weigh the listed items.",
      'one model run; the skill "never rewrites existing context inputs", so a call can only be advice.', "the basic setting, as advice only.")
entry("P-144", "when to mark a pull request ready that a run left as a held draft", "`/sc:pr-submit` (see entry P-33).", "`/sc:pr-submit`", OWNER, ADV, 4,
      f'`{PRS}`, "Merge guard (`--merge-guard`)", line 91.', [(["91"], PRS)],
      'after every exit that leaves the pull request a draft, "The output then reports `merge_guard: held` with the reason and the clear command, which marks the PR ready by hand once you have checked it" (line 91). ' + NOQ + "it leaves the check and the act to the person.", [(["91"], PRS)],
      "something only the owner may settle.", "Decide could weigh the reason the draft is held.",
      "the answer leads to a pull request that can be merged, so a call can only be advice.", "the basic setting, as advice only.")
entry("P-145", "an issue hand-over that is left for a person to resolve", "`/sc:issue`.", "`/sc:issue`", OWNER, ADV, 4,
      f'`{ISSUE}`, "Outputs", line 100. The skill holds the same paragraph at `{ISK}`, "Return contract", line 172, and at `{CLAIM}`, line 160.', [(["100"], ISSUE), (["172"], ISK), (["160"], CLAIM)],
      'the paragraph on the hand-over to the coordinator leaves three things to a person. When the coordinator stopped before a worker started, "with no worker the row stays for a person to resolve". "A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`." A new round of the same issue is opened "at most 3 rounds of one issue and stage; beyond that a person decides" (line 100). ' + NOQ + "it names two ways on in the second case and leaves the others open.", [(["100"], ISSUE)],
      "something only the owner may settle.", "Decide could read the state of the worktree and of the earlier rounds.",
      "one model run; one of the ways removes a worktree, so a call can only be advice.", "the basic setting, as advice only.")

i = find("## The question for the owner")
new = []
for e in E:
    new += [[None, t, c] for t, c in e["lines"]]
items[i:i] = new

# ranking rows: append to the end of each group, then renumber
ROW = re.compile(r"^\| (\d+) \| (P-\d+) \| (.*) \| (\d) \|$")
idx = [k for k, it in enumerate(items) if ROW.match(it[1])]
assert len(idx) == 131 and idx == list(range(idx[0], idx[0] + 131))
rows = [items[k] for k in idx]
for e in E:
    last = max(k for k, r in enumerate(rows) if ROW.match(r[1]).group(4) == str(e["group"]))
    rows.insert(last + 1, [None, f"| 0 | {e['pid']} | {e['cmd']} | {e['title']} | {e['kind']} | {e['setting']} | {e['group']} |", None])
groups = [int(ROW.match(r[1]).group(4)) for r in rows]
assert groups == sorted(groups) and len(rows) == 145
for n, r in enumerate(rows, 1):
    r[1] = re.sub(r"^\| \d+ \|", f"| {n} |", r[1])
items[idx[0]:idx[0] + 131] = rows

text = "\n".join(it[1] for it in items)
assert "\u2014" not in text and "\u2013" not in text
ids = re.findall(r"(?m)^### (P-\d+):", text)
assert ids == [f"P-{n}" for n in range(1, 146)] or len(set(ids)) == 145, len(ids)
assert sorted(re.findall(r"(?m)^\| \d+ \| (P-\d+) \|", text), key=lambda x: int(x[2:])) == sorted(set(ids), key=lambda x: int(x[2:]))

# line table
newno = {it[0]: n for n, it in enumerate(items, 1) if it[0]}
head, body = [], []
for r in TSV.read_text(encoding="utf-8").split("\n"):
    if not r:
        continue
    if r.startswith("#"):
        head.append(r)
        continue
    a, nums, p = r.split("\t")
    if a == "50":
        assert nums == "27 12"
        nums = "27 10"
    body.append((newno[int(a)], nums, p))
for n, it in enumerate(items, 1):
    if isinstance(it[2], list):
        want = [x for run in re.findall(CITE, it[1]) for x in re.findall(r"\d+", run)]
        flat = [x for nums, _ in it[2] for x in nums]
        if it[0]:  # an old line that gained a citation: only the new numbers are listed
            assert want[-len(flat):] == flat, (n, want, flat)
        else:
            assert want == flat, (n, want, flat)
        for nums, p in it[2]:
            assert (ROOT / p).is_file()
            body.append((n, " ".join(nums), p))
# stable sort by document line keeps the order of the runs inside one line
body = [b for _, b in sorted(enumerate(body), key=lambda x: (x[1][0], x[0]))]
head.append("# Rows added after the final review (entries P-132 to P-145 and one sentence of entry P-9) were filled in by the session that wrote the entries, from its own reading of each source line.")
TSV.write_text("\n".join(head) + "\n" + "".join(f"{a}\t{b}\t{c}\n" for a, b, c in body), encoding="utf-8")
DOC.write_text(text, encoding="utf-8")
print("lines", len(old), "->", len(items), "table rows", len(body))
