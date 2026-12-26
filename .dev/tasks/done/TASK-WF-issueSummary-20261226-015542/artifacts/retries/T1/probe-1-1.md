42d0e08e7672908f6a926964d7777ef0f544c236
family: decide-today-accuracy
defect form: a sentence about the watch step that is wider or differently cited than watch.md
command: grep -n -F -e 'For each question' -e 'Line 18' docs/designs/decide-call-sites.md
before:
50:One place calls Decide today. It is the coordinator's watch step, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. For each question that a worker session relays to the coordinator, line 25 of that file
coupled sites: none outside the lines listed (the file is the only delivery file)
family: unexplained-names
defect form: an internal name used with no explanation at first use
command: grep -n -F -e 'v0' -e 'worker session' -e 'Dispatch' docs/designs/decide-call-sites.md
before:
45:1. With the basic setting, the only one that runs today, the calling session answers the question itself. Step 5 of `src/superclaude/skills/sc-decide-protocol/SKILL.md` (line 32) says: "answer it yourself in this sess
50:One place calls Decide today. It is the coordinator's watch step, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. For each question that a worker session relays to the coordinator, line 25 of that file
52:The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"). It says a Decide answer
coupled sites: none outside the lines listed (the file is the only delivery file)
family: background-length
defect form: the Background part longer than two sentences
command: grep -n -F -e 'Background:' docs/designs/decide-call-sites.md
before:
12:Background: This is a ranked list of every place where a command or a skill of this repository stops to ask a person a question or puts a set of decisions to them. It was written for issue 919 (the request to review a
coupled sites: none outside the lines listed (the file is the only delivery file)
after (all families, same commands, run after the fix):
--
45:1. With the basic setting, the only one that runs today, the calling session answers the question itself. Step 5 of `src/superclaude/skills/sc-decide-protocol/SKILL.md` (line 32) says: "answer it y
50:One place calls Decide today. It is the coordinator's watch step, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. A worker session (a separate Claude session doing one piece of work
52:The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"; a Di
--
12:Background: This is a ranked list of every place where a command or a skill of this repository stops to ask a person a question or puts a set of decisions to them, written for issue 919 (the reques
