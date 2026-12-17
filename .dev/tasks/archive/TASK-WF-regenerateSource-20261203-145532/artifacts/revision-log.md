# Revision 4 log

- old package: TASK-WF-regenerateSource-20261203-133034
- new package: TASK-WF-regenerateSource-20261203-145532
- old plan sha256: 4ca59f2ed9ea05aa3527a5b16a841920242604aa3fe44ad80216ebde498a4fd2
- review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-133034/artifacts/rereview-cycle1.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 0, "note": 0}

## Fix map

## Fix map

Owner-directed change (relayed by the coordinator after `git bundle verify -` was found to fail on git 2.47.3 for a bundle with prerequisite commits): the bundle is created and verified as a file in a private temporary folder, the scans run, and only then the bundle parts are written into the evidence partial folder; the temporary file and folder are deleted on every path.

```fixmap-v1
{"id": "OWNER-1", "action": "applied", "reason": "Tasks 4 and 7 and the Constraints now use a private temporary bundle file (register_tempdir, mode 700, removed in a finally block) and real git bundle verify <file>, with acceptance checks that forbid stubbing the verify command."}
```
