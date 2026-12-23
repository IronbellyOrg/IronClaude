ebc9ca92265b3e8f3a031d84fdfd2b33ddcff978

## Family: refusal-token-catalog

defect form: a refusal name the helper can print is missing from the table of refusal names.

command:

```
grep -rn -o -E -e '`bulky-evidence[a-z-]*`|^\| `dev-copy-path`[^|]*' -- src/superclaude/skills/sc-git-protocol plugins/superclaude/skills/sc-git-protocol
```

before:

```
src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:56:`bulky-evidence`
src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1404:`bulky-evidence`
src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1896:`bulky-evidence`
src/superclaude/skills/sc-git-protocol/scripts/vcs.py:49:`bulky-evidence`
src/superclaude/skills/sc-git-protocol/refs/commit.md:35:`bulky-evidence`
src/superclaude/skills/sc-git-protocol/SKILL.md:62:`bulky-evidence`
src/superclaude/skills/sc-git-protocol/SKILL.md:92:| `dev-copy-path`, `outside-repo`, `directory-entry`, `path-unrepresentable`, `gitlink`, `legacy-run-folder`, `too-many-paths` 
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:56:`bulky-evidence`
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1404:`bulky-evidence`
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1896:`bulky-evidence`
plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:49:`bulky-evidence`
plugins/superclaude/skills/sc-git-protocol/refs/commit.md:35:`bulky-evidence`
plugins/superclaude/skills/sc-git-protocol/SKILL.md:62:`bulky-evidence`
plugins/superclaude/skills/sc-git-protocol/SKILL.md:92:| `dev-copy-path`, `outside-repo`, `directory-entry`, `path-unrepresentable`, `gitlink`, `legacy-run-folder`, `too-many-paths` 
```

coupled sites: SKILL.md line 62 and the table row; the plugin copy; tests/skills/test_git_protocol.py.
after:

```
62:`bulky-evidence`
92:| `dev-copy-path`, `outside-repo`, `directory-entry`, `path-unrepresentable`, `gitlink`, `legacy-run-folder`, `too-many-paths`, `bulky-evidence` 
```
