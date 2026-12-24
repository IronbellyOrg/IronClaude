d3099f90df434fcde36a6b87c4c5b914b91de1bc 259d58e5b3a434d731e3f0da45e90f13b9ae1b2a
- T2.AC1: met. docs/getting-started/installation.md:643-651, src/superclaude/cli/user_settings_defaults.json:34-44
- T2.AC2: met. docs/getting-started/installation.md:410-412
- T2.AC3: met. T2.AC3@docs/getting-started/installation.md:407, docs/getting-started/installation.md:412-416
- T2.AC4: met. CHANGELOG.md:7-9
F1.1 sev=blocking trigger=B2 ac=scope at=docs/getting-started/installation.md:413 anchor=src/superclaude/hooks/scripts/reject-workspace-writes.sh:28 chk=n,y,n,n family=guard-scope-overclaim fix=Say the guard refuses writes only into `.claude/skills/<skill-name>-workspace/` first=A1 origin=new: The paragraph says the plugin puts its folders beside whichever skill it tests, and that the guard refuses writes "there". The guard only matches paths under `.claude/skills/`.
