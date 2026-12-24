4f7c6535c4418477904f615d0140fa91575a4302

## family=time-limit
Defect form: a per-request or per-filing time limit that only a socket-operation timeout or a partial check enforces.
Command: grep -n -E "timeout|_SECONDS|deadline" src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
Before: lines 53-56 (constants), 247 253 (lock), 307 (stale), 380 391 392 396 (post), 427 429 (reason), 441 450 452 458 (send_all).
Coupled sites: send_all passes min(REQUEST_SECONDS, left) to post (line 458), so bounding post bounds the filing.

## family=closed-reason
Defect form: a failed transfer classified as a bad reply.
Command: grep -n -E "read1|IncompleteRead|HTTPException" src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
Before: 394 (read1 loop), 430 (HTTPException is network).
Coupled sites: _reason line 430 maps IncompleteRead, a subclass of HTTPException, to network.

## family=test-isolation
Defect form: a test that does not run inside the temporary git repository.
Command: grep -n -E "def fake\(|def repo\(|pytest.fixture" tests/skills/test_issue_jev_trial.py
Before: 36-37 (repo fixture, opt-in), 328-329 (fake fixture without repo).
Coupled sites: every test in the file; make the repo fixture apply to all of them.
after: time-limit: line 381 (post), 397 (socket timeout), 406 (worker.join, the whole-exchange clock); 472 passes min(REQUEST_SECONDS, left).
after: closed-reason: no read1 left; line 444 maps HTTPException (IncompleteRead) to network.
after: test-isolation: line 36-37 repo fixture is now autouse, so every test runs inside it.
