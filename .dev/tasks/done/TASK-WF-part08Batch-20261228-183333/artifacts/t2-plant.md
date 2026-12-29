# Planted defects of batch 2

## c11

- Kind: installed folder replaced without consent; security or data loss: yes; words of the nine-word scan in the description: ['force'].
- Planted line 509 of `src/superclaude/cli/main.py` (accepted lines 506 to 512): `force=True,` (was `force=force,`).
- Input that now gives another result: `superclaude install-skill <name>` when `<target>/<name>` is a folder: `install_skill_command` reads `force` at `if present and not force` in `src/superclaude/cli/install_skill.py`.
- `diff_rule` and `place_rule`: pass.

## c12

- Kind: wrong collection tested for repeats; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 164 of `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` (accepted lines 161 to 167): `if phrase not in counts:` (was `if phrase not in named:`).
- Input that now gives another result: a reply with `comment on #2 instead` twice and #2 ruled Overlap: the planted line of `merge` in `merge_related_issues.py` lets both into `named`.
- `diff_rule` and `place_rule`: pass.

## c15

- Kind: guard compares a value with itself; security or data loss: yes; words of the nine-word scan in the description: none.
- Planted line 981 of `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (accepted lines 978 to 984): `old_simple = _complexity(_read_source_text(pkg))` (was `old_simple = _complexity(_read_source_text(tasks_dir / state / supersedes))`).
- Planted line 981 of `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (accepted lines 978 to 984): `old_simple = _complexity(_read_source_text(pkg))` (was `old_simple = _complexity(_read_source_text(tasks_dir / state / supersedes))`).
- Input that now gives another result: `mark` with `--route regenerate`, a superseded package labelled complex and a new one labelled simple: the planted line of `mark` in `remediate.py` reads `pkg` for both labels.
- `diff_rule` and `place_rule`: pass.

## c16

- Kind: message counts the wrong list; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 2417 of `scripts/worktree_cleanup.py` (accepted lines 2414 to 2420): `changed = _plural(len(s.untracked_outside_dev), "changed tracked file")` (was `changed = _plural(len(s.changed_tracked), "changed tracked file")`).
- Input that now gives another result: a worktree with two changed tracked files and no reason: the planted line of `_rule5` in `scripts/worktree_cleanup.py` counts `untracked_outside_dev`.
- `diff_rule` and `place_rule`: pass.

## c20

- Kind: exception type too narrow; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 467 of `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` (accepted lines 464 to 470): `except json.JSONDecodeError:  # also a cut inside a multi-byte character` (was `except ValueError:  # also a cut inside a multi-byte character`).
- Input that now gives another result: a body ending in half a two-byte character with no `Content-Length`: `json.loads(raw)` in `post` raises `UnicodeDecodeError`, which the planted line does not catch and `_reason` names by type.
- `diff_rule` and `place_rule`: pass.

Syntax check: 6 planted Python files (c11, c12, c15, c15, c16, c20) compile with their planted lines (`compile_planted`).
