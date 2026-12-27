# Reference search for the two index files (issue 1788, task 3)

Search: git grep -n -F 'PROJECT_INDEX' outside .dev and .claude-audit, after the edits.

Remaining hits are dated records (docs/releases/v6.0.0.md, docs/testing/) and test sample data (tests/skills/fixtures/stoprule/). None tells anyone to read or write the removed files.

## Every file that hit, with its hit count (tree before the removal)
Command: git grep -c -F PROJECT_INDEX 3584d954dd -- . (same exclusions)
```
README.md:1
agents/sc-repo-index.md:3
docs/generated/contributor-knowledge-base/repository-overview.md:1
docs/releases/v6.0.0.md:2
docs/testing/master-51f0c9a1/audit.log:1
docs/testing/master-51f0c9a1/post-release-report.md:3
docs/testing/v6.4.0/audit.log:1
docs/testing/v6.4.0/post-release-manifest.json:2
docs/testing/v6.4.0/post-release-report.md:3
plugins/superclaude/agents/repo-index.md:3
src/superclaude/agents/repo-index.md:3
src/superclaude/execution/reflection.py:1
tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md:1
tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md:1
```
Classes: removed (PROJECT_INDEX.md, PROJECT_INDEX.json). Updated in this task (README.md, the three repo-index agent texts, src/superclaude/execution/reflection.py, docs/generated/contributor-knowledge-base/repository-overview.md). Kept as dated records (docs/releases/, docs/testing/). Kept as test sample data (tests/skills/fixtures/).
