13d72f5b5ebffa0dae2655b0bf78420dbff51441

family: case-insensitive-skip-untested
form: no sweep test where the allowed owner and the config owner differ in letter case
command: grep -n -e ignores_case tests/issue_watch/test_dispatch.py
before:
(no hits)
coupled: src/superclaude/cli/issue_watch/dispatch.py (_owner_left_out)
after:
897:def test_the_owner_check_of_a_loaded_config_ignores_case(

family: named-test-not-updated (second probe)
form: a config object in a test names an owner outside the two
command: grep -rn -E Other-Org|octo/ tests/issue_watch/test_cycle.py
after:
6274:    "repo", ["Other-Org/Other.Repo", "ironbelly/personal", "SomeoneElse/IronClaude"]
