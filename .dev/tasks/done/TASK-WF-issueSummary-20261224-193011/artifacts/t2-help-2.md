argv: uv run superclaude evidence check --help
exit code: 0
result: pass
complete: yes
summary: kind=command kept=17 of=17 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t2-help-2-20261224T195845Z-5bc70932.log sha256=5bc70932a8dc08c166967b197e40c0b5aa37e031da36597b7b99457560e9a811 bytes=813 lines=17 redactions=0
@@ raw 1-17 sha256=5bc70932a8dc08c166967b197e40c0b5aa37e031da36597b7b99457560e9a811
Usage: superclaude evidence check [OPTIONS] [PATHS]...

  Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide.

  It also refuses a summary with a missing or wrong header in a package's
  artifacts folders and in .dev/implement/. A file counts as a summary there
  when it is a retry extras or attempt file, or has a line outside a code
  fence that starts "raw: .dev/evidence/", "summary: kind=" or "@@ raw ". No
  other file is noticed, and neither is one with a planning document's or a
  source file's name.

Options:
  --staged       Check the index against HEAD.
  --range A...B  Check every commit in it.
  --files        Check the work-tree bytes of PATHS.
  --exclude REF  With --range: also leave out the commits REF has. Repeatable.
  --help         Show this message and exit.
