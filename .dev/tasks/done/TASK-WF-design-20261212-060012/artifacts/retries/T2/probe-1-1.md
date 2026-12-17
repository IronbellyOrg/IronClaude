e982a1d32745e07809424255aa605be1b9395bf4
family dirty-scope
  defect form: _dirty exempts tracked changes under the always-staged task folder
  command: grep -n -F -e "dev/tasks" -- scripts/release_prep.py
  before: 299:    prep paths, a notes file, untracked files under .dev/, and .dev/tasks (always staged)."""|305:        if path.startswith(".dev/tasks/") or (untracked and path.startswith(".dev/")):|
  coupled sites: the _dirty docstring (the sentence that lists the allowed paths) and the PREP_PATHS comment
family base-field
  defect form: a refusal call that prints version= but no base=
  command: grep -n -E -e "version=version,$" -- scripts/release_prep.py
  before: 147:            version=version,|154:            version=version,|260:                version=version,|268:                version=version,|279:                version=version,|291:            version=version,|415:            version=version,|423:                version=version,|430:                version=version,|451:            version=version,|
  coupled sites: _context (origin, bad_version) and cmd_propose (tag_list_failed, not_above, tag_exists)
  after (dirty-scope): 
  after (base-field, lines still ending version=version,): 147:            version=version,|154:            version=version,|262:                version=version,|270:                version=version,|281:                version=version,|293:            version=version,|418:            version=version,|427:                version=version,|435:                version=version,|457:            version=version,|
family propose-next-text (added at the A2 failure)
  defect form: the no-version PROPOSED next: text lacks the literal X.Y.Z
  command: grep -n -F -e "release-prep X.Y.Z" -- scripts/release_prep.py
  before: (no hit in the next: text)
  after (propose-next-text): 462:        "pick one of the candidate versions above and run /sc:release-prep X.Y.Z",|
