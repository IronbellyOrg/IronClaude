5779d0f4af7cb371fb651aec4023a70858587754
family: seed-session-id
defect form: the seeded-label helper picks a session id other than the constant SESSION_ID that Task 4 names for line 1 of the label.
command: grep -n -F -e 'uuid.uuid4' -- tests/unit/test_ccsession_tag.py
before-output (touched file; run by /tmp/rf925-probe-T4.sh): 2 hits: line 2172 (`_repo_name`, a repository name, not a session id) and line 2194 (`_seed_repo_label`, `session = session or str(uuid.uuid4())`).
coupled sites: `_seed_label` (line 2057 region) writes SESSION_ID to line 1 of its label; the Task 5 intro line of the plan says `SESSION_ID` in Tasks 6 and 7 stands for an id unique to the test, which a test gets by passing its own id to `_seed_repo_label`; no other line depends on the default.
after: re-run of the probe command after the fix: the only remaining hit is `_repo_name` (a repository name); `_seed_repo_label` now defaults to SESSION_ID and returns the id it used.
