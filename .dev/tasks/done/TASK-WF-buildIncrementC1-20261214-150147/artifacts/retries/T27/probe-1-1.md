3d33e1ca2aa962c372536bfc8db5159bef42ee9f
## family ref-size-cap
defect form: a ref under the skill's refs folder that is longer than the plan Constraints cap of 60 lines (refs/files.md was 78 lines).
search command: `wc -l src/superclaude/skills/sc-iteration-clickup-protocol/refs/*.md | sort -n` (read-only; any row above 60 other than the total is a hit).
before-output: refs/files.md 78 is the only ref above 60; the others are errors.md 38, apply.md 10, approve.md 12, derive.md 43, handmade.md 35, import.md 35, intake.md 44, preview.md 32, read.md 41, return-contract.md 46, rollover.md 43, texts.md 34 (total 491).
coupled sites: refs/errors.md (38 lines, cap 60, equal to data/error-codes.json by count of 32 rows; not changed); templates/build/probe-results.md (no size cap; its row in refs/files.md must keep the mark "scaffold for the C-0 write half, not built in this version"); refs/files.md first table must still name each of the 44 files on disk once (both-way file comparison), including refs/errors.md, refs/files.md and the fourteen templates by class (two A, one P, eleven B); the second table (run and state files) must stay true to DESIGN section 5.2 after regrouping.
