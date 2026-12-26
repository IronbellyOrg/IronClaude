# Generated records of more than 1000 lines: issue 1765, part 06

Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.

Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):

| Path | Lines | sha256 |
|---|---|---|
| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-1.md` | 1826 | `9fde144a0bf140b0bc791286d78a0bbc0cbad6426fd6ddc7d50ad00e4796c5c3` |
| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-2.md` | 1472 | `b3e19692ab15755231f759d731c20fde2cabcb62007d4f3f4adfc47a1c2c19d9` |

No file in the plan package or in the two archived packages has more than 1000 lines. The folder `.dev/evidence/` is ignored by git.

## Two saved review assignments taken out of the tracked tree

Added on 2026-12-26 after the Evidence guard check of pull request 1933 refused them with the code EVIDENCE-H1 (no-header). Both are saved review assignments, not test summaries: the helper that builds an assignment quoted a test summary outside a code fence and shortened it, which dropped its `raw:` line, so the check reads the file as a summary without a header. The rule for that code says the file is never repaired, moved, copied or edited. The files stay on disk, unchanged, and are not tracked on the branch `ironbelly/issue-1765-p06` (coordinator decision, not owner words; COORD-IronClaude, messages msg_21c9252deaa6, msg_8c6976da1a6e and msg_cc946b88140f). They stay readable in git at commit `a9641506b`, which first added them; that commit is the head of the branch `ironbelly/issue-1765` and of pull request 1933. The check reads every commit of a pull request, so part 06 was put on the new branch as one commit without the two files, and pull request 1933 is replaced.

| Path | Lines | Bytes | sha256 | In git at |
|---|---|---|---|---|
| `.dev/tasks/done/TASK-WF-part06Source-20261226-093534/artifacts/retries/T3/prompt-1-1.md` | 296 | 23590 | `5cb2e65f502a7fd0b53e9f934c9f9089c3483292e6d2423687f5f6aaafe0113f` | `a9641506b` |
| `.dev/tasks/done/TASK-WF-part06Source-20261226-093534/artifacts/retries/T4/prompt-1-1.md` | 497 | 31415 | `5c40598b341091e7306de17ab797daddde51922afda249c7db4739956b2c9de0` | `a9641506b` |
