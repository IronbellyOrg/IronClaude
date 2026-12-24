argv: uv run superclaude evidence check --help
exit code: 0
result: pass
complete: yes
summary: kind=command kept=15 of=15 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t2-help-20261224T195627Z-d01ee9b9.log sha256=d01ee9b9251b4c386ac0cbce7bc18e747e9a341f9a31e86b2ce8307d59da4239 bytes=677 lines=15 redactions=0
@@ raw 1-15 sha256=d01ee9b9251b4c386ac0cbce7bc18e747e9a341f9a31e86b2ce8307d59da4239
Usage: superclaude evidence check [OPTIONS] [PATHS]...

  Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide.

  It also refuses a missing or wrong summary header in a package's artifacts
  folders and in .dev/implement/. A summary is not noticed when it has no
  header line at all and is not a retry extras or attempt file, or when it
  carries a planning document's name.

Options:
  --staged       Check the index against HEAD.
  --range A...B  Check every commit in it.
  --files        Check the work-tree bytes of PATHS.
  --exclude REF  With --range: also leave out the commits REF has. Repeatable.
  --help         Show this message and exit.
