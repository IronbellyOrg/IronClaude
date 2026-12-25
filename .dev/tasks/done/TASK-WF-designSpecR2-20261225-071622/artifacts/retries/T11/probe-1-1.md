55d84bbdcf220dd368c743e83137f52c39dd28ea
family: artifact-reason-wrong, waiting-list-incomplete
defect form: an entry of `artifacts/t11-docs.md` gives a reason that points at the wrong part of the skill or the wrong line of a document, or a left sentence about the agent in one of the eight documents has no row in the waiting table.
command: grep -n -e 'Wave' -e '^[0-9]\. `docs' -e '^| `docs' .dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/t11-docs.md
before:
21:5. `docs/user-guide/codegraph.md`: lines 124 and 126 say the command and the agent ask codegraph first and fall back to Grep and Read. Still true for the command (skill Wave 0 and Wave 2). No change.
waiting table rows: G03-review-reflect.md 424, 419, 422; agents.md 636; codegraph.md 124; model-aliases.md 47, 58; agent-dispositions.md 24.
coupled sites: the other "Read, not changed" entries (agents.md:636, model-aliases.md:47 and :58, agent-dispositions.md:24, plugin-mirror.md:24) were read again against the documents and name the right lines. A search of the eight documents for the agent's name gives G03-review-reflect.md lines 3, 70, 410, 415, 419; lines 3 and 410 are a front-matter list and a heading, not sentences about its tools or text. Lines 70, 412 and 415 were missing from the waiting table and were added.
after:
21:5. `docs/user-guide/codegraph.md`: line 124 says the command and the agent ask codegraph first and fall back to Grep and Read. Still true for the command (skill Wave 1 step 8, the readiness check, and Wave 3, the lookups). Line 126 says the command calls `/sc:impact` for context only; still true (skill Wave 1 step 9). No change.
waiting table rows: G03-review-reflect.md 424, 412, 415, 70, 419, 422; agents.md 636; codegraph.md 124; model-aliases.md 47, 58; agent-dispositions.md 24.
