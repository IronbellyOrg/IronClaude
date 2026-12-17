1960047448e75f9cab2e32d2b61844bdf0ead02b
family row-kinds
defect form: a sentence states a general rule about row kinds that a row kind of the code does not follow
command: grep -n -F -- 'Each row is' src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
before:
19:Each row is one of three things:
coupled sites: the three bullets after it (write, re-read, left-alone)
family switched-off
defect form: a sentence says what a switched-off kind does for every kind while the code does it for three
command: grep -n -F -- 'switched off' src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
before:
17:`plan-writes` reads the newest live read and the map and plans the pieces each story needs. It writes nothing to GitHub. A story's rows are in this order: board add, Iteration, removal of a ruled a
52:The approved row is planned only when nothing keeps it out. These conditions keep it out, and each is listed as "start left to a person" with its cause: a left-alone assignee, Pipeline or Status ro
coupled sites: the sentence in the first paragraph of the section and the last paragraph's assignee clause
after:
17:`plan-writes` reads the newest live read and the map and plans the pieces each story needs. It writes nothing to GitHub. A story's rows are in this order: board add, Iteration, removal of a ruled a
21:- a write: the current value is empty (for the Status, empty or Backlog), so the release may write it; the removal of a ruled assignee is always a write (its current value is the login, and its pla
