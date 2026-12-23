| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-post-release-protocol/SKILL.md` | touched | The skill permits a confirmed pre-tag run, chooses a previous tag independently of manifests, and describes five workstreams. |
| `src/superclaude/commands/post-release.md` | touched | The command describes five workstreams and includes the two human-test guides in its output. |
| `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md` | touched | The additive procedure maps changes to the two guide workstreams and says the report summarizes all five workstreams. |
| `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md` | touched | The playbook contains the procedures for both guide workstreams and describes five workstreams. |
| `src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md` | touched | The evidence rules explicitly refer to expected results in workstreams D and E and to workstream E finding no sysop surface. |
| `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json` | touched | The manifest contains guide coverage fields and entries for both workstreams to be removed. |
| `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md` | touched | The report template contains guide columns, sections for both guide workstreams, and a test-guide artifact. |
| `src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md` | touched | This is the user-facing guide template the issue asks to delete. |
| `src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md` | touched | This is the sysop-facing guide template the issue asks to delete. |
| `src/superclaude/core/HOW-WE-WORK.md` | touched | Its tagged-release follow-through row says the command produces human test guides, and the issue calls for updating the routing guide. |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | copy | This is the plugin copy of the routing guide, and the parity test compares it byte for byte with the source guide. |
| `tests/skills/test_post_release_base_branch.py` | touched | The issue calls for new checks here for exact tag matching, the manifest baseline, and removal of the guide workstreams. |
| `tests/unit/test_cli_install.py` | touched | Its installed-file inventory lists both guide templates that the issue asks to delete. |
| `tests/recommend/fixtures/routing_refresh_cases.json` | touched | Its post-release case expects human test guides in both the request and the stopping result. |
| `docs/user-guide/commands.md` | touched | Its post-release description says the command produces human-run test guides, which the issue removes. |
| `CHANGELOG.md` | touched | The issue explicitly calls for a new changelog entry describing the change. |
| `tests/core/test_how_we_work_routing_table.py` | wording-pin-test | Its post-release case requires specific routing-row phrases, including “tagged commit” and “consolidated-plan gate.” |