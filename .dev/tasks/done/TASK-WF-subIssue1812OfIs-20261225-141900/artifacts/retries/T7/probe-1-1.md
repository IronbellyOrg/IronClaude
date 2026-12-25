25c5f56c6dc63614ed3cda5c15f41571b588ab53
family: test-misses-named-flag
defect form: a new test that the task says runs through the run command with the transport option sets the transport kind in the job file instead, so the option is never passed
command: grep -n -e '"--transport"' -e 'spec\["transport"\]\["kind"\]' tests/swarm/test_model_pool_guard.py
before:
145:            "--transport",
224:    spec["transport"]["kind"] = "openai_compat"
coupled sites: tests/swarm/test_model_pool_guard.py _run_proxy_job (the only helper that runs the command for the two new tests); line 145 is an older test of the file and is not part of this family; the direct run_preflight tests and the background parent test use a job file whose kind is openai_compat, as the task text says for them
after:
145:            "--transport",
224:    spec["transport"]["kind"] = "openai_compat"
286:    spec["transport"]["kind"] = "stub"
295:            "--transport",
