cc04755e5b9e778f7b47c3c06aa7c2e5cd9908c8

family: overbroad-glm-claim
defect: a sentence in a changed file claiming GLM is never used anywhere
search: grep -n -i -e "never picked" -e "never hands out" -e "GLM is never" src/superclaude/cli/swarm/transports/openai_compat.py src/superclaude/cli/swarm/commands.py
before:
  src/superclaude/cli/swarm/transports/openai_compat.py:206 "GLM is never picked automatically"
coupled: none in these two files
