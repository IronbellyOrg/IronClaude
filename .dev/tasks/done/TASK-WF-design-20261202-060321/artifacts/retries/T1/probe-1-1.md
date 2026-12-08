917af10fb63c0550004d40cdea4ba0a771c4bfc1
family=missing-no-stage-negative-case
defect form: a negative case an AC lists is absent from the test list
command: grep -n -e "stage research" tests/issue_watch/test_launch.py
before-output:
36:PROMPT = "/sc:issue --claim 9 --pipeline none --stage research"
45:        == "/sc:issue --claim 9 --pipeline none --stage research"
111:        "/sc:issue --claim 9 --pipeline none --stage research --submit",
112:        "/sc:issue --claim 9 --pipeline worktree --submit --stage research",
113:        "/sc:issue --claim 9 --pipeline none --submit --stage research",
175:        (1, "/sc:issue --claim 1 --pipeline none --stage research"),
176:        (999999999, "/sc:issue --claim 999999999 --pipeline none --stage research"),
201:        "/sc:issue --claim 9 --pipeline none --stage research",
coupled sites: tests/issue_watch/test_security_invariants.py NO_STAGE_PROMPTS loop (launcher acceptance)
