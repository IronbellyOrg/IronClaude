4267ee27eec26e3a4da3a869adafa04e15a0abe0
family t14-m01-m04-tests/t14-m02-test/t14-r1: duties tests and rule for continuation, stage progress and leftover files
cmd: grep -n -E -e continue.done -e stage.done -e result.done -- tests/skills/test_worker_contract.py src/superclaude/core/WORKER-CONTRACT.md
before:
tests/skills/test_worker_contract.py:3511:        "`continue.md`", "`continue.done`", "run note", "`STAGE_MOVE
tests/skills/test_worker_contract.py:3530:    assert "renames `result.md` to `result.done`" in b
tests/skills/test_worker_contract.py:3531:    assert "renames `stage.md` to `stage.done`" in b
tests/skills/test_worker_contract.py:3579:        "`continue.done` and sends nothing (M-01)"
tests/skills/test_worker_contract.py:3584:    assert "renames `continue.md` to `continue.done`, and a failed p
src/superclaude/core/WORKER-CONTRACT.md:304:- **Stage progress.** At each wake the coordinator reads `<worktre
src/superclaude/core/WORKER-CONTRACT.md:306:- **Continuation of Implement.** Only through `<worktree>/.dev/iss
coupled sites: docs/designs/issue-watcher-status-pipelines.md 14.5 and 14.7
after:
tests/skills/test_worker_contract.py:3516:        "`continue.done`",
tests/skills/test_worker_contract.py:3540:    assert "renames `result.md` to `result.done`" in b
tests/skills/test_worker_contract.py:3541:    assert "renames `stage.md` to `stage.done`" in b
tests/skills/test_worker_contract.py:3554:        "it also renames `stage.md` to `stage.done` when the live St
tests/skills/test_worker_contract.py:3565:        "it renames any existing `stage.md` to `stage.done` and any 
tests/skills/test_worker_contract.py:3566:        "to `result.done`"
tests/skills/test_worker_contract.py:3580:        and "renames any existing `stage.md` to `stage.done` and any
tests/skills/test_worker_contract.py:3589:        "Right after `complete` the coordinator renames `result.md` 
tests/skills/test_worker_contract.py:3594:        "`complete` already renamed it to `result.done`, and writes 
tests/skills/test_worker_contract.py:3608:        "`continue.done` and sends nothing (M-01)"
tests/skills/test_worker_contract.py:3629:    assert "renames `continue.md` to `continue.done` and sends nothi
tests/skills/test_worker_contract.py:3645:        "after a successful send the coordinator renames `continue.m
tests/skills/test_worker_contract.py:3685:        "`continue.done` and sends nothing (M-01)"
tests/skills/test_worker_contract.py:3691:        "renames `continue.md` to `continue.done`, and a failed prob
src/superclaude/core/WORKER-CONTRACT.md:304:- **Stage progress.** At each wake the coordinator reads `<worktre
src/superclaude/core/WORKER-CONTRACT.md:305:- **Continuation of a person's move out of In review (Research, Sp
src/superclaude/core/WORKER-CONTRACT.md:306:- **Continuation of Implement.** Only through `<worktree>/.dev/iss
