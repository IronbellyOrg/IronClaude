0956edb660e320a18c4d7ab8950c7f0cc37fe1c4

## family sha-installed

- defect form: a record that must give the sha256sum of each compared file gives it for some copies and not for the installed one, without naming the gap.
- search command: `grep -n -F -e 'sha256' -e 'hash' -- docs/designs/peer-coordinator-real-prompt-check.md`
- before-output: hits at lines 30, 31, 47, 61, 62, 63, 88, 100 and 125; none says the installed whole-file hash is absent.
- coupled sites: line 61 (hash of the transcribed extract), line 63 (whole-file hashes of two copies), line 100 (Limits, no byte comparison), line 125 (re-check command for the worktree copy).
