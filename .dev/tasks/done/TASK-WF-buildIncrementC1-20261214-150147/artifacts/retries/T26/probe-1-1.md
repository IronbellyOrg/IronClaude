2084c3ab240a63d5443c1ad47fe5b662e7b91e4f
# family probe for review r1-1

## family narrow-claim (F1.4)
defect form: a ref says a verb writes or checks only X, when the driver also writes or checks Y.
command: grep -n -E 'writes only|only under|reads only|writes nothing|only the' src/superclaude/skills/sc-iteration-clickup-protocol/refs
before-output:
  refs/rollover.md:43:Task items first, then tasks made twice, then parents. For each: post the comment and verify it by its marker line; only then writ
  refs/read.md:3:Read when `read` is next. `read --run <run folder>`. It sends ClickUp GET requests and read-only GitHub calls, and writes only under `l
  refs/intake.md:3:Read when the person starts a run. `intake` takes the start flags and never `--run`. A usage error prints usage and writes nothing.
  refs/apply.md:14:- S7 posts and verifies a comment before the status write, and closes parents last. S8 applies only the named hand-made actions.
after: (the directory form prints "Is a directory" without -r, so the refs/* form of the same command was run)
after: refs/apply.md:14: S7 ... S8 applies only the named hand-made actions. (planned, design only: kept)
after: refs/intake.md:3: A usage error prints usage and writes nothing. (a usage stop happens before any run folder exists: kept)
after: refs/rollover.md:43: ... only then write the status word ... (what a later version would do: kept)
after: refs/read.md: no hit (line 3 now says it writes its data under live/ and records the step in state.json and record.md)

## family name-form (F1.6)
defect form: a ref names an event field, file key or flag by a spelling the code does not use.
command: grep -n -E 'repo_source|sent_sha256|recovery_line|found_by|live_desc_sha256|desc_sha256|origin:|imported_from' src/superclaude/skills/sc-iteration-clickup-protocol/refs
before-output:
  refs/import.md:28:A bare number gets a repository from `default_repo` only when the entry's handoff folder holds a story file of that number with no r
after: refs/import.md:28: now names `repo_sources` (a map from Owner/Repo#N to default-repo) and `unresolved_issues`, the keys journal.py writes (lines 1156-1163); no other hit
coupled sites: every ref sentence that names a key or field of a written file; check each against the writer in the driver or lib.
