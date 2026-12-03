8ef03820507c2d9ba6ee1404e8e040f288149cf4
Implementer claims (not evidence):
Built tests/skills/test_coordinator_startup_contract.py: five check functions that take a skill directory (ordering, refusal, precedence, no vendored guide, installed paths) and thirteen tests, most of them mutation cases on a shutil.copytree copy in tmp_path.
Chose static text checks because the skill is Markdown plus one shell loader; the loader's behaviour is tested separately in T3.
After A1 the fix pass tightened the first-command check, the contract-label check and one mutation case.
Believed T4.AC1 met: the four required mutation cases exist (swap Wave 0 and Wave 1, remove the refusal code, add a role-heading file, add a src/superclaude/ path).
Believed T4.AC2 met: the whole tests/skills suite passed before the fix and the three focused files passed after it.
