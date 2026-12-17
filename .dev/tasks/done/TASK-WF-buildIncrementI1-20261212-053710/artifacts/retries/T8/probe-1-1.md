895f5df52fb0205f23c9328c0459560833ca0020
## review r1-1 (A1): blocking family named-stop-code-without-raise (F1.1)
defect form: an error code the task names for a check has no code path that raises it
command: grep -n -E 'E-ITER-[A-Z-]+' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
before-output:
   E-ITER-GH-AUTH, E-ITER-WRITER, E-ITER-REPO-UNREADABLE, E-ITER-REPO-REFUSED (x2), E-ITER-PROJECT-FIELD (x2), E-ITER-NO-ITERATION (x2), E-ITER-NO-REVIEW-ENGINE, E-ITER-CONFIG-INVALID; no E-ITER-REPO-RENAMED
coupled sites: read_repositories, gather, the intake handler (recorded facts on a resume), test World bodies
after:
70:    name), is `E-ITER-REPO-RENAMED` (exit 4, naming both)."""
83:            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is configured as {r['repo']} but GitHub says {live_name or 'nothing'}", 4)
86:            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is {r['repo']} but its node id differs from the one this run recorded", 4)
