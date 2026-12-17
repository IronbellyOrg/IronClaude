sha256 of the file the reader was given: 27201867291355b2151e0bccec2aa5c7439456a1aa7b78b910b91720f081085c
reader prompt: ./artifacts/reader-prompts/final-design-docs-read-2.md

| Status | Result |
|---|---|
| DONE | Read the install-folder paragraph (line 516) and the `test_state.py` bullet's amend sentence (line 872) against the code. Sent the full report to team-lead. |
| NEXT | None. |

I found one omission and no wrong statements.

**O1, complete-claiming:** The text says "every later verb of that run refuses". `status` does not refuse a stopped run.
- Every verb that needs a run goes through the stop check at `scripts/iterplan.py:390-399`, via `state.hold` or `refuse_if_stopped`.
- `status` skips that check, so it runs on a stopped run and exits 0.
- `status --final` explicitly skips its lock refusal for a stopped run (`scripts/lib/closeout.py:463-475`).
- `data/error-codes.json:132` says "status does not".

**Notes, wording only:**
- "The config file the run was started with" is true only until an amend names a different `--config` path.
- The folder hash skips `__pycache__` folders and `.pyc` files.
- The record happens once per wave, and again only after a rebuild.

**What held:**
- The six things hashed.
- The end-check recompute.
- Exit 4, and the stop being recorded in `state.json` and `record.md`.
- Nothing stops before a first record exists.
- An edit that changes no value moves no baseline.
- The baseline moves only when a key changed and a worker wave has already recorded one.
- The `test_state.py` amend sentence.

**Not read:**
- I did not grade the "every later verb refuses" wording inside the line 872 bullet, because you limited me to its amend sentence. It carries the same omission.
- I did not check section 18's threat-model claim.
- I did not open `.dev/` or `tests/`.

All code paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.
