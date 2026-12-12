# Owner order for issue 1285 (recorded 2026-12-11)

- Given by: the owner, about 2026-12-11T14:31Z, relayed to this session in chat.
- Order: the paused ask-net plan of issue 1285 goes first. This plan (Stage 1 of issue 1210) resumes from the ask-net merge commit on integration.
- Effect on this plan: the Constraints line "only Tasks 1 and 3 may be done before the owner has recorded the order" is now met in the sense that the order exists, but the order says to wait for the ask-net merge commit. Task 2 and Tasks 4 to 19 stay not started until that commit is on integration and this branch is rebased or merged onto it.
- State at this record: Task 1 and Task 3 complete in `../progress.md`; Task 2 and Tasks 4 to 19 not started.
- Before resuming: re-read the base commit in `./baseline-sha.txt`. The ask-net merge changes `src/superclaude/cli/asks/`, so the Task 1 baseline records must be retaken on the new base, and the Task 3 pins (`net.PROMPT` hash, the handler pin, the harness argv test) re-checked against the merged code.
- Not recorded here: the three owner-pending rules (retry rule, size stop at Task 8, `latest.json` not written counts as `degraded`). They are still open.
