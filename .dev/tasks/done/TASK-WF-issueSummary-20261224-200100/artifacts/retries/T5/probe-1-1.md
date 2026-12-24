5706387a84ec88507b30b25b56c5a9d2390a6313
family=pr-statement-missing
form: the note claims a pull request statement that does not exist yet
command: grep -n -F 'pull request' .dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/t5-combined.md
before:
  6:- So whichever of the two changes merges second must run `tests/sweep` and `tests/asks` with both changes in. The pull request says the same.
coupled: the description of the pull request this run opens after the last task

family=exit-trailer-not-own-line
form: a line that only ends with the exit trailer is taken as the trailer
command: grep -n -F '_EXIT' src/superclaude/cli/sweep/asks.py
before:
  384:_EXIT_TRAILER = re.compile(r"\[exited with code (\d+)\]\Z")
  421:    trailer = _EXIT_TRAILER.search(body)
coupled: _exited_output (both the answering read and the id-only read use it)
after:
  6:- So whichever of the two changes merges second must run `tests/sweep` and `tests/asks` with both changes in. No pull request exists yet: this run opens it after the last task, with the description 
  384:_EXIT_TRAILER = re.compile(r"^\[exited with code (\d+)\]\Z", re.MULTILINE)
  421:    trailer = _EXIT_TRAILER.search(body)
