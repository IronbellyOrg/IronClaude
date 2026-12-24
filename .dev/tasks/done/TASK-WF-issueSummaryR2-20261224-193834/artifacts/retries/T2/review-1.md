cc04755e5b9e778f7b47c3c06aa7c2e5cd9908c8 513c158d5149cdd9611713b2a2afa8e2c6b60627
T2.AC1 met src/superclaude/cli/swarm/transports/openai_compat.py:219, tests/swarm/test_coder_tier_env_2026_10.py:185
T2.AC2 met tests/swarm/test_coder_tier_env_2026_10.py:193
T2.AC3 met ./artifacts/t2-tests.log:80
T2.AC4 met src/superclaude/cli/swarm/transports/openai_compat.py:184
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/swarm/transports/openai_compat.py:206 anchor=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:758 chk=n,y,n,n family=overbroad-glm-claim fix=Narrow the sentence to what this function does first=A1 origin=new: The new docstring says "GLM is never picked automatically". The gateway shim still runs GLM automatically when no other model can.
F1.1 resolved
