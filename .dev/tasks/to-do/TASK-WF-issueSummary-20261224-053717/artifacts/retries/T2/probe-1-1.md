564e150614158b5d89eb77e64c9e6ea5fd352c79
family: vacuous-test
form: a second-page test whose assertion also holds when the lookup finds nothing
command: grep -n -F -e "--cursor" tests/asks/test_module_relay.py tests/asks/test_run_discovery.py tests/coord_watch/test_target.py
before: tests/asks/test_module_relay.py second-page test uses the scan's own Run id; the discovery and watcher tests assert the found id directly with no fallback
coupled sites: none
after: the second-page row uses an id the scan does not name
