# Follow-ups and open decisions for issue 1593

## In plain words

Background: issue 1593 makes the pull request monitor report a merge it sees, and makes the coordinator ask the person about closeout at every start, wake and wait timeout. Five gaps stay open on purpose, and two of them need the owner's yes before any work starts.

What each answer does: the two entries under "Open owner decisions" each say what yes does and what no does. The five follow-ups below need no answer; a coordinator can paste each one into an issue when the owner wants it.

Risks: until the follow-ups are done, the guarantee has the limits quoted below, and the contract states each of them in plain words.

Every quoted limit sentence below is copied word for word from `src/superclaude/core/WORKER-CONTRACT.md` (the Post-merge finish duty).

## Follow-ups

### (a) Reopened pull requests

Make `CLOSED` and `NONE` set a separate "told" mark, so they no longer consume the merge-asked mark, and read a told number again at later triggers. A coordinator can paste this: today a pull request read `CLOSED` and then reopened and merged never gets the merge question, because the first read set the mark; a separate told mark keeps the person's notice once and still lets a later `MERGED` read ask the question.

Limit sentence: "a pull request read `CLOSED` and later reopened is not read again"

### (b) Head-branch identity check at save time

When a number is saved, compare the pull request's head branch with the branch recorded for the issue, and tell the person once when they differ. A coordinator can paste this: the saved number is whatever the agent wrote in its result file, so a typo or a number of another issue's pull request is asked about as if it were this one.

Limit sentence: "the saved number is the one the agent wrote, so a wrong number reads `NONE` (told once) or asks about another pull request, and the person's yes is the guard"

### (c) Durable listing of the merge and cleanup questions on the decision view

List an asked merge question and a pending cleanup question on the decision view until the person answers. A coordinator can paste this: both questions are shown once, in the turn that raises them, and a person who looks only at the later decision view never sees them.

Limit sentence: "the merge and cleanup questions are shown in the turn that raises them, and the decision view does not list them afterwards"

### (d) Branch read for a pull request that is not learned (RCV-8)

At each existing trigger, for a claimed issue whose pull request is not learned, run `gh pr list --head <recorded branch> --state all` and save any number found with outcome `unknown`. A coordinator can paste this: an agent that stopped before writing its result file leaves no number, so its pull request, merged or not, is never found. This is new scope and needs the owner's yes (see "Open owner decisions").

Limit sentence: "a pull request whose agent stopped before writing `result.md` is not learned"

### (e) Where the run note is stored

Define one storage place for the run note in code, so that a saved number survives a lost note. A coordinator can paste this: the note that holds saved numbers and marks is defined only in the contract text, so a number that was saved only for a pull request the coordinator opened itself is lost with the note.

Limit sentence: "where the run note is stored is not defined in code, so an O3 number that lived only in a lost note is not found again"

## Open owner decisions

### 1. The branch read (follow-up d, RCV-8)

Question: may the coordinator read the pull request list by head branch at each trigger for a claimed issue whose pull request is not learned?

- Yes: a follow-up issue is written for the branch read; it adds a read-only `gh pr list` call at the existing triggers and saves the number it finds with outcome `unknown`. Pull requests of agents that stopped early are then found.
- No: nothing is added; the limit "a pull request whose agent stopped before writing `result.md` is not learned" stays in the contract as it is.

### 2. Reopened pull requests (follow-up a)

Question: is a pull request that was closed and later reopened and merged in scope?

- Yes: a follow-up issue is written for the separate told mark; the coordinator then reads a `CLOSED` number again and can ask the merge question after a reopen.
- No: nothing is added; the limit "a pull request read `CLOSED` and later reopened is not read again" stays in the contract as it is.

## Chain

The work that precedes the implementation, in order:

- Brainstorm output (the written requirements): `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md`
- Design: `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/design-spec.md`
- Reviewed plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-061650/TASK-WF-designSpec-20261222-061650.md` (it moves to `.dev/tasks/done/TASK-WF-designSpec-20261222-061650/` when the run archives it)
- Plan review report: `.dev/reflect/pre-designSpec1593-20261222053542/REPORT.md`, with the passing re-reviews in `.dev/reflect/pre-designSpec1593-20261222053542/rereview-1/REPORT.md` and `.dev/reflect/pre-designSpec1593-20261222053542/rereview-2/REPORT.md`
