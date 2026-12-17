7bf370f76e98290f405139900ff2a7a2ceeaf465
family read-only-text-scan
  defect form: a read-only check built on list structure only misses a write verb written as text
  command: grep -n -E -e "git (push|commit|add|merge)" -- scripts/release_prep.py
  before: 0 hits in the script
  coupled sites: test_the_source_holds_only_read_verbs
  after (read-only-text-scan): 0 hits in the script; the text scan test is in tests/release_prep/test_script_rules.py
  after (F5.1 gh verb of a literal list): rule added in the read-only test
