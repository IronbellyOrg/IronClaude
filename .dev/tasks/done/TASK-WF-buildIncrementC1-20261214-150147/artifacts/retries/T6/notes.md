25e71b2b27c8869720e5c49ee400b49e66f9c82e
F1.1 medium (follow-up candidate): src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py:557 probe_task says None when there is none or more than one, but a probe journal with two created ids and no released between raises E-CLK-STATE-INVALID through events() (journal.py:325-329). Recorded in deviations.md. The only caller is the C-0 write half cleanup, not built here.
F1.2 note: test_mapping_journal.py:441 the "incrementally maintained" mapping is rebuild called after each append, because append never writes the mapping (deviations.md). The test still fails if rebuild depends on an earlier mapping file.
F1.3 note: journal.py:669 unmapped_matches has a fifth argument team_slug (deviations.md).
F1.4 note: journal.py:81 the disagreeing-events check compares only intent, created, adopted and imported events on named fields (a reading choice; deviations.md).
