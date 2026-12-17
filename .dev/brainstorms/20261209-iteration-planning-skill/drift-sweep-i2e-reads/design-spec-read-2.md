sha256 of the file the reader was given: 8a099e230013b2e576cd63062e5e3aafb1ea728f96e14b4e552e3c44074b6f54
reader prompt: ./artifacts/reader-prompts/design-spec-read-2.md

| Status | Result |
|---|---|
| DONE | Read the `--amend-config` sentence (line 518 of `design-spec.md`) against the code and sent the full report to team-lead. |
| NEXT | None. |

**Result:** The sentence has no wrong statements. It has one omission, and the omission does not claim to be the whole rule.

- **The omission:** after an amend that takes in a changed key, a wave that has started but not yet been end-checked can still stop. The amend rewrites `config.lock.json` and `facts.json`, and neither is on the driver-own list in `workers.py:42-43`. The end check (`workers.py:511-536`) flags the changed `config.lock.json` as a change outside the workers' stubs and raises `E-ITER-OVERWRITE-REFUSED`. I did not run any of this.
- **What matched the code:**
  - The baseline reset only happens when a key changed and a worker wave has already recorded a baseline.
  - An edit that changes no value moves nothing.
  - Both the next wave start and the end check of a started wave stop the run in that case.
- **Not checkable:** the flag name `--amend-config` itself. The driver flag is `--amend` on `intake --run`, and SKILL.md:30 maps the two.
