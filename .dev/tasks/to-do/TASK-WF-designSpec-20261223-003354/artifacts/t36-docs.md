# Task 36 docs checks

`grep -rn -i "temporary v0\|temporary-v0" docs`:
no hit

`grep -rn -i "schandoff---session-log" docs`:
docs/user-guide/commands.md:47:| [`/sc:handoff`](#schandoff---session-log-to-handoff-document) | Turn one session log into a handoff documen

`grep -rn -i "temporary.*handoff" docs`:
no hit

Changed docs files: docs/user-guide/commands.md, docs/developer-guide/coordinator-standing-interface.md, docs/testing/v6.4.1/post-release-report.md, docs/testing/v6.4.1/post-release-manifest.json.
