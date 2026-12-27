# T7: reference search before deleting plugin-mirror.md

Command: git grep -n -F plugin-mirror.md -- . (excluding .dev and .claude-audit)

docs/developer-guide/README.md:62:- [The Plugin Mirror](plugin-mirror.md): what `plugins/superclaude/` holds, which files a test ties to the source, and what to
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:986:`plugins/superclaude/` is a separate, hand-kept, partial copy for plugin installs
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1058:9. **Check the plugin copy.** A new file has no twin under `plugins/superclaude/
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1125:- `make build-plugin` runs `scripts/build_superclaude_plugin.py`. It copies the 
docs/developer-guide/documentation-index.md:128:- [The Plugin Mirror](plugin-mirror.md) - What `plugins/superclaude/` holds, which files a test ties to the sour
docs/developer-guide/test-suite-and-ci.md:40:| The plugin drift list and the plugin counts; the repo name on every `gh` call | `tests/skills/test_release_testin
docs/testing/v6.4.0/post-release-manifest.json:1575:      "tech_doc": "created: docs/developer-guide/plugin-mirror.md",
docs/testing/v6.4.0/post-release-manifest.json:2903:        "docs/developer-guide/plugin-mirror.md",
docs/testing/v6.4.0/post-release-report.md:76:- **Created (5):** `docs/developer-guide/release-pipeline.md` (branch roles, the release commands and what is buil
docs/testing/v6.4.1/post-release-manifest.json:68:      "to": "mirror of the sc-workflow files above (docs/developer-guide/plugin-mirror.md)"
docs/testing/v6.4.1/post-release-manifest.json:1683:      "tech_doc": "created: docs/developer-guide/plugin-mirror.md",

The two developer-guide index pages, the developer guide and test-suite-and-ci.md are updated in this task. The hits under docs/testing are dated release records and stay.
