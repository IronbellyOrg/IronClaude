| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-post-release-protocol/SKILL.md` | touched | This is the main protocol file; it contains the tag lookup, previous-tag diff baseline, and the five-workstream instructions that the issue asks to change. |
| `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md` | touched | This reference defines the additive diff baseline and maps changes to workstreams D and E, so it must match the new manifest-based baseline and A/B/C-only model. |
| `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md` | touched | This reference describes workstream execution and writing guides, so it is a protocol reference that must be checked and updated for the removal of workstreams D and E. |
| `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md` | touched | Its table of contents and dedicated sections describe workstreams D and E and their guide templates, which the issue removes. |
| `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json` | touched | This template has D and E workstream records and user/sysop guide coverage fields that the issue says to remove. |
| `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md` | touched | This report template includes D and E coverage columns, workstream sections, and a test-guide artifact entry that must be removed. |
| `src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md` | touched | The issue explicitly says to delete this guide template. |
| `src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md` | touched | The issue explicitly says to delete this guide template. |
| `src/superclaude/commands/post-release.md` | touched | The command summary and output-directory description mention five workstreams and test guides, and the issue explicitly requires removing the pre-tag route from the command text. |
| `src/superclaude/core/HOW-WE-WORK.md` | touched | The routing row describes post-release as producing human test guides; the issue identifies this routing guide as a shared file to update. |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | copy | This is the plugin copy of `src/superclaude/core/HOW-WE-WORK.md`, and the issue requires the two routing-guide files to remain identical. |
| `tests/skills/test_post_release_base_branch.py` | touched | The issue calls for new tests here covering exact tag matching, the manifest-based baseline, and removal of the pre-tag route and workstreams D and E. |
| `tests/unit/test_cli_install.py` | touched | The issue calls for an edit to this test alongside deletion of the two guide templates; its template inventory includes both guide-template paths. |
| `tests/recommend/fixtures/routing_refresh_cases.json` | touched | Its post-release fixture asks for human test guides and expects them as outputs, so it must be aligned with the changed command behavior. |
| `docs/user-guide/commands.md` | touched | This guide contains the post-release command description and examples, which must reflect the updated command behavior. |
| `CHANGELOG.md` | touched | The issue explicitly names this shared file for the new changelog entry. |